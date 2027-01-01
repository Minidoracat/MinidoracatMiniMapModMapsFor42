-- MinidoracatMiniMapModMaps.lua — Minidoracat 小地圖「地圖包」（純資料註冊，
-- 掛載/框線/選項等本體邏輯全在主 MOD MinidoracatMiniMapFor42）。
-- mod.info 的 require=MinidoracatMiniMapFor42 保證主 MOD 的 client lua 先載入，
-- 此時 MinidoracatMiniMapAPI 已存在；主 MOD 於 OnGameBoot 檢查「有註冊」才會
-- 顯示地圖包相關選項（顯示 MOD 地圖區塊／框線開關／框線顏色）。
--
-- 條目格式（同主 MOD MAPS manifest）：
--   zip     = 本 MOD media/minimap/ 下的 pyramid zip 檔名（pzmap 渲染輸出）
--   mapMod  = 對應地圖 MOD 的 mod ID（啟用才掛載）
--   mapDir  = 選配，地圖目錄名（該 MOD media/maps/ 下資料夾）：一 mod 多地圖
--             （SecretZ、NewEllroy+Shadyside）才指定——MP 伺服器 Map= 未載入
--             該目錄就不顯示（未載入的據點不誤畫）；單地圖 mod 免填
--   bounds  = 渲染時 pyramid.txt 的世界 square 座標（右/下排他）
--   nameKey = UI.json 翻譯鍵（缺譯退 mapMod）
--   streetNames = 選配，「上游英文原街名 → UI 翻譯鍵」查表，主 MOD 依遊戲語言取
--             getText 顯示；查不到的街名原樣顯示（上游新增、尚未補譯照樣可導航）。
--             表由 scripts/gen_streets_i18n.py 生成在 shared/ 全域表
--             MinidoracatMiniMapModMapsStreetNames，本檔只引用不定義。
--             街名翻譯不碰幾何：上游 streets.xml 一律原件，各語系看到的路網完全相同
--             （見 docs/street-names-i18n-plan.md）
--   streetRepairs = 選配，該圖的**道路修正**資料（與街名翻譯完全分離的另一套）：
--             {schemaVersion, mapMod, mapDir, operations = {[0-based 原始街道索引] = {
--                 expectedWidth, expectedPoints,   -- 當前上游的 width 與完整點列
--                 replacementPoints = 選配, replacementWidth = 選配, -- 換線或改寬
--                 navCut = 選配, noJunction = 選配, -- 略過指定路段或路口，只影響導航
--                 hideLabel = 選配, reference = {index, width, points} }}}
--             執行期逐值比對 expectedWidth／expectedPoints，不符就略過該筆並 log
--             ⇒ 上游改版安全退回原樣，不擋同圖其他修正、也不擋新道路。
--             hideLabel 只藏玩家地圖上的重複路名，**不從導航路網移除該道路**；
--             reference 是 vanilla 對應街道的證據，執行期確認那條 canonical 道路
--             仍在且看得見才隱藏。表由 scripts/gen_street_repairs.py 從
--             road-repairs/<dataset>.json 生成在 shared/ 全域表
--             MinidoracatMiniMapModMapsStreetRepairs，本檔只引用不定義。
--   streetSupplement = 選配，本包補上的**補充道路**（作者沒放進 streets.xml 的路）：
--             {schemaVersion, mapMod, mapDir, file, upstreamStreetCount, roadCount, names}。
--             file 是本包 media/minimap/streets/<dataset>.xml；路名帶「(MiniMap)」＝不是作者
--             取的名字。作者自己的 streets.xml 街道數 ≠ upstreamStreetCount 時主 MOD 整份停用。
--             必須明寫 mapDir。表由 scripts/gen_road_supplements.py 從
--             road-supplements/<dataset>.json 生成在 shared/ 全域表
--             MinidoracatMiniMapModMapsStreetSupplements，本檔只引用不定義。
--   hideVanillaRoads = 選配，{ {x1,y1,x2,y2}, … }（世界座標，含左上、不含右下，落在 bounds 內）：
--             地圖作者把原版道路鋪成草地的地方，這張圖載入時那裡的原版道路不畫、不導航。
--             舊主 MOD 忽略。寫在 bounds 後面（工具只解析到 bounds）。
-- shared/ 早於 client/ 載入 ⇒ 三張全域表此時已就緒；`or {}` 只防生成檔缺席時
-- 整份註冊清單被 nil 索引炸掉（缺表只是街名退英文／修正不生效，不該連地圖都不掛）。
local StreetNames = MinidoracatMiniMapModMapsStreetNames or {}
local StreetRepairs = MinidoracatMiniMapModMapsStreetRepairs or {}
local StreetSupplements = MinidoracatMiniMapModMapsStreetSupplements or {}
if MinidoracatMiniMapAPI and MinidoracatMiniMapAPI.registerMaps then
    MinidoracatMiniMapAPI.registerMaps("MinidoracatMiniMapModMapsFor42", {
        { zip = "Muldraugh_FireDept.pyramid.zip", mapMod = "beek_muldraugh_firedept",
            mapDir = "Muldraugh_FireDept", streetSupplement = StreetSupplements["muldraugh-fire-dept"],
            bounds = { 10496, 8960, 11008, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_MuldraughFireDept" },
        { zip = "Estate 39.pyramid.zip", mapMod = "Estate 39",
            mapDir = "Estate 39", streetSupplement = StreetSupplements["estate39"],
            bounds = { 8192, 9728, 8704, 10240 }, nameKey = "UI_MinidoracatMiniMapModMaps_Estate39" },
        { zip = "Atlas Underground Complex.pyramid.zip", mapMod = "Atlas Underground", mapDir = "Atlas Underground Complex",
            bounds = { 9728, 11264, 10752, 12544 }, nameKey = "UI_MinidoracatMiniMapModMaps_AtlasUnderground" },
        -- 唐人街群組＝兩個 Workshop 項目、三個 mod ID，彼此**不是**依賴關係：
        --   3703704638 拓展（本條與下一條，同項目互斥變體）cell 42-43 × 32-35
        --   3703704021 本體（再下一條）cell 43-44 × 33-36
        -- 兩張圖在 cell (43,33)(43,34)(43,35) 三格交疊，卻無 require/incompatible 互相
        -- 宣告 ⇒ 玩家可能只裝其中一張，伺服器 Map= 也通常只列一張。故三條都明寫
        -- mapDir 設掛載閘門（省略＝一律放行，未載入的那張會照樣畫框——同 SecretZ 據點回報）
        { zip = "Chinatown Expansion B42 version.pyramid.zip", mapMod = "Chinatown Expansion B42 version",
            mapDir = "Chinatown Expansion B42 version",
            bounds = { 10752, 8192, 11264, 9216 }, nameKey = "UI_MinidoracatMiniMapModMaps_Chinatown" },
        -- 同 Workshop 互斥變體（mod.info incompatible=本體）：同 zip/bounds 作 ID alias，
        -- 主 MOD 掛載（絕對路徑）與建層（indexOfLayer）自帶去重
        { zip = "Chinatown Expansion B42 version.pyramid.zip", mapMod = "Chinatown Expansion B42 version (Less Traffic Jam)",
            mapDir = "Chinatown Expansion B42 version",
            streetSupplement = StreetSupplements["chinatown-less-traffic"],
            bounds = { 10752, 8192, 11264, 9216 }, nameKey = "UI_MinidoracatMiniMapModMaps_Chinatown" },
        { zip = "Chinatown B42 version.pyramid.zip", mapMod = "Chinatown B42 version",
            mapDir = "Chinatown B42 version",
            streetSupplement = StreetSupplements["chinatown-base"],
            bounds = { 11008, 8448, 11520, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_ChinatownBase" },
        { zip = "AnruisiTown.pyramid.zip", mapMod = "AnruisiTown", mapDir = "AnruisiTown",
            streetNames = StreetNames["anruisi-town"], streetRepairs = StreetRepairs["anruisi-town"],
            streetSupplement = StreetSupplements["anruisi-town"],
            bounds = { 11776, 11008, 13056, 12032 }, nameKey = "UI_MinidoracatMiniMapModMaps_AnruisiTown" },
        { zip = "Asakusa lake town.pyramid.zip", mapMod = "Asakusa lake town",
            mapDir = "Asakusa lake town", streetSupplement = StreetSupplements["asakusa-lake-town"],
            bounds = { 10496, 11264, 11264, 12032 }, nameKey = "UI_MinidoracatMiniMapModMaps_AsakusaLakeTown" },
        { zip = "AshenwoodNewB42.pyramid.zip", mapMod = "AshenwoodmodNewB42",
            mapDir = "AshenwoodNewB42", streetSupplement = StreetSupplements["ashenwood"],
            bounds = { 11264, 11008, 11776, 11776 }, nameKey = "UI_MinidoracatMiniMapModMaps_Ashenwood" },
        -- mod ID 原文「Atlanta - Safe Zone-Chinese Survivors’ Community」：’（U+2019）寫成 UTF-8 位元組跳脫，
        -- Kahlua 字面值直接寫非 ASCII 會被截斷、永遠對不上（verify_mod 4c）
        { zip = "Atlanta - Safe Zone.pyramid.zip", mapMod = "Atlanta - Safe Zone-Chinese Survivors\226\128\153 Community",
            mapDir = "Atlanta - Safe Zone-Chinese Survivors\226\128\153 Community", streetSupplement = StreetSupplements["atlanta-safe-zone"],
            bounds = { 8448, 7680, 9216, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_AtlantaSafeZone" },
        { zip = "Atlanta Tower Survival.pyramid.zip", mapMod = "Atlanta Tower Survival",
            mapDir = "Atlanta Tower Survival", streetSupplement = StreetSupplements["atlanta-tower"],
            bounds = { 11008, 12544, 11520, 13056 }, nameKey = "UI_MinidoracatMiniMapModMaps_AtlantaTower" },
        { zip = "Atlanta.pyramid.zip", mapMod = "Atlanta",
            mapDir = "Atlanta", streetSupplement = StreetSupplements["atlanta"],
            bounds = { 10496, 12288, 13056, 14592 }, nameKey = "UI_MinidoracatMiniMapModMaps_Atlanta" },
        -- 大熊湖與多多市（20 cell）、SecretZ 北方檢查站（9）、青蛙鎮（8）、海文弗爾與梅肯與 SecretZ 鹿頭湖基地（各 4）、
        -- 班寧堡（3）地塊重疊＝事實上互斥，各自依啟用 mod 顯示。根目錄 mod.info 是 B41 殘留（id=b42_bigbearlake），
        -- B42 讀 42.0/ 的 id=bigbearlake42（ChooseGameInfo.readModInfoAux 先讀版本資料夾）。
        { zip = "BBL_b42.pyramid.zip", mapMod = "bigbearlake42", mapDir = "BBL_b42",
            streetSupplement = StreetSupplements["big-bear-lake"],
            streetNames = StreetNames["big-bear-lake"], streetRepairs = StreetRepairs["big-bear-lake"],
            bounds = { 3584, 6656, 6144, 8704 }, nameKey = "UI_MinidoracatMiniMapModMaps_BigBearLake" },
        { zip = "Blackmaze.pyramid.zip", mapMod = "blackmaze", mapDir = "Blackmaze",
            streetNames = StreetNames["blackmaze"],
            bounds = { 15872, 3072, 16384, 3840 }, nameKey = "UI_MinidoracatMiniMapModMaps_BlackMaze" },
        { zip = "BlackpineCounty.pyramid.zip", mapMod = "BlackpineCounty",
            mapDir = "BlackpineCounty", streetSupplement = StreetSupplements["blackpine-county"],
            bounds = { 9728, 14080, 11776, 15360 }, nameKey = "UI_MinidoracatMiniMapModMaps_BlackpineCounty" },
        { zip = "Camden County B42.pyramid.zip", mapMod = "CamdenCountyB42", mapDir = "Camden County B42",
            streetNames = StreetNames["camden-county"], streetRepairs = StreetRepairs["camden-county"],
            streetSupplement = StreetSupplements["camden-county"],
            bounds = { 12800, 8448, 19200, 14848 }, nameKey = "UI_MinidoracatMiniMapModMaps_CamdenCounty" },
        { zip = "Cathaya Valley2.0 highway.pyramid.zip", mapMod = "Cathaya Valley 2.0 B42 version highway",
            mapDir = "Cathaya Valley2.0 highway", streetSupplement = StreetSupplements["cathaya-valley-highway"],
            bounds = { 7424, 12288, 7936, 13312 }, nameKey = "UI_MinidoracatMiniMapModMaps_CathayaValleyHighway" },
        { zip = "Cathaya Valley2.0.pyramid.zip", mapMod = "Cathaya Valley 2.0 B42 version",
            mapDir = "Cathaya Valley2.0", streetSupplement = StreetSupplements["cathaya-valley"],
            bounds = { 7168, 12544, 7680, 13312 }, nameKey = "UI_MinidoracatMiniMapModMaps_CathayaValley" },
        -- 作者沒有 streets.xml：路名、搜尋、導航全靠本包補充道路（依作者 worldmap.xml 推導）
        { zip = "Constown, KY.pyramid.zip", mapMod = "Constown42", mapDir = "Constown, KY",
            streetSupplement = StreetSupplements["constown"],
            bounds = { 4864, 10752, 6400, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_Constown" },
        -- 舊移植（3502623745）與 2026 移植版（3821470553，另一位作者）mod id 都是 CoryerdonB42，
        -- 圖資不同（新版多 8 個 cell、河岸與東南緣重畫）⇒ 各自一顆 zip，只能靠地圖資料夾名（mapDir）分辨。
        -- 兩版都沒有 streets.xml、lotheader 佔滿的 300 格把原版路裁掉：補充道路沿原版補回（號碼兩版共用：01 Rock Ridge、02 Crowbar）
        { zip = "Coryerdon B42.pyramid.zip", mapMod = "CoryerdonB42", mapDir = "Coryerdon B42",
            streetSupplement = StreetSupplements["coryerdon"],
            bounds = { 7168, 5632, 10752, 7424 }, nameKey = "UI_MinidoracatMiniMapModMaps_Coryerdon" },
        { zip = "Coryerdon.pyramid.zip", mapMod = "CoryerdonB42", mapDir = "Coryerdon",
            streetSupplement = StreetSupplements["coryerdon-2026"],
            bounds = { 7168, 5632, 10752, 7424 }, nameKey = "UI_MinidoracatMiniMapModMaps_Coryerdon2026" },
        -- 42.22 移植（3856103098，第三位作者）：拿舊移植改的，61 個 cell 相同，差在缺圖的地面換成現有圖磚、少數家具。
        -- mod id 與地圖資料夾都是自己的；和上面兩版整張重疊，三版擇一。補充道路點列與舊移植相同（主 MOD 照 mapMod 掛，要自己一份），改一份要同步另一份
        { zip = "Coryerdon 42.22.pyramid.zip", mapMod = "Coryerdon4222", mapDir = "Coryerdon 42.22",
            streetSupplement = StreetSupplements["coryerdon-4222"],
            bounds = { 7168, 5632, 10752, 7424 }, nameKey = "UI_MinidoracatMiniMapModMaps_Coryerdon4222" },
        -- 上游把 44/44 條街全畫成輪廓矩形（width 已表達寬度 ⇒ 重複表達）：引擎在兩條
        -- 長邊各畫一次路名，修正壓成中心線；另於全幅封鎖處切斷導航
        { zip = "Daisy County.pyramid.zip", mapMod = "Daisy County B42 version", mapDir = "Daisy County",
            streetNames = StreetNames["daisy-county"], streetRepairs = StreetRepairs["daisy-county"],
            streetSupplement = StreetSupplements["daisy-county"],
            bounds = { 9728, 7168, 10752, 8192 }, nameKey = "UI_MinidoracatMiniMapModMaps_DaisyCounty" },
        { zip = "DawnTown.pyramid.zip", mapMod = "dawn_town",
            mapDir = "DawnTown", streetSupplement = StreetSupplements["dawn-town"],
            bounds = { 2816, 7936, 3328, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_DawnTown" },
        -- 德克丹 440 cell（x 5–40、y 7–21），其中 54 個與原版同座標、整格重畫（含 Riverside 東 28,21／29,20／30,20
        -- 與 Brandenburg 北 5,20／5,21 兩座接橋）。
        -- 外框內另有 90 個本圖沒有的原版 cell 照原版畫進 zip：漂浮烏托邦（2 cell）、河畔豪宅（3 cell）排在本圖
        -- 後面時，那幾格會被本圖的原版影像蓋住。
        -- 補充道路掛本體（本體沒有 streets.xml＝0 條）：Map Fix 的 Village Dr 停在 Brandenburg 北接橋北端，
        -- 01 號補橋面接原版橋；02／03 號補兩個斷點；04–08 號補分隔路的對向車道。掛 Fix 的話 Fix 每次改街道數都會停用。
        -- 世界未載入 Fix 時，主 MOD 改選含 01–33 與 34 起新增路號的完整檔；不要另註冊第二份本體。
        { zip = "Dirkerdam Integrated B42.pyramid.zip", mapMod = "DirkerdamIntegratedB42", mapDir = "Dirkerdam Integrated B42",
            streetSupplement = StreetSupplements["dirkerdam"],
            bounds = { 1280, 1792, 10496, 5632 }, nameKey = "UI_MinidoracatMiniMapModMaps_Dirkerdam" },
        -- Dirkerdam Map Fix（另一位作者）沒有 cell，只帶修好的世界地圖資料與 streets.xml，Map= 規定排在本體正前方。
        -- 街名翻譯要有明寫 mapDir 的來源條目 ⇒ 同 zip/bounds 作 alias（主 MOD 掛載去重）；資源點只由本體條目註冊。
        -- 補充道路 1034 號（Mauri Ave 檢查站車道）掛 Fix：它和 Mauri 切段是一組，沒載 Fix 的世界不能有。
        -- 必須排在本體條目之後：rebuild_pyramids 等工具同 zip 取第一條可解析的條目渲染
        { zip = "Dirkerdam Integrated B42.pyramid.zip", mapMod = "DirkerdamMapFix", mapDir = "Dirkerdam Integrated B42 Fix",
            streetNames = StreetNames["dirkerdam"], streetRepairs = StreetRepairs["dirkerdam"],
            streetSupplement = StreetSupplements["dirkerdam-map-fix"],
            bounds = { 1280, 1792, 10496, 5632 }, nameKey = "UI_MinidoracatMiniMapModMaps_Dirkerdam" },
        -- 與海文弗爾（4 cell）、蕁麻鎮（2 cell）、提基鎮與特雷萊 4x4（各 1 cell）地塊重疊＝事實上互斥，各自依啟用 mod 顯示。
        { zip = "DuoDuoCity.pyramid.zip", mapMod = "DuoDuoCity",
            mapDir = "DuoDuoCity", streetSupplement = StreetSupplements["duo-duo-city"],
            bounds = { 4864, 7680, 6656, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_DuoDuoCity" },
        { zip = "EchoCreek MilitaryBase.pyramid.zip", mapMod = "EchoCreek MilitaryBase",
            mapDir = "EchoCreek MilitaryBase\229\155\158\233\159\179\230\178\179 \229\134\155\228\186\139\229\159\186\229\156\176", streetSupplement = StreetSupplements["echo-creek"],
            bounds = { 2816, 9984, 3840, 11008 }, nameKey = "UI_MinidoracatMiniMapModMaps_EchoCreek" },
        { zip = "EdsAutoSalvageB42.pyramid.zip", mapMod = "EdsAutoSalvageB42", mapDir = "EdsAutoSalvageB42",
            streetNames = StreetNames["eds-auto-salvage"],
            bounds = { 8448, 8192, 9216, 8704 }, nameKey = "UI_MinidoracatMiniMapModMaps_EdsAutoSalvage" },
        { zip = "Erikas_Furniture_Store.pyramid.zip", mapMod = "Erikas_Furniture_Store",
            mapDir = "Erikas_Furniture_Store", streetSupplement = StreetSupplements["erikas-furniture"],
            bounds = { 11264, 7936, 11776, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_ErikasFurniture" },
        -- 與 VaultTec 聯絡道路（3 cell，含監獄建築北側）、SecretZ 火車站難民營（2 cell）、VaultTec 避難所－馬爾德勞（1 cell）
        -- 地塊重疊＝事實上互斥，各自依啟用 mod 顯示。作者沒有 streets.xml，lotheader 又佔滿 300 格 (39,31)(40,31)：
        -- 原版 Tioga Road／Magazine Road 在這兩格被裁（WorldMapStreets.initObscuredCells 不看有沒有 streets.xml），
        -- 路面還在 ⇒ 補充道路沿原版幾何接回
        { zip = "FCooperTWDPrison.pyramid.zip", mapMod = "FCooperTWDPrison", mapDir = "FCooperTWDPrison",
            streetSupplement = StreetSupplements["twd-prison"],
            bounds = { 11520, 9216, 12544, 9728 }, nameKey = "UI_MinidoracatMiniMapModMaps_TWDPrison" },
        { zip = "Floatopia.pyramid.zip", mapMod = "Floatopia",
            bounds = { 4352, 5376, 4864, 5888 }, nameKey = "UI_MinidoracatMiniMapModMaps_Floatopia" },
        { zip = "FoxtrotWarehouse.pyramid.zip", mapMod = "FoxtrotWarehouse", mapDir = "FoxtrotWarehouse",
            streetSupplement = StreetSupplements["foxtrot-warehouse"],
            bounds = { 10496, 13056, 11008, 13568 }, nameKey = "UI_MinidoracatMiniMapModMaps_FoxtrotWarehouse" },
        { zip = "Fort Benning B42.pyramid.zip", mapMod = "FortBenningB42",
            bounds = { 5888, 6656, 6400, 7424 }, nameKey = "UI_MinidoracatMiniMapModMaps_FortBenning" },
        { zip = "Fort JadeLake.pyramid.zip", mapMod = "Fort JadeLake",
            mapDir = "Fort JadeLake", streetSupplement = StreetSupplements["fort-jade-lake"],
            bounds = { 11008, 8448, 11520, 9216 }, nameKey = "UI_MinidoracatMiniMapModMaps_FortJadeLake" },
        { zip = "Fort Waterfront B42.pyramid.zip", mapMod = "Fort Waterfront B42",
            mapDir = "Fort Waterfront B42", streetSupplement = StreetSupplements["fort-waterfront"],
            bounds = { 9984, 10752, 10752, 11264 }, nameKey = "UI_MinidoracatMiniMapModMaps_FortWaterfront" },
        { zip = "Fort_Boonesborough.pyramid.zip", mapMod = "Fort_Boonesborough",
            mapDir = "Fort_Boonesborough", streetSupplement = StreetSupplements["fort-boonesborough"],
            bounds = { 13824, 1792, 14592, 2048 }, nameKey = "UI_MinidoracatMiniMapModMaps_FortBoonesborough" },
        { zip = "Grapeseed.pyramid.zip", mapMod = "42Grapeseed",
            mapDir = "Grapeseed", streetSupplement = StreetSupplements["grapeseed"],
            bounds = { 6144, 10752, 7680, 11776 }, nameKey = "UI_MinidoracatMiniMapModMaps_Grapeseed" },
        { zip = "Greenleaf.pyramid.zip", mapMod = "Greenleaf B42 version",
            mapDir = "Greenleaf", streetSupplement = StreetSupplements["greenleaf"],
            bounds = { 6144, 9984, 6912, 11008 }, nameKey = "UI_MinidoracatMiniMapModMaps_Greenleaf" },
        -- 獵人基地：同 Workshop 兩個 mod ID（完整版／小型版），bounds 相同但 4 個 cell
        -- 檔有 1 個不同（cell 23_22 的 lotheader／lotpack／chunkdata／worldmap 全異）
        -- ⇒ 圖像不同，不能作同 zip alias（會讓裝小型版的玩家看到完整版的建築）
        { zip = "hunter's_base.pyramid.zip", mapMod = "Hunter'sBaseB42", mapDir = "hunter's_base",
            streetSupplement = StreetSupplements["hunters-base"],
            bounds = { 5888, 5632, 6400, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_HuntersBase" },
        { zip = "hunter's_base_small.pyramid.zip", mapMod = "Hunter'sBaseB42Small", mapDir = "hunter's_base_small",
            streetSupplement = StreetSupplements["hunters-base-small"],
            bounds = { 5888, 5632, 6400, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_HuntersBaseSmall" },
        { zip = "Hazelnut Manor.pyramid.zip", mapMod = "HazelnutManor",
            mapDir = "Hazelnut Manor", streetSupplement = StreetSupplements["hazelnut-manor"],
            bounds = { 12544, 5888, 13056, 6400 }, nameKey = "UI_MinidoracatMiniMapModMaps_HazelnutManor" },
        { zip = "Hazelnut Manor[Poor Version].pyramid.zip", mapMod = "HazelnutManor[Poor Version]",
            mapDir = "Hazelnut Manor[Poor Version]", streetSupplement = StreetSupplements["hazelnut-manor-poor"],
            bounds = { 12544, 5888, 13056, 6400 }, nameKey = "UI_MinidoracatMiniMapModMaps_HazelnutManorPoor" },
        -- 1 個 cell（33,43），與普雷斯頓堡、台北路各重疊這一格。同 Workshop 的 ICFCompoundSpawn 只加出生點、沒有地圖目錄。
        { zip = "ICF Compound.pyramid.zip", mapMod = "ICFCompound",
            bounds = { 8448, 11008, 8704, 11264 }, nameKey = "UI_MinidoracatMiniMapModMaps_RosewoodCompound" },
        { zip = "IrisEyot.pyramid.zip", mapMod = "IrisEyot",
            mapDir = "IrisEyot", streetSupplement = StreetSupplements["iris-eyot"],
            bounds = { 4096, 11008, 4864, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_IrisEyot" },
        -- 肯塔基中央莊園（3494693499）：4 cell（x 31–32、y 37–38），佔滿 300 格 (27,32)；作者沒有 streets.xml，
        -- 補充道路沿原版補回被裁的 KY-163、Old Logging Road 南段與 Angler Road
        { zip = "Kentucky Center Manor_Renovation_B42.pyramid.zip", mapMod = "Kentucky Center Manor_Renovation",
            mapDir = "Kentucky Center Manor_Renovation_B42", streetSupplement = StreetSupplements["kentucky-center-manor"],
            bounds = { 7936, 9472, 8448, 9984 }, nameKey = "UI_MinidoracatMiniMapModMaps_KentuckyCenterManor" },
        { zip = "KillMingLake.pyramid.zip", mapMod = "KillMingLake",
            mapDir = "KillMingLake", streetSupplement = StreetSupplements["kill-ming-lake"],
            bounds = { 8192, 11776, 8704, 12544 }, nameKey = "UI_MinidoracatMiniMapModMaps_KillMingLake" },
        { zip = "Kingsmouth North B42.pyramid.zip", mapMod = "KingsmouthNorthB42",
            mapDir = "Kingsmouth North B42", streetSupplement = StreetSupplements["kingsmouth-north"],
            bounds = { 0, 3840, 1280, 5120 }, nameKey = "UI_MinidoracatMiniMapModMaps_KingsmouthNorth" },
        { zip = "linzi.pyramid.zip", mapMod = "linzimod",
            mapDir = "linzi", streetSupplement = StreetSupplements["white-forest"],
            bounds = { 8960, 11008, 9728, 11776 }, nameKey = "UI_MinidoracatMiniMapModMaps_WhiteForest" },
        { zip = "LittleTownshipB42.pyramid.zip", mapMod = "LittleTownshipB42", mapDir = "LittleTownshipB42",
            streetNames = StreetNames["little-township"],
            bounds = { 7936, 8192, 8448, 8704 }, nameKey = "UI_MinidoracatMiniMapModMaps_LittleTownship" },
        -- 楓木林鎮與上面的小鎮區佔用**完全相同的 4 個 cell**（31-32 × 32-33），但 22 個
        -- 同名檔內容全異＝兩位作者的兩張不同地圖搶同一塊地（小鎮區作者自述「原作者出
        -- B42 版就會刪」，而本圖正是原作的 B42 版）⇒ 事實上互斥，靠 mapDir 閘門擇一顯示
        { zip = "Maplewood.pyramid.zip", mapMod = "Maplewood", mapDir = "Maplewood",
            streetNames = StreetNames["maplewood"],
            streetSupplement = StreetSupplements["maplewood"],
            bounds = { 7936, 8192, 8448, 8704 }, nameKey = "UI_MinidoracatMiniMapModMaps_Maplewood" },
        { zip = "Louisville_Riverboat.pyramid.zip", mapMod = "Louisville_Riverboat",
            bounds = { 13056, 1024, 13312, 1280 }, nameKey = "UI_MinidoracatMiniMapModMaps_LouisvilleRiverboat" },
        { zip = "Megurigaoka City, Kanagawa.pyramid.zip", mapMod = "Project Gurashi",
            mapDir = "Megurigaoka City, Kanagawa", streetNames = StreetNames["megurigaoka-city"],
            streetSupplement = StreetSupplements["megurigaoka-city"],
            streetRepairs = StreetRepairs["megurigaoka-city"],
            bounds = { 0, 2304, 1280, 4864 }, nameKey = "UI_MinidoracatMiniMapModMaps_Megurigaoka" },
        -- 與卡姆登郡（58 cell）、途安里（3 cell）、安瑞斯鎮（1 cell）地塊重疊＝事實上互斥，各自依啟用 mod 顯示。
        { zip = "Mount Crow City.pyramid.zip", mapMod = "MountCrowCityVanilla", mapDir = "Mount Crow City",
            streetNames = StreetNames["mount-crow-city"], streetRepairs = StreetRepairs["mount-crow-city"],
            streetSupplement = StreetSupplements["mount-crow-city"],
            bounds = { 12800, 9472, 14848, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_MountCrowCity" },
        -- 本圖是 Muldraugh 重製版，上游 streets.xml 含大量與 vanilla 同座標的官方路網
        -- 複本；names.json 翻譯本圖自己的路名，與官方同名的 877 個列在 skip_names、維持
        -- 上游英文（gen_streets_i18n verify 會擋兩邊都沒列的新路名）。
        -- 那些複本的路名會與官方漢化疊字，streetRepairs 只針對與官方**逐點相同**的
        -- 913 條下隱藏標籤候選（幾何 100% 被覆蓋但點列不同的不算——那一段的名字
        -- 可能是唯一可見的）；實際是否隱藏由執行期判定官方那條已載入且看得見。
        -- 路本身一律留在導航路網，一條都不刪。
        { zip = "Muldraugh 1993 B42.pyramid.zip", mapMod = "muldraugh1993b42",
            mapDir = "Muldraugh 1993 B42", streetNames = StreetNames["muldraugh-1993"],
            streetRepairs = StreetRepairs["muldraugh-1993"],
            streetSupplement = StreetSupplements["muldraugh-1993"],
            bounds = { 10496, 8960, 11264, 11008 }, nameKey = "UI_MinidoracatMiniMapModMaps_Muldraugh1993" },
        { zip = "Muldraugh-SouthernCheckpoint.pyramid.zip", mapMod = "Muldraugh-Checkpoint",
            mapDir = "Muldraugh-SouthernCheckpoint", streetSupplement = StreetSupplements["muldraugh-overpass"],
            bounds = { 10496, 10752, 11008, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_MuldraughOverpass" },
        { zip = "muldraughmilitarybaseas24.pyramid.zip", mapMod = "muldraughmilitarybaseas24",
            mapDir = "muldraughmilitarybaseas24", streetSupplement = StreetSupplements["fort-preston"],
            bounds = { 8448, 10752, 9472, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_FortPreston" },
        { zip = "Nekomata Ridge.pyramid.zip", mapMod = "Nekomata Ridge",
            mapDir = "Nekomata Ridge",
            streetSupplement = StreetSupplements["nekomata-ridge"],
            bounds = { 11776, 8192, 13312, 9216 }, nameKey = "UI_MinidoracatMiniMapModMaps_NekomataRidge" },
        -- 與黑松郡（25 cell）、亞特蘭大（10 cell）地塊重疊＝事實上互斥，各自依啟用 mod 顯示。
        -- 上游另有負座標 lotheader（-108_-124 等，非地表區域），bounds 只取地表 cell 41-45 × 55-60
        { zip = "Nellis Air Force Base.pyramid.zip", mapMod = "NellisAFB",
            mapDir = "Nellis Air Force Base", streetSupplement = StreetSupplements["nellis-afb"],
            bounds = { 10496, 14080, 11776, 15616 }, nameKey = "UI_MinidoracatMiniMapModMaps_NellisAFB" },
        { zip = "Nettle Township.pyramid.zip", mapMod = "Nettle Township B42 version",
            mapDir = "Nettle Township", streetSupplement = StreetSupplements["nettle-township"],
            bounds = { 6400, 8960, 7424, 9728 }, nameKey = "UI_MinidoracatMiniMapModMaps_NettleTownship" },
        -- 新哈特堡：20 個 cell 全落在葡萄籽鎮範圍內，與 SecretZ 八號檢查站（4）、康斯鎮與綠葉鎮（各 3）、SecretZ 三號地堡與 VaultTec 羅斯伍德（各 1）重疊。
        { zip = "New Hartburg, KY.pyramid.zip", mapMod = "newhartburg", mapDir = "New Hartburg, KY",
            streetNames = StreetNames["new-hartburg"], streetSupplement = StreetSupplements["new-hartburg"],
            streetRepairs = StreetRepairs["new-hartburg"],
            bounds = { 6144, 10752, 7424, 11776 }, nameKey = "UI_MinidoracatMiniMapModMaps_NewHartburg" },
        { zip = "Path of Zenith, Louisville.pyramid.zip", mapMod = "PZ_ACSM_LV",
            bounds = { 12800, 768, 13312, 1280 }, nameKey = "UI_MinidoracatMiniMapModMaps_PathOfZenith" },
        { zip = "pzkNewCoalfield.pyramid.zip", mapMod = "PZKNewCoalfieldTownMap",
            mapDir = "pzkNewCoalfield", streetSupplement = StreetSupplements["new-coalfield"],
            bounds = { 2816, 8192, 3584, 8960 }, nameKey = "UI_MinidoracatMiniMapModMaps_NewCoalfield" },
        { zip = "RaccoonCity.pyramid.zip", mapMod = "RaccoonCityB42",
            mapDir = "RaccoonCity", streetSupplement = StreetSupplements["raccoon-city"],
            bounds = { 9728, 9728, 10496, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_RaccoonCity" },
        { zip = "Raven Creek B42.pyramid.zip", mapMod = "RavenCreekB42", mapDir = "Raven Creek B42",
            streetNames = StreetNames["raven-creek"], streetSupplement = StreetSupplements["raven-creek"],
            streetRepairs = StreetRepairs["raven-creek"],
            bounds = { 4096, 14336, 6656, 17920 }, nameKey = "UI_MinidoracatMiniMapModMaps_RavenCreek" },
        -- Kardinal 團隊的另一個 B42 移植版：與上者同地圖資料夾名（二選一，勿同時啟用），
        -- 但圖資內容不同且範圍更大，故獨立渲染；靠 mapMod 各自偵測
        { zip = "Kardinal Raven Creek B42.pyramid.zip", mapMod = "kardinal_ravencreek_B42",
            mapDir = "Raven Creek B42", streetNames = StreetNames["raven-creek-kardinal"],
            streetSupplement = StreetSupplements["raven-creek-kardinal"],
            streetRepairs = StreetRepairs["raven-creek-kardinal"],
            bounds = { 4096, 14336, 7168, 18176 }, nameKey = "UI_MinidoracatMiniMapModMaps_RavenCreekKardinal" },
        -- 河畔豪宅三版互斥（mod.info incompatible=）：空物資版畫面和一般版相同，但資源點與道路追蹤依地圖目錄登記，仍各給一顆 zip。
        { zip = "RMSafeHouseUnofficial.pyramid.zip", mapMod = "RMSafeHouseUnofficial", mapDir = "RMSafeHouseUnofficial",
            bounds = { 5376, 5120, 5888, 5632 }, nameKey = "UI_MinidoracatMiniMapModMaps_RiversideMansion" },
        { zip = "RMSafeHouseEmpty.pyramid.zip", mapMod = "RMSafeHouseEmpty", mapDir = "RMSafeHouseEmpty",
            bounds = { 5376, 5120, 5888, 5632 }, nameKey = "UI_MinidoracatMiniMapModMaps_RiversideMansionEmpty" },
        { zip = "RMSafeHouseWoodEmpty.pyramid.zip", mapMod = "RMSafeHouseWoodEmpty", mapDir = "RMSafeHouseWoodEmpty",
            bounds = { 5376, 5120, 5888, 5632 }, nameKey = "UI_MinidoracatMiniMapModMaps_RiversideMansionWood" },
        { zip = "RustBury.pyramid.zip", mapMod = "rustbury_2026_b42", mapDir = "RustBury",
            streetSupplement = StreetSupplements["rust-bury"],
            bounds = { 8960, 12544, 9472, 13056 }, nameKey = "UI_MinidoracatMiniMapModMaps_RustBury" },
        -- 安泊戍鎮（Safeharbor Garrison，Workshop 3522517059）：上游 mod.info 真的是
        -- id=modid（作者未改模板佔位符，2026-08-11 實查本機訂閱檔確認），勿「修正」此值
        { zip = "SafeharborGarrison.pyramid.zip", mapMod = "modid",
            mapDir = "SafeharborGarrison", streetSupplement = StreetSupplements["safeharbor-garrison"],
            bounds = { 11520, 10496, 12800, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_SafeharborGarrison" },
        { zip = "SafeWayHamlet.pyramid.zip", mapMod = "SafeWayHamlet",
            mapDir = "SafeWayHamlet", streetSupplement = StreetSupplements["safe-way-hamlet"],
            bounds = { 12544, 10752, 13056, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_SafeWayHamlet" },
        -- B42 讀 42/mod.info 的 id=sd_cc_test；common/mod.info 的 SD_CC_TEST_42 不會被引擎採用。
        -- 與唐人街（8）、唐人街擴張區與翠湖堡（各 6）、馬爾德勞 1993（4）、馬爾德勞消防局（2）地塊重疊。
        { zip = "sd_cc.pyramid.zip", mapMod = "sd_cc_test", mapDir = "sd_cc",
            streetNames = StreetNames["community-center"],
            streetSupplement = StreetSupplements["community-center"],
            bounds = { 10752, 8448, 11520, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_CommunityCenter" },
        -- 日落湖鎮的 story addon（id 同名加 "(story addon)"）沒有自己的 media/maps，
        -- 且 require= 本圖 ⇒ 不需另立條目
        { zip = "Sunset Lake Town B42 version.pyramid.zip", mapMod = "Sunset Lake Town B42 version",
            mapDir = "Sunset Lake Town B42 version",
            streetSupplement = StreetSupplements["sunset-lake-town"],
            bounds = { 9472, 11008, 10240, 12032 }, nameKey = "UI_MinidoracatMiniMapModMaps_SunsetLakeTown" },
        { zip = "Sunset Tower.pyramid.zip", mapMod = "SunsetTower", mapDir = "Sunset Tower",
            streetSupplement = StreetSupplements["sunset-tower"],
            bounds = { 11264, 7168, 11776, 7680 }, nameKey = "UI_MinidoracatMiniMapModMaps_SunsetTower" },
        -- SecretZ：單一 mod 內 12 個獨立據點目錄，MP 伺服器常只挑部分進 Map=
        -- ——逐條指定 mapDir，未載入的據點不畫（需主 MOD ≥ mapDir 支援版）
        { zip = "SZ_Bunker_3.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Bunker_3",
            bounds = { 5888, 11520, 6400, 12032 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZBunker3" },
        { zip = "SZ_Checkpoint1.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Checkpoint1",
            streetSupplement = StreetSupplements["sz-checkpoint1"],
            bounds = { 11776, 7936, 12544, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZCheckpoint1" },
        { zip = "SZ_Checkpoint5.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Checkpoint5",
            streetSupplement = StreetSupplements["sz-checkpoint5"],
            bounds = { 10752, 11008, 11264, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZCheckpoint5" },
        { zip = "SZ_Checkpoint6.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Checkpoint6",
            streetRepairs = StreetRepairs["sz-checkpoint6"],
            bounds = { 5632, 5632, 6144, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZCheckpoint6" },
        { zip = "SZ_Checkpoint8.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Checkpoint8",
            streetRepairs = StreetRepairs["sz-checkpoint8"],
            bounds = { 6400, 11008, 6912, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZCheckpoint8" },
        { zip = "SZ_DeerheadLake_Base.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_DeerheadLake_Base",
            bounds = { 4352, 8192, 4864, 8704 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZDeerheadLake" },
        { zip = "SZ_Louisville_Military_Complex.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Louisville_Military_Complex",
            streetSupplement = StreetSupplements["sz-louisville-military"],
            bounds = { 13568, 1792, 15360, 3072 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZLouisvilleMilitary" },
        { zip = "SZ_MarchRidge_ResearchFacility.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_MarchRidge_ResearchFacility",
            streetRepairs = StreetRepairs["sz-march-ridge-research"],
            bounds = { 9984, 11776, 10752, 12800 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZMarchRidgeResearch" },
        { zip = "SZ_Muldraugh_Traindepot_Refugee.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Muldraugh_Traindepot_Refugee",
            streetSupplement = StreetSupplements["sz-train-depot"],
            bounds = { 11264, 9472, 12032, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZTrainDepot" },
        { zip = "SZ_MuldraughCrossroads_Checkpoint.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_MuldraughCrossroads_Checkpoint",
            streetSupplement = StreetSupplements["sz-crossroads"],
            bounds = { 10496, 11008, 11008, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZCrossroads" },
        { zip = "SZ_North_Checkpoint.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_North_Checkpoint",
            streetSupplement = StreetSupplements["sz-north-checkpoint"],
            bounds = { 3584, 6400, 4352, 7424 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZNorthCheckpoint" },
        { zip = "SZ_The_Mall.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_The_Mall",
            streetSupplement = StreetSupplements["sz-the-mall"],
            bounds = { 13568, 5632, 14336, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZTheMall" },
        { zip = "SZ_Westpoint_Bridge_Checkpoint.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Westpoint_Bridge_Checkpoint",
            streetRepairs = StreetRepairs["sz-westpoint-bridge"],
            bounds = { 12288, 6400, 12800, 6912 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZWestpointBridge" },
        { zip = "SZ_Riverside_Checkpoint_1.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Riverside_Checkpoint_1",
            streetSupplement = StreetSupplements["sz-riverside1"],
            streetRepairs = StreetRepairs["sz-riverside1"],
            bounds = { 6400, 6400, 6912, 6912 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZRiverside1" },
        -- Riverside_2 與六號檢查站同 bounds 但內容不同（作者重建版）：mapDir 閘門依伺服器載入者擇一顯示
        { zip = "SZ_Riverside_Checkpoint_2.pyramid.zip", mapMod = "Secretz42", mapDir = "SZ_Riverside_Checkpoint_2",
            streetRepairs = StreetRepairs["sz-riverside2"],
            bounds = { 5632, 5632, 6144, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_SZRiverside2" },
        { zip = "taibeiroad.pyramid.zip", mapMod = "Taibeiroad4",
            mapDir = "taibeiroad", streetSupplement = StreetSupplements["taibeiroad"],
            bounds = { 7936, 9984, 9216, 11776 }, nameKey = "UI_MinidoracatMiniMapModMaps_Taibeiroad" },
        { zip = "Taylorsville.pyramid.zip", mapMod = "Taylorsville",
            mapDir = "Taylorsville", streetSupplement = StreetSupplements["taylorsville"],
            bounds = { 8960, 6144, 10496, 7680 }, nameKey = "UI_MinidoracatMiniMapModMaps_Taylorsville" },
        { zip = "Tikitown.pyramid.zip", mapMod = "tikitown", mapDir = "Tikitown",
            streetNames = StreetNames["tikitown"],
            streetSupplement = StreetSupplements["tikitown"],
            streetRepairs = StreetRepairs["tikitown"],
            bounds = { 6400, 6656, 7936, 7936 }, nameKey = "UI_MinidoracatMiniMapModMaps_Tikitown" },
        { zip = "Trapalaketown.pyramid.zip", mapMod = "TrapalaketownB42",
            mapDir = "Trapalaketown", streetSupplement = StreetSupplements["trapalaketown"],
            bounds = { 8192, 11520, 9216, 12032 }, nameKey = "UI_MinidoracatMiniMapModMaps_Trapalaketown" },
        -- Kardinal 團隊把 B41 的 Trelai 4x4 移植到 B42（作者自述重映射到 cell 25,25..30,30）：
        -- 與上面的提基鎮範圍大幅重疊（cell 25-30 × 26-30），兩者都靠 mapDir 閘門擇一顯示
        { zip = "Trelai_4x4.pyramid.zip", mapMod = "Trelai_B42", mapDir = "Trelai_4x4",
            streetSupplement = StreetSupplements["trelai-kardinal"],
            bounds = { 6400, 6400, 7936, 7936 }, nameKey = "UI_MinidoracatMiniMapModMaps_TrelaiKardinal" },
        { zip = "vilaz.pyramid.zip", mapMod = "VilaZMap",
            mapDir = "vilaz", streetSupplement = StreetSupplements["vilaz"],
            bounds = { 9472, 9472, 9984, 9984 }, nameKey = "UI_MinidoracatMiniMapModMaps_VilaZ" },
        { zip = "West Point Expansion_B42.pyramid.zip", mapMod = "WestPointExpansionB42",
            mapDir = "West Point Expansion_B42", streetNames = StreetNames["west-point-expansion"],
            streetSupplement = StreetSupplements["west-point-expansion"],
            bounds = { 11776, 6400, 13312, 7680 }, nameKey = "UI_MinidoracatMiniMapModMaps_WestPointExpansion" },
        { zip = "WILDSTEEL.pyramid.zip", mapMod = "WILDSTEEL", mapDir = "WILDSTEEL",
            streetNames = StreetNames["wildsteel"], streetSupplement = StreetSupplements["wildsteel"],
            bounds = { 14080, 5632, 14848, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_FortSpiffo" },
        { zip = "Willowbrook Bastion! 2026.pyramid.zip", mapMod = "Willowbrook Bastion! 2",
            mapDir = "Willowbrook Bastion! 2026", streetSupplement = StreetSupplements["willowbrook-bastion-2026"],
            bounds = { 8448, 9472, 9728, 10240 }, nameKey = "UI_MinidoracatMiniMapModMaps_WillowbrookBastion2026" },
        -- 2026 完整版與純地圖版共用圖像，補充道路則須各自對應啟用的 mod ID。
        { zip = "Willowbrook Bastion! 2026.pyramid.zip", mapMod = "Willowbrook Bastion! MO",
            mapDir = "Willowbrook Bastion! 2026", streetSupplement = StreetSupplements["willowbrook-bastion-mo"],
            bounds = { 8448, 9472, 9728, 10240 }, nameKey = "UI_MinidoracatMiniMapModMaps_WillowbrookBastion2026" },
        { zip = "Clover Lake.pyramid.zip", mapMod = "Clover Lake", streetNames = StreetNames["clover-lake"],
            mapDir = "Clover Lake", streetSupplement = StreetSupplements["clover-lake"],
            bounds = { 9472, 8960, 9984, 9984 }, nameKey = "UI_MinidoracatMiniMapModMaps_CloverLake" },
        -- L 形公路：37_31–35、38–41_35；外框空白與鄰圖交界由 rebuild_pyramids.CLEAR 透出。
        { zip = "Clover Lake Highway KY-316.pyramid.zip", mapMod = "Clover Lake Highway KY-316",
            mapDir = "Clover Lake Highway KY-316", streetNames = StreetNames["clover-lake-highway"],
            bounds = { 9472, 7936, 10752, 9216 }, nameKey = "UI_MinidoracatMiniMapModMaps_CloverLakeHighway" },
        { zip = "Bunker 42.pyramid.zip", mapMod = "Bunker42",
            mapDir = "Bunker 42", streetSupplement = StreetSupplements["bunker42"],
            bounds = { 11008, 9728, 11520, 10240 }, nameKey = "UI_MinidoracatMiniMapModMaps_Bunker42" },
        { zip = "Greenport, KY.pyramid.zip", mapMod = "GreenportB42", mapDir = "Greenport, KY",
            streetNames = StreetNames["greenport"],
            bounds = { 7936, 7168, 8704, 7936 }, nameKey = "UI_MinidoracatMiniMapModMaps_Greenport" },
        -- NewEllroy+Shadyside：一 mod 兩鎮，同 SecretZ 逐條 mapDir
        { zip = "New Ellroy.pyramid.zip", mapMod = "NewEllroyShadysideB42", mapDir = "New Ellroy",
            streetSupplement = StreetSupplements["new-ellroy"],
            bounds = { 4864, 9728, 5888, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_NewEllroy" },
        { zip = "Shadyside.pyramid.zip", mapMod = "NewEllroyShadysideB42", mapDir = "Shadyside",
            streetSupplement = StreetSupplements["shadyside"],
            bounds = { 5632, 9728, 6400, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_Shadyside" },
        { zip = "Blackmaze_wp.pyramid.zip", mapMod = "blackmaze_wp", mapDir = "Blackmaze_wp",
            streetNames = StreetNames["blackmaze-wp"],
            bounds = { 10752, 6144, 11264, 6656 }, nameKey = "UI_MinidoracatMiniMapModMaps_BridgeCitadel" },
        { zip = "ningzi.pyramid.zip", mapMod = "White_forest_ridge",
            mapDir = "ningzi", streetSupplement = StreetSupplements["white-forest-ridge"],
            bounds = { 8960, 11520, 9728, 12800 }, nameKey = "UI_MinidoracatMiniMapModMaps_WhiteForestRidge" },
        { zip = "Yanghu Town.pyramid.zip", mapMod = "Yanghu Town",
            mapDir = "Yanghu Town", streetSupplement = StreetSupplements["yanghu-town"],
            bounds = { 8448, 8960, 9728, 9728 }, nameKey = "UI_MinidoracatMiniMapModMaps_YanghuTown" },
        { zip = "Begonia_Town.pyramid.zip", mapMod = "Begonia_Town",
            mapDir = "Begonia_Town", streetSupplement = StreetSupplements["begonia-town"],
            bounds = { 11264, 7424, 12544, 7936 }, nameKey = "UI_MinidoracatMiniMapModMaps_BegoniaTown" },
        { zip = "Frogtown.pyramid.zip", mapMod = "Frogtown",
            mapDir = "Frogtown", streetSupplement = StreetSupplements["frogtown"],
            bounds = { 2816, 6656, 4096, 7680 }, nameKey = "UI_MinidoracatMiniMapModMaps_Frogtown" },
        { zip = "HavenFall.pyramid.zip", mapMod = "HavenFall",
            mapDir = "HavenFall", streetSupplement = StreetSupplements["haven-fall"],
            bounds = { 4096, 8448, 5120, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_HavenFall" },
        { zip = "Macon.pyramid.zip", mapMod = "Macon",
            mapDir = "Macon", streetSupplement = StreetSupplements["macon-twd"],
            bounds = { 3584, 6400, 4608, 6912 }, nameKey = "UI_MinidoracatMiniMapModMaps_MaconTWD" },
        { zip = "Xixi's Serene Cottage.pyramid.zip", mapMod = "Xixi's Serene Cottage",
            mapDir = "Xixi's Serene Cottage", streetSupplement = StreetSupplements["xixi-cottage"],
            bounds = { 7424, 7936, 7936, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_XixiCottage" },
        -- VaultTec：一 mod 四座避難所，逐條 mapDir（MP 伺服器 Map= 未載入的不誤畫）；
        -- Louisville 座與 SecretZ 路易斯維爾軍事複合區範圍重疊（各自依啟用 mod 顯示，非衝突）
        { zip = "VaultTec_Louisville.pyramid.zip", mapMod = "VaultTec B42 version", mapDir = "VaultTec_Louisville",
            streetSupplement = StreetSupplements["vault-tec-louisville"],
            bounds = { 14336, 2560, 14848, 3072 }, nameKey = "UI_MinidoracatMiniMapModMaps_VaultTecLouisville" },
        { zip = "VaultTec_Muldraugh.pyramid.zip", mapMod = "VaultTec B42 version", mapDir = "VaultTec_Muldraugh",
            streetSupplement = StreetSupplements["vault-tec-muldraugh"],
            bounds = { 12288, 8960, 12800, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_VaultTecMuldraugh" },
        { zip = "VaultTec_road.pyramid.zip", mapMod = "VaultTec B42 version", mapDir = "VaultTec_road",
            streetSupplement = StreetSupplements["vault-tec-road"],
            bounds = { 11776, 8960, 12544, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_VaultTecRoad" },
        { zip = "VaultTec_Rosewood.pyramid.zip", mapMod = "VaultTec B42 version", mapDir = "VaultTec_Rosewood",
            streetSupplement = StreetSupplements["vault-tec-rosewood"],
            bounds = { 5888, 10496, 6400, 11008 }, nameKey = "UI_MinidoracatMiniMapModMaps_VaultTecRosewood" },
        -- Snake's ModPack Build 42（3800233932）：一個 Workshop 項目、每張圖一個子 MOD（SMP_*），全部蓋在原版
        -- 地塊上（lots=Muldraugh, KY）；作者目前只支援單人。require= 只有材質包 SMP_CustomMapBridge
        -- （SnakeVille 另加 SMP_AquaFarmResources）。和已支援地圖的重疊見指南衝突段（各自依啟用 mod 顯示）
        { zip = "BarcoAbandonado.pyramid.zip", mapMod = "SMP_BarcoAbandonado",
            bounds = { 12032, 6400, 12288, 6656 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeBarco" },
        -- Factory 佔滿 300 格 (42,37)、streets.xml 0 條 ⇒ 原版 KY-60 東端 300 格被裁，補充道路沿原版補回
        { zip = "Factory.pyramid.zip", mapMod = "SMP_Factory", mapDir = "Factory",
            streetSupplement = StreetSupplements["snake-factory"],
            bounds = { 12544, 11008, 13056, 11520 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeFactory" },
        { zip = "MilitaryComplex.pyramid.zip", mapMod = "SMP_MilitaryComplex",
            mapDir = "MilitaryComplex", streetSupplement = StreetSupplements["snake-military-complex"],
            bounds = { 5376, 8960, 5888, 9472 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeMilitaryComplex" },
        { zip = "NumarkComplex.pyramid.zip", mapMod = "SMP_NumarkComplex",
            bounds = { 15872, 3584, 16384, 4096 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeNumarkComplex" },
        { zip = "SnakeMansion.pyramid.zip", mapMod = "SMP_SnakeMansion",
            bounds = { 11008, 10752, 11520, 11264 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeMansion" },
        -- SnakeVille 兩個地圖目錄在 cell 24_22、24_23 重疊且內容不同：各自一顆 zip、逐條 mapDir，
        -- 那兩格以 Map= 在前的為準（主 MOD 疊圖同序）
        { zip = "snakeville_0.pyramid.zip", mapMod = "SMP_SnakeVille", mapDir = "snakeville_0",
            streetNames = StreetNames["snakeville-0"],
            bounds = { 5888, 5632, 6400, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeVille0" },
        { zip = "snakeville_1.pyramid.zip", mapMod = "SMP_SnakeVille", mapDir = "snakeville_1",
            streetNames = StreetNames["snakeville-1"],
            bounds = { 6144, 5632, 6656, 6144 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeVille1" },
        -- Snake's Mechanical Overhaul（玩法子 MOD）附帶三處修車廠地塊，逐條 mapDir。用到 SMP_CustomMapBridge
        -- 的材質卻沒寫 require=，照宣告渲染（加掛該包只差 8–13 像素）
        { zip = "tlv.pyramid.zip", mapMod = "SMP_SnakeMechanicalOverhaul", mapDir = "tlv",
            bounds = { 14336, 2816, 14592, 3072 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeShopLouisville" },
        { zip = "tmarch.pyramid.zip", mapMod = "SMP_SnakeMechanicalOverhaul", mapDir = "tmarch",
            bounds = { 9984, 12288, 10240, 12544 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeShopMarchRidge" },
        { zip = "tvs.pyramid.zip", mapMod = "SMP_SnakeMechanicalOverhaul", mapDir = "tvs",
            bounds = { 13312, 5632, 13568, 5888 }, nameKey = "UI_MinidoracatMiniMapModMaps_SnakeShopValleyStation" },
        -- Bedford Falls（3824438499，B41 舊圖的 B42 移植）：186 cell（x 49–56、y 29–51，另有 47_32／48_32 一段路），
        -- lots=Muldraugh, KY、蓋在原版地塊上；和已支援地圖的重疊見指南衝突段。外框內 x 47–48 另有 44 個本圖沒有的
        -- 原版 cell 照原版畫進 zip：陰屍路監獄、海棠鎮、VaultTec 聯絡道路（和本圖不重疊）與安瑞斯鎮等 8 張重疊圖
        -- 排在本圖後面時，那幾格會被本圖的原版影像蓋住。
        -- 作者沒有 streets.xml：補充道路 01–74 由作者 worldmap.xml 推導（骨架把寬 12 與寬 7 的路接成 20 號，
        -- 窄段拆成 74 號），75 號沿原版補回被裁的 KY-60 東端（本圖佔滿 300 格 (42,37)，同 Snake 工廠 01 號）
        { zip = "BedfordFalls.pyramid.zip", mapMod = "BedfordFallsB42", mapDir = "BedfordFalls",
            streetSupplement = StreetSupplements["bedford-falls"],
            bounds = { 12032, 7424, 14592, 13312 }, nameKey = "UI_MinidoracatMiniMapModMaps_BedfordFalls" },
        -- JIB - Peanut Butter Factory（3595453862）：6 cell（x 55–56、y 12–14），佔滿 300 格 (47,11)；作者沒有 streets.xml，
        -- 補充道路沿原版補回被裁的 KY-841 雙向與 One Horse Road 兩段
        { zip = "jibs.pyramid.zip", mapMod = "jibsMap", mapDir = "jibs",
            streetSupplement = StreetSupplements["jib-factory"],
            bounds = { 14080, 3072, 14592, 3840 }, nameKey = "UI_MinidoracatMiniMapModMaps_JIBPeanutButterFactory" },
        { zip = "Basement06.pyramid.zip", mapMod = "Basement06",
            bounds = { 4864, 11520, 5632, 12032 }, nameKey = "UI_MinidoracatMiniMapModMaps_Basement06" },
        -- Oakshire（3535422434）：20 cell（x 31–35、y 29–32），和亞特蘭大安全區 9、綠港 6、艾德汽車回收場 3、
        -- 小鎮區 2、楓木林鎮 2 個 cell 重疊。作者沒有 streets.xml：補充道路由作者 worldmap.xml 推導鎮內道路，
        -- 被裁的原版 River Walk Road、Riverside Road、Riverside Link Road 沿原版頂點補回（佔滿 3×3 個 300 格）
        { zip = "Oakshire42.pyramid.zip", mapMod = "Oakshire42", mapDir = "Oakshire42",
            streetSupplement = StreetSupplements["oakshire"],
            bounds = { 7936, 7424, 9216, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_Oakshire" },
        -- Moores Mechanic [B42]（3699636604）：4 cell（x 43–44、y 31–32），和唐人街擴張區（43_32）、
        -- 艾莉卡家具店（44_31、44_32）重疊；唐人街本體只在 y 8448 相鄰。作者沒有 streets.xml，
        -- 佔滿 300 格 (37,27)：補充道路沿原版補回被裁的 Riverside Road（鐵道在這格被作者拿掉，不補）
        -- 2026-12-31 作者把地圖目錄 Moores Mechanic Plus 改名 MooresMechanicPlus，mod ID 不變；
        -- 舊目錄改由同項目的舊存檔版（mod ID `Moores Mechanic Plus`，作者寫明兩版不可同開）提供。
        -- 兩版地圖檔逐檔相同，但資源點與道路追蹤依地圖目錄登記，仍各給一顆 zip
        { zip = "MooresMechanicPlus.pyramid.zip", mapMod = "MooresMechanicPlus", mapDir = "MooresMechanicPlus",
            streetSupplement = StreetSupplements["moores-mechanic"],
            bounds = { 11008, 7936, 11520, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_MooresMechanic" },
        { zip = "Moores Mechanic Plus.pyramid.zip", mapMod = "Moores Mechanic Plus", mapDir = "Moores Mechanic Plus",
            streetSupplement = StreetSupplements["moores-mechanic-legacy"],
            bounds = { 11008, 7936, 11520, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_MooresMechanicLegacy" },
        -- Delta-Creek-Munitions-B42 Alpha（3665994726）：6 cell（x 23–25、y 32–33），整張落在多多市範圍內，
        -- 另和大熊湖重疊 2 個 cell（23_32、23_33）。作者沒有 streets.xml，佔滿 300 格 (20,28)(21,28)：
        -- 補充道路沿原版補回被裁的 Trinca Road、Jasper Road，園區內道路不補
        { zip = "DeltaCreek.pyramid.zip", mapMod = "Delta-Creek-Munitions", mapDir = "DeltaCreek",
            streetSupplement = StreetSupplements["delta-creek"],
            bounds = { 5888, 8192, 6656, 8704 }, nameKey = "UI_MinidoracatMiniMapModMaps_DeltaCreek" },
        -- Bunker: Last Minute Prepper (B42)（3428165477）：4 cell（x 51–52、y 14–15），南緣和 LV 國際機場相鄰、不重疊。
        -- 作者沒有 streets.xml，佔滿 300 格 (44,12)：補充道路沿原版補回被裁的 Louisville Road、Corn Road、Cob Road
        { zip = "LastMinutePrepperReloaded.pyramid.zip", mapMod = "LastMinutePrepperReloadedB42",
            mapDir = "LastMinutePrepperReloaded", streetSupplement = StreetSupplements["last-minute-prepper"],
            bounds = { 13056, 3584, 13568, 4096 }, nameKey = "UI_MinidoracatMiniMapModMaps_LastMinutePrepper" },
        -- LV International Airport [B41/B42]（3045726312）：B42 讀 42/mod.info（require 四個 B42 材質包）與
        -- common/ 的 11 cell（x 49–52、y 16–18，缺 49_16）；外框內缺的 49_16 照原版畫進 zip。和同作者的 Louisville Shipping Port
        -- 共用 49_17、49_18、50_18（見下方港口條目：Map= 機場排前）
        { zip = "lvinternationalairport.pyramid.zip", mapMod = "SimonMDLVInternationalAirport",
            mapDir = "lvinternationalairport", streetNames = StreetNames["lv-international-airport"],
            streetSupplement = StreetSupplements["lv-international-airport"],
            bounds = { 12544, 4096, 13568, 4864 }, nameKey = "UI_MinidoracatMiniMapModMaps_LVInternationalAirport" },
        -- Muldraugh Military Base B42（3783856502）：6 cell（x 37–38、y 39–41），和浣熊市（38_39–38_41）、
        -- 柳溪堡壘兩版（37_39）重疊；沒有佔滿任何 300 格，基地內道路不補
        { zip = "MMB B42.pyramid.zip", mapMod = "MMB_B42",
            bounds = { 9472, 9984, 9984, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_MuldraughMilitaryBase" },
        -- Li Shiya's Safehouse & Jefferson Foothills Villa District（3761618628）：mod ID 原文「modid(李诗雅的安全屋)」，
        -- 中文寫成 UTF-8 位元組跳脫。4 cell（x 45–46、y 31–32），和艾莉卡家具店（45_31、45_32）、SecretZ 一號檢查站
        -- （46_31、46_32）、貓又嶺（46_32）重疊。作者沒有 streets.xml，佔滿 300 格 (39,27)：補充道路沿原版補回被裁的
        -- Tioga Road（同格的鐵道與院內道路不補）
        { zip = "LiShiya SafeHouse.pyramid.zip",
            mapMod = "modid(\230\157\142\232\175\151\233\155\133\231\154\132\229\174\137\229\133\168\229\177\139)",
            mapDir = "LiShiya SafeHouse", streetSupplement = StreetSupplements["lishiya-safehouse"],
            bounds = { 11520, 7936, 12032, 8448 }, nameKey = "UI_MinidoracatMiniMapModMaps_LiShiyaSafehouse" },
        -- WheatfieldTown（3835967037）：4 cell（x 31–32、y 36–37），和肯塔基中央莊園重疊 2 個 cell（31_37、32_37，兩邊都有
        -- 建築）。作者沒有 streets.xml，佔滿 300 格 (27,31)：補充道路沿原版補回被裁的 Old Logging Road，鎮內道路不補
        { zip = "WheatfieldTown.pyramid.zip", mapMod = "WheatfieldTown",
            mapDir = "WheatfieldTown", streetSupplement = StreetSupplements["wheatfield-town"],
            bounds = { 7936, 9216, 8448, 9728 }, nameKey = "UI_MinidoracatMiniMapModMaps_WheatfieldTown" },
        -- Research Facility B42 Test（3826245228）：9 cell（x 21–23、y 48–50），和已支援地圖都不重疊。require 的 mod id
        -- UnofficialMappersCommunityTilePack 有兩個 Workshop 項目提供（3628736763、作者頁面列的 3827415627），材質檔相同。
        -- 作者沒有 streets.xml，佔滿的 4 個 300 格裡沒有原版街道，不用補
        { zip = "ResearchFacilityB42Test.pyramid.zip", mapMod = "ResearchFacilityB42Test",
            bounds = { 5376, 12288, 6144, 13056 }, nameKey = "UI_MinidoracatMiniMapModMaps_ResearchFacility" },
        -- Louisville Shipping Port [B41/B42]（3149613879）：B42 讀 42/mod.info（require 四個 B42 材質包）與 common/ 的 8 cell
        -- （x 48–50、y 17–19，缺 50_17）。和同作者的 LV 國際機場共用 49_17、49_18、50_18：內容照 300 格切開、逐格重疊 0，
        -- 引擎逐格合併，兩種順序地塊都完整；兩顆 zip 在對方有內容的範圍是透明的（rebuild_pyramids.py CLEAR）。
        -- Map= 仍要機場排前：港口排前時引擎丟掉機場 4 棟建築的房間定義，300 格 (42,15) 的機場街道也被裁。
        -- 作者的 streets.xml 是空的，蓋住 300 格 (41,15)、(41,16)、(42,15)、(42,16)：補充道路沿原版補回被裁的 Dixie Highway、
        -- Bearcamp Road、Tinsley Road、Oliver Road、Appletree Lane（同格的鐵道與港區道路不補）
        { zip = "lvharbor.pyramid.zip", mapMod = "SimonMDLVHarbor",
            mapDir = "lvharbor", streetSupplement = StreetSupplements["lv-shipping-port"],
            bounds = { 12288, 4352, 13056, 5120 }, nameKey = "UI_MinidoracatMiniMapModMaps_LVShippingPort" },
        -- March Ridge Expansion + C.O.N. Research & Testing Facility（3846974567，B41 兩張單格圖的 B42 移植，同一 Workshop
        -- 項目兩個 mod）：MRE 4 cell（x 37–38、y 49–50）內容恰好佔滿 300 格 (32,42)，CONRTF 4 cell（x 36–37）佔滿 (31,42)。
        -- 兩張共用 37_49、37_50，和鏽堡鎮（(30,42)，共用 36_49、36_50）、白森嶺（y<12600，共用 36_49、37_49）同樣逐格重疊 0：
        -- 四顆 zip 在彼此有內容的範圍是透明的（rebuild_pyramids.py CLEAR）。作者沒有 streets.xml：MRE 補充道路照作者 worldmap
        -- 推導 6 條，連同被裁的原版 Folger St、Yorktown St 西段；CONRTF 只有園區內車道，不補
        { zip = "MarcH RiDge ExPansion.pyramid.zip", mapMod = "MRE",
            mapDir = "MarcH RiDge ExPansion", streetSupplement = StreetSupplements["march-ridge-expansion"],
            bounds = { 9472, 12544, 9984, 13056 }, nameKey = "UI_MinidoracatMiniMapModMaps_MarchRidgeExpansion" },
        { zip = "C.O.N. ResearcH & TesTing FaciliTy.pyramid.zip", mapMod = "CONRTF", mapDir = "C.O.N. ResearcH & TesTing FaciliTy",
            bounds = { 9216, 12544, 9728, 13056 }, nameKey = "UI_MinidoracatMiniMapModMaps_CONResearchFacility" },
        -- Sunshine Farm（3569932518）：1 cell（17_54），和已支援地圖都不重疊（南邊隔一格是渡鴉溪兩版，y 56 起；
        -- 兩種 Map= 順序都 0 危險）。作者沒有 streets.xml、worldmap 也沒有道路；單格佔不滿任何 300 格，不裁原版道路
        { zip = "Sunshine Farm.pyramid.zip", mapMod = "Sunshine Farm",
            bounds = { 4352, 13824, 4608, 14080 }, nameKey = "UI_MinidoracatMiniMapModMaps_SunshineFarm" },
        -- Lake Ivy Township（3840538897）：兩版房間不同，路網相同；資源點和補充道路都要按世界目錄分開掛載。
        { zip = "ARC_li_township.pyramid.zip", mapMod = "ARC_LakeIvyTownship_B42",
            mapDir = "ARC_li_township", streetSupplement = StreetSupplements["lake-ivy"],
            bounds = { 8448, 9472, 9728, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_LakeIvyTownship" },
        { zip = "ARC_li_township Roof Fix.pyramid.zip", mapMod = "ARC_LakeIvyTownship_B42",
            mapDir = "ARC_li_township Roof Fix", streetSupplement = StreetSupplements["lake-ivy-roof-fix"],
            bounds = { 8448, 9472, 9728, 10752 }, nameKey = "UI_MinidoracatMiniMapModMaps_LakeIvyTownshipRoofFix" },
        -- Uncle Red's Bunker（3636964628）：同一 Workshop 項目三個 mod，同一塊地的三種蓋法，建築都不同 ⇒ 各自一顆 zip、三版擇一。
        -- 內容恰好佔滿 300 格 (36,36)：和 SecretZ 十字路口檢查站真重疊（19,136 格，擇一）；和馬爾德勞 1993、馬爾德勞軍事檢查站－天橋、
        -- SecretZ 五號檢查站、Snake 豪宅共用 cell 但逐格重疊 0，彼此有內容的範圍是透明的（rebuild_pyramids.py CLEAR）
        { zip = "Uncle Red's Bunker B42.pyramid.zip", mapMod = "Uncleredsbunkerb42", mapDir = "Uncle Red's Bunker B42",
            bounds = { 10752, 10752, 11264, 11264 }, nameKey = "UI_MinidoracatMiniMapModMaps_UncleRedsBunker" },
        { zip = "Uncle Red's Bunker B42 Remaster.pyramid.zip", mapMod = "Uncleredsbunkerb42remaster", mapDir = "Uncle Red's Bunker B42 Remaster",
            bounds = { 10752, 10752, 11264, 11264 }, nameKey = "UI_MinidoracatMiniMapModMaps_UncleRedsBunkerRemaster" },
        { zip = "Uncle Red's Bunker Redux B42.pyramid.zip", mapMod = "UncleRedsBunkerRedux", mapDir = "Uncle Red's Bunker Redux B42",
            bounds = { 10752, 10752, 11264, 11264 }, nameKey = "UI_MinidoracatMiniMapModMaps_UncleRedsBunkerRedux" },
        -- Louisville Mall Base（3540209438）：4 cell（53–55,4 與 55,5），外框裡的 53_5、54_5 沒有地塊、畫原版；和已支援地圖都不重疊
        { zip = "Louisville Mall Base (Build 42).pyramid.zip", mapMod = "Louisville Mall Base (Build 42)",
            mapDir = "Louisville Mall Base (Build 42)",
            bounds = { 13568, 1024, 14336, 1536 }, nameKey = "UI_MinidoracatMiniMapModMaps_LouisvilleMallBase" },
        -- Rosewood VHS & Gun Stores（3756111134）：和落明湖、特拉帕湖鎮共用 cell，逐格重疊 0（本圖 x<8400、它們 x≥8400），CLEAR 同上。
        -- 作者把原版 Rosewood Road 中段（y 12000–12123）和 Catkin St 尾段鋪成草地，在西邊另鋪一條斜路、沒有 streets.xml：
        -- 藏掉那兩段，補充道路 01 號沿斜路走，北端跨 14 列草地接 Rosewood Road 與 Angel Road 的轉角
        { zip = "RosewoodVhsAndGunStores.pyramid.zip", mapMod = "RosewoodVhsAndGunStoresB42", mapDir = "RosewoodVhsAndGunStores",
            streetSupplement = StreetSupplements["rosewood-vhs"],
            bounds = { 8192, 11776, 8448, 12288 }, hideVanillaRoads = { { 8340, 12000, 8400, 12125 } },
            nameKey = "UI_MinidoracatMiniMapModMaps_RosewoodVhsGunStores" },
        -- Westpoint Fire and Mall（3673217333）：和日落塔共用 cell 44_28，逐格重疊 0，CLEAR 同上。作者沒有 streets.xml，
        -- 裁掉原版 Main St、River Walk Road、Carlow Road 在 300 格 (36,23)、(37,23) 的路段，補充道路 01–03 號沿原版接回
        { zip = "WestPoint-Fire.pyramid.zip", mapMod = "Westpoint-Fire", mapDir = "WestPoint-Fire",
            streetSupplement = StreetSupplements["westpoint-fire"],
            bounds = { 10752, 6656, 11520, 7424 }, nameKey = "UI_MinidoracatMiniMapModMaps_WestpointFireMall" },
        -- Rex Log House（3845188934）：同一項目兩個互斥的 mod，房間與家具不同、地圖資料夾也不同 ⇒ 各自一顆 zip。
        -- 整格蓋在西點擴張區的 50_26 上；擴張區那格只有原版的河、路和草地，本圖在 Map= 排前面就能一起用。
        { zip = "RexLogHouse.pyramid.zip", mapMod = "RexLogHouse", mapDir = "RexLogHouse",
            bounds = { 12800, 6656, 13056, 6912 }, nameKey = "UI_MinidoracatMiniMapModMaps_RexLogHouse" },
        { zip = "RexLogHouse_Normal.pyramid.zip", mapMod = "RexLogHouseHarder", mapDir = "RexLogHouse_Normal",
            bounds = { 12800, 6656, 13056, 6912 }, nameKey = "UI_MinidoracatMiniMapModMaps_RexLogHouseHarder" },
        -- Ryan's Farm（3789324845）：內容恰好佔滿 300 格 (26,35)，和台北路共用 31_41、31_42 但逐格重疊 0，兩邊 CLEAR。
        -- 作者沒有 streets.xml，原版 Harley Chase Road 在這格被裁，補充道路 01 號沿原版接回
        { zip = "Ryan's Farm.pyramid.zip", mapMod = "Ryan's Farm", mapDir = "Ryan's Farm",
            streetSupplement = StreetSupplements["ryans-farm"],
            bounds = { 7680, 10496, 8192, 11008 }, nameKey = "UI_MinidoracatMiniMapModMaps_RyansFarm" },
        -- Rottentown（3855235569）：內容恰好佔滿 300 格 (37,37)、(37,38)，和淺草湖畔小鎮、灰木鎮、SecretZ 五號檢查站、Snake 豪宅、
        -- 瑞德叔叔的地堡三版共用 cell 但逐格重疊 0，兩邊 CLEAR。作者沒有 streets.xml，原版 KY-60、Lizard Road 在這兩格被裁，
        -- 補充道路 01–02 號接回，03–13 號是鎮內道路
        { zip = "00ARottentown.pyramid.zip", mapMod = "Rottentown", mapDir = "00ARottentown",
            streetSupplement = StreetSupplements["rottentown"],
            bounds = { 11008, 11008, 11520, 11776 }, nameKey = "UI_MinidoracatMiniMapModMaps_Rottentown" },
        -- March Ridge Military Base（3857349352）：和已支援地圖都不重疊；Map= 要排在亞特蘭大、狐步軍事倉庫前面，排反會崩服
        { zip = "MarchRidgeMilitaryBase.pyramid.zip", mapMod = "MarchRidgeMilitaryBase", mapDir = "MarchRidgeMilitaryBase",
            streetNames = StreetNames["march-ridge-military-base"],
            bounds = { 9984, 12800, 10496, 13312 }, nameKey = "UI_MinidoracatMiniMapModMaps_MarchRidgeMilitaryBase" },
    })
else
    print("[MinidoracatMiniMapModMaps] main MOD API (MinidoracatMiniMapAPI) not found -- install and enable the Minidoracat MiniMap for B42 main MOD")
end
