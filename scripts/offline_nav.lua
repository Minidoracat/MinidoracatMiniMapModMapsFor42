-- 離線導航：照 Map= 順序載入地圖目錄的 streets.xml，套本包道路修正、加上本包補充道路，用主 MOD 的 NavCore 與 cell 覆蓋規則（makeWinnerOf）算路線。
-- 寫 E2E 情境前，先用它算預期值（可搜名稱數、補前／補後路線長度），不要猜。
-- 用法（repo 根目錄；主 MOD 預設在 ../MinidoracatMiniMapFor42，--main 可換成別的 checkout／worktree）：
--   lua scripts/offline_nav.lua [--main <主 MOD repo 根或 NavRoute.lua>] --map "<地圖目錄>" [--map ...] [--sup <dataset>]... [--legacy-sup] [--drive] [--route sx sy tx ty]... [--dump]
--   --main   主 MOD repo 或 MinidoracatMiniMap_NavRoute.lua；單給 Lua 時，原版道路補丁沿用本機主 MOD。
--   --map    地圖目錄的完整路徑（含 X_Y.lotheader 的那層），照 Map= 順序、第一個優先；原版 Muldraugh, KY 自動補在最後
--   --sup    指定補線；依註冊清單核對上游 mod.info 的 ID、地圖目錄、作者與補線條數後再套用。補線帶 alternate 時
--            照 --map 自動選：沒載 alternate.absentMapDir 就整份改用獨立完整檔，載了用預設（同新主 MOD，不混用）
--   --legacy-sup 照不認得 alternate 的舊主 MOD 一律用預設補線（不從 --main 路徑猜版本）
--   --route  起點與終點；有 --sup 或該目錄有本包道路修正時印補前（作者原始資料）、補後（套修正＋補充道路）兩組
--   --drive  照開車查路（端點權重 12，主 MOD 0.67.0 起會守住分隔道路的車道）；不加＝走路（權重 3）
--   --dump   印出路線的每個點（判斷有沒有跨過某座橋、某條線）
-- 道路修正讀生成的 shared 表（MinidoracatMiniMapModMapsStreetRepairs.lua），照主 MOD 規則逐筆比對 expectedWidth／
-- expectedPoints，相符才換 replacementPoints／replacementWidth，並和主 MOD 抽取一樣帶上 repairIndex／noJunction、
-- 把 navCut 換成 segRemoved（--main 指向還不認得 navCut 的舊主 MOD 時不套，同實機；舊 NavCore 也不認得 noJunction）；
-- hideLabel 只影響顯示，這裡不管。
-- 例：lua scripts/offline_nav.lua --map "D:/SteamCMD/steamapps/workshop/content/108600/3821470553/mods/Coryerdon/common/media/maps/Coryerdon" \
--       --sup coryerdon-2026 --route 7300 5500 7422 6000
-- ponytail: 不重做主 MOD 的跨目錄重複街道去重（seenSig），重複的街通常只會多一份同樣的邊，路線長度不變。
-- 例外：同時載入「自帶整份原版道路的地圖」（馬爾德勞 1993）和裁到原版道路的地圖時，實機只留原版那條、會被裁掉，
-- 這裡還留著複本，路線會算得太短（2026-12-26 西點消防局與商場：這裡 641，實機 2,000）。這種組合以實機為準。
local MAIN_REL = "MOD/MinidoracatMiniMapFor42/Contents/mods/MinidoracatMiniMapFor42/42/media/lua/client/MinidoracatMiniMap_NavRoute.lua"
local mainRoot = "../MinidoracatMiniMapFor42"
local MAIN = mainRoot .. "/" .. MAIN_REL
local PACK = "MOD/MinidoracatMiniMapModMapsFor42/Contents/mods/MinidoracatMiniMapModMapsFor42/42/media"
local VANILLA = "D:/SteamLibrary/steamapps/common/ProjectZomboid/media/maps/Muldraugh, KY"

local function slurp(path)
    local f = assert(io.open(path, "rb"))
    local s = f:read("*a")
    f:close()
    return (s:gsub("\r\n", "\n"))
end

local function block(src, tag)
    local t = tag:gsub("%-", "%%-")
    return assert(src:match("%-%- test:" .. t .. ":start\n(.-)\n%-%- test:" .. t .. ":end"), "主 MOD 找不到 " .. tag .. " 區段")
end

local function base(path)
    return (path:gsub("[/\\]+$", "")):match("([^/\\]+)$")
end

local maps, sups, routes, dump, legacySup = {}, {}, {}, false, false
local approachWeight = 3
local i = 1
while arg[i] do
    local a = arg[i]
    if a == "--main" then
        local p = assert(arg[i + 1], "--main 後面要接主 MOD repo 根或 NavRoute.lua"):gsub("\\", "/"):gsub("/+$", "")
        if p:match("%.lua$") then
            MAIN = p
        else
            mainRoot, MAIN = p, p .. "/" .. MAIN_REL
        end
        i = i + 2
    elseif a == "--map" or a == "--sup" then
        local list = a == "--map" and maps or sups
        list[#list + 1] = assert(arg[i + 1], a .. " 後面要接值")
        i = i + 2
    elseif a == "--route" then
        local r = { tonumber(arg[i + 1]), tonumber(arg[i + 2]), tonumber(arg[i + 3]), tonumber(arg[i + 4]) }
        assert(r[4], "--route 要四個數字：sx sy tx ty")
        routes[#routes + 1] = r
        i = i + 5
    elseif a == "--dump" then
        dump = true
        i = i + 1
    elseif a == "--drive" then
        approachWeight = 12
        i = i + 1
    elseif a == "--legacy-sup" then
        legacySup = true
        i = i + 1
    else
        error("不認得的參數：" .. a)
    end
end
if #maps == 0 or base(maps[#maps]) ~= "Muldraugh, KY" then maps[#maps + 1] = VANILLA end

-- 同名目錄可能來自不同移植版，common 的 mod.info 也可能仍是舊 ID。
local packMinor = tonumber(slurp(PACK .. "/../mod.info"):match("versionMin=42%.(%d+)"))
local function owner(path)
    local root, version = path:gsub("\\", "/"):match("^(.*)/([^/]+)/media/maps/[^/]+/*$")
    if not root then return nil end
    local function readId(folder)
        local f = io.open(root .. "/" .. folder .. "/mod.info", "rb")
        if not f then return nil end
        local text = f:read("*a")
        f:close()
        return ("\n" .. text:gsub("^\239\187\191", "") .. "\n"):match("\n%s*id%s*=%s*([^\r\n]-)%s*[\r\n]")
    end
    if version ~= "common" then return readId(version) end
    for minor = packMinor, 0, -1 do
        local id = readId("42." .. minor)
        if id then return id end
    end
    return readId("42") or readId("common")
end

local entries
MinidoracatMiniMapAPI = { registerMaps = function(_, list) entries = list end }
dofile(PACK .. "/lua/shared/MinidoracatMiniMapModMapsStreetRepairs.lua")
dofile(PACK .. "/lua/shared/MinidoracatMiniMapModMapsStreetSupplements.lua")
dofile(PACK .. "/lua/client/MinidoracatMiniMapModMaps.lua")
local active, counts = {}, {}
for _, path in ipairs(maps) do
    local dir, id = base(path)
    for _, entry in ipairs(entries) do
        if entry.mapDir == dir and (entry.streetRepairs or entry.streetSupplement) then
            id = id or assert(owner(path), path .. " 找不到上游 mod.info 的 id")
            if id == entry.mapMod then
                active[dir] = entry
                break
            end
        end
    end
end

local function samePoints(a, b)
    if #a ~= #b then return false end
    for k = 1, #a do
        if math.abs(a[k] - b[k]) > 1e-3 then return false end
    end
    return true
end

local source = slurp(MAIN)
local NavCore = assert((loadstring or load)(block(source, "navroute-core") .. "\nreturn NavCore", "navcore"))()

-- cell 覆蓋規則直接跑主 MOD 的 makeWinnerOf：getLoadedMapDirs 換成 --map 的順序，fileExists 換成真檔案
local order, pathOf = {}, {}
for idx, path in ipairs(maps) do
    assert(not pathOf[base(path)], "不能同時載入兩個同名目錄：" .. base(path))
    order[base(path)], pathOf[base(path)] = idx, path
end
local function fileExists(rel)
    local dir, file = rel:match("^media/maps/(.+)/([^/]+)$")
    local f = dir and pathOf[dir] and io.open(pathOf[dir] .. "/" .. file, "rb")
    if f then f:close() end
    return f and true or false
end
local winnerChunk = assert((loadstring or load)(
    "local Core, fileExists, STREET_CELL, LOT_CELL = ...\nlocal floor = math.floor\n"
    .. block(source, "nav-winner") .. "\nreturn makeWinnerOf", "nav-winner"))
local winnerOf = assert(winnerChunk({ getLoadedMapDirs = function() return order end }, fileExists,
    tonumber(source:match("local STREET_CELL = (%d+)")), tonumber(source:match("local LOT_CELL = (%d+)")))())

-- 遊戲抽街道時跳過鐵路（NavCore.isRailroadStreet），可搜名稱與路網都不含它們；ops＝本包修正（nil＝作者原始資料）
local function readStreets(path, src, out, ops)
    local f = io.open(path, "rb")
    if not f then return nil end
    local xml = f:read("*a")
    f:close()
    local names, searchable, rail, idx, fixed = {}, {}, 0, -1, 0
    for name, attrs, body in xml:gmatch('<street name="([^"]*)"([^>]*)>(.-)</street>') do
        idx = idx + 1
        local pts = {}
        for x, y in body:gmatch('<point x="([%d%.%-]+)" y="([%d%.%-]+)"') do
            pts[#pts + 1] = tonumber(x)
            pts[#pts + 1] = tonumber(y)
        end
        local width = tonumber(attrs:match('width="([%d%.]+)"'))
        local op = ops and ops[idx]
        local matched = op and op.expectedWidth == width and samePoints(op.expectedPoints, pts)
        if matched and (op.replacementPoints or op.replacementWidth or op.noJunction or op.navCut) then
            pts = op.replacementPoints or pts
            width = op.replacementWidth or width
            fixed = fixed + 1
        end
        local segRemoved
        if matched and op.navCut and source:find("navCut", 1, true) then
            segRemoved = {}
            for _, k in ipairs(op.navCut) do segRemoved[k + 1] = true end
        end
        if #pts >= 4 then
            names[name] = true
            if NavCore.isRailroadStreet(name, pts[1], pts[2]) then
                rail = rail + 1
            else
                searchable[name] = true
                out[#out + 1] = { name = name, width = width, src = src, pts = pts, segRemoved = segRemoved,
                    repairIndex = matched and idx or nil, noJunction = matched and op.noJunction or nil }
            end
        end
    end
    local function count(t) local n = 0 for _ in pairs(t) do n = n + 1 end return n end
    return ("名稱 %d、可搜 %d、鐵路段 %d"):format(count(names), count(searchable), rail)
        .. (ops and ("、套用本包修正 %d 筆"):format(fixed) or ""), idx + 1
end

local base_streets, fixed_streets, anyRepair = {}, {}, false
for _, path in ipairs(maps) do
    local dir = base(path)
    local repair = active[dir] and active[dir].streetRepairs
    local ops = repair and repair.operations
    local summary, count = readStreets(path .. "/streets.xml", dir, base_streets)
    counts[dir] = count or 0
    print(("%s：%s"):format(dir, summary or "沒有 streets.xml"))
    if ops then
        anyRepair = true
        print(("  修正後：%s"):format(readStreets(path .. "/streets.xml", base(path), fixed_streets, ops) or "沒有 streets.xml"))
    else
        readStreets(path .. "/streets.xml", base(path), fixed_streets)
    end
end

-- 原版補丁是主 MOD 的基線，補前、補後都要套；指紋不符時與實機一樣用原始路網。
if NavCore.applyRoadPatches then
    local shared = MAIN_REL:match("^(.*)/client/") .. "/shared/"
    dofile(mainRoot .. "/" .. shared .. "MinidoracatMiniMapRoadPatches.lua")
    for _, streets in ipairs({ base_streets, fixed_streets }) do
        local ok, reason = NavCore.applyRoadPatches(streets, MinidoracatMiniMapRoadPatches, base(VANILLA))
        if not ok then print("原版道路補丁未套用：" .. tostring(reason)) end
    end
end

for _, ds in ipairs(sups) do
    local sup = assert(MinidoracatMiniMapModMapsStreetSupplements[ds], ds .. " 找不到補充道路")
    local dir = sup.mapDir
    local entry = active[dir]
    assert(entry and entry.streetSupplement == sup and entry.mapMod == sup.mapMod,
        ds .. " 只適用於 " .. sup.mapMod .. " / " .. dir .. "，與 --map 或註冊清單不符")
    local use, how = sup, ""
    local alt = sup.alternate
    if alt ~= nil then
        assert(type(alt) == "table" and alt.alternate == nil and alt.schemaVersion == sup.schemaVersion
            and alt.mapMod == sup.mapMod and alt.mapDir == sup.mapDir
            and alt.upstreamStreetCount == sup.upstreamStreetCount
            and type(alt.absentMapDir) == "string" and alt.absentMapDir ~= ""
            and alt.absentMapDir:lower() ~= dir:lower() and alt.file ~= sup.file,
            ds .. " 的 alternate 無效（遊戲不會用它）")
        local absentLoaded = false
        for _, path in ipairs(maps) do
            if base(path):lower() == alt.absentMapDir:lower() then absentLoaded = true end
        end
        if legacySup then
            how = "，--legacy-sup：舊主 MOD 只讀預設"
        elseif absentLoaded then
            how = "，有載 " .. alt.absentMapDir .. "：用預設"
        else
            use, how = alt, "，沒載 " .. alt.absentMapDir .. "：整份改用 " .. alt.file
        end
    end
    assert(counts[dir] == use.upstreamStreetCount, ds .. " 作者街道數不符，遊戲不會載入它")
    local summary, count = readStreets(PACK .. "/../" .. use.file, dir, fixed_streets)
    assert(summary, ds .. " 缺補線檔 " .. use.file .. "，遊戲不會載入它")
    assert(count == use.roadCount, ds .. " 補充道路條數不符，遊戲不會載入它")
    print(("補充道路 %s（掛 %s%s）：%s"):format(ds, dir, how, summary))
end

local rects = {}
for _, e in ipairs(entries) do if pathOf[e.mapDir] and e.hideVanillaRoads then for _, r in ipairs(e.hideVanillaRoads) do rects[#rects + 1] = r end end end
local function build(streets)
    -- 舊主 MOD 沒有藏路：同實機，忽略登記
    local hide = rects[1] and NavCore.hiddenRows and NavCore.hiddenRows(streets, rects, MinidoracatMiniMapRoadPatches) or nil
    if hide then print("藏路：碰到 " .. hide.count .. " 條") end
    local b = NavCore.newBuild(streets, winnerOf, hide)
    while not NavCore.step(b, 100000) do end
    return b.graph
end

local function show(tag, g, r)
    local route = NavCore.findRoute(g, r[1], r[2], r[3], r[4], nil, nil, nil, approachWeight)
    if not route then
        print("  " .. tag .. " noroad")
        return
    end
    local pts, n = route.pts, #route.pts
    print(("  %s len %d  點 %d  終點離目標 %.1f"):format(tag, math.floor(route.len), n / 2,
        math.sqrt((pts[n - 1] - r[3]) ^ 2 + (pts[n] - r[4]) ^ 2)))
    if dump then
        for k = 1, n, 2 do print(("    %.1f,%.1f"):format(pts[k], pts[k + 1])) end
    end
end

if #routes > 0 then
    local before = (#sups > 0 or anyRepair) and build(base_streets) or nil
    local after = build(fixed_streets)
    for _, r in ipairs(routes) do
        print(("路線 %g,%g → %g,%g"):format(r[1], r[2], r[3], r[4]))
        if before then show("補前", before, r) end
        show(before and "補後" or "", after, r)
    end
end
