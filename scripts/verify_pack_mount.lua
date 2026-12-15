-- 掛載驗收（離線）：用主 MOD 的「真實」collectPyramids／passesMapDir／resolveMapDirByMod／
-- orderByMapPriority／registerMaps 程式碼，餵本包的真實註冊表、真實 minimap 目錄檔案，
-- 驗證每張圖只在該地圖 MOD 啟用時掛載、互斥變體各自掛對、alias 去重、優先序 identity
-- 全數解析。補上「靜態驗證（verify_mod）」與「進遊戲點擊驗收」之間的空隙：GUI 一次只
-- 能看一張圖，這裡一次覆蓋全部註冊條目。新增/移除地圖後必跑。
--
-- 用法（cwd＝本 repo 根）：lua scripts/verify_pack_mount.lua [主MOD的MinidoracatMiniMap.lua]
local HOST = arg[1] or "../MinidoracatMiniMapFor42/MOD/MinidoracatMiniMapFor42/Contents/mods/"
    .. "MinidoracatMiniMapFor42/42/media/lua/client/MinidoracatMiniMap.lua"
local PACK_ROOT = "MOD/MinidoracatMiniMapModMapsFor42/Contents/mods/"
    .. "MinidoracatMiniMapModMapsFor42/42/"
local PACK_LUA = PACK_ROOT .. "media/lua/client/MinidoracatMiniMapModMaps.lua"
local MINIMAP_DIR = PACK_ROOT .. "media/minimap/"
local PACK_ID = "MinidoracatMiniMapModMapsFor42"

-- 1) 地圖包真實註冊表：提供 API stub 讓它自己註冊進來。
--    原始碼先過 kahluaLex：模擬實機 Kahlua 的字串字面值（LexState.save 把每個字元 (byte) 截斷存進
--    byte[]、newstring 再以 UTF-8 解碼）。標準 Lua 原樣保留 UTF-8，直接 loadfile 會漏掉
--    「字面值寫了非 ASCII 字元 ⇒ 實機 mapMod 對不上真 mod ID」這類錯；\ddd 位元組跳脫兩邊一致
local function kahluaChar(ch)
    local b = utf8.codepoint(ch) % 256
    -- ponytail: 截斷後的單一 byte ≥ 0x80 一律當無效 UTF-8（U+FFFD）；連續幾個截斷 byte 恰好
    -- 拼成合法 UTF-8 的罕見情形不模擬
    return b < 128 and ("\\%03d"):format(b) or "\239\191\189"
end
local function kahluaLex(code)
    local out, i, n = {}, 1, #code
    local function lit(s) return (s:gsub("[\194-\244][\128-\191]+", kahluaChar)) end
    while i <= n do
        local c = code:sub(i, i)
        local eqs = code:match("^%-%-%[(=*)%[", i)
        local j
        if eqs then -- 長註解：原樣
            j = select(2, code:find("]" .. eqs .. "]", i, true))
            out[#out + 1] = code:sub(i, j)
        elseif code:sub(i, i + 1) == "--" then -- 單行註解：原樣
            j = (code:find("\n", i, true) or n + 1) - 1
            out[#out + 1] = code:sub(i, j)
        elseif code:match("^%[=*%[", i) then -- 長字串
            eqs = code:match("^%[(=*)%[", i)
            j = select(2, code:find("]" .. eqs .. "]", i, true))
            out[#out + 1] = lit(code:sub(i, j))
        elseif c == '"' or c == "'" then -- 短字串（跳脫成對跳過）
            j = i + 1
            while code:sub(j, j) ~= c do j = j + (code:sub(j, j) == "\\" and 2 or 1) end
            out[#out + 1] = lit(code:sub(i, j))
        else
            j = i
            out[#out + 1] = c
        end
        i = j + 1
    end
    return table.concat(out)
end
local entries, owner
MinidoracatMiniMapAPI = { registerMaps = function(o, list) owner, entries = o, list end }
do
    local pf = assert(io.open(PACK_LUA, "rb"))
    local packSrc = pf:read("*a")
    pf:close()
    assert(load(kahluaLex(packSrc), "@" .. PACK_LUA))()
end
assert(entries and owner == PACK_ID, "抽不到地圖包註冊表")

-- 2) zipFiles＝真實檔案系統存在性（不是假資料）
local zipFiles, zipCount = {}, 0
for _, e in ipairs(entries) do
    local key = PACK_ID .. "|" .. e.zip
    if not zipFiles[key] then
        local fh = io.open(MINIMAP_DIR .. e.zip, "rb")
        assert(fh, "註冊表指名但檔案不存在：" .. e.zip)
        fh:close()
        zipFiles[key], zipCount = true, zipCount + 1
    end
end

-- 3) 主 MOD 真實程式碼區段（同 scripts/test_mapdir_gate.lua 的離線手法）
local fh = assert(io.open(HOST, "rb"))
local src = fh:read("*a"):gsub("\r\n", "\n")
fh:close()
local function seg(name)
    return assert(src:match("%-%- test:" .. name .. ":start\n(.-)\n%-%- test:" .. name .. ":end"),
        "找不到區段 " .. name)
end
local prelude = [=[
local mapStr, worldError, activeMods, registeredPacks = nil, false, {}, {}
local mapOverlays, logs = {}, {}
local function log(msg) logs[#logs + 1] = msg end
local print = function(msg) logs[#logs + 1] = msg end
MinidoracatMiniMapAPI = {}
local mapFolders = {}
local function getMapFoldersForMod(id)
    local list = mapFolders[id]
    if list == nil then return nil end
    return { size = function(_) return #list end, get = function(_, i) return list[i + 1] end }
end
local MAPS, OWN_MOD_ID = {}, "MinidoracatMiniMapFor42"
local LEGACY_CANONICAL = "minidoracat_minimap.pyramid.zip"
local boolOptions, knownMods, zipFiles = {}, {}, {}
local function getFileSeparator() return "/" end
local function getBoolOption(key, default)
    local v = boolOptions[key]
    if v == nil then return default end
    return v
end
local function getModInfoByID(id)
    if not knownMods[id] then return nil end
    return { id = id }
end
local function findZip(modInfo, sep, zip)
    if zipFiles[modInfo.id .. "|" .. zip] then
        return "/mods" .. sep .. modInfo.id .. sep .. "media" .. sep .. "minimap" .. sep .. zip
    end
    return nil
end
local function getWorld()
    if worldError then error("boom") end
    if mapStr == nil then return nil end
    return { getMap = function(_) return mapStr end }
end
-- 主 MOD 2026-11-08 起 getLoadedMapDirs 讀引擎 getLotDirectories()；缺這個 stub 會拋錯→fail-open，mapDir 閘門案例全失效。
-- 只照分號拆：引擎另外會 trim、去重，沒分號時循 map.info 的 lots= 展開，這裡當成單一目錄
local function getLotDirectories()
    local list = {}
    for dir in string.gmatch(mapStr or "", "[^;]+") do list[#list + 1] = dir end
    return { size = function(_) return #list end, get = function(_, i) return list[i + 1] end }
end
local function getActivatedMods()
    return { size = function(_) return #activeMods end, get = function(_, i) return activeMods[i + 1] end }
end
]=]
local suffix = [=[
return {
    collectPyramids = collectPyramids,
    logs = logs,
    setup = function(o)
        mapStr = o.mapStr
        activeMods = o.activeMods or {}
        registeredPacks = o.packs and { { owner = o.owner, entries = o.packs } } or {}
        mapFolders = o.mapFolders or {}
        MAPS = o.maps or {}
        knownMods = o.knownMods or {}
        zipFiles = o.zipFiles or {}
        boolOptions = o.boolOptions or {}
        for i = #logs, 1, -1 do logs[i] = nil end
    end,
}
]=]
local mod = assert(load(prelude .. "\n" .. seg("mapdir%-gate") .. "\n" .. seg("resolve%-mapdir")
    .. "\n" .. seg("map%-priority") .. "\n" .. seg("collect%-pyramids") .. "\n"
    .. seg("register%-maps") .. "\n" .. suffix, "pack-mount"))()

-- 4) 案例：只有「該地圖 MOD 啟用」時才掛，互斥變體各自掛對
local OLD_ID, NEW_ID, MO_ID = "Willowbrook Bastion!", "Willowbrook Bastion! 2", "Willowbrook Bastion! MO"
local OLD_ZIP, NEW_ZIP = "Willowbrook Bastion!.pyramid.zip", "Willowbrook Bastion! 2026.pyramid.zip"
local OLD_DIR, NEW_DIR = "Willowbrook Bastion!", "Willowbrook Bastion! 2026"

local function run(active, dirs, extraFolders)
    local known = { [PACK_ID] = true }
    local folders = { [OLD_ID] = { OLD_DIR }, [NEW_ID] = { NEW_DIR }, [MO_ID] = { NEW_DIR } }
    for id, list in pairs(extraFolders or {}) do folders[id] = list end
    for _, id in ipairs(active) do known[id] = true end
    local mods = { PACK_ID }
    for _, id in ipairs(active) do mods[#mods + 1] = id end
    mod.setup({ owner = PACK_ID, packs = entries, activeMods = mods, knownMods = known,
        zipFiles = zipFiles, mapFolders = folders, mapStr = dirs })
    local got = {}
    for _, p in ipairs(mod.collectPyramids()) do got[p.zip] = p.path end
    return got
end

local function check(label, cond) print((cond and "  OK   " or "  FAIL ") .. label); return cond end
local pass = true

local g = run({ NEW_ID }, NEW_DIR .. ";Muldraugh, KY")
pass = check("啟用 2026 版 → 掛 " .. NEW_ZIP, g[NEW_ZIP] ~= nil) and pass
pass = check("啟用 2026 版 → 不掛舊版 zip", g[OLD_ZIP] == nil) and pass

g = run({ OLD_ID }, OLD_DIR .. ";Muldraugh, KY")
pass = check("啟用舊版 → 掛 " .. OLD_ZIP, g[OLD_ZIP] ~= nil) and pass
pass = check("啟用舊版 → 不掛 2026 zip", g[NEW_ZIP] == nil) and pass

g = run({ MO_ID }, NEW_DIR .. ";Muldraugh, KY")
pass = check("啟用 2026 Map Only 版 → 掛 " .. NEW_ZIP .. "（alias）、不掛舊版 zip",
    g[NEW_ZIP] ~= nil and g[OLD_ZIP] == nil) and pass

g = run({}, "Muldraugh, KY")
pass = check("三個變體皆未啟用 → 兩張都不掛", g[OLD_ZIP] == nil and g[NEW_ZIP] == nil) and pass

-- 4b) 案例：唐人街群組——兩個 Workshop 項目（本體 3703704021／拓展 3703704638）在
--     cell (43,33)-(43,35) 三格重疊，卻彼此無 require/incompatible 宣告 ⇒ 玩家可能只裝
--     一張、伺服器 Map= 也通常只列一張。三條註冊都明寫 mapDir 就是為了這個閘門：
--     省略時未載入的那張照樣會被畫框（SecretZ 據點回報的失效模式）
local CT_BASE, CT_EXP = "Chinatown B42 version", "Chinatown Expansion B42 version"
local CT_BASE_ZIP, CT_EXP_ZIP = CT_BASE .. ".pyramid.zip", CT_EXP .. ".pyramid.zip"
local CT_FOLDERS = { [CT_BASE] = { CT_BASE }, [CT_EXP] = { CT_EXP } }  -- 兩者 mapDir 恰同 mod id

g = run({ CT_BASE }, CT_BASE .. ";Muldraugh, KY", CT_FOLDERS)
pass = check("唐人街：只啟用本體 → 掛本體、不掛拓展",
    g[CT_BASE_ZIP] ~= nil and g[CT_EXP_ZIP] == nil) and pass

g = run({ CT_EXP }, CT_EXP .. ";Muldraugh, KY", CT_FOLDERS)
pass = check("唐人街：只啟用拓展 → 掛拓展、不掛本體",
    g[CT_EXP_ZIP] ~= nil and g[CT_BASE_ZIP] == nil) and pass

g = run({ CT_BASE, CT_EXP }, CT_EXP .. ";Muldraugh, KY", CT_FOLDERS)
pass = check("唐人街：兩 MOD 都啟用但伺服器只載拓展 → 只掛拓展（mapDir 閘門）",
    g[CT_EXP_ZIP] ~= nil and g[CT_BASE_ZIP] == nil) and pass

g = run({ CT_BASE, CT_EXP }, CT_BASE .. ";" .. CT_EXP .. ";Muldraugh, KY", CT_FOLDERS)
pass = check("唐人街：兩張都啟用且都載入 → 兩張都掛（重疊區靠疊層優先序）",
    g[CT_BASE_ZIP] ~= nil and g[CT_EXP_ZIP] ~= nil) and pass

-- 4c) 案例：mod ID 含非 ASCII 字元（Workshop 3580819781 的 id= 與地圖目錄都有 U+2019 ’）。
--     實機 getActivatedMods 給的是正確 Unicode（這裡以 UTF-8 位元組表示）；註冊表直接寫 ’ 的話，
--     Kahlua 截成 \025、永遠對不上，這張圖從沒掛上過
local ATL_ID = "Atlanta - Safe Zone-Chinese Survivors\226\128\153 Community"
local ATL_ZIP = "Atlanta - Safe Zone.pyramid.zip"
g = run({ ATL_ID }, ATL_ID .. ";Muldraugh, KY", { [ATL_ID] = { ATL_ID } })
pass = check("亞特蘭大安全區：真 mod ID（含 ’）啟用 → 掛 " .. ATL_ZIP, g[ATL_ZIP] ~= nil) and pass

-- 4d) 案例：兩個 Workshop 項目同一個 mod id（Coryerdon 舊移植 3502623745 與 2026 移植版 3821470553 都是
--     CoryerdonB42），圖資不同。activated mods 分不出來，只能靠實際載入的地圖資料夾（mapDir）各掛各的
local CORY_ID = "CoryerdonB42"
local CORY_OLD, CORY_NEW = "Coryerdon B42.pyramid.zip", "Coryerdon.pyramid.zip"
g = run({ CORY_ID }, "Coryerdon;Muldraugh, KY", { [CORY_ID] = { "Coryerdon" } })
pass = check("科里爾登：裝 2026 移植版 → 只掛 " .. CORY_NEW, g[CORY_NEW] ~= nil and g[CORY_OLD] == nil) and pass
g = run({ CORY_ID }, "Coryerdon B42;Muldraugh, KY", { [CORY_ID] = { "Coryerdon B42" } })
pass = check("科里爾登：裝舊移植 → 只掛 " .. CORY_OLD, g[CORY_OLD] ~= nil and g[CORY_NEW] == nil) and pass

-- 同一份 MOD 同時提供兩個目錄，只能按世界實際載入的目錄掛圖。
local IVY_ID, IVY, ROOF = "ARC_LakeIvyTownship_B42", "ARC_li_township", "ARC_li_township Roof Fix"
local ivyFolders = { [IVY_ID] = { IVY, ROOF } }
for _, dir in ipairs({ IVY, ROOF, IVY .. ";" .. ROOF }) do
    g = run({ IVY_ID }, dir .. ";Muldraugh, KY", ivyFolders)
    pass = check("常春藤湖鎮：" .. dir,
        (g[IVY .. ".pyramid.zip"] ~= nil) == (dir ~= ROOF)
        and (g[ROOF .. ".pyramid.zip"] ~= nil) == (dir ~= IVY)) and pass
end

-- 5) 全量：所有 mapMod 啟用且所有地圖目錄都載入 → 掛上全部 zip（alias 去重後）。
--    有 mapDir 的條目（SecretZ 據點類）吃「該目錄實際載入」閘門，故 mapStr 要含全部目錄
local allMods, uniq, dirList, folders = {}, {}, {}, {}
for _, e in ipairs(entries) do
    local dir = e.mapDir or e.zip:gsub("%.pyramid%.zip$", "")
    if e.mapMod then
        allMods[#allMods + 1] = e.mapMod
        folders[e.mapMod] = folders[e.mapMod] or {}
        folders[e.mapMod][#folders[e.mapMod] + 1] = dir
    end
    dirList[#dirList + 1] = dir
    uniq[e.zip] = true
end
dirList[#dirList + 1] = "Muldraugh, KY"
local total = 0
for _ in pairs(uniq) do total = total + 1 end
g = run(allMods, table.concat(dirList, ";"), folders)
local mounted = 0
for _ in pairs(g) do mounted = mounted + 1 end
pass = check(("全部啟用＋全部載入 → 掛載 %d／註冊 %d 顆不同 zip（檔案實測 %d）")
    :format(mounted, total, zipCount), mounted == total and total == zipCount) and pass
-- 疊層優先序的 identity 必須全數解析成功（正式資料應 0 筆 cannot resolve）
local unresolved = {}
for _, l in ipairs(mod.logs) do
    if l:find("cannot resolve map directory", 1, true) then unresolved[#unresolved + 1] = l end
end
pass = check(("疊層優先序 identity 全數解析（cannot resolve %d 筆）"):format(#unresolved),
    #unresolved == 0) and pass
if #unresolved > 0 then for _, l in ipairs(unresolved) do print("       " .. l) end end

-- 6) 選項關閉時不掛地圖包（回歸保護）
mod.setup({ owner = PACK_ID, packs = entries, activeMods = { PACK_ID, NEW_ID },
    knownMods = { [PACK_ID] = true, [NEW_ID] = true }, zipFiles = zipFiles,
    mapFolders = { [NEW_ID] = { NEW_DIR } }, mapStr = NEW_DIR,
    boolOptions = { MapPackLayers = false } })
local off = #mod.collectPyramids()
pass = check("「顯示 MOD 地圖區塊」關閉 → 0 顆", off == 0) and pass

print(("\n註冊 %d 條／不同 zip %d 顆；%s"):format(#entries, total, pass and "全部通過" or "有失敗"))
os.exit(pass and 0 or 1)
