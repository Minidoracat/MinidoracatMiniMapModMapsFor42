# Minidoracat MiniMap - MOD Maps

**By Minidoracat**

[Minidoracat MiniMap](../MinidoracatMiniMapFor42) 主 MOD 的**地圖包 addon**：
收錄多張地圖 MOD 的小地圖圖像（ImagePyramid）與範圍框線資料，依啟用的地圖 MOD 自動掛載。

- **需要主 MOD**（mod.info `require=MinidoracatMiniMapFor42`）
- 裝了本地圖包後，主 MOD 的地圖顯示設定多出「MOD 地圖」分類（ESC 選項頁也有）：
  - 顯示 MOD 地圖圖像（掛不掛地圖包圖像）
  - MOD 地圖框線（範圍框＋名稱，名稱含 12 語翻譯）：小地圖、世界地圖各一顆開關，預設都開；名稱寫在範圍最上方那個角的外面
  - MOD 地圖框線顏色（預設白，另有綠/青/黃/紫）與透明度
  - 伺服器可用主 MOD 的沙盒選項「允許顯示 MOD 地圖框線」關掉所有玩家的框線（預設開）
- 沒裝本地圖包時，上述選項不出現，主 MOD 行為不變

## 截圖

![MOD 地圖框線與名稱](docs/screenshots/mod-map-outlines.png)

## 收錄地圖

共 **155 張**（116 個 Workshop 項目；亦見 [Steam 收藏](https://steamcommunity.com/sharedfiles/filedetails/?id=3766382352)）。
支援新地圖申請與圖像問題回報請走 [GitHub Issue 表單](https://github.com/Minidoracat/MinidoracatMiniMapModMapsFor42/issues/new/choose)。

**街名翻譯**：下列 **27 組**地圖資料提供繁中／簡中／
日文翻譯，共 860 條——提基鎮、安瑞斯鎮、渡鴉溪（本體與 Kardinal 移植版各一套）、雛菊郡、
坎登郡、西點擴張、綠港、小鎮、狂鋼、黑迷宮橋頭堡、艾德汽車回收場、三葉湖、目黑丘城、
馬爾德勞 1993 重製版、楓木林鎮、烏鴉山市、大熊湖、黑迷宮、新哈特堡、社區中心、四葉草湖 316 號公路、
德克丹（路名來自 Dirkerdam Map Fix）、SnakeVille 兩區、路易斯維爾國際機場、三月嶺軍事基地。英文與其他語言維持地圖作者原本的英文路名；
只有安瑞斯鎮例外：作者把路名改成翻譯代號，地圖上顯示作者自己附的譯名；小地圖 42.23.0-0.69.0 起，搜尋和導航也會顯示正常街名，更舊的版本才會看到 `MapLabel_Street_…` 代號。
與官方地圖同名的路直接沿用官方譯名，跨地圖用詞一致。
其餘地圖多半**上游本來就沒有路名資料**（如浣熊市），不是翻譯缺漏——每張地圖有沒有作者道路資料、
本包有沒有翻譯／修正／補充道路，見 [道路資料清單](docs/road-data.md)（追蹤器每日隨作者更新自動維護）。

**補路**：收錄的 155 張地圖裡，117 張的作者沒附道路資料（`streets.xml`），作者新增的路在地圖上就沒有路名，也不能搜尋或導航。
本包照地圖畫面替其中 93 張描出 3,345 條路（其餘 24 張多是地下設施、基地這類沒有對外公路的地圖），
另補作者資料漏掉的 180 條（19 張）與德克丹的 1,034 條（沒載入 Map Fix 時用其中 1,033 條，載入時用 34 條），合計 **4,559 條、總長約 58 萬格**
（同一張圖的不同版本只算一次）；另修正 18 張地圖的作者道路共 1,097 處。
道路資料和路名本來應該由地圖作者附上：城鎮的故事只有作者知道，路名也該由作者來取。
我們不替別人的城鎮編故事，只能用「地圖名 NN 號路（小地圖補）」命名；作者日後附上道路資料，該圖補線會自動停用，改用作者的路名。
描好的路線在 [`road-supplements/`](road-supplements/)，地圖作者可以拿去參考。

另外幾項行為值得知道：

- **街名與道路修正分開**：所有語系讀取原作者目前安裝的 `streets.xml`；
  翻譯字典只處理名稱，已確認的幾何修正另外存放，不再輸出整份語系 XML。
- **原名與譯名都可搜尋**：由小地圖本體的即時路網索引提供，兩者使用相同的道路錨點。
- **德克丹不必另裝 Map Fix 才能導航**：請一起更新小地圖主 MOD 和地圖包。世界沒載入 Map Fix 時，搜尋「德克丹 34 號路」這類編號即可。
  兩種模式共用 01–33 號。沒載入時另有 34–1033 號；有載入時沿用 Map Fix 的街名與路網，另有 Mauri Ave 檢查站的 1034 號。自動切換，不用改存檔。
- **缺譯不缺路**：新增／改名的街道若未命中翻譯表，顯示原名；作者只改座標則翻譯照用，
  不需等本包更新才能讀到新道路。改檔後需重啟遊戲，不會即時監看 XML。
- **獨立道路修正**：雛菊郡 44 條已知輪廓道路恢復為中心線；卡姆登郡 3 處停在路口前的街道
  沿實際路面接回路網，Brooklawn Blvd（有花台分隔島的林蔭大道，作者只標一條車道寬）路寬改成實際的 11 格；
  德克丹 Map Fix 66 條、大熊湖 2 條作者標得比路面寬的路寬改成實際寬度，德克丹 3 處多畫的折返點拿掉、Euclid Ave、
  Quarry Road 北端與 Cedar Ave 東端退回圍籬前，Prospect Ave 與 Emily Ave 上的兩道高圍籬，以及 Dolores Lane、New York Ave 封死的運河橋和 Karen Ave 的關卡不再讓導航穿過，Dogwood Lane 南端與 Euclid Ave 兩處只剩兩格寬的窄口改走 Willow Ave，
  Mauri Ave 北端的檢查站改走實際車道（補充道路 1034 號，三道門要玩家自己開，都開著自動駕駛才開得過），5 條中線畫在分隔帶上的分隔路與大熊湖 KY-18（線畫在一側車道上）改成一側車道線（對向車道由補充道路提供），
  Main Ave、Cedar Ave、Cypress Lane 不再讓導航穿過 Mauri Ave 的分隔圍籬與樹籬（只影響導航，需主 MOD 新版）；
  大熊湖 KY-38 與德克丹 US Highway 13、Newport Road、Colonial Dr 作者畫的中線偏到路邊，逐點移到實際路面中間並改成實際路寬
  （KY-38 旁 5 條、KY-18 旁 1 條支路路尾延伸到新線上、照樣相接）（路寬需主 MOD 0.47.0 以上）；
  安瑞斯鎮農業大道（Agriculture Boulevard）東端已經拆掉的路面不再讓導航走進樹林（只影響導航）。顯示與導航共用修正；原始點列或路寬改變就略過該筆，避免對新版上游盲套舊補丁。
- **固定路障**：部分街道的路名會保留在地圖上，導航則在斷橋、圍籬或檢查站前停止。請搭配主 MOD 0.52.0 以上；若沒有可通行的替代路，請改從目的地所在的一側導航。
- **補充道路**：按地圖的實際路面補上公共街道，並接回被地圖截斷的原版道路。園區、基地與私人車道原則上只補到入口（新哈特堡接通兩條公路的工廠路例外），
  遇到鐵門、固定路障或斷橋就停在障礙前。例如科里爾登（三個移植版）可在島內導航，不會指引車輛穿越橋上的路障。
  柳溪堡壘 2026 的兩版都保留 01–03 號幹道，鎮內從 04 號起；麥田鎮保留 01 號 Old Logging Road，鎮內從 02 號起。
  搜尋「康斯鎮 07 號路（小地圖補）」或英文「Constown Rd 07 (MiniMap)」即可找到補線。號碼按地圖各自編排，修線不換號。
  需要支援補充道路的主 MOD；作者街道數與收錄時不同時，該圖補線會停用，改用作者資料。
- **重複名稱不靠刪路處理**：馬爾德勞 1993 提供 913 筆完整複本候選，僅在同張地圖已有
  未被遮蔽的參照時抑制重複顯示。原 MOD 在自己區域的不同名稱仍保留，導航道路不刪除。
  原版尚未載入、局部重疊等不確定情況保持顯示，因此不保證消除所有疊字。
- **主 MOD 與本包應一起更新**：新舊混載可能只顯示原名。完整資料契約見
  [主 MOD Addon API](../MinidoracatMiniMapFor42/docs/addon-api.md)，
  生成與驗證流程見 [街名設計](docs/street-names-i18n-plan.md)。

| 地圖 | 對應 MOD（mod ID) | 範圍（世界 square） |
|------|--------------------|---------------------|
| 馬爾德勞消防局 | `beek_muldraugh_firedept` | 10496,8960 – 11008,9472 |
| Estate 39 | `Estate 39` | 8192,9728 – 8704,10240 |
| 阿特拉斯地下複合設施（僅地表） | `Atlas Underground` | 9728,11264 – 10752,12544 |
| 唐人街擴張區 | `Chinatown Expansion B42 version`（含 Less Traffic Jam 變體） | 10752,8192 – 11264,9216 |
| 唐人街 | `Chinatown B42 version` | 11008,8448 – 11520,9472 |
| 安瑞斯鎮（軍事堡壘） | `AnruisiTown` | 11776,11008 – 13056,12032 |
| 淺草湖畔小鎮 | `Asakusa lake town` | 10496,11264 – 11264,12032 |
| 灰木鎮 | `AshenwoodmodNewB42` | 11264,11008 – 11776,11776 |
| 亞特蘭大安全區（華人社區） | `Atlanta - Safe Zone-Chinese Survivors’ Community` | 8448,7680 – 9216,8448 |
| 亞特蘭大大廈生存 | `Atlanta Tower Survival` | 11008,12544 – 11520,13056 |
| 亞特蘭大 | `Atlanta` | 10496,12288 – 13056,14592 |
| 大熊湖 | `bigbearlake42` | 3584,6656 – 6144,8704 |
| 黑迷宮 | `blackmaze` | 15872,3072 – 16384,3840 |
| 黑松郡 | `BlackpineCounty` | 9728,14080 – 11776,15360 |
| 卡姆登郡 | `CamdenCountyB42` | 12800,8448 – 19200,14848 |
| 銀杉谷 2.0－公路 | `Cathaya Valley 2.0 B42 version highway` | 7424,12288 – 7936,13312 |
| 銀杉谷 2.0 | `Cathaya Valley 2.0 B42 version` | 7168,12544 – 7680,13312 |
| 康斯鎮 | `Constown42` | 4864,10752 – 6400,11520 |
| 科里爾登 | `CoryerdonB42`（地圖資料夾 `Coryerdon B42`） | 7168,5632 – 10752,7424 |
| 科里爾登（2026 移植版） | `CoryerdonB42`（與上者同 mod id、另一位作者的新移植；地圖資料夾 `Coryerdon`，需要 Melos Tiles for Miles） | 7168,5632 – 10752,7424 |
| 科里爾登（42.22 移植版） | `Coryerdon4222`（第三位作者，改自最上面那版；地圖資料夾 `Coryerdon 42.22`） | 7168,5632 – 10752,7424 |
| 雛菊郡 | `Daisy County B42 version` | 9728,7168 – 10752,8192 |
| 拂曉鎮 | `dawn_town` | 2816,7936 – 3328,8448 |
| 德克丹 | `DirkerdamIntegratedB42`（原街名需 `DirkerdamMapFix`，未載入時用路號） | 1280,1792 – 10496,5632 |
| 多多市 | `DuoDuoCity` | 4864,7680 – 6656,9472 |
| 迴音河軍事基地 | `EchoCreek MilitaryBase` | 2816,9984 – 3840,11008 |
| 艾德汽車回收場 | `EdsAutoSalvageB42` | 8448,8192 – 9216,8704 |
| 艾莉卡家具店 | `Erikas_Furniture_Store` | 11264,7936 – 11776,8448 |
| 陰屍路監獄 | `FCooperTWDPrison` | 11520,9216 – 12544,9728 |
| 漂浮烏托邦 | `Floatopia` | 4352,5376 – 4864,5888 |
| 狐步軍事倉庫 | `FoxtrotWarehouse` | 10496,13056 – 11008,13568 |
| 班寧堡 | `FortBenningB42` | 5888,6656 – 6400,7424 |
| 翠湖堡 | `Fort JadeLake` | 11008,8448 – 11520,9216 |
| 濱水堡壘 | `Fort Waterfront B42` | 9984,10752 – 10752,11264 |
| 布恩斯伯勒堡 | `Fort_Boonesborough` | 13824,1792 – 14592,2048 |
| 葡萄籽鎮 | `42Grapeseed` | 6144,10752 – 7680,11776 |
| 綠葉鎮 | `Greenleaf B42 version` | 6144,9984 – 6912,11008 |
| 獵人基地 | `Hunter'sBaseB42` | 5888,5632 – 6400,6144 |
| 獵人基地（小型版） | `Hunter'sBaseB42Small` | 5888,5632 – 6400,6144 |
| 榛果莊園 | `HazelnutManor` | 12544,5888 – 13056,6400 |
| 榛果莊園（簡樸版） | `HazelnutManor[Poor Version]` | 12544,5888 – 13056,6400 |
| 羅斯伍德宅院 | `ICFCompound` | 8448,11008 – 8704,11264 |
| 鳶尾島 | `IrisEyot` | 4096,11008 – 4864,11520 |
| 肯塔基中央莊園（翻新） | `Kentucky Center Manor_Renovation` | 7936,9472 – 8448,9984 |
| 落明湖 | `KillMingLake` | 8192,11776 – 8704,12544 |
| 金斯茅斯北區 | `KingsmouthNorthB42` | 0,3840 – 1280,5120 |
| 白森林 | `linzimod` | 8960,11008 – 9728,11776 |
| 小鎮區 | `LittleTownshipB42` | 7936,8192 – 8448,8704 |
| 楓木林鎮 | `Maplewood` | 7936,8192 – 8448,8704 |
| 路易斯維爾河船 | `Louisville_Riverboat` | 13056,1024 – 13312,1280 |
| 巡之丘市（學園孤島） | `Project Gurashi` | 0,2304 – 1280,4864 |
| 烏鴉山市 | `MountCrowCityVanilla` | 12800,9472 – 14848,11520 |
| 馬爾德勞 1993 | `muldraugh1993b42` | 10496,8960 – 11264,11008 |
| 馬爾德勞軍事檢查站－天橋 | `Muldraugh-Checkpoint` | 10496,10752 – 11008,11520 |
| 普雷斯頓堡 | `muldraughmilitarybaseas24` | 8448,10752 – 9472,11520 |
| 貓又嶺 | `Nekomata Ridge` | 11776,8192 – 13312,9216 |
| 內利斯空軍基地 | `NellisAFB` | 10496,14080 – 11776,15616 |
| 蕁麻鎮 | `Nettle Township B42 version` | 6400,8960 – 7424,9728 |
| 新哈特堡 | `newhartburg` | 6144,10752 – 7424,11776 |
| 天頂號郵輪 | `PZ_ACSM_LV` | 12800,768 – 13312,1280 |
| 新煤田鎮 | `PZKNewCoalfieldTownMap` | 2816,8192 – 3584,8960 |
| 浣熊市 | `RaccoonCityB42` | 9728,9728 – 10496,10752 |
| 渡鴉溪 | `RavenCreekB42` | 4096,14336 – 6656,17920 |
| 渡鴉溪（Kardinal 移植版） | `kardinal_ravencreek_B42` | 4096,14336 – 7168,18176 |
| 河畔豪宅（非官方修改版） | `RMSafeHouseUnofficial`，三版擇一 | 5376,5120 – 5888,5632 |
| 河畔豪宅（非官方空物資版） | `RMSafeHouseEmpty`，三版擇一 | 5376,5120 – 5888,5632 |
| 河畔豪宅（非官方木圍欄版） | `RMSafeHouseWoodEmpty`（同樣是空物資），三版擇一 | 5376,5120 – 5888,5632 |
| 鏽堡鎮 | `rustbury_2026_b42` | 8960,12544 – 9472,13056 |
| 安泊戍鎮 | `modid`（上游作者未改佔位符，非錯誤） | 11520,10496 – 12800,11520 |
| 途安里 | `SafeWayHamlet` | 12544,10752 – 13056,11520 |
| 社區中心 | `sd_cc_test` | 10752,8448 – 11520,9472 |
| 日落湖鎮 | `Sunset Lake Town B42 version` | 9472,11008 – 10240,12032 |
| 日落塔（17 層住宅樓） | `SunsetTower` | 11264,7168 – 11776,7680 |
| SecretZ 三號地堡 | `Secretz42` | 5888,11520 – 6400,12032 |
| SecretZ 一號檢查站 | `Secretz42` | 11776,7936 – 12544,8448 |
| SecretZ 五號檢查站 | `Secretz42` | 10752,11008 – 11264,11520 |
| SecretZ 六號檢查站 | `Secretz42` | 5632,5632 – 6144,6144 |
| SecretZ 八號檢查站 | `Secretz42` | 6400,11008 – 6912,11520 |
| SecretZ 鹿頭湖基地 | `Secretz42` | 4352,8192 – 4864,8704 |
| SecretZ 路易斯維爾軍事複合區 | `Secretz42` | 13568,1792 – 15360,3072 |
| SecretZ 三月嶺研究設施 | `Secretz42` | 9984,11776 – 10752,12800 |
| SecretZ 火車站難民營 | `Secretz42` | 11264,9472 – 12032,10752 |
| SecretZ 十字路口檢查站 | `Secretz42` | 10496,11008 – 11008,11520 |
| SecretZ 北方檢查站 | `Secretz42` | 3584,6400 – 4352,7424 |
| SecretZ 購物中心 | `Secretz42` | 13568,5632 – 14336,6144 |
| SecretZ 西點大橋檢查站 | `Secretz42` | 12288,6400 – 12800,6912 |
| SecretZ 河畔鎮一號檢查站 | `Secretz42` | 6400,6400 – 6912,6912 |
| SecretZ 河畔鎮二號檢查站 | `Secretz42` | 5632,5632 – 6144,6144 |
| 台北路 | `Taibeiroad4` | 7936,9984 – 9216,11776 |
| 泰勒斯維爾 | `Taylorsville` | 8960,6144 – 10496,7680 |
| 提基鎮＆發電廠 | `tikitown` | 6400,6656 – 7936,7936 |
| 特拉帕湖鎮 | `TrapalaketownB42` | 8192,11520 – 9216,12032 |
| 特雷萊 4x4（Kardinal 移植版） | `Trelai_B42` | 6400,6400 – 7936,7936 |
| Z 村 | `VilaZMap` | 9472,9472 – 9984,9984 |
| 西點擴張區 | `WestPointExpansionB42` | 11776,6400 – 13312,7680 |
| 斯皮福堡（WILDSTEEL） | `WILDSTEEL` | 14080,5632 – 14848,6144 |
| 柳溪堡壘 2026 | `Willowbrook Bastion! 2`（完整版）、`Willowbrook Bastion! MO`（純地圖版），兩者擇一 | 8448,9472 – 9728,10240 |
| 四葉草湖畔農莊 | `Clover Lake` | 9472,8960 – 9984,9984 |
| 四葉草湖 316 號公路 | `Clover Lake Highway KY-316`（與上者同 Workshop 項目，接四葉草湖、Sleeper Road 與 Riverside Road，兩張共用兩個地塊） | 9472,7936 – 10752,9216 |
| 42 號地堡 | `Bunker42` | 11008,9728 – 11520,10240 |
| 綠港 | `GreenportB42` | 7936,7168 – 8704,7936 |
| 新艾爾羅伊 | `NewEllroyShadysideB42` | 4864,9728 – 5888,10752 |
| 沙德賽德 | `NewEllroyShadysideB42` | 5632,9728 – 6400,10752 |
| 西點橋城 | `blackmaze_wp` | 10752,6144 – 11264,6656 |
| 白森嶺 | `White_forest_ridge` | 8960,11520 – 9728,12800 |
| 楊湖鎮 | `Yanghu Town` | 8448,8960 – 9728,9728 |
| 海棠鎮 | `Begonia_Town` | 11264,7424 – 12544,7936 |
| 青蛙鎮 | `Frogtown` | 2816,6656 – 4096,7680 |
| 海文弗爾 | `HavenFall` | 4096,8448 – 5120,9472 |
| 梅肯（陰屍路） | `Macon` | 3584,6400 – 4608,6912 |
| 汐汐的靜謐小屋 | `Xixi's Serene Cottage` | 7424,7936 – 7936,8448 |
| VaultTec 避難所－路易斯維爾 | `VaultTec B42 version` | 14336,2560 – 14848,3072 |
| VaultTec 避難所－馬爾德勞 | `VaultTec B42 version` | 12288,8960 – 12800,9472 |
| VaultTec 聯絡道路 | `VaultTec B42 version` | 11776,8960 – 12544,9472 |
| VaultTec 避難所－羅斯伍德 | `VaultTec B42 version` | 5888,10496 – 6400,11008 |
| Snake 廢棄船 | `SMP_BarcoAbandonado` | 12032,6400 – 12288,6656 |
| Snake 工廠 | `SMP_Factory` | 12544,11008 – 13056,11520 |
| Snake 軍事複合區 | `SMP_MilitaryComplex` | 5376,8960 – 5888,9472 |
| Snake Numark 複合區 | `SMP_NumarkComplex` | 15872,3584 – 16384,4096 |
| Snake 豪宅 | `SMP_SnakeMansion` | 11008,10752 – 11520,11264 |
| SnakeVille 零號區 | `SMP_SnakeVille` | 5888,5632 – 6400,6144 |
| SnakeVille 一號區 | `SMP_SnakeVille` | 6144,5632 – 6656,6144 |
| Snake 修車廠－路易斯維爾 | `SMP_SnakeMechanicalOverhaul` | 14336,2816 – 14592,3072 |
| Snake 修車廠－三月嶺 | `SMP_SnakeMechanicalOverhaul` | 9984,12288 – 10240,12544 |
| Snake 修車廠－山谷站 | `SMP_SnakeMechanicalOverhaul` | 13312,5632 – 13568,5888 |
| 貝德福德瀑布 | `BedfordFallsB42` | 12032,7424 – 14592,13312 |
| JIB 花生醬工廠 | `jibsMap` | 14080,3072 – 14592,3840 |
| 地下室 06 | `Basement06` | 4864,11520 – 5632,12032 |
| 奧克郡 | `Oakshire42` | 7936,7424 – 9216,8448 |
| 摩爾修車廠 | `MooresMechanicPlus`，兩版擇一 | 11008,7936 – 11520,8448 |
| 摩爾修車廠（舊存檔版） | `Moores Mechanic Plus`，兩版擇一 | 11008,7936 – 11520,8448 |
| 德爾塔溪軍火庫 | `Delta-Creek-Munitions` | 5888,8192 – 6656,8704 |
| 最後一刻末日地堡 | `LastMinutePrepperReloadedB42` | 13056,3584 – 13568,4096 |
| 路易斯維爾國際機場 | `SimonMDLVInternationalAirport` | 12544,4096 – 13568,4864 |
| 馬爾德勞軍事基地 | `MMB_B42` | 9472,9984 – 9984,10752 |
| 李詩雅的安全屋 | `modid(李诗雅的安全屋)` | 11520,7936 – 12032,8448 |
| 麥田鎮 | `WheatfieldTown` | 7936,9216 – 8448,9728 |
| 研究設施 | `ResearchFacilityB42Test` | 5376,12288 – 6144,13056 |
| 路易斯維爾貨運港 | `SimonMDLVHarbor` | 12288,4352 – 13056,5120 |
| 三月嶺擴張區 | `MRE` | 9472,12544 – 9984,13056 |
| C.O.N. 研究測試設施 | `CONRTF` | 9216,12544 – 9728,13056 |
| 陽光農場 | `Sunshine Farm` | 4352,13824 – 4608,14080 |
| 常春藤湖鎮 | `ARC_LakeIvyTownship_B42`（地圖目錄 `ARC_li_township`） | 8448,9472 – 9728,10752 |
| 常春藤湖鎮（屋頂修正版） | `ARC_LakeIvyTownship_B42`（地圖目錄 `ARC_li_township Roof Fix`，限新世界） | 8448,9472 – 9728,10752 |
| 瑞德叔叔的地堡 | `Uncleredsbunkerb42` | 10752,10752 – 11264,11264 |
| 瑞德叔叔的地堡（重製版） | `Uncleredsbunkerb42remaster` | 10752,10752 – 11264,11264 |
| 瑞德叔叔的地堡（Redux 版） | `UncleRedsBunkerRedux` | 10752,10752 – 11264,11264 |
| 路易斯維爾購物中心基地 | `Louisville Mall Base (Build 42)` | 13568,1024 – 14336,1536 |
| 羅斯伍德錄影帶店與槍店 | `RosewoodVhsAndGunStoresB42` | 8192,11776 – 8448,12288 |
| 西點消防局與商場 | `Westpoint-Fire` | 10752,6656 – 11520,7424 |
| 雷克斯木屋 | `RexLogHouse` | 12800,6656 – 13056,6912 |
| 雷克斯木屋（困難版） | `RexLogHouseHarder`（地圖資料夾 `RexLogHouse_Normal`） | 12800,6656 – 13056,6912 |
| 萊恩的農場 | `Ryan's Farm` | 7680,10496 – 8192,11008 |
| 羅騰鎮 | `Rottentown`（地圖資料夾 `00ARottentown`） | 11008,11008 – 11520,11776 |
| 三月嶺軍事基地 | `MarchRidgeMilitaryBase` | 9984,12800 – 10496,13312 |

### 新增地圖的限制與衝突

- [WILDSTEEL - FORT SPIFFO](https://steamcommunity.com/sharedfiles/filedetails/?id=3691773420)：和 SecretZ 購物中心共用 2 個地塊（x 14080–14336、y 5632–6144）。兩邊在那裡都是原版同一片工地，建築相同、只有草地略有不同，可以一起用。作者的 `streets.xml` 只有堡內 4 條街，沿原版補回被裁的 Damon Road、Bearcamp Road、Poorpath Road、Jeff Road。
- [Foxtrot Warehouse](https://steamcommunity.com/sharedfiles/filedetails/?id=3600377019)（原作者 Caçador）：4 個地塊全部與 Atlanta 重疊，請二選一；本包收錄圖片不代表兩張原地圖可共用。
- [Atlas Underground Complex](https://steamcommunity.com/sharedfiles/filedetails/?id=3717208771)（原作者 SD JUAN）：**只提供地表頂視圖，不提供地下樓層平面圖**。實際地塊與淺草湖畔小鎮、Atlanta、馬爾德勞軍事檢查站－天橋、日落湖鎮、SecretZ 三月嶺研究設施及十字路口檢查站部分重疊；不保證混用相容。
- 兩張圖都沒有上游 `streets.xml`，本次不新增街名翻譯或導航路網；亦不自動加入全地圖測試組合，避免與既有地圖同時載入。
- [Snake's ModPack Build 42](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932)（原作者 Snake）：作者目前只支援單人。每張圖是合集裡的一個子 MOD，啟用哪個就掛哪張；修車廠三處跟著玩法子 MOD Snake's Mechanical Overhaul。地塊和已收錄地圖重疊：軍事複合區整張落在多多市裡，SnakeVille 零號區與獵人基地兩版整格重疊、和 SecretZ 六號檢查站、SecretZ 河畔鎮二號檢查站、提基鎮部分重疊，SnakeVille 一號區與獵人基地、提基鎮部分重疊，工廠與途安里整格重疊、和安瑞斯鎮、卡姆登郡、安泊戍鎮部分重疊，Numark 複合區與黑迷宮、豪宅與灰木鎮／馬爾德勞 1993／SecretZ 五號檢查站、廢棄船與西點擴張區各重疊一部分；修車廠路易斯維爾那處與 SecretZ 路易斯維爾軍事複合區、VaultTec 避難所－路易斯維爾同格，三月嶺那處與阿特拉斯地下複合設施、SecretZ 三月嶺研究設施同格。SnakeVille 兩區彼此重疊兩格，以 `Map=` 在前的為準。不加入全地圖測試組合，掛載用 E2E 單機情境 `snake-sp` 驗。
- [Bedford Falls 贝德福德瀑布 [B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3824438499)（原作者 MX145，B41 舊圖的 B42 移植）：大部分地塊與卡姆登郡重疊，另與烏鴉山市、貓又嶺、安瑞斯鎮、亞特蘭大、途安里、安泊戍鎮、Snake 工廠、西點擴張區、SecretZ 一號檢查站、VaultTec 避難所－馬爾德勞部分重疊，請擇一。範圍框西側兩欄（x 12032–12544）大多沒有本圖地塊，小地圖在那裡畫原版影像：和陰屍路監獄、海棠鎮、VaultTec 聯絡道路一起用時，`Map=` 要把它排在這幾張後面。作者沒附 `streets.xml`，鎮內 74 條路由本包依作者世界地圖補上，另沿原版補回被裁的 KY-60 東端。不加入全地圖測試組合，掛載與補充道路用 E2E 單圖情境 `bedford-mp` 驗。
- [Oakshire [B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3535422434)（原作者 Txoba）：和亞特蘭大安全區、綠港、艾德汽車回收場、小鎮區、楓木林鎮部分重疊，請擇一。作者沒附 `streets.xml`，鎮內 84 條路由本包依作者世界地圖補上，另沿原版補回被裁的 River Walk Road、Riverside Road 兩段與 Riverside Link Road。不加入全地圖測試組合，掛載與補充道路用 E2E 情境 `oakshire-jib-mp` 驗。
- [Moores Mechanic [B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3699636604)（原作者 Auxhu）：和唐人街擴張區（1 格）、艾莉卡家具店（2 格）重疊，請擇一；院區跨這幾格，哪張排在 `Map=` 前面，另一張在重疊格的內容就不見。唐人街本體只相鄰、不重疊。作者沒附 `streets.xml`，沿原版在路障兩側分別補回被裁的 Riverside Road；院區內車道不補，被作者拿掉的鐵道也不補。作者 2026-12-31 把地圖資料夾改名 `MooresMechanicPlus`，舊名 `Moores Mechanic Plus` 移到給舊存檔用的另一個 mod ID（Legacy）。兩版地圖檔相同、都有收錄，作者寫明不可同時啟用。一般版不加入全地圖測試組合，掛載與補充道路用 E2E 單圖情境 `moores-mp` 驗。
- [Delta-Creek-Munitions-B42 Alpha](https://steamcommunity.com/sharedfiles/filedetails/?id=3665994726)：整張落在多多市範圍內，另和大熊湖重疊 2 格，請擇一。作者沒附 `streets.xml`，沿原版補回被裁的 Trinca Road、Jasper Road；園區內道路不補。不加入全地圖測試組合，掛載與補充道路用 E2E 情境 `lv-delta-bunker-mmb-mp` 驗。
- [Bunker: Last Minute Prepper (B42)](https://steamcommunity.com/sharedfiles/filedetails/?id=3428165477)：和已收錄地圖都不重疊，南緣緊鄰路易斯維爾國際機場。作者沒附 `streets.xml`，沿原版補回被裁的 Louisville Road、Corn Road、Cob Road。
- [LV International Airport [B41/B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3045726312)（原作者 Simon MD）：和同作者的路易斯維爾貨運港共用 3 個地塊，兩張一起用時 `Map=` 要把機場排在港口前面（見下方貨運港那條）；和其他已收錄地圖都不重疊。作者有附道路資料（22 條，本包翻譯 19 個路名）；原版 Louisville Road 經過機場的一段被作者改成跑道，本包不補。範圍框西北角一格（49_16）不是本圖地塊，小地圖在那裡畫原版影像。
- [Muldraugh Military Base B42](https://steamcommunity.com/sharedfiles/filedetails/?id=3783856502)（Sector_Jazza 原作、B42 重新上傳）：和浣熊市（3 格）、柳溪堡壘 2026（1 格）重疊，請擇一。作者沒附 `streets.xml`，基地內道路不補。不加入全地圖測試組合。
- [Kentucky Center Manor_Renovation_B42](https://steamcommunity.com/sharedfiles/filedetails/?id=3494693499)：和 Estate 39 有 1 個地塊重疊（x 8192–8448、y 9728–9984）、和麥田鎮有 2 個地塊重疊（x 7936–8448、y 9472–9728），請擇一。作者沒附 `streets.xml`，地圖又蓋住原版 KY-163、Old Logging Road 南段與 Angler Road，本包沿原版補回這 3 段。必要項目 Dylan's Tile Pack（2599752664）只有 B41 格式、B42 載不入，要改訂閱 B42 移植版 [B42] Dylan's tiles（3754850359），否則遊戲不載入這張圖。曾在 v0.10.1 因無法公開存取移除，2026-10-28 恢復公開，等到 Dylan's 有 B42 版後重新收錄。不加入全地圖測試組合（maptest 已有 Estate 39），掛載與補充道路用 E2E 情境驗。
- [Li Shiya's Safehouse & Jefferson Foothills Villa District](https://steamcommunity.com/sharedfiles/filedetails/?id=3761618628)（原作者 走路也要卖萌）：和艾莉卡家具店（2 格）、SecretZ 一號檢查站（2 格）、貓又嶺（1 格）重疊，請擇一；哪張排在 `Map=` 前面，另一張在重疊格的內容就不見。作者沒附 `streets.xml`，沿原版補回被裁的 Tioga Road 一段；安全屋與別墅區內道路不補。42.22 少了部分地面圖磚，第 0 層約 0.2% 像素透明、露出原版底圖（使用者 2026-11-15 同意照現況收錄）。不加入全地圖測試組合，掛載與補充道路用 E2E 單圖情境 `lishiya-mp` 驗。
- [WheatfieldTown](https://steamcommunity.com/sharedfiles/filedetails/?id=3835967037)（原作者 掉渣饼团）：和肯塔基中央莊園重疊 2 個地塊（x 7936–8448、y 9472–9728，兩邊都有建築），請擇一；哪張排在 `Map=` 前面，另一張在重疊格的內容就不見。作者沒附 `streets.xml`，沿原版補回被裁的 Old Logging Road 一段；鎮內道路不補。作者頁面的必要項目列了 Rocco's Tiles，但 mod.info 沒有 `require=`（作者說明材質已內建），本包照 mod.info 渲染、不追蹤它。掛載與補充道路用 E2E 情境 `wheat-rf-lvport-mp` 驗。
- [Research Facility B42 Test](https://steamcommunity.com/sharedfiles/filedetails/?id=3826245228)（SCP-Vandelli 移植，原作 StormFather）：和已收錄地圖都不重疊。必要項目的 mod id `UnofficialMappersCommunityTilePack` 有兩個 Workshop 項目提供：Community Tile Pack（3628736763）與作者頁面列的 Community Tiles Pack B42 Redux Test（3827415627），2026-11-23 比對兩者的材質檔相同，本包追蹤前者。作者沒附 `streets.xml`，沒有原版道路被裁，園區內道路不補。42.22 少了部分地面圖磚，第 0 層 445 個像素（約 0.08%）透明、露出原版底圖（同李詩雅的安全屋，照現況收錄）。
- [Louisville Shipping Port [B41/B42]](https://steamcommunity.com/sharedfiles/filedetails/?id=3149613879)（原作者 Simon MD）：和同作者的路易斯維爾國際機場共用 3 個地塊（x 12544–13056、y 4352–4864 裡的 49_17、49_18、50_18）。兩張的內容照 300 格切開、逐格互不重疊（港口是 x<12600 與 y≥4800，機場是 x≥12600 且 y<4800），遊戲逐格合併，兩張可以一起用；兩顆 zip 在對方有內容的範圍是透明的（`scripts/rebuild_pyramids.py` 的 `CLEAR`），小地圖任何順序都拼得起來。`Map=` 仍要把機場（`lvinternationalairport`）排在港口（`lvharbor`）前面：港口排前面時，遊戲會丟掉機場西側 4 棟建築的房間定義，主 MOD 也會把機場在 300 格 (42,15) 的街道裁掉。作者的 `streets.xml` 是空的，沿原版補回被裁的 Dixie Highway（Route 31W）、Bearcamp Road、Tinsley Road、Oliver Road、Appletree Lane 共 5 條；港區內道路與鐵道不補。不加入全地圖測試組合，掛載、順序與補充道路用 E2E 情境 `wheat-rf-lvport-mp` 驗。
- [March Ridge Expansion + C.O.N. Research & Testing Facility (Port B42.22)](https://steamcommunity.com/sharedfiles/filedetails/?id=3846974567)（Zanthyn 移植，原作 Nerd）：一個 Workshop 項目含兩張圖，三月嶺擴張區（`MRE`）與 C.O.N. 研究測試設施（`CONRTF`），可以分開啟用；作者只測過單人。兩張共用 2 個地塊（37_49、37_50），研究設施又和鏽堡鎮（36_49、36_50）、白森嶺（36_49、37_49）同格、擴張區和白森嶺同格（37_49）。四張的內容照 300 格切開、逐格互不重疊（y 12600–12899 由西到東是鏽堡鎮 x 9000–9299、研究設施 x 9300–9599、擴張區 x 9600–9899，白森嶺在 y 12600 以北），四張可以一起用；四顆 zip 在別張有內容的範圍是透明的（`CLEAR`），小地圖任何順序都拼得起來。`Map=` 順序不影響房間與街道（`check_map_conflicts.ps1` 兩種順序都 0 危險），作者建議擴張區排在研究設施前。擴張區作者沒附 `streets.xml`，鎮內 6 條路由本包依作者世界地圖補上，含被裁的原版 Folger St、Yorktown St 西段；研究設施園區內道路不補。不加入全地圖測試組合，掛載與補充道路用 E2E 情境 `march-ridge-mp` 驗。
- [Sunshine Farm](https://steamcommunity.com/sharedfiles/filedetails/?id=3569932518)（原作者 AromiaFlyce）：和已收錄地圖都不重疊；南邊隔一個地塊是渡鴉溪兩版，`Map=` 兩種順序都不會崩服（`check_map_conflicts.ps1` 0 危險）。作者沒附 `streets.xml`，世界地圖也沒有道路；只佔一個地塊，沒有原版道路被裁，農場內車道不補。
- [Lake Ivy Township \[B42\]](https://steamcommunity.com/sharedfiles/filedetails/?id=3840538897)（Midgar 移植，原作 [D-FENS]）：兩個目錄只能選一個。既有存檔請沿用 `ARC_li_township`；新世界可選 `ARC_li_township Roof Fix`，修正餐廳跨地塊的房間歸屬。兩版俯視圖相同，資源點依目錄分開。請照作者說明選用 Arcadia Atlas 或 Foundations。與柳溪堡壘各版、台北路有實際重疊，請勿混用。與 Estate 39、楊湖鎮、四葉草湖畔農莊、Z 村、馬爾德勞軍事基地則各自共用部分地塊但內容互補，可分別搭配。兩版補路編號相同：01–03 號接回 KY-163、Pony Trot Road、Buck Road，04–98 號為鎮內道路。
- [Coryerdon \[42.22\]](https://steamcommunity.com/sharedfiles/filedetails/?id=3856103098)（whymonty 移植）：和另外兩個科里爾登移植版整張重疊，三版擇一（作者在 mod.info 也標了和 `CoryerdonB42` 不相容）。和泰勒斯維爾也重疊約 11.7 萬格，建議擇一：兩張一起開時泰勒斯維爾要排前才不會崩，但科里爾登重疊的那一塊會被換成泰勒斯維爾的地面，有建築會變成水面或草地。已經兩張都裝的舊存檔不要直接拔掉其中一張，會讓存檔開不起來。`Map=` 要排在泰勒斯維爾後面、綠港前面，排反開服會崩；和提基鎮、特雷萊 4x4、綠港、雛菊郡分別搭配時內容不重疊，可以一起用（這四張彼此能不能同開要另外看）。地塊和最早那版相同，差在 42.22 缺圖的地面換成了現有圖磚。作者沒附道路資料，本包照最早那版補上同樣的 95 條路（鎮內街道，以及原版 Rock Ridge Road、Crowbar Road 被這張圖蓋住的路段），可以搜尋與導航。西橋（x 7504）和前兩版一樣被路障封死，開車進不了鎮，補的路在橋上也是斷開的，從鎮外設目標會找不到路線。
- [Uncle Red's Bunker B42](https://steamcommunity.com/sharedfiles/filedetails/?id=3636964628)（原作者 dragonsher0）：一個 Workshop 項目含三個 mod，是同一塊地的三種蓋法，只能選一個。和 SecretZ 十字路口檢查站重疊（x 10800–11008、y 11008–11100），請擇一；和馬爾德勞 1993、馬爾德勞軍事檢查站－天橋、SecretZ 五號檢查站、Snake 豪宅分別搭配時共用地塊但內容不重疊，可以一起用，`Map=` 順序不拘。一般版在 x 11022–11043、y 10855–10862 的地面用了遊戲缺圖的圖磚，小地圖在那裡露出原版底圖。
- [Louisville Mall Base](https://steamcommunity.com/sharedfiles/filedetails/?id=3540209438)：和已收錄地圖都不重疊，`Map=` 順序不拘。作者頁提醒和 Project Indiana Expansion（本包未收錄）衝突。作者沒附道路資料，沒有原版道路被裁；沿原版道路可以導航到離建築約 63 格的地方。作者的 `objects.lua` 帶了整份舊版肯塔基的區域資料：約 6,900 筆會登記的區域在這張圖外面，其中停車區約 5,400 塊，多數和原版同一塊重複，遊戲生車時會多擲一次，新世界全地圖的車會多約一半（那張地圖本身造成的，和小地圖無關）：42.23.0 單機新世界、車輛生成率「低」，有裝沒裝各 5 個世界、每個世界數 50 個地點，合計 503 → 733 輛（大停車場 1.82 倍、沒有重複的地點不變）；全地圖照引擎規則推算是 1.49 倍。車只在第一次去到的地方生成，已經去過的地方不受影響。
- [Rosewood VHS & Gun Stores](https://steamcommunity.com/sharedfiles/filedetails/?id=3756111134)：和落明湖、特拉帕湖鎮共用地塊但內容不重疊，可以一起用，`Map=` 順序不拘。作者說明只做到 42.19：現在的原版把 Rosewood Road 往東移了約 64 格，那段約 121 格、加上 Catkin St 尾段約 118 格，在這張圖裡是草地，各有 5 格長了樹。小地圖不再畫這兩段，導航與自動駕駛改走作者新鋪的斜路（本包補的「羅斯伍德錄影帶店與槍店 01 號路（小地圖補）」），斜路北端到原版 Rosewood Road 之間有 14 格長的草地，車開得過去。這需要小地圖 0.68.0 以上；舊版小地圖照舊畫出那兩段，導航有時仍會走草地。另有 7 棟原版建築和這張圖的內容錯位相疊，房間資料可能對不上；其中餐廳 (8287,12158) 與加油站 (8283,12229) 已被這張圖蓋掉，小地圖上還會留著它們的圖示。
- [Westpoint Fire and Mall](https://steamcommunity.com/sharedfiles/filedetails/?id=3673217333)：和日落塔共用一個地塊但內容不重疊，可以一起用，`Map=` 順序不拘；和西點擴張區不重疊。用到多個材質包的圖磚，但 mod.info 沒有宣告 `require=`，本包照 mod.info 渲染（298 種找不到）。遊戲裡沒裝材質包時同樣會少掉部分物件（實機 286 種圖磚找不到）；要補裝的是 [Unofficial Mappers Community Tile Pack](https://steamcommunity.com/sharedfiles/filedetails/?id=3628736763)、[Melos Tiles for Miles](https://steamcommunity.com/sharedfiles/filedetails/?id=2879745353)、[Perts Party Tiles](https://steamcommunity.com/sharedfiles/filedetails/?id=2837923608)、[Simon MD's Tiles](https://steamcommunity.com/sharedfiles/filedetails/?id=2852704777)，四個都有時一種都不缺。作者沒附 `streets.xml`，會切斷原版 Main St（約 740 格）、River Walk Road（約 60 格）、Carlow Road（約 100 格）在這張圖範圍內的路段，本包沿原版路線接回（01–03 號）：從西邊 (10500,7000) 導航到商場走路 613 格、開車 641 格，和沒裝這張圖時相同（沒接回時要繞 5,802 格）。作者新畫的院內車道沒有補。附近 16 棟原版房屋（主要在 x 10800–11400、y 6900–7200）外觀還在，但遊戲會丟掉它們的房間資料，那裡的物資與室內判定會不正常。
- [Rex Log House](https://steamcommunity.com/sharedfiles/filedetails/?id=3845188934)（原作者 Montium Rex）：一個 Workshop 項目含兩個 mod（`RexLogHouse` 與物資較少的 `RexLogHouseHarder`），同一塊地、只能選一個，兩版各有自己的圖與資源點。和西點擴張區整格重疊（x 12800–13056、y 6656–6912），擴張區在那一格沒有建築：`Map=` 把這張排在 `West Point Expansion_B42` 前面就能一起用，排後面會少掉木屋（兩種順序都不會崩服）。作者沒附道路資料，沒有原版道路被裁；沿原版道路可以導航到離木屋約 65 格的地方。`RexLogHouseHarder` 不加入全地圖測試組合。
- [Ryan's Farm](https://steamcommunity.com/sharedfiles/filedetails/?id=3789324845)：和台北路共用 2 個地塊但內容不重疊，可以一起用，`Map=` 順序不拘。作者沒附道路資料，原版 Harley Chase Road 穿過這張圖的路段由補充道路 01 號接回，導航到農場外的路邊；農場內車道有關著的門，不補。
- [Rottentown](https://steamcommunity.com/sharedfiles/filedetails/?id=3855235569)：和淺草湖畔小鎮、灰木鎮、SecretZ 五號檢查站、Snake 豪宅、瑞德叔叔的地堡三版分別搭配時共用地塊但內容不重疊，可以一起用，`Map=` 順序不拘。作者沒附道路資料，補充道路 01、02 號接回原版 KY-60 與 Lizard Road，03–13 號是鎮內道路，可以一路導航到鎮中心。
- [March Ridge Military Base](https://steamcommunity.com/sharedfiles/filedetails/?id=3857349352)（原作者 BlizzardWolf）：和已收錄地圖都不重疊，作者說明可以和 Abandoned Medical Bunker 一起用。`Map=` 要排在 `Atlanta`、`FoxtrotWarehouse` 前面，排反開服會崩。作者附了 6 條道路，本包翻譯路名；基地西門（Parade Road，x 10061、y 12984–12991）開局關著、沒上鎖，要玩家下車打開，導航照樣會走這裡；正門在北邊的 Garrison Avenue（10237,12843），沒有門。

### 已下架地圖與版本

整個 Workshop 項目下架後會停止每日追蹤；如果只有一個版本被移除，仍追蹤同一項目內的其他版本。

| 地圖 | Workshop ID | 下架時間 | 備註 |
|------|-------------|----------|------|
| 美雅鎮（Meiya'sTownB42） | 3478788261 | 2026-07 | v0.4.1 移除支援 |
| 7號淪陷區（Sector-7 Breach，含 Highway） | 3513107552 | 2026-07-21 | v0.4.1 移除支援；正式伺服器移除（下架項目會讓開服崩潰） |
| White Wolf Ridge | 3499861271 | 收藏建立前 | 未收錄（無圖） |
| 柳溪堡壘原版（Willowbrook Bastion!） | 3479667649 | 2026-12-15 | 作者移除原版，仍支援 2026 完整版與純地圖版。城鎮配置不同，請勿在原版存檔直接切換版本。 |
| 哈特堡（Hartburg B42） | 3576750203 | 2026-12-21 | 已從 Steam 下架，移除支援。新哈特堡（3741334453）是另一張地圖，照常支援；城鎮不同，請勿在哈特堡存檔直接切換。 |

## 本機地圖測試

1. `link_workshop.bat` 選 **4**：建立地圖／材質包的本機連結，並寫入 `maptest.ini`；不會把整套地圖寫進 `servertest.ini`。腳本排除清單中的地圖不會加入。
2. 開啟 `PZ_Test.bat`，在「伺服器設定」下拉選 `maptest`，選 Steam／no-Steam 與「伺服器 + 客戶端」，需要時勾「啟用 Debug」，再按 **同步並啟動**。no-Steam 可選兩個客戶端；選擇會按專案保存，下次不用重選。
3. 等伺服器啟動完成後，在遊戲選「加入」，連到 **127.0.0.1，埠 16271**。一鍵選項只啟動程式，不會自動連線；不要沿用舊的 `16261` 連線。兩端模式須一致，切換前先正常關服。

兩個伺服器的世界分別位於 `%USERPROFILE%\Zomboid\Saves\Multiplayer\maptest` 與 `servertest`；
重新啟動會沿用各自的既有存檔，不會自動清空或複製另一份世界。啟動後可在「詳細紀錄」查看設定檔、連線埠與存檔路徑。

啟動器回歸（攔截程式啟動，只使用暫存設定，不碰真實存檔；同步會在 TEMP fixture 上真的複製檔案）：
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/test_pz_launcher.ps1
# 也可驗其他變體（需與該啟動器同目錄的 scripts/sync_mod.ps1）
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/test_pz_launcher.ps1 -LauncherPath ..\MinidoracatMiniMapFor42\scripts\PZ_Test.ps1
```

## 專案結構

```
MinidoracatMiniMapModMapsFor42/
├── STEAM_DESCRIPTION.md           # Steam 商店頁描述（繁中）——改動時必同步 _EN / _JP
│                                  # 版；_CN 由 `opencc tw2sp` 自繁中轉出，勿手改
├── link_workshop.bat              # 本包實體同步管理／第三方地圖獨立管理
├── PZ_Test.bat                    # PZ 本地測試啟動器（雙擊啟動）
├── .github/workflows/track_maps.yml  # 每日追蹤：地圖更新（含圖資 hash 重渲判定、道路資料判定）＋遊戲 build
├── scripts/                       # PowerShell / Python 腳本（map_tracker.py＝追蹤器本體）
├── street-names/                  # 街名翻譯來源（原名 → 繁中／簡中／日文）
├── road-repairs/                  # 作者道路資料的修正 pin（中心線、斷點接線、重複路名）
├── road-supplements/             # 本包補上的道路（作者沒放進 streets.xml 的路）
├── docs/road-data.md              # 道路資料清單（生成檔，給玩家查）
├── tracker-state/                 # 追蹤器基準（timestamps／mapdata_hashes／road_status，進版控）
└── MOD/MinidoracatMiniMapModMapsFor42/Contents/mods/MinidoracatMiniMapModMapsFor42/42/
    ├── mod.info                   # require=MinidoracatMiniMapFor42
    └── media/
        ├── lua/client/MinidoracatMiniMapModMaps.lua   # 向主 MOD 註冊地圖清單
        ├── lua/shared/            # 生成的街名／道路修正／補充道路表＋Translate/{CH,CN,EN,JP}/UI.json
        ├── minimap/               # pyramid zip（渲染產物，不進版控）
        └── minimap/streets/       # 補充道路 XML（生成檔，進版控）
```

## ☕ 支持作者

MOD 永遠免費。喜歡的話可以請我喝杯咖啡，贊助會用在伺服器與 MOD 開發上。

[![Ko-fi](https://raw.githubusercontent.com/Minidoracat/workshop-resources/refs/heads/main/badges/badge_kofi.png)](https://ko-fi.com/minidoracat)

### 發布到 Workshop

雙擊 `Publish_Workshop.bat`：先確認 Steam 用戶端已以作者帳號登入（未登入會喚起 Steam 並等你登入後重試），
再選擇更新 MOD 內容（含 `STEAM_CHANGELOG.md` 更新說明）／GIF 封面／簡介／全部；提交後回查 Steam，
任一不符即以非零碼結束。設定在 `scripts/workshop_publish.json`（Workshop ID、簡介語言槽來源、GIF 路徑）。

```
uv run --no-project python -B scripts/publish_workshop.py --mode all --yes       # 自動化／AI；或 content / preview / description
uv run --no-project python -B scripts/publish_workshop.py --mode all --dry-run   # 只檢查、顯示計畫
```

退出碼：`0` 成功／`2` 參數或取消／`3` 未登入、帳號不是擁有者／`4` 前置檢查失敗／`5` 提交失敗／`6` 已提交但回查不符。
網頁動態封面放 `MOD/<資料夾>/workshop/preview.gif`（不在 `Contents/`，不會下載給玩家）；遊戲內上傳器仍用 `preview.png`，
且每次會把網頁封面覆回靜態，需要動態封面時一律改用本工具發布。

## 授權

程式碼與設定以 [MIT License](LICENSE) 釋出。地圖圖像（pyramid.zip）不進版控；
其內容衍生自 Project Zomboid 遊戲資產與第三方地圖 MOD，發佈規範見上方授權清單。

## 新增支援地圖

1. pzmap Studio 選該地圖 MOD →「遊戲內小地圖」模式輸出 `<地圖名>.pyramid.zip`
   （預設輸出名，免改名）放進 `media/minimap/`
2. `MinidoracatMiniMapModMaps.lua` 註冊清單加一行（bounds 抄渲染輸出 pyramid.txt）；
   一 mod 多地圖（SecretZ 類）逐條加 `mapDir`＝該 MOD `media/maps/` 下的資料夾名，
   MP 伺服器 `Map=` 未載入的地圖才不會誤畫（單地圖 mod 免填）
3. `Translate/*/UI.json` 加地圖名翻譯鍵

