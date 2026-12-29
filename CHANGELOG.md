# Changelog

## [Unreleased]

### 修正

- **德克丹莫里大道檢查站南邊（有載入 Map Fix 時）**：出了檢查站往南約 360 格的路，導航線原本太靠近路中央的圍籬，自動駕駛會把圍籬當成擋路，放慢速度貼著開，偶爾就卡在旁邊。現在導航線往東移了不到一格，不會再被圍籬擋到，仍畫在同一條車道上。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：`road-repairs/dirkerdam.json` #11（Mauri Ave）y 2790–3150 由 x 6836.5 移到 x 6837.25，3150–3175 緩接回原線；補充道路 1034 號的終點跟著移到 (6837.25,2790)。離圍籬面（x 6835.1）由 1.4 格變 2.15 格。只改載入 Dirkerdam Map Fix 的世界，沒載入時的路網逐邊相同。

## [42.23.0-0.38.2] - 2026-12-29

### 修正

- **安瑞斯鎮農業大道（Agriculture Boulevard）東端的導航**：地圖作者把這段路改了方向，附的道路資料沒跟著改，舊版會把導航線畫進樹林。
  - 導航和自動駕駛不再走已經拆掉的那一段。

### 備註

- 作者在旁邊新鋪了一條斜路，往南接到軍械街（Arms St），可以手動開。導航和自動駕駛暫時不走這條路，往軍械街還是照原本的路線往西繞。
- **已知問題**：遊戲語言不是繁中、簡中、日文時，安瑞斯鎮的路名在搜尋和導航裡仍會顯示英文代號，地圖上的路名是正常的。
- 更新後請重新啟動遊戲。

> 技術要點：#130 後續。`road-repairs/anruisi-town.json` 新增 1 筆 `survey: blocked`，作者街 #44 的 `navCut: [3, 4]` 拿掉末兩段 (12551,11922)→(12572,11921.5)→(12586,11906.5)，點列、路寬 5 與地圖上的路名都不動。這兩段中線逐格 52 格有 48 格不是路面、6 格有實心樹。真建圖對照 0.38.1：全圖節點 5776→5774、邊 6526→6524，只少這兩段；附近 122 個點兩兩 14,762 組開車路線有 242 組不同，全部是原本沿這兩段走進樹林的。作者改動座標、點數或路寬時整筆停用、回到作者原樣。斜路 (12554,11924.5)→(12579,11949.5)→Arms St 沒有接進導航：接上後自動駕駛 0.46.2 右轉進斜路會往外偏 0.5～1.0 格，實機撞過左側石頭，等自動駕駛修好再評估。

## [42.23.0-0.38.1] - 2026-12-28

### 變更

- **安瑞斯鎮（軍事堡壘）換成新圖**：跟上地圖作者 12 月 28 日的更新。
  - **圖片**：跑道旁的空地蓋成了機場基地，西側幾棟軍事建築和它們的停車場也改建了。
  - **圖示**：資源點由 63 個增加到 65 個。機場基地多了一處加油機，全鎮共 5 處。軍事建築改建後，有兩區停車場變成房子、旁邊新增一區，合計由 30 區變成 29 區。

### 修正

- **安瑞斯鎮的路名**：地圖作者把路名改成翻譯代號，舊版在搜尋和導航裡會直接顯示一串英文代號。遊戲語言是繁中、簡中、日文時，現在照舊顯示翻好的路名。其他語言的搜尋和導航還是會看到代號，地圖上的路名則是正常的。
- **德克丹莫里大道檢查站（有載入 Map Fix 時）**：從展望大道轉進檢查站的那一段，導航線原本畫在圍籬和崗亭上，現在畫在旁邊的路面上。三道門先自己打開的話，自動駕駛可以開過檢查站；門關著時照舊會改走遠路。

### 備註

- **已知問題**：安瑞斯鎮農業大道（Agriculture Boulevard）的東端，地圖作者把路改了方向，附的道路資料卻沒跟著改，導航線的最後約 50 格會畫進樹林裡。
- 更新後請重新啟動遊戲。

> 技術要點（安瑞斯鎮）：#130，核對的是 Workshop 3659676359 的 `time_updated` 1798469909（12-28 14:58 UTC）。重渲後第 0 層有 37,158／1,310,720 像素、任一色彩通道差超過 2，沒有新破洞、沒有新增缺圖。作者 59 條街的幾何和路寬不變，只把名稱改成 `MapLabel_Street_<原名>`，`street-names/anruisi-town` 的 32 個鍵跟著換，譯文不變。補充道路 3 條取樣 2,159/2,159 在路面，只更新來源指紋。`room-aliases.json` 新審 24 個房名（13 個別名、11 個忽略），拿掉作者已移除的 2 個。

> 技術要點：#122 後續。街道修正 #22（Prospect Ave）x 6837.5–6985 由 y 2702 移到 y 2697，補充道路 1034 號起點跟著移到 (6863,2697)。只改載入 Dirkerdam Map Fix 的世界，沒載入時的路網逐邊相同。

## [42.23.0-0.38.0] - 2026-12-28

### 新增

- **新增支援四個玩家許願的地圖 MOD，共五張圖**：啟用後小地圖會顯示它們的圖片、框線與名稱，也會標出資源點、停車場與加油機（地圖裡有的話）。
  - **雷克斯木屋（Rex Log House）**：一般版和困難版各有自己的圖，只能選一個。要和西點擴張區一起用的話，伺服器地圖順序（Map=）把雷克斯木屋排在前面，排後面會看不到木屋。
  - **萊恩的農場（Ryan's Farm）**：地圖作者沒有附道路資料，本包接回穿過農場的原版道路（Harley Chase Road），可以導航到農場外的路邊。農場裡的車道有一道關著的門，沒有補。
  - **羅騰鎮（Rottentown）**：地圖作者沒有附道路資料，本包補了 13 條路，包含接回被蓋住的 KY-60 和 Lizard Road，可以一路導航到鎮中心，也能直接穿過鎮。
  - **三月嶺軍事基地（March Ridge Military Base）**：可以導航進基地，路名有繁中、簡中和日文。伺服器地圖順序（Map=）要排在 Atlanta、FoxtrotWarehouse 前面，排反會開不了服。西門開局關著、沒上鎖，下車就能打開；不想下車就走北邊的正門。
- **補上兩張新地圖的路，共 14 條**：可以搜尋與導航，名稱是「羅騰鎮 01 號路（小地圖補）」「萊恩的農場 01 號路（小地圖補）」這種格式（英文「Rottentown Rd 01 (MiniMap)」）。

### 變更

- **八張相鄰的地圖不會蓋住新地圖**：一起使用時，小地圖會同時畫出兩邊。單獨使用這八張時，地圖內容不變。
  - 羅騰鎮：瑞德叔叔的地堡（三版）、SecretZ 五號檢查站、Snake 豪宅、淺草湖畔小鎮、灰木鎮。
  - 萊恩的農場：台北路。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：#129。新增 5 顆 pyramid zip（3845188934 兩個 mod、3789324845、3855235569、3857349352），註冊條目 152→157、張數 149→154。與鄰圖共用 cell 但內容互補的組合，在 `rebuild_pyramids.py` 的 `CLEAR` 兩邊都把沒動過的地面設成透明：新圖 2 顆渲染時處理，既有 8 顆用 `--clear-only` 重寫。兩種 `Map=` 順序逐對跑 `check_map_conflicts.ps1`：只有三月嶺軍事基地有會崩的順序（排在 Atlanta 後危險 2、排在 FoxtrotWarehouse 後危險 1）。街名新資料集 `march-ridge-military-base`（6 條），26→27 組、854→860 條。

> 技術要點（補充道路）：`ryans-farm`（`vanilla-continuation-v1`，1 條，439 格）沿原版 Harley Chase Road 接回 300 格 (26,35) 裡被裁的段；`rottentown`（`worldmap-highway-skeleton-v1` 起稿後逐條照實際路面調中線，13 條，約 2,487 格）01 號接回 KY-60、02 號接回 Lizard Road（作者把它改接到 x 11300 的路上），03–13 號是鎮內道路。14 條的取樣點 2,919/2,919 在路面，中線 2 格寬車身沿線沒有牆、實心物、樹或門。開車路線（離線）：(10800,11204)→鎮中心 (11208,11536) 2,505→924 格、離目標 240.9→0 格；(10800,11204)→(11700,11204) 5,169→900 格；(7800,10300)→(8098,11200) 4,115→1,199 格。

## [42.23.0-0.37.0] - 2026-12-27

### 新增

- **新增支援五個玩家許願的地圖 MOD，共七張圖**：啟用後小地圖會顯示它們的圖片、框線與名稱，也會標出資源點、停車場與加油機（地圖裡有的話）。
  - **科里爾登 42.22 移植版（Coryerdon [42.22]）**：和另外兩個科里爾登移植版只能選一個，和 Taylorsville 部分重疊、建議擇一。伺服器地圖順序（Map=）要排在 Taylorsville 後面、Greenport, KY 前面，排反會開不了服。
  - **瑞德叔叔的地堡（Uncle Red's Bunker）**：一般版、重製版、Redux 版各有自己的圖，只能選一個。和 SecretZ 十字路口檢查站部分重疊，請擇一。
  - **路易斯維爾購物中心基地（Louisville Mall Base）**：新世界全地圖的車會多約一半，大停車場接近兩倍。這是那張地圖本身造成的（作者的檔案帶了整份舊版地圖的停車格資料），和小地圖無關。
  - **羅斯伍德錄影帶店與槍店（Rosewood VHS & Gun Stores）**：有兩段原版道路在這張圖裡是草地（Rosewood Road 中段、Catkin St 尾段）。小地圖不再畫它們，導航與自動駕駛改走地圖作者新鋪的斜路。
  - **羅斯伍德的斜路**：北端有一小段草地，車開得過去。需要小地圖 0.68.0 以上；舊版小地圖照舊畫出那兩段草地，導航有時仍會走進去。
  - **羅斯伍德的兩個圖示**：小地圖上有一間餐廳和一座加油站的圖示是原版留下的，實際已經不在。
  - **西點消防局與商場（Westpoint Fire and Mall）**：附近 16 棟原版房屋外觀還在，但會少掉房間資料，裡面的物資可能不正常。
- **補上三張新地圖的路**：科里爾登 42.22 移植版補了 95 條鎮內街道與幹道，西點消防局與商場接回被切斷的原版 Main St、River Walk Road、Carlow Road，羅斯伍德錄影帶店與槍店補了作者新鋪的斜路，都能搜尋與導航。科里爾登的西橋被路障封死，開車進不了鎮。

### 變更

- **九張相鄰的地圖不會蓋住新地圖**：一起使用時，小地圖會同時畫出兩邊。單獨使用這九張時，地圖內容不變。
  - 瑞德叔叔的地堡：馬爾德勞 1993、馬爾德勞軍事檢查站－天橋、SecretZ 五號檢查站、Snake 豪宅。
  - 羅斯伍德錄影帶店與槍店：落明湖、特拉帕湖鎮。
  - 科里爾登 42.22 移植版：提基鎮、特雷萊 4x4、綠港。

### 修正

- **科里爾登的西橋（兩個舊移植版）**：西橋被路障封死，但從橋邊導航到對岸時，路線會直接穿過路障。現在會顯示找不到道路，鎮內的路線不變。
- **小地圖不再畫出已經拆掉的原版房子**：地圖作者拆掉或挖空的地方，小地圖原本還畫著原版的屋頂、電線或草地。這次修好 87 張地圖，變最多的是亞特蘭大（下沉的馬路現在看得到了）、馬爾德勞 1993 和貝德福德瀑布。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：新增 7 顆 pyramid zip（3856103098、3636964628 三個 mod、3540209438、3756111134、3673217333），註冊條目 145→152、張數 142→149。與鄰圖共用 cell 但內容互補的組合，在 `rebuild_pyramids.py` 的 `CLEAR` 兩邊都把沒動過的地面設成透明：新圖 6 顆渲染時處理，既有 9 顆（Muldraugh 1993 B42、Muldraugh-SouthernCheckpoint、SZ_Checkpoint5、SnakeMansion、KillMingLake、Trapalaketown、Tikitown、Trelai_4x4、Greenport, KY）用 `--clear-only` 重寫。兩種 `Map=` 順序逐對跑 `check_map_conflicts.ps1`：只有科里爾登 42.22 有會崩的順序（排在 Taylorsville 前危險 2、排在 Greenport, KY 後危險 1）。`gen_map_resources.py` 新增 `own_areas`：地圖作者帶了整份原版 `objects.lua` 時，只留碰到這張圖自己地塊的停車區（同 MOD 的地圖資料夾合起來算；Louisville Mall Base 575→1，SZ_The_Mall 與 SZ_Muldraugh_Traindepot_Refugee 各少 1 個和原版圖層重複的，畫面不變）。Uncle Red's Bunker 作者的 `streets.xml` 只有和原版同名的 Lizard Road，不建翻譯資料。Louisville Mall Base 的車數：42.23.0 單機新世界、CarSpawnRate 3、有裝沒裝各 5 個世界 × 50 個地點，合計 503→733 輛（重複停車格最密的 14 處 1.82 倍、無重複的 8 處 1.04 倍）；全地圖照 `IsoChunk.AddVehicles` 模擬 4,032→5,999。

> 技術要點（補充道路）：`coryerdon-4222`（95 條）路線逐條照 `coryerdon`。三個移植版的西橋幹道（`coryerdon`、`coryerdon-4222` 的 03、04，`coryerdon-2026` 的 07、08）在斷口兩側各加兩個同線頂點（x 7484、7495.5 與 7514.5、7526，y 5736.5）：主 MOD 起終點各取最近 2 段路，斷口每側只有 1 段時第二個會落到對岸、路線跨過路障；緊貼斷口的那一點管站在路障正前方的情況。`coryerdon-4222` 另存一份的原因：兩版 `worldmap.xml`、`streets.xml`（0 條）sha256 相同，主 MOD 要求 `streetSupplement.mapMod` 等於條目 `mapMod`，所以各自一份；對 42.22 移植版重新取樣 27,137/27,137 在路面。西橋 (7504,5733–5739) 的斷口照舊，鎮內是獨立路網，鎮外與橋對岸設目標都回 `noroad`。`westpoint-fire`（3 條，`vanilla-continuation-v1`）：01 Main St、02 River Walk Road、03 Carlow Road，取樣 1,155/1,155；03 只補被裁的 x 10800–10900，西端接在主 MOD 修正過的斜線頂點。離線導航（42.23.0、主 MOD 0.67.0）：西點 (10500,7000)→商場 (11128,6947) 走路 5,802→613、開車 641；科里爾登鎮內 (8300,6100)→(8605,6585) 終點離目標 799→20.5 格。

> 技術要點（羅斯伍德）：3756111134 註冊條目加 `hideVanillaRoads = { { 8340, 12000, 8400, 12125 } }`（小地圖 0.68.0 新增的欄位，舊版忽略），藏掉 Rosewood Road（x 8347）與 Catkin St 尾段。新資料集 `rosewood-vhs`（1 條，寬 6）：原版 Rosewood Road 接 Angel Road 的轉角 (8273,11982) → 跨 14 列草地（y 11986–11999）→ 斜路 → 原版 Rosewood Road (8347,12131.5)，中線無阻擋，最近的障礙物是離中線 2.46 格的兩棵樹。

> 技術要點（重畫屋頂）：pzmap `af465f1` 改成整格挑圖（引擎 `IsoCell.PlaceLot` 的 `bDoneSquares`），以已發布的圖為底只換多畫的格子，其餘圖塊檔原封不動。換 56＋34 顆 pyramid zip（含這版新收的 3 顆），變色 354,483＋7,131 格，多畫格以外 0 格；外框、透明範圍、註冊與導航資料不變。`Mount Crow City`、`RustBury` 重畫後無變化，未換。

## [42.23.0-0.36.1] - 2026-12-26

### 修正

- **德克丹的高圍籬（有載入 Map Fix 時）**：導航不再叫你直接開過展望大道和艾蜜莉大道的兩道高圍籬，改帶你繞能走的路。圍籬對面的地點可能要多開約 0.9–1.9 公里。
- **德克丹莫里大道檢查站（有載入 Map Fix 時）**：導航改走檢查站的實際車道，不再對準崗哨的牆。三道門都沒上鎖，要自己下車打開。自動駕駛開不過這三道門，會改走遠路；請自己開過檢查站再啟動。
- **德克丹封死的橋和關卡（有載入 Map Fix 時）**：多洛莉絲巷和紐約大道的運河橋、凱倫大道的關卡都開不過去，導航不再走那裡，改走公主大道的橋。
- **德克丹的兩處窄口（有載入 Map Fix 時）**：山茱萸巷南端和歐幾里得大道在春日大道東邊的缺口只有兩格寬，導航改走旁邊的柳樹大道，直通的路線多約 7 格。

> 技術要點：#122。只改載入 Dirkerdam Map Fix 的世界，沒載入時的路網逐邊相同。街道修正新增 12 筆並改寫 Mauri Ave 1 筆；補充道路新增 1034 號，掛在 Map Fix 的地圖目錄。這四項都需要小地圖 0.52.0 以上。

## [42.23.0-0.36.0] - 2026-12-24

### 新增

- **河畔豪宅的兩個新版本**：作者新出的空物資版和木圍欄版，也會顯示地圖圖片、框線、名稱與資源點。連同一般版共三版，只能選一個。
- **斯皮福堡（WILDSTEEL）可以導航進堡**：接回堡外四條原版道路，從北邊或西邊都能一路導航到堡內。西門有作者擺的水泥護欄，自動駕駛常會停在門前，請接手慢慢開進去。補上的路可以用「斯皮福堡 01 號路（小地圖補）」這類名稱搜尋。

### 變更

- **河畔豪宅（非官方修改版）**：跟著作者的更新重畫。作者把範圍縮小到豪宅周邊，其他地方恢復成原版地圖。
- **斯皮福堡（WILDSTEEL）**：跟著作者的更新重畫。框線往西多出 256 格，把西側的原版工地也框進來，那一帶的資源點改由這張地圖標示。
- **提基鎮**：跟著作者的材質更新重畫：一塊招牌換成新外觀，部分地面顏色跟上現在的遊戲。
- **河畔豪宅與德克丹**：兩張地圖不再重疊，可以一起使用。一起用時，把河畔豪宅排在德克丹前面，小地圖才會畫出豪宅。
- **哈特堡（Hartburg, KY）**：這張地圖已從 Steam 下架，本包不再顯示它的地圖圖片、資源點與導航，不會刪除原地圖或玩家存檔。新哈特堡是另一張地圖，照常支援；城鎮不同，請勿在哈特堡存檔直接切換過去。

> 技術要點：追蹤器 #124、#126、#127、#128；#123（Simon MDs Tiles）8 張地圖以新舊材質包各渲一次，第 0 層 0 像素差異，圖不換。WILDSTEEL 註冊範圍改 14080,5632–14848,6144（新增 55_22、55_23，內容和原版逐格相同），資源點 62→79；作者的道路資料只有堡內 4 條街，地塊又蓋住原版道路，沿原版補回 Damon Road、Bearcamp Road、Poorpath Road、Jeff Road（資料集 `wildsteel`，北、西、西北三個方向到堡內由無路可走變成 635、1055、1049 格；03、04 號的點序和原版相反，否則會被主 MOD 當成同一條路、讓整份原版道路修正停用）。河畔豪宅改 5376,5120–5888,5632（移除 21_19、21_21、22_19）；`RMSafeHouseEmpty` 的圖與本體相同，但資源點與道路追蹤依地圖目錄登記，仍另給一顆 zip；`RMSafeHouseWoodEmpty` 圍籬 331 像素不同。哈特堡（3576750203，`hartburgb42`）移除登記、圖檔、資源點與 12 條補路。註冊 144→145 條、圖檔 141→142 顆。`gen_map_resources.py check` 新增檢查：共用 zip 而目錄對不上、因此沒有資源點的註冊會擋下。

## [42.23.0-0.35.0] - 2026-12-19

### 新增

- **城鎮道路搜尋**：在小地圖搜尋地圖名稱和路號，就能導航到新補的街道。柳溪堡壘 2026 兩版從 04 號起、麥田鎮從 02 號起。原有路號不變。
- **更多地圖接回公路**：補上 VaultTec 聯絡道路、SecretZ 火車站難民營等地圖的對外通路。基地、園區和私人院落只帶到入口，不穿過院內。
- **唐人街擴張區**：少塞車版的 Dixie Highway 可以一路導航通過。一般版出入口有路障，不接成通路。
- **沒裝 Map Fix 也能在德克丹導航**：請一起更新小地圖和地圖包。世界沒載入 Map Fix 時，可用路號搜尋能從外面開進去的街道。
  - 兩種模式共用 01–33 號。沒載入 Map Fix 的世界另有 34–1033 號；有載入時沿用 Map Fix 的街名與道路。只更新地圖包、沒更新小地圖時，只會載入 01–33 號補線。
  - 05 號保留原號，修正車陣西側把南北車道接在一起的問題，改從西端開口繞行。

### 修正

- **導航穿過圍欄或路障**：修正摩爾修車廠、最後一刻末日地堡、常春藤湖鎮等地圖的路線。道路被截斷時，請從所在一側進入。
- **大熊湖與烏鴉山市**：大熊湖 KY-38 南段改沿路面中央行駛，烏鴉山市 Timberline Way 不再從西端穿越圍欄。
- **雛菊郡**：從 04 號可以進入 Weinifan Street，不再直接穿過路障到 Orchid Court。目的地若緊貼路障，請先確認導航終點在正確的一側。
- **德克丹**：Bristol Pike 的兩側車道都在圍籬西側停止，西段保留 07 號。
- **檢查站**：SecretZ 西點大橋檢查站改走東側通道，六號、八號、河畔鎮兩處檢查站和三月嶺研究設施的導航會避開已確認的封路。若其他地圖也畫了同一段路，仍可能穿越路障。
- **渡鴉溪**：兩版都不再導航通過斷橋與軍營。Kardinal 版北側公路無法進城，不再沿錯位的 Main Street 向西穿過樹林。
- **雛菊郡和提基鎮**：避開橫跨車道的圍籬、鐵門和廢料堆。巡之丘市與烏鴉山市的錯位街道只保留可通行部分。

## [42.23.0-0.34.1] - 2026-12-17

### 變更

- **柳溪堡壘原版**：作者已移除原版，本包不再顯示原版的地圖、資源點與導航，不會刪除原地圖或玩家存檔。2026 完整版與純地圖版仍可擇一使用。城鎮配置不同，請勿在原版存檔直接切換到 2026 版。

## [42.23.0-0.34.0] - 2026-12-15

### 新增

- **常春藤湖鎮（Lake Ivy Township）**：原版與屋頂修正版都能顯示地圖和資源點。兩版只能選一個，既有存檔請保留原版，屋頂修正版限新世界使用。兩版都與柳溪堡壘各版、台北路重疊，請勿混用。
- **常春藤湖鎮導航**：兩版都接回 KY-163、Pony Trot Road 和 Buck Road，另補 95 條鎮內道路，可搜尋路名並導航。

### 變更

- **四葉草湖畔農莊與 316 號公路**：更新兩張地圖，公路往東延伸 790 格。公路轉彎內側與常春藤湖鎮周邊的空白處不再遮住相鄰地圖。
- **汐汐的靜謐小屋**：更新湖畔地圖及地下資源點範圍。

### 修正

- **Z 村（Vila Z）**：接回 KY-163 東段。單獨載入 Z 村或搭配常春藤湖鎮、四葉草湖畔農莊時，沿公路往東不再繞路。

## [42.23.0-0.33.1] - 2026-12-15

### 相容性

- **支援 Project Zomboid 42.23.0**：這版起需要遊戲 42.23.0，並搭配主 MOD 42.23.0-0.63.0 以上；還在 42.22.2 的玩家與伺服器請先更新遊戲。地圖圖片、街名翻譯與道路資料沿用原有內容，不用重新設定。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：`versionMin` 跟著主 MOD 42.23.0-0.63.0（`versionMin=42.23.0`，需要 UI 框架）提到 42.23.0；註冊資料、街名鍵與 140 顆地圖圖檔不變。引擎讀 lotheader 與 `Map=` 崩服判定（`LotHeader`、`MapFiles`）兩版邏輯相同，伺服器 `Map=` 先後表照舊。42.23.0 原版把 Muldraugh 兩段鐵路的 Doe Valley 改名 Valley Station（幾何與路寬不變），道路修正的原版基準改釘 42.23.0，修正內容不變。Muldraugh 1993 與 LV 國際機場自帶的 Doe Valley 鐵路名照作者原字串保留。

## [42.22.2-0.33.0] - 2026-12-06

### 新增

- **地圖 MOD 的加油機也標在小地圖上**：主 MOD 新的「加油機」圖層現在涵蓋本包收錄的地圖，95 張圖共 364 處、959 台加油機，也包括地圖用到的材質包裡可以取油的油槽與油桶。地圖蓋掉原版的地方，原版那處照舊藏起來，同一處不會標兩次。
  > 要搭配主 MOD 42.22.2-0.61.0 以上（兩包同一班發）；舊版主 MOD 不顯示加油機，也不會出錯。

### 修正

- **三張地圖的加油站不再標成超市**：海文弗爾、渡鴉溪、渡鴉溪（Kardinal 移植版）各有一棟加油站兼賣場，現在標成加油站。兩張渡鴉溪路邊的油料儲物棚也不再標成加油站，改標戶外或倉儲，或不標。
  > 原因：主 MOD 改了規則：同一棟有超市也有加油站時比兩者的房間面積，油料儲物間算附屬房。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：伺服器匯出的資源點清單裡，地圖目錄 `HavenFall` 一棟、`Raven Creek B42`（本體與 Kardinal 移植版同名）兩版各一棟由 `grocery` 改 `gas`；兩版渡鴉溪各 5 筆 `gas`（儲物棚）改成 `outdoor` 2 筆、`storage` 1 筆、不標 2 筆。照「類別@地圖目錄」設機率的工具要跟著改。

## [42.22.2-0.32.2] - 2026-12-06

### 修正

- **陰屍路監獄的主樓改標「監獄」**：小地圖上這棟原本標成「學校」，現在和原版玫瑰鎮監獄一樣顯示監獄的資源點。範圍、名稱、停車場與補充道路都不變。
  > 原因：主樓走廊很大，牢房佔整棟的比例差一點沒到監獄的門檻，就被樓上一間教室判成學校；本版把監獄的鑰匙保管室算進監獄的房間。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：伺服器匯出的資源點清單裡，這棟的類別從 `school` 改成 `prison`，地圖目錄照舊是 `FCooperTWDPrison`；照「類別@地圖目錄」設定機率的工具要把 `school@FCooperTWDPrison` 改成 `prison@FCooperTWDPrison`。

## [42.22.2-0.32.1] - 2026-12-05

### 更新

- **三月嶺擴張區的運動場與院子不再透明**：原作者 12-04 更新了這張圖，補上遊戲 42.22 缺的地面圖磚。小地圖圖像已依最新資料重新產生，上一版透明、露出原版草地的運動場與一排院子，現在照原作者的設計顯示。範圍、名稱、資源點與補充道路都不變。
- **C.O.N. 研究測試設施維持原圖**：原作者同時更新了這張，重新產生後圖像沒有變化，沿用原本的圖。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點（追蹤器）：#112 3846974567（12-04 19:58 UTC，timeupdated 1796414326）steamcmd 副本 timeupdated＝API；`hash_mod_mapdata` 兩個 mapDir 都變，bounds、`mods` 不變。重渲比第 0 層：`MarcH RiDge ExPansion` 新破洞 0、補上 5,361 px（上一版 42.22 缺圖磚的透明處）、差 >2 共 6,054 px，pzmap 沒有 `warn:`；`C.O.N. ResearcH & TesTing FaciliTy` 0 差異，留原檔。新版內容逐格仍是 MRE x 9600–9899、CON x 9300–9599（y 12600–12899，各 90,000 格），`CLEAR` 不變；四圖疊圖各 zip 在別張內容範圍內不透明 0、兩種疊放順序差 818 px（同 #101）；24 種 `Map=` 排列丟房間定義 0 棟；`check_map_conflicts.ps1` 兩種順序 0 危險。資源點兩顆重烘不變；`road-scan`、`gen_road_supplements.py verify` 無變更，補充道路 6 條中線 ±1 格沒有物件。E2E `march-ridge-mp`（9950X3D，`modmaps-march-1205a`）PASS steps=8 checks=30。#111 3800233932（12-02 19:16 UTC）只改服裝子 MOD，免重渲已關。

## [42.22.2-0.32.0] - 2026-12-01

### 新增

- **新增支援陽光農場（Sunshine Farm，玩家許願）**：歐文頓東邊田野裡的農場，有農舍與地下室、雞羊豬兔牛各自的畜欄、魚池小屋、倉庫與車庫。啟用後小地圖會顯示它的圖片、框線與名稱，也會標出資源點。原作者沒附道路資料，農場內的車道不能搜尋與導航。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：3569932518（原作者 AromiaFlyce，GitHub #107）`id=Sunshine Farm`、地圖資料夾 `Sunshine Farm`，`42.0/` 與 `common/` 的 mod.info 相同，沒有 `require=`，`fixed2x=true`，沒有 `streets.xml`，`worldmap.xml` 只有建築與水面。1 cell（17_54），bounds 4352 13824 4608 14080；和已收錄地圖都不重疊，最近的渡鴉溪兩版從 y 56 起（隔一格），`check_map_conflicts.ps1` 兩種順序都 0 危險。單格佔不滿任何 300 格，不裁原版街道（最近的 Cattle Road 在 405 格外）。渲染跳過 12 個 `floors_exterior_natural_01_19`（42.22 缺的圖磚），被上層蓋住，第 0 層透明 0 px。資源點 5 個、停車區 0。

## [42.22.2-0.31.0] - 2026-11-29

### 新增

- **新增支援三月嶺擴張區（March Ridge Expansion，玩家許願）**：原版三月嶺西邊的擴建街區，有學校、運動場與住宅。啟用後小地圖會顯示它的圖片、框線與名稱，也會標出資源點。少數地面圖磚在遊戲 42.22 沒有圖片，運動場與一排院子（約全圖 6%）是透明的，會露出原版草地。
- **補上三月嶺擴張區的導航資料**：本包依原作者的世界地圖補上 6 條路，接上被蓋住的原版 Folger St、Yorktown St 西段，從三月嶺可以導航進來。搜尋名稱如「三月嶺擴張區 01 號路（小地圖補）」（英文「March Ridge Expansion Rd 01 (MiniMap)」）。
- **新增支援 C.O.N. 研究測試設施（C.O.N. Research & Testing Facility，玩家許願）**：三月嶺擴張區西邊的研究園區，和擴張區在同一個訂閱裡，可以分開啟用。啟用後小地圖會顯示它的圖片、框線與名稱，也會標出資源點。園區內的車道沒有補導航資料。
- **兩張新圖可以和鏽堡鎮、白森嶺一起用**：四張圖共用幾個地塊，但內容互不重疊，小地圖會把它們拼在一起顯示，伺服器地圖順序（`Map=`）不影響。原作者只測過單人。

### 更新

- **路易斯維爾貨運港、Snake Numark 複合區的小地圖圖像更新**：原作者 11-28 更新了這兩張（港區一棟建築旁的物件、Numark 園區內的零星物件），小地圖圖像已依最新資料重新產生。Numark 上一版因缺圖留用舊圖，這次沒有多出透明小洞，改用新圖。
- **路易斯維爾貨運港有 4 棟建築改標「軍事」**：原作者把這 4 棟的房間改成軍用品店，小地圖的資源點跟著從「槍店」改成「軍事」。
- **Snake's ModPack 的其他地圖維持原圖**：原作者同時更新了軍事複合區、豪宅、SnakeVille、廢棄船、工廠與三處修車廠，重新產生後圖像沒有變化，沿用原本的圖。範圍、名稱、街名與導航資料都不變。

### 修正

- **鏽堡鎮與白森嶺一起用時，不再互相蓋掉一部分**：兩張圖的小地圖圖片在對方的範圍內畫的是原版地景，會依順序蓋住對方的建築。這一版把那幾塊改成透明：一起用時兩邊都看得到，單獨用時照樣顯示原版底圖。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：3846974567（Zanthyn 移植，原作 Nerd）含兩個 mod：`MRE`（地圖資料夾 `MarcH RiDge ExPansion`，cell 37–38 × 49–50）與 `CONRTF`（`C.O.N. ResearcH & TesTing FaciliTy`，cell 36–37 × 49–50），都沒有 `require=`，`fixed2x=true`，沒有 `streets.xml`。內容逐格：鏽堡鎮 x 9000–9299、CON x 9300–9599、MRE x 9600–9899（都在 y 12600–12899），白森嶺 y ≤12599，逐格重疊 0；`check_map_conflicts.ps1` 兩種順序 0 危險；四張各自佔住的 300 格（`hasCell300`）互不重疊，四張的 24 種 `Map=` 排列都不會丟建築的房間定義（0 棟）。四顆 zip 都加 `CLEAR`（鏽堡鎮、白森嶺重算既有 zip）。MRE sprites skipped 6928（42.22 缺的 `floors_exterior_natural_01_*`），自身範圍 5361/90000 px 透明；CON skipped 5，透明 0。補充道路 `march-ridge-expansion` 6 條（`worldmap-highway-skeleton-v1`，中線取樣全在路面）。房名審查：CON `ridge_con_medical`→`medicalstorage`，armory／laboffice／security 不別名（armory 別名成 `armystorage` 會讓整棟設施改標軍事）；MRE `ridge_mre_classroom`→`classroom`。

> 技術要點（追蹤器）：#104 3149613879（11-28 12:58 UTC）、#105 3800233932（11-28 01:16 UTC）steamcmd 副本 timeupdated＝API。重渲 11 顆比第 0 層：`lvharbor` 91 px、`NumarkComplex` 981 px 差 >2，新破洞都是 0；其餘 9 顆各通道差 ≤2，留原檔。`lvharbor` 與機場逐格重疊仍 0（`mask2.py`），CLEAR 不變。資源點：`lvharbor` 48_17_0、48_18_3、48_18_12、48_18_13 的房名 `gunstore`→`armysurplus`（作者改），另一處餐飲點平移 1 格；Snake 10 顆不變。`road-scan`、`deps-scan` 無變更。#102 2844685624、#103 3821109144 的 acf timeupdated 與最後一次判定相同（沒有更新）。

## [42.22.2-0.30.0] - 2026-11-23

### 新增

- **新增支援麥田鎮（WheatfieldTown，玩家許願）**：KY-163 公路北側、Old Logging Road 旁的一座小鎮，四周是農田，東邊有一條小河。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點。這張圖和肯塔基中央莊園重疊 2 格，請擇一：伺服器地圖順序（`Map=`）排在後面的那張，重疊格的內容會不見。
- **補上麥田鎮南側的導航資料**：這張圖蓋住原版 Old Logging Road 約 300 格，那段原本沒有導航資料，沿 Old Logging Road 走要繞一大圈（約 400 格變成約 4,100 格）。本包沿原版路線補上，搜尋名稱是「麥田鎮 01 號路（小地圖補）」（英文「Wheatfield Town Rd 01 (MiniMap)」）。鎮內的道路沒有補。
- **新增支援研究設施（Research Facility B42 Test，玩家許願）**：羅斯伍德西邊的一座研究園區，有研究大樓、衛星發射場、直升機停機坪、軍事哨站與員工住的小鎮。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點。和已收錄的地圖都不重疊。少數地面圖磚在目前的遊戲版本（42.22）沒有圖片，小地圖上那幾處（約全圖的 0.08%，主要是園區西側一棟建物的外緣）是透明的，會露出原版底圖。
- **新增支援路易斯維爾貨運港（Louisville Shipping Port，玩家許願）**：路易斯維爾國際機場西邊、河岸上的貨運港，有碼頭、貨輪與倉庫。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點。這張圖和同作者的路易斯維爾國際機場共用 3 格，兩張可以一起用：兩張圖在共用格子裡的內容互不重疊，小地圖會把兩邊拼在一起顯示。伺服器地圖順序（`Map=`）請把機場（`lvinternationalairport`）排在港口（`lvharbor`）前面：港口排前面時，遊戲會略過機場西側 4 棟建築的房間資料，機場最西邊一格的道路也會從導航資料裡被裁掉。
- **補上路易斯維爾貨運港一帶的導航資料**：這張圖蓋住原版 Dixie Highway（Route 31W）約 700 格，以及 Bearcamp Road、Tinsley Road、Oliver Road、Appletree Lane 各一段，那幾段原本沒有導航資料，沿 Dixie Highway 南北走要繞一大圈（約 1,100 格變成約 6,400 格）。本包沿原版路線補上 5 條，搜尋名稱是「路易斯維爾貨運港 01 號路（小地圖補）」這種格式（英文「Louisville Shipping Port Rd 01 (MiniMap)」）。港區內的道路與鐵道沒有補。

### 更新

- **8 個地圖 MOD 的小地圖圖像更新**：原作者 11-16 到 11-20 更新了 Snake's ModPack（軍事複合區、豪宅、SnakeVille 一號區、廢棄船與三處修車廠）、蕁麻鎮、銀杉谷 2.0（含公路段）、綠葉鎮、VaultTec 避難所三處、唐人街、唐人街擴張區、日落湖鎮，主要是植被與部分建築的變動。小地圖圖像已依最新資料重新產生，資源點跟著更新（唐人街、唐人街擴張區、綠葉鎮、日落湖鎮、VaultTec 避難所－羅斯伍德有增減或範圍調整）。範圍、名稱、街名與導航資料不變。
- **雛菊郡、Snake Numark 複合區維持原圖**：原作者也更新了這兩張，但依最新資料重新產生後會多出透明的小洞（遊戲 42.22 缺的地面圖磚），所以留用原本的圖像。雛菊郡的資源點照最新資料更新（多一處雜貨）。
- **路易斯維爾國際機場的小地圖圖像調整**：圖像西緣與南緣原本畫的是原版地景，和貨運港一起用時會蓋住港口東側的建築。這一版把那一條改成透明：兩張一起用時看得到港口，只用機場時照樣顯示原版底圖。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：三張新圖都用 steamcmd 匿名下載、`rebuild_pyramids.py` 渲染，bounds＝lotheader cell min/max＝輸出 `pyramid.txt`。**WheatfieldTown** 3835967037（作者 掉渣饼团，mod id `WheatfieldTown`，沒有 `require=`；地圖資料夾 `WheatfieldTown`，4 cell x 31–32 × y 36–37）：sprites skipped 10（`floors_overlay_wood_01_*`），第 0 層透明 0；和肯塔基中央莊園共用 31_37、32_37（逐格重疊 38,400 格）。補充道路 `wheatfield-town` 01（`vanilla-continuation-v1`，寬 7，(8050,9508.5)→(8299.5,9700)，中線取樣 425/425）；離線 NavCore (8050,9508.5)→(8299.5,9700) 4,139→426。房名審查：6 個自訂房名都 ignored（`dzbt_bullets` 是警局裡 8 格的彈藥間，別名成 `armystorage` 會讓整棟警局改標成軍事）；資源點 26、停車場 8 區。**Research Facility B42 Test** 3826245228（SCP-Vandelli 移植，mod id `ResearchFacilityB42Test`，`require=UnofficialMappersCommunityTilePack`；9 cell x 21–23 × y 48–50）：sprites skipped 885（42.22 缺的 `floors_exterior_natural_01_0/1/2/18/19` 838 個、`location_business_office_generic_01_*` 47 個），第 0 層 589,824 像素有 445 個透明，照李詩雅的安全屋先例收錄；蓋住的 4 個 300 格裡沒有原版街道。作者頁面的必要項目是同 mod id 的 Community Tiles Pack B42 Redux Test（3827415627），`common/media` 141 個檔和 Community Tile Pack（3628736763）雜湊相同，追蹤後者。資源點 23、停車場 16 區。**Louisville Shipping Port** 3149613879（Simon MD，mod id `SimonMDLVHarbor`，B42 的 `42/mod.info` require simonMDsTiles、melos、Perts、Community 四個 B42 材質包；地圖資料夾 `lvharbor`，8 cell x 48–50 × y 17–19 缺 50_17）：sprites skipped 2。和 LV 國際機場共用 49_17、49_18、50_18：兩邊的內容照 300 格切開、逐格重疊 0（港口是 x<12600 與 y≥4800，機場是 x≥12600 且 y<4800），引擎逐格合併（`CellLoader.LoadCellBinaryChunk`），兩種順序地塊都完整。pzmap 在本圖沒有內容的格畫原版，疊在上面的那顆會蓋掉鄰圖（機場在上約 2.4 萬格、港口在上約 12 萬格），所以 `rebuild_pyramids.py` 新增 `CLEAR`：港口 zip 的 (12600,4352)–(13056,4800)、機場 zip 的 (12544,4352)–(12600,4864) 與 (12600,4800)–(13056,4864) 渲完改成透明（範圍內本圖 0 格有內容），四種啟用組合的疊圖和世界逐格比都只差 178 格（兩顆 zip 畫原版的細微差異）；機場 zip 沒有重渲，只補做這一步。順序仍要機場在前：港口在前時引擎照 300 格規則丟掉機場 4 棟建築的房間定義（`IsoMetaGrid`：49_18_0、50_17_2、50_17_3、50_18_0），主 MOD 也把 300 格 (42,15) 的機場街道裁掉。補充道路 `lv-shipping-port` 5 條（Dixie Highway 寬 14 取樣 886/905、Bearcamp 347/347、Tinsley 500/500、Oliver 268/268、Appletree 84/84）；離線 NavCore (12681,5300)→(12513,4300) 只開港口 6,381→1,106，機場排前一起開 8,048→1,105；機場的 Tinsley Road (12400,4637)→(12904,4655) 在港口也開時 5,825→359。被蓋住的 300 格照主 MOD `makeWinnerOf` 的規則算（原點 lot 與 (+1,+1) lot 都在）：港口是 (41,15)、(41,16)、(42,15)、(42,16)。資源點 40、停車場 14 區。`check_map_conflicts`：三張新圖和鄰圖兩兩各排前後共 44 條 `Map=` 都是 [OK]。追蹤器 #86–#95：#86 安瑞斯鎮免重渲、資源點不變；其餘重渲 22 顆，17 顆換新圖，和上一版比第 0 層差 >2 的像素：銀杉谷 2.0－公路 33,651、蕁麻鎮 13,874、唐人街 11,718、唐人街擴張區 8,839、日落湖鎮 7,854、Snake 豪宅 4,549、銀杉谷 2.0 3,297、Snake 軍事複合區 3,285、三處修車廠 1,108／1,913／1,297、VaultTec 524／1,666／1,070、綠葉鎮 1,118、SnakeVille 一號區 222、廢棄船 4；5 顆留原檔：Snake 工廠、SnakeVille 零號區、VaultTec 聯絡道路差異 0，Numark 複合區（新破洞 12 像素，`floors_exterior_natural_01_48`）與雛菊郡（新破洞 1 像素）照 2026-11-10 的裁定留舊圖（新破洞＝舊 alpha>0、新 alpha=0）。街名、道路修正、補充道路的 verify 都沒有漂移。

## [42.22.2-0.29.0] - 2026-11-15

### 新增

- **新增支援李詩雅的安全屋（Li Shiya's Safehouse & Jefferson Foothills Villa District，玩家許願）**：馬爾德勞與西點之間、Tioga Road 旁並排的兩棟多層安全屋，往東是一片蓋到一半的別墅區。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點。這張圖和艾莉卡家具店（2 格）、SecretZ 一號檢查站（2 格）、貓又嶺（1 格）重疊，請擇一：伺服器地圖順序（`Map=`）排在後面的那張，重疊格的內容會不見。少數地面圖磚在目前的遊戲版本（42.22）沒有圖片，小地圖上那幾處（約全圖的 0.2%，主要是池塘外圍的細線與東側一棟建物的地板）是透明的，會露出原版底圖。
- **補上李詩雅的安全屋門前的導航資料**：這張圖蓋住原版 Tioga Road 約 300 格，那段原本沒有導航資料，沿 Tioga Road 走要繞一大圈（約 500 格變成約 4,100 格）。本包沿原版路線補上，搜尋名稱是「李詩雅的安全屋 01 號路（小地圖補）」（英文「Li Shiya's Safehouse Rd 01 (MiniMap)」）。安全屋與別墅區內的道路沒有補。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Li Shiya's Safehouse & Jefferson Foothills Villa District 3761618628（作者 走路也要卖萌，mod id `modid(李诗雅的安全屋)`，註冊表寫 UTF-8 十進位跳脫；地圖資料夾 `LiShiya SafeHouse`，4 cell x 45–46 × y 31–32，`lots=Muldraugh, KY`，沒有 `require=`），沒有 `streets.xml`；bounds 與輸出 `pyramid.txt` 一致。42.22.2 材質渲染 sprites skipped 5,635 個（95 種名稱：42.22 的 `floors_exterior_natural_01_*` 與舊名 `TileFloorInt`、`TileRoadMarkings`、`TileTrees`、`TileFarmhouse` 等，42.22.2 tiledef 與反編譯都查不到改名對照），第 0 層 262,144 像素有 518 個透明；使用者 2026-11-15 核准照現況出貨（42.22 後第一張新收錄，沒有舊圖可留）。作者用了沒宣告的 Rocco's Tiles（3666137359），加掛後第 0 層只差 55 像素、破洞數不變，照宣告渲染、不加追蹤。實際 cell 重疊：艾莉卡家具店 45_31／45_32、SecretZ 一號檢查站 46_31／46_32、貓又嶺 46_32。補充道路 `road-supplements/lishiya-safehouse.json` 1 條 vanilla-continuation（本圖佔滿 300 格 (39,27)；原版 Tioga Road 只有 x 11651／12209.5 兩個頂點，y 8328、x 11660–12100、寬 8，取樣 441/441 在路面）；同格原版 Northwestern Railroad 不補。資源點 2 處（雜貨、五金）、沒有停車場，沒有要審的房名（作者沒有 Lua loot 表）。

## [42.22.2-0.28.6] - 2026-11-14

### 更新

- **四葉草湖畔小地圖圖像更新**：原作者 11-14 更新四葉草湖畔，湖岸與溪流的形狀、兩處建物周邊與東側的植被有變動。小地圖圖像已依最新資料重新產生。資源點跟著更新：地面一處雜貨店移除（地下那處保留），兩區停車場範圍調整。範圍、名稱、街名、導航與補上的 163 號公路不變；KY-316 公路段沒有變動，維持原圖。

> 技術要點：四葉草湖畔 Clover Lake 3759558202（11-14 14:36 UTC，CI 還沒開 issue，本機先處理後 `accept`）。副本 timeupdated＝Steam API。`Clover Lake` 圖資 hash 變、`Clover Lake Highway KY-316` 不變。`rebuild_pyramids.py` 重渲後和已發布版比第 0 層差 >2 的像素 9,018（1.72%），沒有新破洞、沒有 `not in atlas`。作者 `streets.xml` 仍只有 Alfalfa Road（已翻），只更新 pin；補充道路 01（`vanilla-continuation-v1`）在新版路面重新取樣 401/401，作者街道數仍 1、lotheader 範圍不變，只更新 `source` 的 sha256 與 `captured`。同批 #83 柳溪堡壘、#84 安瑞斯鎮、#85 汐汐小屋都免重渲、資源點不變，已免發版關閉。

## [42.22.2-0.28.5] - 2026-11-13

### 更新

- **柳溪堡壘 2026 小地圖圖像更新**：原作者 11-12 更新柳溪堡壘，2026 版的植被與部分建築圍欄有變動。2026 版與純地圖版（Map Only）共用的小地圖圖像已依最新資料重新產生。範圍、名稱、資源點、停車場、街名與導航資料不變；舊版柳溪堡壘的地圖沒有變動，維持原圖。
- **汐汐的靜謐小屋小地圖圖像更新**：原作者 11-12、11-13 連續更新小屋，部分建築細節有變動。小地圖圖像已依最新資料重新產生。範圍、名稱與資源點不變。

> 技術要點：#80 Willowbrook Bastion! 3479667649（11-12 09:38 UTC）、#82 [B42]Xixi's Serene Cottage 3685508479（開單時 11-11 16:16 UTC，之後 11-12 16:20 UTC 又更新，照最新的渲）。副本 timeupdated 都＝Steam API。`rebuild_pyramids.py` 重渲後和上一版比第 0 層差 >2 的像素：`Willowbrook Bastion! 2026` 70,097（7.1%，大多是植被花色；道路、163 號公路與補充道路一帶沒有差異），新破洞 13 像素（8952,9936–9951 一戶圍欄邊，42.22 缺的 `floors_exterior_natural_01_18`）；使用者 2026-11-13 看過對照後同意換圖。`Xixi's Serene Cottage` 114 像素、沒有新破洞，這版已沒有 `not in atlas`。舊版 `Willowbrook Bastion!` 上游沒改地圖，重渲只會多 1,529 像素 42.22 缺圖破洞，依 2026-11-10 裁定留舊圖。柳溪 2026 新增有 loot 表的房名 `heji`（作者的保底藏寶房）列入 `room-aliases.json` 的 ignored，資源點不變；#81 AnruisiTown 免重渲、資源點不變，已免發版關閉。

## [42.22.2-0.28.4] - 2026-11-12

### 修正

- **柳溪堡壘：163 號公路可以導航了**：這張地圖蓋住鎮南原版 163 號公路（KY-163）約 900 格，以及 Pony Trot Road、Buck Road 接上 163 號公路的南段，那幾段原本沒有導航資料，沿 163 號公路橫越要繞一大圈（約 1,700 格變成約 5,900 格），從鎮北兩條路下來的路線會停在鎮外約 300 格。現在本包沿原版路線補上，舊版、2026 版與純地圖版（Map Only）都有；可以搜尋與導航，搜尋名稱是「柳溪堡壘 01 號路（小地圖補）」這種格式。2026 版的 Buck Road 被原作者往西移，補的路跟著實際路面走。鎮內的道路沒有補。
- **四葉草湖畔農莊：163 號公路東端可以導航了**：這張地圖蓋住原版 163 號公路東端約 300 格，從湖畔的 Alfalfa Road 往東要繞一大圈（約 600 格變成約 9,800 格）。現在沿原版路線補上，搜尋名稱是「四葉草湖畔 01 號路（小地圖補）」。

### 變更

- **遊戲內 MOD 清單的海報換成實機畫面**：改用世界地圖上提基鎮的遊戲截圖。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：AutoDrive 作品頁玩家回報（2026-11-09）。兩張圖都沒把 KY-163（y 9789）寫進自己的街道資料，佔滿的 300 格照 cell 覆蓋規則被裁：柳溪 x 8700–9600（另含 Pony Trot Road x 8756、Buck Road x 9440 的 y 9600–9785），四葉草湖畔 x 9600–9900。補充道路 dataset `willowbrook-bastion`／`-2026`／`-mo` 各 3 條、`clover-lake` 1 條（vanilla-continuation；2026 版 03 號沿實測路面手畫，x 9432.5、寬 5）。`offline_nav.lua`：(8300,9789)→(10000,9789) 5916→1700，(9780,9500)→(10100,9789) 9792→606。E2E `ky163-mp`（9950X3D，CH）：`modmaps-ky163-wb-1112a` 7 步 14 項、`modmaps-ky163-cl-1112a` 6 步 11 項 PASS，五條路線長度與離線值相同。

## [42.22.2-0.28.3] - 2026-11-12

### 更新

- **安瑞斯鎮（軍事堡壘）小地圖圖像更新**：原作者 11-11 更新安瑞斯鎮，鎮中心與北側多處建築重新配置。小地圖圖像已依最新資料重新產生；資源點從 56 處變成 63 處（五金多 2 處，軍事、警察、藥局、消防、槍店、倉儲各多 1 處，農場少 1 處），其中多處在地下室；兩處停車場位置跟著移動。範圍、名稱、街名與導航資料不變。
- **Snake 工廠、SnakeVille 零號區與一號區小地圖圖像更新**：原作者 11-11 更新 Snake's ModPack，工廠周圍的地面與水池、SnakeVille 的部分建築與空地有變動。小地圖圖像已依最新資料重新產生。範圍、名稱、資源點、停車場與導航資料不變；合集裡其他地圖沒有變化。
- **汐汐的靜謐小屋小地圖圖像更新**：原作者 11-10 更新小屋與旁邊的菜園。小地圖圖像已依最新資料重新產生。範圍、名稱與資源點不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：#79 AnruisiTown 3659676359（11-11 10:48 UTC）、#78 Snake's ModPack Build 42 3800233932（11-11 01:13 UTC）、#76 [B42]Xixi's Serene Cottage 3685508479（11-10 17:16 UTC），SteamCMD 副本 timeupdated 都＝Steam API。lotheader cell 範圍＝註冊 bounds，沒有新 mod ID、地圖目錄或道路項目（四個項目 `road-scan` 無變更）。`rebuild_pyramids.py` 重渲後和上一版比第 0 層差 >2 的像素：`AnruisiTown` 19,353、`Factory` 19,676、`snakeville_0` 1,455、`snakeville_1` 2,265、`Xixi's Serene Cottage` 1,320；五顆都沒有「舊圖不透明、新圖透明」的像素（汐汐小屋 x190 一排 17 格舊圖 alpha 只有 26）。Snake 這版改掉了 42.22 缺的舊地面圖磚：`floors_exterior_natural_01_*` 被跳過的數量 Factory 4,281→0、snakeville_0 113→0、snakeville_1 124→26。資源點 bake：安瑞斯鎮 rawRecords 111→126、條目 56→63，新房名 `SSSWW`（技能書房）→ `bookstore`、`cell`（Lua 變數名）→ ignored；其餘四顆條目不變。實機 E2E（9950X3D，42.22.2＋主 MOD 0.57.2）：`snake-sp`（7 步 11 項）、`mount-maptest-mp` 汐汐小屋與安瑞斯鎮單圖變體（各 4 步 5 項）PASS。

> 技術要點：#77 Moores Mechanic [B42] 3699636604（11-10 03:20 UTC）不換圖、免發版已關閉：重渲只差 27 個像素，其中 20 個是 42.22 缺圖（`floors_exterior_natural_01_14`／`_18`）造成的透明破洞，維持上一版的圖。補充道路 `moores-mechanic` 01 號在新版地圖重新取樣 501/501 在路面，只更新來源 `worldmap_xml_sha256`，點列不動；`moores-mp`（7 步 13 項）PASS。

## [42.22.2-0.28.2] - 2026-11-10

### 更新

- **支援 Project Zomboid 42.22.2**：已確認新版遊戲照常載入本包，地圖圖片、框線、名稱與導航資料都不用改。42.22.2 改了原版地形與材質，但本包圖片範圍內露出原版地形的地方只差幾百個像素，圖片維持原樣。
- **阿特拉斯地下複合設施、狐步軍事倉庫補上停車場**：這兩張圖之前沒有停車場資料，現在小地圖會標出停車場（各 1 處）。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：#75（PZ build 25485521→26486631）。本包 Lua 只呼叫主 MOD 的 `registerMaps`／`registerMapResources`；引擎讀圖與註冊用到的 `ImagePyramid`、`WorldMapStreets`、`LotHeader`、`MapFiles`、`Translator` 兩版反編譯內容相同。原版 Muldraugh cell 數不變（4065 個；882 個 lotheader、277 個 lotpack 有改），原版 `streets.xml` 沒改；補充道路 15 個 dataset、240 條用 42.22.2 資料重新取樣，沒有一條的路面比例下降。133 顆 zip 和上一版逐檔相同（sha256）。全量重渲沒有採用：42.22.2 的材質包裡 `floors_exterior_natural_01_*` 只剩 8–11、16、17，其他編號遊戲自己也畫不出來，重渲會把這些格子畫成透明（1,199 萬個、95 顆 zip），所以維持上一版的圖。資源點 bake：`all` 不再是原版房名，加進 14 張圖的 `ignored`（資源點不變）；Atlas Underground Complex、FoxtrotWarehouse 各多 1 區停車場；pzmap `b9c3e9a`（非 fixed2x 地圖照引擎 `Fix2x` 改名）之後停車場全量重算，133 份都沒變。實機 E2E（9950X3D，42.22.2＋主 MOD 0.57.2）：`register-mp`（4 步 11 項）、`dirkerdam-mp`（21 步 43 項）、`mount-tikitown-sp`（4 步 7 項）PASS。

> 技術要點（工具，不隨 Workshop 發佈）：`scripts/check_map_conflicts.ps1` 的結論改成「危險組合非 0 就會崩」並以 exit 1 結束，拿掉建築掃描（不再需要 pzmap）。實機（42.22.2 專用伺服器）`Map=Coryerdon B42;Taylorsville;Muldraugh, KY`（危險 2、沒有建築踩到）崩在 `MapCollisionData.init`，兩張圖對調就正常開服。全部註冊地圖兩兩枚舉共 10 對會崩的先後關係（`docs/server-map-order-npe.md`），`link_workshop.ps1` 的 `$MapOrderFirst` 補上原本沒涵蓋的 `Coryerdon`、`pzkNewCoalfield`（全新的 `maptest` 照字母序會把 `BBL_b42` 排在 `pzkNewCoalfield` 前面）。`scripts/server/reset_map_mod_chunks.sh`：`isoregiondata/datachunk_X_Y.bin` 改照 chunk 座標搬（之前照 cell 座標，範圍內的檔沒搬到）、檔名不是標準格式的不動、中途失敗時印還原指令；`test_reset_script.sh` 補對應案例。`rebuild_pyramids.py` 渲染成功時也印 pzmap 的 `warn:` 區塊。

## [42.21.0-0.28.1] - 2026-11-08

### 更新

- **貓又嶺小地圖圖像更新**：原作者 11-02、11-04 兩次更新貓又嶺，鎮上多處建築與地貌重新配置。小地圖圖像已依最新資料重新產生，資源點跟著更新（多一處槍店，少一處軍事、一處餐飲、一處工具），停車場 43 區變成 42 區。範圍、名稱與導航資料不變。
- **漂浮烏托邦、馬爾德勞軍事檢查站－天橋小地圖圖像更新**：材質包 Simon MDs Tiles 11-04 更新，這兩張圖用到的部分圖磚換了新外觀，小地圖圖像已用新版材質包重新產生。範圍、名稱、資源點與導航資料不變。同樣用這個材質包的肯塔基中央莊園、馬爾德勞 1993、天頂號郵輪、日落湖鎮、路易斯維爾國際機場重新產生後和上一版相同。
- **羅斯伍德宅院（Rosewood Compound 11-01 更新）**：小地圖圖像依最新資料重新產生（只差 2 個像素，看不出差別），工具類資源點的範圍跟著原作者的房間配置更新。範圍、名稱不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：#71 Nekomata Ridge 3782173659（11-02 02:13、11-04 10:21 UTC）、#70 Rosewood Compound 3818580211（11-01 00:35 UTC）、#73 Simon MDs Tiles 2852704777（11-04 16:35 UTC），Steam 客戶端副本 timeupdated 都＝Steam API。兩張地圖的 lotheader cell 範圍＝註冊 bounds（貓又嶺 24 格、ICF Compound 1 格），沒有新 mod ID、地圖目錄或道路項目。`rebuild_pyramids.py` 重渲後和已發布版（訂閱副本 3763914102）逐檔比 sha256：`Nekomata Ridge` 34 檔 27 個不同（第 0 層 30,620 像素）、`ICF Compound` 2 檔 1 個（2 像素）、`Floatopia` 6 檔 3 個（2,730 像素）、`Muldraugh-SouthernCheckpoint` 10 檔 4 個（1,465 像素）；Simon MDs Tiles 的其他 5 張相同。資源點 bake：貓又嶺 rawRecords 258→254、條目 109→107、停車場 43→42；ICF Compound rawRecords 5→1、條目仍 1 筆（bbox 變大）。實機 E2E（9950X3D，一次性 SP 情境 `modmaps-changed-1107b`）PASS：4 個目錄載入、4 個圖層掛上且沒有其他本包圖層、名稱鍵解析成繁中，資源點載入數＝新 bake（ICF Compound 1、Nekomata Ridge 107）。

> 技術要點：#72 Snake's ModPack Build 42（11-03 17:22 UTC）與 #74 Asian Style Builds（11-07 05:39 UTC，用於巡之丘市）追蹤器判免重渲；重渲 Snake 10 顆與巡之丘市都和已發布版逐檔相同、Snake 10 顆 bake 不變，免發版已關閉。

## [42.21.0-0.28.0] - 2026-10-31

### 新增

- **重新支援肯塔基中央莊園（Kentucky Center Manor_Renovation_B42，玩家許願）**：馬爾德勞西邊、KY-163 旁一座有湖的莊園。0.10.1 時原地圖無法從 Workshop 公開存取而移除支援；之後地圖恢復公開，但它的必要項目 Dylan's Tile Pack 只有 B41 格式，B42 載不入這張圖。現在有了 B42 移植版 [B42] Dylan's tiles，重新收錄。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。**要讓遊戲載入這張圖，請訂閱並啟用 [B42] Dylan's tiles（Workshop 3754850359）**；原本的 Dylan's Tile Pack 在 B42 不會載入。這張圖和 Estate 39 莊園重疊一個地塊，請擇一。
- **補上肯塔基中央莊園周圍的導航資料**：莊園蓋住原版 KY-163 約 300 格，以及 Old Logging Road 南段與 Angler Road，那幾段原本沒有導航資料，沿 KY-163 經過這裡要繞一大圈（約 700 格變成約 4,700 格），Old Logging Road 南段也到不了。本包沿原版路線補上，搜尋名稱是「肯塔基中央莊園 01 號路（小地圖補）」這種格式（英文「Kentucky Center Manor Rd 01 (MiniMap)」）。原作者日後提供道路資料時，自動改用原作者的。

### 更新

- **Snake Numark 複合區小地圖圖像更新**：原作者 10-31 更新 Snake's ModPack，在 Numark 複合區的池塘東邊新增一處地下醫療設施的入口。小地圖圖像已依最新資料重新產生，資源點多一處醫療（地下）。範圍、名稱與導航資料不變；合集裡其他地圖的小地圖圖像與資源點沒有變化。
- **德克丹（Dirkerdam Map Fix 10-30 更新）**：原作者因為森林圖層讓小地圖 FPS 明顯下降，把 10-28 的改動退回：Mack Dr 恢復原本的長度，`Dirkerdam Integrated B42 Forest` 只剩一個相容用的空資料夾（仍要留在 `Map=`，順序照舊）。已核對，本包的路名翻譯、道路修正與補充道路都照常套用，導航不受影響。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：#65 Kentucky Center Manor_Renovation_B42 3494693499（10-27 06:26 UTC 版；mod id `Kentucky Center Manor_Renovation`、地圖資料夾 `Kentucky Center Manor_Renovation_B42`；`42/`、`common/` 兩份 mod.info 的 `require=` 都列 9 個材質包、第一個是 `DylansTiles`），沒有 `streets.xml`。`DylansTiles` 有兩個 Workshop 項目：原版 Dylan's Tile Pack 2599752664 只有根目錄 mod.info（B41 格式，`ZomboidFileSystem.getAllModFoldersAux` 不列入，10-28 E2E 因此 `required mod "DylansTiles" not found`）；[B42] Dylan's tiles 3754850359 是第三方移植（`42/mod.info` id 同為 `DylansTiles`，`42/media` 有 `DTilesPack.pack` 與 `dylanstiles.tiles`）。`rebuild_pyramids.index_workshop` 同一 id 同時有只含根目錄 mod.info 的項目與 B42 項目時，改以 B42 那份為主（map_tracker self-test 加案例；目前只影響 `DylansTiles`），`deps-scan --allow-drop` 把它的追蹤從 2599752664 換到 3754850359（used_by：肯塔基、Path of Zenith、LV 國際機場）。4 個 lotheader（x 31–32 × y 37–38），bounds 7936,9472 – 8448,9984 與輸出 `pyramid.txt` 一致；加掛 B42 Dylan 包與 B41 包渲出的 zip 逐檔相同（頂視看不到 Dylan 圖磚），31 個 sprites skipped 都不是 Dylan 的（`crafted_03_*` 是原版缺圖，另有 `bzm_fixtures_counters_01_7` 與 `recolor_melos_tiles_roofs_04b_*` 等 melos 名稱）。佔滿 300 格 (27,32)，補充道路 `road-supplements/kentucky-center-manor.json` 3 條 vanilla-continuation（10-28 使用者核准只補原版）：01 KY-163 x 8000–8500（路面 501/501）、02 Old Logging Road 最後一段（250/250）、03 Angler Road（135/138）；`offline_nav` KY-163 4661→700、Old Logging Road 南段到不了→415、Angler Road 尾 4861→406。和 Estate 39 重疊 cell 32_38，maptest 排除。資源點 2 個、停車場 3 區。

> 技術要點：#69 Snake's ModPack Build 42 3800233932 10-31 05:14 UTC 更新。steamcmd 與 Steam 客戶端副本 timeupdated＝Steam API；10 個地圖資料夾的 lotheader cell 範圍＝註冊 bounds，沒有新 mod ID 或地圖目錄，道路資料沒變。`rebuild_pyramids.py` 重渲 10 顆 zip，只有 `NumarkComplex` 不同（6 個檔 5 個，第 0 層 8,836 像素，都在 300 格 (53,12) 內）；`SnakeMansion` 圖資 hash 變了但重渲逐檔相同，追蹤器報的 MOD 自帶材質變更也沒讓其他 zip 改變。資源點：Numark 原始紀錄 8→10，多 1 處地下 medical，其他 9 顆不變。

> 技術要點：Moores Mechanic [B42] 3699636604 在 10-29 10:21 UTC 更新；0.26.0 收錄時用的是 08 月的副本，追蹤器第一次看到它就把新版記成基準，沒開 issue。重渲與舊 zip 逐檔相同，資源點不變；`worldmap.xml` 改了。補充道路 01 號沿原版 Riverside Road，不取自 worldmap；新版 worldmap 重跑 derive 推出的是院區車道與同一段 Riverside Road，照 10-28 裁定不改，只更新來源 sha（c08bb8…→7bc251…）。

> 技術要點：Dirkerdam Map Fix 3821109144（不公開項目）10-30 18:48 與 23:00 UTC 兩次更新（第一次說明「Temporary switch due to performance issues.」）。`Fix/streets.xml` 退回 10-28 之前的版本（sha 9a6190…，第 220 條 Mack Dr 回到 3 點、南端 y 5372.5），696 條、221 個名稱不變；Forest 只剩 `map.info`。`road-repairs/dirkerdam.json` 83 筆 pin 逐點相符，補充道路 01–08 端點不變，`offline_nav` ND1 5052、ND2 131 與 10-28 相同；`street-names/dirkerdam` 與 `road-repairs/dirkerdam.json` 只把來源 sha 改回 9a6190…，生成的 Lua 不變。圖像來自本體（3818766091，未更新），不重渲；資源點不變。CI 10-31 那輪讀更新紀錄頁被 429、本輪不判，沒開 issue；本機 `map_tracker.py accept --time-updated 1793401228` 推進三份基準。

## [42.21.0-0.27.0] - 2026-10-29

### 新增

- **新增支援路易斯維爾國際機場（LV International Airport [B41/B42]，玩家許願）**：原作者 Simon MD 的路易斯維爾國際機場，有航廈、停機坪與兩條跑道。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。原作者附了 22 條路（跑道、滑行道與機場聯絡道路），路名有繁中／簡中／日文翻譯，可以搜尋與導航。原版 Louisville Road 經過機場的那段被原作者改成跑道，本包不補。和已支援的地圖都不重疊。
- **新增支援最後一刻末日地堡（Bunker: Last Minute Prepper (B42)，玩家許願）**：路易斯維爾國際機場北邊、Louisville Road 旁的一座大型末日地堡。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點。和已支援的地圖都不重疊。
- **新增支援德爾塔溪軍火庫（Delta-Creek-Munitions-B42 Alpha，玩家許願）**：被河流圍起來的工業研究與物流園區。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。這張圖整張落在多多市範圍內，另和大熊湖重疊 2 格，請擇一。
- **新增支援馬爾德勞軍事基地（Muldraugh Military Base B42，玩家許願）**：馬爾德勞西邊一處有圍牆的軍事基地。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點。這張圖和浣熊市（3 格）、柳溪堡壘兩版（1 格）重疊，請擇一。
- **補上兩張新地圖蓋住的原版道路**：最後一刻末日地堡蓋住原版 Louisville Road、Corn Road、Cob Road 各一段，德爾塔溪軍火庫蓋住原版 Trinca Road、Jasper Road 各一段，那幾段原本沒有導航資料、要繞路（沿 Louisville Road 約 700 格變成約 1,600 格，沿 Trinca Road 約 600 格變成約 1,400 格）。本包沿原版路線補上，搜尋名稱是「最後一刻末日地堡 01 號路（小地圖補）」「德爾塔溪軍火庫 01 號路（小地圖補）」這種格式。兩張圖內部的車道沒有補。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：四張都用 steamcmd 匿名下載（Steam 客戶端沒訂閱），地圖都是 `lots=Muldraugh, KY`，bounds＝lotheader cell min/max＝輸出 `pyramid.txt`。Delta-Creek-Munitions-B42 Alpha 3665994726（mod id `Delta-Creek-Munitions`、資料夾 `DeltaCreek`，6 cell x 23–25 × y 32–33，沒有 `require=`）渲染有 306 個 sprites skipped（Dylan's、throttlekitty、Diederiks 等 B41 材質包，加掛 melos／Perts 只差 14 像素，照宣告渲染）；佔滿 300 格 (20,28)(21,28)，補充道路 `road-supplements/delta-creek.json` 2 條 vanilla-continuation（Trinca 寬 8 取樣 440/440、Jasper 寬 5 取樣 316/333）。Bunker: Last Minute Prepper (B42) 3428165477（`LastMinutePrepperReloadedB42`、`LastMinutePrepperReloaded`，4 cell x 51–52 × y 14–15，沒有 `require=`、沒有 `worldmap.xml`）佔滿 300 格 (44,12)，`road-supplements/last-minute-prepper.json` 3 條（Louisville Road 寬 6 605/605、Corn Road 寬 7 192/192、Cob Road 寬 4 121/121）。LV International Airport 3045726312（`SimonMDLVInternationalAirport`、`lvinternationalairport`，B42 讀 `42/mod.info` 與 `common/` 的 11 cell x 49–52 × y 16–18、缺 49_16）有 `streets.xml` 22 條、19 個名稱，街名 dataset `lv-international-airport`；渲染只有原版缺圖的 `camping_04_*` skipped。Muldraugh Military Base B42 3783856502（`MMB_B42`、`MMB B42`，6 cell x 37–38 × y 39–41）沒有佔滿任何 300 格、不補路。離線 NavCore：Louisville Road (13272,3400)→(13424,4100) 補前 1601、補後 707；Trinca (6508,8250)→(6699,8700) 1410／594；Jasper (6440.5,8900)→(6508,8250) 2811／683。資源點：德爾塔溪 10 處／停車場 1 區、地堡 2／0、機場 11／12、軍事基地 8／0，沒有要審的房名。`rebuild_pyramids.index_workshop` 改成同一 mod 根目錄多份 `mod.info` 的 `require=` 取聯集：LV 根目錄（B41）那份沒列、`42/` 才列的 Community Tile Pack 原本不渲也不追蹤（map_tracker self-test 7 加案例）；其他已收錄地圖的依賴不變。deps-scan 讓 LV 加進 6 個材質包的 `used_by`。肯塔基中央莊園（#65）照 2026-10-28 裁定維持暫緩。

## [42.21.0-0.26.0] - 2026-10-28

### 新增

- **新增支援摩爾修車廠（Moores Mechanic [B42]，玩家許願）**：唐人街北邊一處有圍牆的修車廠院區，院區裡有修車廠、幾棟住家與一座池塘。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。這張圖和唐人街擴張區（1 格）、艾莉卡家具店（2 格）重疊，請擇一：院區跨這幾格，伺服器地圖順序（`Map=`）排在後面的那張，重疊格的內容會不見。唐人街本體只相鄰、不重疊。
- **補上摩爾修車廠門前的導航資料**：院區蓋住原版 Riverside Road 約 300 格，那段原本沒有導航資料，沿 Riverside Road 走要繞一大圈（約 700 格變成約 5,800 格）。本包沿原版路線補上，搜尋名稱是「摩爾修車廠 01 號路（小地圖補）」（英文「Moores Mechanic Rd 01 (MiniMap)」）。院區內的車道沒有補。

### 更新

- **德克丹（Dirkerdam Map Fix 10-28 更新）**：原作者把 Mack Dr 縮短到地面上實際的盡頭，另外新增一個只畫世界地圖森林的資料夾 `Dirkerdam Integrated B42 Forest`。已核對過，本包的路名翻譯、道路修正與補充道路都照常套用，導航不受影響。伺服器要用新的森林圖時，照原作者說明把 `Dirkerdam Integrated B42 Forest` 排在 `Map=` 的 `Dirkerdam Integrated B42 Fix` 後面；本包不需要它。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Moores Mechanic [B42] 3699636604（作者 Auxhu，mod id `MooresMechanicPlus`、地圖資料夾 `Moores Mechanic Plus`，4 cell x 43–44 × y 31–32，`lots=Muldraugh, KY`，`require=Erikas_Tiles,melos_tiles_for_miles_pack`，兩個材質包都已在追蹤），沒有 `streets.xml`；bounds 與輸出 `pyramid.txt` 一致，渲染沒有 sprites skipped。實際 cell 重疊：唐人街擴張區 43_32、艾莉卡家具店 44_31／44_32。補充道路 `road-supplements/moores-mechanic.json` 1 條 vanilla-continuation（本圖佔滿 300 格 (37,27)；y 8328、x 11000–11500、寬 8，取樣 501/501 在路面）；同一格的原版 Northwestern Railroad 鐵軌被作者拿掉，不補。資源點 13 處、停車場 4 區，沒有要審的房名。不加入 maptest（`link_workshop.ps1` 排除），掛載與補充道路用 E2E 單圖情境 `moores-mp` 驗。

> 技術要點：Dirkerdam Map Fix 3821109144（不公開項目）10-28 06:49 UTC 更新（更新紀錄四筆，都沒有說明）。`Dirkerdam Integrated B42 Fix/streets.xml` 只改第 220 條 Mack Dr（3 點→2 點，南端 y 5372.5→5262），街道數仍 696；`worldmap.xml` 不變、`.bin` 重產；新增 `Dirkerdam Integrated B42 Forest`（沒有 lotheader、沒有 streets.xml，只有 worldmap），不註冊。本包修正沒有第 220 條、補充道路 03 號接的是 Mack Dr 北端（未變），`street-names/dirkerdam` 與 `road-repairs/dirkerdam.json` 只更新來源 sha（a26e73…），生成的 Lua 不變。圖像來自本體（3818766091，未更新），不重渲；資源點不變。

## [42.21.0-0.25.1] - 2026-10-28

### 更新

- **貝德福德瀑布小地圖圖像更新**：原作者 2026-10-26 更新了鎮中心一帶的建築，小地圖圖像已依最新資料重新產生。原作者把鎮上幾處房間改成警察局，資源點跟著更新：原本標成槍店的 10 處與 1 處五金改標警察局，另多 3 處警察局。範圍、名稱與導航資料不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：#63 Bedford Falls 3824438499 作者 10-26 15:47 UTC 更新（沒有更新註記）。steamcmd 副本 timeupdated＝Steam API；186 個 lotheader、cell 範圍與 bounds 不變，`worldmap.xml` sha256 與補充道路來源相同、仍沒有 `streets.xml`（`bedford-falls` 補充道路不受影響）。`rebuild_pyramids.py --only BedfordFalls`：317 個分片 45 個不同，第 0 層變動範圍 x 12905–14314、y 9903–11396；資源點 290→293。

## [42.21.0-0.25.0] - 2026-10-27

### 修正

- **遊戲內 MOD 清單看不到本 MOD 的封面圖**：從 0.9.0 起，MOD 清單裡本 MOD 的封面一直是空白。現在 MOD 清單會正常顯示封面。MOD 功能沒有受影響，更新後不用做任何設定。
- **德克丹（Dirkerdam Map Fix 的道路資料）導航修正**：
  - 東南一帶約 55 條街（Lincoln Ave、Locust Lane、Beachway Ave、Hawthorn Ave、Garfield Ave 一帶）和主要路網之間有兩處斷點，從城裡導航不過去、在那一帶也導航不出來。本包沿實際路面補上 River Road 南端接 Lincoln Ave 的路段（「德克丹 02 號路（小地圖補）」，路口中間堆滿廢棄物，只留一條窄道）與 Garfield Ave 接 Mack Dr 的路段（「德克丹 03 號路（小地圖補）」，中間約 30 格是土地）。
  - Stephen Ave 一處原作者多畫一段往回折的線，路線在那裡折成髮夾彎、自動駕駛會原地反覆調頭；River Road 西端多畫一小段越過 State Road，同樣會調頭。兩處都拿掉多出來的點。
  - Euclid Ave 北端原作者直接接到 Prospect Ave，但實際上那裡有一整排圍籬；Cedar Ave 東段是兩排圍籬中間 1 格寬的走道，原作者卻接到 Church St。兩處都把路尾退回能開的地方，導航改走真正的路口。5th Ave 接 Old Turnpike 那段的線貼著路口的柱子，改成從兩根柱子中間過。
  - Highway 11 西段、Bristol Pike、Beachway Road、Montgomery Ave、Louise Ave 東段是中間有分隔帶（種樹）的雙向路，原作者只畫一條中線、線落在分隔帶上，自動駕駛會沿著分隔帶的樹開。改成兩側車道各一條線（對向車道的搜尋名稱是「德克丹 04～08 號路（小地圖補）」）。
  - Mauri Ave 中間有一整排分隔圍籬，Main Ave、Cedar Ave 在地圖上直直穿過去，導航以為可以穿越；Cypress Lane 西端畫在 Mauri Ave 南段種樹的分隔帶上。現在導航不再從圍籬和樹中間穿過（地圖照原樣畫），改走真正通的路口。需要小地圖主 MOD 0.52.0 以上才生效，舊版照舊。
  - 66 條原作者標的路寬比實際路面寬（多半標 8 格、實際 6 格），自動駕駛靠右時車身會壓出路面、擦到路邊的樹；路寬改成實際寬度。
  - US Highway 13、Newport Road、Colonial Dr 原作者畫的中線偏到路的一邊，路寬也標得比路面寬，自動駕駛靠右時一側車身會壓出路面、擦路邊；把線移到路面中間、路寬改成實際寬度。
- **大熊湖**：Lakeview Dr、Deerhead Road 原作者標的路寬比實際路面寬，改成實際寬度。KY-38 原作者畫的中線偏到路邊、有一段整條畫在路外，路寬也標得太寬，自動駕駛靠右時常開出路面；把線移到路面中間、路寬改成實際寬度，旁邊的 Standfield Cutoff、Steinbach Rd、Green Valley Lake Dr 路尾跟著延伸到 KY-38 上，照樣接得上。KY-18 西段是中間有分隔帶的雙向路，原作者只畫一條很寬的線、多半畫在北側車道上，自動駕駛靠右時一邊壓到分隔帶、一邊壓到對向車道；改成北側車道一條線、南側車道補一條線（搜尋名稱「大熊湖 01 號路（小地圖補）」），分隔帶的缺口與 Standfield Cutoff 北端也補上短接線（02～06 號），Tofu Rd 路尾延伸到新線上，原本相接的路照樣接得上。
- 這些修正需要小地圖主 MOD 0.47.0 以上；原作者日後改動那幾條路時，該筆修正自動停用、改用作者版本。

> 技術要點：`road-repairs/dirkerdam.json`（Map Fix 3821109144，sha 9a6190…）83 筆：drop-vertex 3（Stephen Ave #53、River Road #6 尾端點 trimTo State Road、5th Ave #144）、width-fix 66（Coventry Lane #88 另加 drop-vertex 頭端點，P18 路線 0.1 格微段）、新型態 median-split 5（#1 Bristol Pike、#5 Highway 11、#10 Beachway Road、#30 Montgomery Ave、#79 Louise Ave：本線改成一側 6 格車道中線＋`replacementWidth`，對向車道是補充道路 04–08 號；Louise 西段本來就畫在南車道上，08 號北車道西段和 Canal Road #76 重疊）、新型態 trim-detach 2（Euclid Ave #147 北端退到 Prospect 吸附距離＋1 格外；Cedar Ave #532 東端退出 Church St）、新型態 median-cut 2（Main Ave #64、Cedar Ave #17：穿過 Mauri Ave 分隔圍籬那段插兩個共線點、`navCut` 拿掉 3 格）、新型態 no-junction 2（Cypress Lane #201、Mauri Ave #11 列回 #17／#64／#201）、新型態 center-shift 3（US Highway 13 #0 w10→6、Newport Road #9 w8→6、Colonial Dr #28 w16→8：點數不變、逐點平移到 road-surfaces 實測路面中心，最多 4.2／1.3／1.1 格）。`road-repairs/big-bear-lake.json` width-fix 2、center-shift 1（KY-38 #3 w15→8，48 點最多移 7.2 格、在原路半寬 7.5 內）、gap-bridge 3（Standfield Cutoff #2、Steinbach Rd #37、Green Valley Lake Dr #78 接到平移後的 KY-38；路寬縮小後它們的端點落到吸附距離外）。補充道路 `dirkerdam` 02–08（02、03 用 `evidence.dirt` 記裸土缺口取樣）。新型態與裸土缺口欄位寫進 `gen_street_repairs.py`／`gen_road_supplements.py` 的判定與 selftest；center-shift 的 verify 讀上游確認原本相接的街套用全部修正後仍相接（斷了是錯誤），gap-bridge 的接線端點改照套用後的目標街幾何驗。`replacementPoints`＋`replacementWidth` 並用 0.47.0 起支援；`noJunction`／`navCut` 要主 MOD 0.51.0 之後的下一版，舊版把只帶 `noJunction` 的筆當空修正略過（各 log 一次）、median-cut 只套共線點列，照舊相通。離線 `offline_nav.lua`（本版起套本包修正，`--main` 指定主 MOD）：(6157,2363)→(8887,4878) 修前 noroad、修後 5040；(7878.5,5200)→(7918,5101) 修前 noroad、修後 131；德克丹 300 組隨機起訖修前 43 組 noroad、修後 3 組（作者其他孤立小街），沒有任何一組變成 noroad；套新主 MOD 時穿過 Mauri 分隔圍籬 44→0、穿過 Cypress 樹籬 27→0，變長的 44 組修前全是穿越路線。center-shift 靠右落點車身（AutoDrive 靠右＝寬/4、夾在 寬/2−1.9 內、車半寬 0.9，兩向各算）出路面：KY-38 42.9%→4.5%、US Highway 13 22.0%→0.8%、Newport Road 42.1%→0%、Colonial Dr 26.8%→0.4%；Louise Ave 拖車（走線本身）出路面 73.4%→0%。德克丹、大熊湖各 300 組隨機起訖 0 組變 noroad、0 組變長（差 −12～+10 格）。

> 技術要點（第二輪，2026-10-26 使用者核准）：`gen_street_repairs.py` median-split 新增 `onCarriageway`（原中線多半畫在一側車道上：`medianEvidence` 不在車道鋪面的比例 < 50%；`medianEvidence.sections` >= 4 個同一條截面線上的 near／far 車道段、中間分隔帶 >= 1 格，原線落在 near 或分隔帶上，新線與 pair 各在車道中心 ±0.5 格且路寬帶在車道內；新線每點仍在原路半寬內，pair 每點在原路寬內、兩端在新線吸附距離內；`medianSplit.lanes` 同 center-shift；verify 路口檢查把同一份地圖的補充道路算進套用後的路網）。一般 median-split 與舊資料判定不變（新舊 generator verify 輸出逐字相同）。大熊湖 KY-18 #1 median-split onCarriageway（36 點，w15→6，最多移 6.8 格；靠右落點車身出路面任一向 45.1%→0.6%、拖車（走線本身）37.7%→0%）、Tofu Rd #14 gap-bridge（13.9 格）；新增補充道路 `big-bear-lake`（作者 87 條街，`upstream_street_count` 87）：01 南車道（任一向 0%）、02 Standfield Cutoff 北端沿西車道接 KY-18（原本 14.7 格斜穿分隔欄杆尾端吸附）、03–06 分隔帶缺口跨接（x 3814／4500／4894.5／5142.5；NavCore 端點只吸最近一條線，少了這幾條左轉要繞約 200 格）；註冊表 BBL_b42 加 `streetSupplement`。離線 `offline_nav.lua`（`--main` mm-1026-nojunction，對照 fix/1026-dirkerdam）：大熊湖 300 組隨機起訖 noroad 18→18，0 組新增 noroad、0 組變長（−14～+19 格）。

## [42.21.0-0.24.0] - 2026-10-27

### 新增

- **新增支援 3 張地圖**（玩家許願）：
  - **JIB 花生醬工廠（JIB - Peanut Butter Factory）**：路易斯維爾南邊、KY-841 旁的花生醬工廠，倉庫的紙箱裡放滿花生醬，資源點標成超市類。
  - **地下室 06（Basement 06 [B42]）**：迴音河附近一棟藏著地下室的房子。
  - **奧克郡（Oakshire [B42]）**：一座有湖的小鎮。這張圖和亞特蘭大安全區、綠港、艾德汽車回收場、小鎮區、楓木林鎮部分重疊，請擇一，重疊清單見指南的「衝突與重疊」。

  啟用後小地圖會顯示它們的地圖圖片、框線與名稱，也會標出資源點（JIB 與奧克郡另有停車場）。
- **補上奧克郡的導航資料**：原作者沒附道路資料，鎮上原本沒有路名、搜不到路，也不能導航。本包依原作者的世界地圖補上鎮內 84 條路，搜尋名稱是「奧克郡 01 號路（小地圖補）」這種格式（英文「Oakshire Rd 01 (MiniMap)」）。地圖蓋住鎮旁原版 River Walk Road、Riverside Road（兩段）與 Riverside Link Road，那幾段原本沒有導航資料、要繞一大圈，本包也沿原版路線補上（01、42、76、88 號），從鎮外可以一路導航進鎮；原版 Riverside Road 有一段彎路被原作者改成湖與樹林，那段沒有補。原作者日後提供道路資料時，自動改用原作者的。
- **補上 JIB 花生醬工廠門前的導航資料**：工廠蓋住原版 KY-841（雙向兩條）與 One Horse Road 約 300 格，那幾段原本沒有導航資料，沿 KY-841 走要繞路（約 600 格變成約 1,500 格）。本包沿原版路線補上，搜尋名稱是「JIB 花生醬工廠 01 號路（小地圖補）」這種格式（英文「JIB Peanut Butter Factory Rd 01 (MiniMap)」）。

### 更新

- **貓又嶺小地圖圖像更新**：原作者 2026-10-25 改了地圖配置、加了新建築，10-26 又修了一些地圖錯誤；鎮北的新建築群、鎮東的擴建與新的湖都已畫進小地圖。範圍與名稱不變，資源點跟著新建築更新。
- **舊版柳溪堡壘小地圖圖像更新**：原作者 2026-10-26 更新時一併換了舊版自帶的材質，鎮上有幾處零星的圖像改變；小地圖圖像已依最新資料重新產生。柳溪堡壘 2026 與純地圖版的圖像不變；範圍、名稱與資源點不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：JIB 3595453862（mod id `jibsMap`、地圖資料夾 `jibs`，6 cell x 55–56 × y 12–14）、地下室 06 3599769747（`Basement06`，6 cell x 19–21 × y 45–46）、奧克郡 3535422434（`Oakshire42`，20 cell x 31–35 × y 29–32），三張都 `lots=Muldraugh, KY`、沒有 `require=`、沒有 `streets.xml`，bounds 與輸出 `pyramid.txt` 一致。渲染時有少量 sprite 不在 atlas（`vegetation_wall_01_*`、`crafted_03_*`、部分 `camping_04_*`，都是原版 tiledef 有定義、原版材質包沒有圖的名稱，不是漏宣告的材質包）。資源點：JIB 的 `jibsroom`（紙箱裝滿花生醬）別名成 `grocery`，3／3／96 個資源點、3／0／51 區停車場。補充道路 `road-supplements/oakshire.json` 88 條（`derive_road_supplements.py` 推導後截去和原版重複的段，4 條 `vanilla-continuation`；舊 42 號拆成寬 8／12 兩段、寬 4 的土分隔帶兩側車道 46／47，舊 44 號拆成寬 6／12）與 `jib-factory.json` 4 條（全部 `vanilla-continuation`）。奧克郡 maptest 排除（和亞特蘭大安全區等 5 張整格重疊）。貓又嶺（#61）46–51 × 32–35 的圖資與自帶材質都換了，重渲後 34 個分片 33 個不同；舊版柳溪堡壘（#60）只換 `dahai.pack`／`dahai.floor.pack`，第 0 層 1,264 像素不同；柳溪堡壘 2026 重渲與已發布版逐位元組相同。貓又嶺新增 loot 房名 `nekonekodx`（自訂槍的彈匣）照同圖舊例列 ignored，資源點 103→109、停車場 33→43 區。

## [42.21.0-0.23.0] - 2026-10-25

### 新增

- **新增支援貝德福德瀑布（Bedford Falls 贝德福德瀑布 [B42]）**：B41 舊地圖 Bedford Falls 的 B42 移植，位在西點東南、卡姆登郡一帶的瀑布小鎮。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。這張圖和卡姆登郡大部分地塊重疊，也和烏鴉山市、貓又嶺、安瑞斯鎮等幾張已支援的地圖部分重疊，請擇一，重疊清單見指南的「衝突與重疊」。
- **補上貝德福德瀑布鎮內的導航資料**：原作者沒附道路資料，鎮上原本沒有路名、搜不到路，也不能導航。本包依原作者的世界地圖補上鎮內 74 條路，搜尋名稱是「貝德福德瀑布 01 號路（小地圖補）」這種格式（英文「Bedford Falls Rd 01 (MiniMap)」）；地圖蓋住的原版 KY-60 東端最後約 300 格也沿原版路線補上（75 號），從 KY-60 可以一路導航進鎮。鎮外往北、往南的兩條長聯絡道路不在原作者的世界地圖裡，沒有補。原作者日後提供道路資料時，自動改用原作者的。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Workshop 3824438499，mod id `BedfordFallsB42`、地圖資料夾 `BedfordFalls`，`lots=Muldraugh, KY`、沒有 `require=`。186 個 lotheader（x 49–56 × y 29–51，另有 47_32、48_32），bounds 12032,7424 – 14592,13312 與輸出 `pyramid.txt` 一致；外框內 x 47–48 另有 44 個原版 cell 照原版畫進 zip（陰屍路監獄、海棠鎮、VaultTec 聯絡道路與 8 張重疊圖排在它後面時被蓋住，指南寫了 `Map=` 順序建議）。zip 約 40 MB。補充道路 `road-supplements/bedford-falls.json`：`derive_road_supplements.py` 推導 73 條（中線 100% 在路面），20 號骨架把寬 12 與寬 7 的路接成一條，窄段拆成 74 號（寬 6）；75 號 `vanilla-continuation` 同 Snake 工廠 01 號（原版 KY-60 x 12500–12900，寬 15，路面取樣 400/401）。資源點：房名審查 1 個（`Offices` 是 ZombiesType 區域名，列 ignored），290 個資源點、15 區停車場。maptest 排除（和卡姆登郡等 11 張整格重疊）。

## [42.21.0-0.22.0] - 2026-10-25

### 新增

- **新增支援 Snake's ModPack Build 42 的 6 張地圖**：Barco Abandonado（河上的廢棄船）、Factory（工廠）、Military Complex（軍事複合區）、Numark Complex、Snake Mansion（豪宅），以及分成零號區、一號區兩張圖的小鎮 SnakeVille。這個合集的每張圖是一個子 MOD，啟用哪個，小地圖就顯示哪張的圖片、框線與名稱，也會標出資源點與停車場；SnakeVille 作者自訂的 17 個路名有繁中／簡中／日文翻譯。作者目前只支援單人。這幾張圖蓋在原版地塊上，和多多市、獵人基地、途安里等已支援的地圖重疊，請擇一，重疊清單見指南的「衝突與重疊」。
- **一併支援 Snake's Mechanical Overhaul 附帶的 3 處修車廠**（路易斯維爾、三月嶺、山谷站）：啟用這個玩法子 MOD 時，小地圖在那 3 處顯示加了修車廠的樣子。
- **補上 Snake 工廠門口的導航資料**：工廠蓋住原版 KY-60 東端通往工廠的最後約 300 格，那段沒有導航資料，導航與自動駕駛會停在工廠前約 300 格。本包沿原版路線補上，搜尋名稱是「Snake 工廠 01 號路（小地圖補）」（英文「Snake's Factory Rd 01 (MiniMap)」）。

### 更新

- **汐汐的靜謐小屋小地圖圖像更新**：原作者 2026-10-24 兩次更新（修正錯誤、調整屋頂），湖中小屋與南側小屋有幾處圖像跟著改變；小地圖圖像已依最新資料重新產生。範圍、名稱與資源點不變。
- **柳溪堡壘 2026 小地圖圖像更新**：原作者 2026-10-24 更新時一併修改了 2026 版鎮內的地圖，鎮上有多處零星的圖像改變；2026 版與純地圖版（Map Only）共用的小地圖圖像已依最新資料重新產生。舊版柳溪堡壘的圖像不變；範圍、名稱與資源點不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Workshop 3800233932，10 顆 zip、10 條註冊（`SMP_BarcoAbandonado`、`SMP_Factory`、`SMP_MilitaryComplex`、`SMP_NumarkComplex`、`SMP_SnakeMansion`，`SMP_SnakeVille` 的 `snakeville_0`／`snakeville_1`，`SMP_SnakeMechanicalOverhaul` 的 `tlv`／`tmarch`／`tvs`），全部 `lots=Muldraugh, KY`。SnakeVille 兩個資料夾在 cell 24_22、24_23 都有、內容不同，各自一顆 zip 並寫明 `mapDir`。渲染：`require=` 只有材質包 `SMP_CustomMapBridge`（SnakeVille 另加 `SMP_AquaFarmResources`）；Military Complex 有 1 個 sprite（`furniture_military_02_47`）不在 atlas；修車廠三處用了 Custom Map Bridge 的材質卻沒宣告，照宣告渲染（加掛只差 8–13 像素）。資源點：房名審查 56 個（37 個別名、19 個 ignored，Snake Mansion 的私人軍火室、酒吧照「私人藏寶房不算」列 ignored），合計 104 個資源點、32 區停車場。補充道路 `road-supplements/snake-factory.json`（`vanilla-continuation-v1`，寬 15）：Factory 佔滿 300 格 (42,37)、`streets.xml` 0 條，原版 KY-60 x 12600–12900 被裁；原版 KY-60 只有兩個頂點（另一個在 x 6000），重疊段只取到原版線上的 (12500,11204.5)。路面取樣 397/401（鋪面到 x 12896 為止，原版端點 12900 前的最後 4 個取樣不在路面），左右車道 ±3.75、±5 同樣 397/401。離線 NavCore 從 (12300,11204.5) 到工廠前 (12880,11204.5)：補前停在離目標 288.5 格，補後 580 到點。`link_workshop.ps1` 把 7 個 SMP 子 MOD 加進 maptest 排除清單（作者只支援單人，且多張與 maptest 現有地圖整格重疊）。

## [42.21.0-0.21.1] - 2026-10-24

### 更新

- **汐汐的靜謐小屋小地圖圖像更新**：原作者 2026-10-22 修正了湖中小屋一帶的 3D 物件問題，小屋附近有幾處圖像跟著改變；小地圖圖像已依最新資料重新產生。範圍、名稱與資源點不變。

### 備註

- 更新後請重新啟動遊戲。

## [42.21.0-0.21.0] - 2026-10-24

### 新增

- **新增支援德克丹（Dirkerdam Integrated B42）與 Dirkerdam Map Fix**：Riverside 北邊一大片新土地上的城市地圖，共 440 個地塊，另有 Riverside 東邊與 Brandenburg 北邊兩座橋接回原版。啟用後小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。原地圖沒有附道路資料，路名來自另一位作者的 Dirkerdam Map Fix：一起裝時有 696 條街的路名，可以搜尋與導航，繁中／簡中／日文顯示譯名；只裝本體只有地圖圖片和下面這條補上的橋。它和河畔豪宅（非官方修改版）重疊兩個地塊，請擇一；漂浮烏托邦與河畔豪宅另有幾個地塊落在德克丹的範圍框內，一起用時那幾格的小地圖圖片以伺服器地圖順序（`Map=`）在前的那張為準。
- **補上德克丹 Brandenburg 北邊接橋的導航資料**：Map Fix 的道路資料停在這座橋的北端，到原版橋段之間約 290 格沒有導航資料，從 Brandenburg 導航到德克丹西邊過不了河。本包沿實際路面補上這段，搜尋名稱是「德克丹 01 號路（小地圖補）」（英文「Dirkerdam Rd 01 (MiniMap)」），導航與自動駕駛可以直接過橋。
- **新增支援科里爾登 2026 移植版（Coryerdon (科里尔登) [B42]）**：另一位作者 2026-10 重新移植的科里爾登，比舊移植多 8 個地塊，河岸與東南邊緣也重畫過。它和舊移植的 mod id 都是 `CoryerdonB42`，之前裝新版的玩家會看到舊移植的圖；現在小地圖依伺服器實際載入的地圖資料夾分辨，裝新版顯示新版的圖，裝舊版照舊。也會標出資源點與停車場。地圖名稱是「科里爾登（2026 移植版）」；這張圖需要 Melos Tiles for Miles。兩個版本請二選一。
- **補上科里爾登蓋住的原版道路導航資料**：兩個版本都沒有附道路資料，地圖又蓋住幾段原版的路；路面還在，但那幾段沒有導航資料，導航與自動駕駛要繞一大圈或到不了（例：沿 Rock Ridge Road 約 600 格的路要繞約 2,300 格）。本包沿原版路線補上：舊移植版 Rock Ridge Road、Crowbar Road，2026 移植版另加 River Walk Road、Prewitt Dr、Kiss Road、Lipstick Road，搜尋名稱是「科里爾登 01 號路（小地圖補）」這種格式（英文「Coryerdon Rd 01 (MiniMap)」），兩版同一條路號碼相同。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Map Fix 沒有地塊，只帶世界地圖資料與道路資料。伺服器照 Map Fix 作者的要求，把 `Dirkerdam Integrated B42 Fix` 排在 `Dirkerdam Integrated B42` 正前方。補充道路 `road-supplements/dirkerdam.json` 掛在本體條目（本體沒有 `streets.xml`，`upstream_street_count` 0；掛 Map Fix 的話它每次改街道數都會讓補充道路停用）：從 Map Fix Village Dr 南端旁 (1503,5112) 沿 pzmap 路面中線到原版 Esther Kinsella Memorial Bridge 北端 (1501.5,5400)，寬 13（橋面實測 x 1494–1506），路面取樣 289/289，左右車道（±3.25、±5 格）全在路面上。外框跨進原版擁有的 300 格，地圖上不另畫這個路名，搜尋與導航照常。

> 技術要點（科里爾登）：新版 Workshop 3821470553，地圖資料夾 `Coryerdon`，69 個 lotheader（cell 28–41 × 22–28，範圍與舊移植相同），`require=melos_tiles_for_miles_pack`，沒有 `streets.xml`。舊條目補 `mapDir = "Coryerdon B42"`、新條目 `mapDir = "Coryerdon"`；舊 zip 重渲後與已發布版 sha256 相同。渲染時 194 個 sprite（27 種 `melos_tiles_*` 名稱，多半是牆面裝飾與園藝店擺設）不在 Melos Tiles 目前版本的 atlas。資源點 197 個、停車場 65 區；`junkyard` 照舊移植列 ignored（objects.lua 的車輛區名，不是 loot 表）。工具：`rebuild_pyramids.index_workshop` 把同 id 的其他 Workshop 項目收進 `alts`，`entry_root` 依 mapDir 挑項目與它自己的 `require=`；rebuild、`gen_map_resources` bake／parking、deps-scan、road-scan 都改走它。

> 技術要點（科里爾登補充道路）：`road-supplements/coryerdon.json`（舊移植，2 條）、`coryerdon-2026.json`（6 條），`method: vanilla-continuation-v1`，逐點沿用原版頂點，伸出裁切範圍的一端多取一個原版頂點和未裁段重疊。例外是 Kiss Road：原版最後一段伸出裁切範圍 216 格、外段是土路，只重疊到 (10510,6642)（仍在原版線上），路面取樣 162/172；其餘 100% 或 429/432。舊移植附了一個 0 條街的 `streets.xml`，pin 它的 sha256；`gen_road_supplements` 原本要求「0 條 ⇔ sha 為 null」，改成「非 0 才必填 sha」。離線 NavCore（照主 MOD cell winner 裁段）：Rock Ridge 補前 2268→補後 596、River Walk 2960→764、Prewitt Dr／Lipstick Road／Crowbar Road 補前停在離目標 87–145 格處、補後到點。只有 04 號 Prewitt Dr 整條落在科里爾登擁有的格子裡、地圖上會畫路名；其餘外框跨進原版擁有的 300 格，不另畫路名，搜尋與導航照常（log `2 labels under other maps`／`5 labels under other maps`）。

## [42.21.0-0.20.2] - 2026-10-22

### 更新

- **汐汐的靜謐小屋小地圖圖像更新**：原作者 2026-10-21 修改了湖中小屋一帶的建築，也更新了地圖自帶的材質；小地圖圖像已依最新資料重新產生。範圍、名稱與資源點不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：追蹤器 #53：[B42]Xixi's Serene Cottage（3685508479）2026-10-21 15:41 UTC 更新，Steam 客戶端副本 timeupdated 與上游一致，`hash_mod_mapdata` 等於追蹤器新基準（assets `3118f85`、圖資 `15d588f`）。圖資只有 cell 29_32 的 lotheader／lotpack／chunkdata 變更，lotheader 範圍不變（29–30 × 31–32，bounds 與註冊值一致）；自帶 `xixicici.pack`／`.tiles` 一併變更，mod.info 與 worldmap.xml 未動、沒有 streets.xml。`rebuild_pyramids.py --only Xixi` 重渲，與已發布 0.20.1 比對 6 個分片中 2 個不同，第 0 層 108 像素，全部落在 cell 29_32；`gen_map_resources.py bake --only` 後資源點與停車場資料不變。

## [42.21.0-0.20.1] - 2026-10-18

### 修正

- **卡姆登郡 Brooklawn Blvd 的路寬標錯，自動駕駛會壓上中間的花台**：這條路是中間有花台分隔島的雙向林蔭大道，原作者的道路資料只標了一條車道的寬度，自動駕駛照這個寬度靠右行駛時，車身會壓上分隔島的花台。現在卡姆登郡 Brooklawn Blvd 的路寬改成實際的雙向林蔭大道寬度，自動駕駛不再壓上中間的花台；地圖上這條路的路名範圍也跟著變寬。（需要同時更新小地圖主 MOD 到 0.47.0 以上；主 MOD 還沒更新時這項修正不生效、照原本路寬，不會出錯。）

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：道路修正新增型態 width-fix（點列不動、只換整數路寬 `replacementWidth`，證據是路面橫截面）。Camden County 作者街道 #12 Brooklawn Blvd 路寬 5→11：4 個 road-surfaces 橫截面都量到 11 格（兩條 4 格車道夾 3 格花台島），作者中線落在島上。這條街只有兩個點，路寬不能分段，所以南端沒有島、只有 8 格路面的那段也一起改成 11。主 MOD 0.47.0 起顯示副本與導航都吃新路寬；更舊的主 MOD 把這筆當無效修正略過（log 一次 `street repair invalid operation`），同來源其他修正照常。

## [42.21.0-0.20.0] - 2026-10-18

### 新增

- **柳溪堡壘 2026 純地圖版（Map Only）也會顯示小地圖**：原作者 2026-10-17 在同一個 Workshop 項目加入不含 MOD 物品、武器與自訂掉落的純地圖版。它的地圖和柳溪堡壘 2026 完全相同，啟用後小地圖會顯示柳溪堡壘 2026 的地圖圖片、框線與名稱，也會標出資源點與停車場。純地圖版與柳溪堡壘原版、2026 版互斥，三選一。
- **新增支援四葉草湖 316 號公路（Clover Lake Highway KY-316）**：四葉草湖畔農莊的作者在同一個 Workshop 項目附的公路 MOD，從四葉草湖往北接到 Riverside Road。啟用後小地圖會顯示它的地圖圖片、框線與名稱；原作者附了道路資料，「316號公路」可以搜尋與導航，繁中／簡中／日文顯示譯名。它和四葉草湖畔農莊共用公路接進農莊的那一個地塊，兩張一起用時，那一格的小地圖圖片以伺服器地圖順序（`Map=`）在前的那張為準。

### 更新

- **楓木林鎮小地圖圖像更新**：原作者 2026-10-16 修改了鎮上多棟房屋（集中在北側住宅區），小地圖圖像已依最新資料重新產生；範圍、名稱與街名翻譯不變。資源點也跟著重算：一間店從餐飲改標為超市，地下室的資源點有一處移除、一處新增（警局地下室）。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：追蹤器 #52：Maplewood [B42]（3644794945）2026-10-16 15:01 UTC 更新，Steam 客戶端副本 timeupdated／manifest（6946674935883819135）與上游一致，`hash_mod_mapdata` 等於追蹤器新基準（322c9f9）。4 個 cell（31_32、31_33、32_32、32_33）的 lotheader／lotpack 與 3 個 chunkdata 變更，lotheader 範圍不變（31–32 × 32–33，bounds 與註冊值一致），mod.info、streets.xml／worldmap.xml 未動。`rebuild_pyramids.py --only Maplewood` 重渲，與已發布 0.19.1 比對 6 個分片中 4 個不同，第 0 層 2,848 像素；`gen_map_resources.py bake --only Maplewood` 後資源點仍 17 筆（rawRecords 67→75）。追蹤器 #51：Willowbrook Bastion!（3479667649）2026-10-17 07:27 UTC 更新，新增 mod 資料夾 `Willowbrook Bastion! 2026 map only`（`42/mod.info` 的 `id=Willowbrook Bastion! MO`、`require=\Roccos_Tiles`；`common/mod.info` 照抄 2026 版的 id，B42 不讀它），其 media 104 檔有 103 檔與 2026 版逐檔 sha256 相同（地圖目錄、`dahai.pack`／`dahai.floor.pack`／`dahai.tiles`、depthmaps），只有 loot 分配 lua 不同；追蹤器報的「自帶材質變更＋2026 圖資變更」就是這個新資料夾（`hash_mod_mapdata` 以 mapDir 名合併同名目錄）。原有兩個資料夾只改 lua／音效／腳本，`42/mod.info` 的 `incompatible=` 加上 MO（`id=`、`require=` 不變）。新增 MO 作 2026 zip 的 ID alias；兩顆 zip 重渲後與已發布版逐位元組相同，資源點 json 不變。`verify_pack_mount.lua` 加入 MO 啟用案例，`deps-scan`、`road-scan` 無變更。

> 技術要點（四葉草湖 316 號公路）：補追蹤器 `mods` 基準時比對註冊表找到。Workshop 3759558202 的 `Clover Lake Highway KY-316`（`42/`、`common/` 兩份 mod.info 的 `id=` 相同，沒有 `require=`），地圖資料夾同名，lotheader 為 cell 37 × 31–35（5 個），bounds `9472,7936 – 9728,9216`，渲染沒有不在 atlas 的 sprite。cell 37_35 和 Clover Lake 都有、內容不同（公路版只有路口那段），`check_map_conflicts.ps1` 兩種先後順序危險組合皆 0。作者 `streets.xml` 1 條（KY-316，寬 10），新增街名 dataset `clover-lake-highway`；單欄 256 格不會佔滿任何 300 格街道格，原版道路不會被裁。資源點與停車場皆 0。

## [42.21.0-0.19.1] - 2026-10-16

### 修正

- **康斯鎮旁的原版 Deer Trail Road 路寬標錯**：康斯鎮蓋住了原版 Deer Trail Road 從 KY-60 往北約 400 格的那段碎石路。本包之前把這段和 KY-60 接成同一條「康斯鎮 32 號路」，路寬照 KY-60 記成 14 格，中線也偏了 1–2 格。導航與自動駕駛因此把這段當成寬路，自動駕駛靠右行駛時會開出碎石路、靠到路肩的樹。現在這段改沿原版路線補上，路寬 5 格，和實際路面一樣，搜尋名稱是「康斯鎮 38 號路（小地圖補）」；「康斯鎮 32 號路」只剩 KY-60 那段。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：`road-supplements/constown.json` 的 32 號去掉 Deer Trail 南北段的前三點，路面證據 1225/1225 paved。新增 38 號，沿原版 Deer Trail Road 頂點 (6295.5,10594)→(6295.5,11197)、寬 5（vanilla-continuation），pzmap road-surfaces 取樣 595/604，未過的 9 點是未裁段重疊點那個轉角。成因：Constown 的 lotheader 佔滿 300 格 (20,36)、(20,37)，原版 Deer Trail 在這兩格被裁；骨架推導在 KY-60 路口把 Deer Trail 和 KY-60 接成同一條，寬度取整條中位數。離線 NavCore（主 MOD 0.45.0 建圖）：KY-60 東端到 Deer Trail 北段的路線，Deer Trail 段由寬 14、x 6293.5–6296.5 變成寬 5、x 6295.5，路線長 806 不變；沿 KY-60 穿越康斯鎮 2056→2061。

## [42.21.0-0.19.0] - 2026-10-15

### 新增

- **新增支援陰屍路監獄（The Walking Dead Prison）**：重現影集《陰屍路》第 3、4 季的監獄，位在馬爾德勞東邊。啟用該地圖 MOD 後，小地圖會顯示它的地圖圖片、框線與名稱，也會標出資源點與停車場。原作者沒有附道路資料；這張地圖蓋住了監獄旁原版 Tioga Road 與 Magazine Road 各一段，那兩段原本沒有導航資料，本包沿原版路線補上，導航與自動駕駛可以直接經過、也開得到監獄東門（例：沿 Tioga Road 南北走，原本要繞約 5,300 格，補上後約 950 格）。這兩段可以用「陰屍路監獄 01 號路（小地圖補）」「陰屍路監獄 02 號路（小地圖補）」搜尋到。它和 VaultTec 聯絡道路（含監獄建築北側）、SecretZ 火車站難民營、VaultTec 避難所－馬爾德勞的部分地塊重疊，請擇一使用。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：來自 Steam 討論串許願（SwOwl）。Fred Cooper's The Walking Dead Prison（Workshop 3712968614，mod ID `FCooperTWDPrison`，地圖資料夾 `FCooperTWDPrison`，根目錄、`42/`、`common/` 三份 mod.info 的 `id=` 相同）lotheader 為 cell 45–48 × 36–37（8 個，滿版；作者描述寫的 45x35 實際檔案是 45_36），bounds `11520,9216 – 12544,9728`；與 VaultTec_road 重疊 3 個 cell、SZ_Muldraugh_Traindepot_Refugee 2 個、VaultTec_Muldraugh 1 個，`check_map_conflicts.ps1` 對單圖、與這三張圖各自的前後順序，以及四張合併的 `Map=`，危險組合皆 0。mod.info 沒有 `require=`，渲染沒有不在 atlas 的 sprite。資源點 1 筆（監獄內教室分到 school）、停車場 2 處；自訂 loot 房名 `fcooperprisonkeystorage`（文件櫃放鑰匙與文件）列 ignored。作者只附 `worldmap.xml`、沒有 `streets.xml`，lotheader 卻佔滿 300 格街道格 (39,31)(40,31)：原版 Tioga Road（index 322）與 Magazine Road（253）在這兩格依地圖優先序被裁（`WorldMapStreets.initObscuredCells` 不看高優先地圖有沒有 streets.xml），實際路面還在。新增 `road-supplements/twd-prison.json`（2 條，`vanilla-continuation-v1`，逐點沿用原版頂點，伸出裁切範圍的一端多取一個原版頂點、和未被裁的原版段重疊；pzmap 路面取樣 423/423、342/342 paved），註冊時補上 `mapDir`。離線 NavCore：Tioga Rd 南段→北段 947（原版）→5328（裁後）→947（補後），Magazine Rd 西段→Tioga Rd 北段 738→3515→738。兩條的外框都跨進原版擁有的 300 格，地圖上不另畫這兩個補充路名（同渡鴉溪 01 號路）；VaultTec 聯絡道路、SecretZ 火車站難民營的同類裁切這次未補。

## [42.21.0-0.18.0] - 2026-10-14

### 新增

- **新增支援新哈特堡（New Hartburg, KY）**：啟用該地圖 MOD 後，小地圖會顯示新哈特堡的地圖圖片、框線與名稱，也會標出資源點與停車場。原作者附了 13 條道路資料，路名可以搜尋與導航，繁中／簡中／日文顯示譯名。它整張落在葡萄籽鎮（Grapeseed）範圍內，也和哈特堡（Hartburg, KY）重疊，原作者註明與這兩張衝突，請擇一使用；另與康斯鎮、綠葉鎮、SecretZ 八號檢查站等地圖的邊緣地塊重疊。
- **新增支援大熊湖（Big Bear Lake）**：顯示地圖圖片、框線與名稱，也會標出資源點與停車場。原作者附了 87 條道路資料，同樣有譯名、可搜尋與導航。它和多多市、青蛙鎮、海文弗爾（原作者註明衝突）、梅肯的地塊重疊，請擇一使用；另與班寧堡、SecretZ 北方檢查站、SecretZ 鹿頭湖基地部分重疊。這張地圖仍是 Alpha 版，作者更新後本包會跟著更新圖像。
- **新增支援黑迷宮（BlackMaze）**：PvP 迷宮城市，顯示地圖圖片、框線與名稱，也會標出資源點。原作者附了 4 條道路資料，有譯名、可搜尋與導航。
- **新增支援社區中心（Community Center）**：顯示地圖圖片、框線與名稱，也會標出資源點。原作者附了 10 條道路資料，有譯名、可搜尋與導航。它和唐人街、唐人街擴張區、翠湖堡、馬爾德勞 1993、馬爾德勞消防局的部分地塊重疊，請擇一使用。
- **新增支援羅斯伍德宅院（Rosewood Compound）**：羅斯伍德東邊的一座宅院，顯示地圖圖片、框線與名稱。原作者沒有附道路資料，這張地圖上沒有路名。它和普雷斯頓堡、台北路重疊一個地塊，請擇一使用。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：五張都來自 Steam 討論串許願（SwOwl）。New Hartburg（Workshop 3741334453，mod ID `newhartburg`，資料夾 `New Hartburg, KY`）cell 24–28 × 42–45，bounds `6144,10752 – 7424,11776`，自帶 PineVilleTiles 材質、沒有 `require=`。Big Bear Lake（3816175183，`bigbearlake42`，`BBL_b42`）cell 14–23 × 26–33，bounds `3584,6656 – 6144,8704`；根目錄 mod.info 是 B41 殘留的 `b42_bigbearlake`，B42 讀 `42.0/` 的 `bigbearlake42`。BlackMaze（3691888819，`blackmaze`，`Blackmaze`）cell 62–63 × 12–14，bounds `15872,3072 – 16384,3840`，與已收錄的 `blackmaze_wp`（West Point: The Bridge Citadel）是不同地圖。Community Center（3774052732，`sd_cc_test`，`sd_cc`）cell 42–44 × 33–36，bounds `10752,8448 – 11520,9472`；`common/mod.info` 寫的 `SD_CC_TEST_42` 不會被 B42 採用（引擎先讀 `42/mod.info`）。Rosewood Compound（3818580211，`ICFCompound`，`ICF Compound`）cell 33,43，bounds `8448,11008 – 8704,11264`；同項目的 `ICFCompoundSpawn` 只加出生點。五張 lotheader 都是滿版矩形，pzmap 輸出 bounds 與 lotheader 一致；`check_map_conflicts.ps1` 對每張單圖、以及與各自重疊圖的前後順序，危險組合皆 0。新增四組街名資料 `new-hartburg`、`big-bear-lake`、`blackmaze`、`community-center`（共 114 條），與官方同名的路（KY-60、Oak St、Deerhead Road 等）沿用 LangFor42 譯名。資源點：大熊湖 117 筆／停車場 106 處、黑迷宮 104 筆、新哈特堡 35 筆／9 處、社區中心 3 筆、羅斯伍德宅院 1 筆；大熊湖作者自訂的 `mymod_toolshed`（單間、物資是撬棍／武士刀／大鎚／突擊步槍的彩蛋房）列入 ignored。

## [42.21.0-0.17.0] - 2026-10-14

### 新增

- **新增支援多多市（DuoDuo City）**：啟用該地圖 MOD 後，小地圖會顯示多多市的地圖圖片、框線與名稱，也會標出資源點與停車場。原作者沒有附道路資料，這張地圖上沒有路名。它和海文弗爾（Haven Fall）、蕁麻鎮（Nettle Township）的邊緣地塊重疊，另與提基鎮、特雷萊 4x4 各重疊一個角落地塊，請擇一使用。

### 更新

- **提基鎮小地圖圖像更新**：原作者 2026-10-12 小幅修改了鎮東南一角的建築，小地圖圖像已依最新資料重新產生；範圍、名稱與資源點不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：追蹤器 #50：Tikitown & Powerplant（3037854728）2026-10-12 20:42 UTC 更新，Steam 客戶端副本 timeupdated／manifest 與上游一致，圖資 hash 等於追蹤器新基準。Tikitown 目錄只有 29_29、29_30 兩個 cell 的 lotheader／lotpack 變更，lotheader 範圍不變（25–30 × 26–30，bounds 與註冊值一致），mod.info、自帶材質與道路資料未動；其餘變更是 Power Plant、Scrap Works 子 MOD 的 Lua 與配方腳本，不進圖像。`rebuild_pyramids.py --only Tikitown` 重渲，與已發布 0.16.1 比對 45 個分片中 7 個不同，第 0 層 19 像素，全部落在這兩個 cell；`gen_map_resources.py bake --only Tikitown` 重烘，資源點與停車場資料不變。

> 技術要點：DuoDuo City!（Workshop 3710155331，mod ID `DuoDuoCity`，地圖資料夾 `DuoDuoCity`）lotheader 為 cell 19–25 × 30–36（49 個，滿版，B42 格式），bounds `4864,7680 – 6656,9472`；與 HavenFall 重疊 4 個 cell、Nettle Township 2 個、Tikitown 與 Trelai_4x4 各 1 個，`check_map_conflicts.ps1` 對單圖及與這四張圖的前後順序危險組合皆 0。mod.info 沒有 `require=`；渲染時 73 個 sprite 不在 atlas（`carpentry_02_112`／`113`、`vegetation_wall_01_0`–`3`），這些圖塊在 B42 遊戲材質包裡也沒有。資源點 323 筆、停車場 168 處，沒有要審的自訂房名。作者只附 `worldmap.xml`、沒有 `streets.xml`，本版不做補充道路。

## [42.21.0-0.16.1] - 2026-10-11

### 修正

- **亞特蘭大安全區（華人社區）小地圖一直沒有顯示**：從 0.2.0 收錄這張地圖起，就算裝了並啟用該地圖 MOD，小地圖上也看不到它的圖像與框線，該區只顯示原版地形。原因是這張地圖的 MOD 名稱含有特殊撇號，本包一直沒認出它已啟用。現在會正確顯示；其他地圖不受影響。更新後請重新啟動遊戲。

> 技術要點：該地圖的 mod ID（`Atlanta - Safe Zone-Chinese Survivors’ Community`，含 U+2019）在註冊表改寫成 UTF-8 位元組跳脫，比對仍是逐字元相等，不會誤配其他 MOD。它的資源點與停車場註冊原本就是同樣寫法，不受這個問題影響。

## [42.21.0-0.16.0] - 2026-10-10

### 新增

- **地圖 MOD 也有停車場**：小地圖主 MOD 新增「停車場」圖層後，本包支援的地圖 MOD 也會標出停車場，76 張地圖合計 2,199 處。判定方式和原版相同（有停車格線、或能停 6 台以上），但地圖 MOD 不排除路邊停車格：這些地圖的世界地圖把停車場也畫成道路，分不出來。需要搭配支援停車場的小地圖主 MOD 新版，主 MOD 較舊時只是不顯示、不會出錯。更新後請重新啟動遊戲。

> 技術要點：註冊時 spec 多帶 `parking`（主 MOD `resourceApiVersion` 3 起讀取；2 版照舊只讀資源點，守衛維持 `>= 2`）。資料由 `scripts/gen_map_resources.py parking`（或 `bake`）用主 MOD `scripts/gen_parking_data.py` 的規則離線產生，每處停車場各有一個 P。

## [42.21.0-0.15.0] - 2026-10-10

### 新增

- **地圖 MOD 也有資源點**：小地圖「資源版本」選「小地圖資源」時，本包支援的地圖 MOD 建築也會標出資源點（藥局、警局、超市等圖示與區塊），分類方式和原版建築相同，收錄的地圖合計約 6,850 筆。地圖 MOD 蓋掉原版城鎮時，原版那些已經不存在的資源點會改成地圖 MOD 自己的。地圖作者自訂、而且寫了物資表的房間類型，依物資內容逐一歸類，兩種資源版本都照著標。需要搭配支援此功能的小地圖主 MOD 新版，主 MOD 較舊時只是不顯示、不會出錯。更新後請重新啟動遊戲。

> 技術要點：新增 shared `MinidoracatMiniMapModMapsResources.lua`（客戶端與伺服器都載入），對每個註冊條目呼叫主 MOD `MinidoracatMiniMapResourceAPI.registerMapResources`（resourceApiVersion 2），帶該地圖的資源點、300 格擁有清單與房名別名；主 MOD 低於此版本時只印一行 log 並略過。兩張地圖重疊時跟引擎一樣以 `Map=` 排前者為準，被蓋掉的建築不顯示資源點。資料由 `scripts/gen_map_resources.py` 用主 MOD 的分類規則離線產生，作者有寫 loot 表的自訂房名必須先在 `room-aliases.json` 歸類或忽略才能產生。

## [42.21.0-0.14.1] - 2026-10-09

### 更新

- **柳溪堡壘 2026 小地圖圖像更新**：原作者 2026-10-09 更新了地圖與自帶材質，小地圖圖像已依最新資料重新產生；範圍與名稱不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：追蹤器 #47：Willowbrook Bastion!（3479667649）2026-10-09 08:07 UTC 更新，Steam 客戶端副本 timeupdated／manifest 與上游一致。Willowbrook Bastion! 2026 的 6 個 cell（34_37、34_38、35_37、35_39、36_38、36_39）lotheader／lotpack／chunkdata 與自帶 `dahai.pack`／`dahai.tiles` 變更；lotheader 範圍不變（33–37 × 37–39，bounds 與註冊值一致），mod.info 未改（`id=`、`require=` 不變），道路資料未動。`rebuild_pyramids.py --only Willowbrook` 重渲，與已發布 0.14.0 比對 25 個分片中 13 個不同，第 0 層 46 像素，多在城區南緣運河沿線；改用舊版上游（steamcmd 10-05 副本）重渲則與已發布版逐檔相同，差異來自上游。舊版 Willowbrook Bastion! 只動腳本、音效、模型與貼圖，重渲逐位元組相同。

## [42.21.0-0.14.0] - 2026-10-09

### 新增

- **介面新增 8 種語言**：韓文、俄文、西班牙文、葡萄牙文、土耳其文、法文、波蘭文、德文。遊戲語言選這些語言時，本 MOD 的地圖名稱會跟著顯示該語言（西班牙文同時用於阿根廷、智利、墨西哥，葡萄牙文同時用於葡萄牙）；路名維持地圖作者的英文原名，和原版街名在這些語言下的顯示一致。翻譯有問題請回報。更新後重開遊戲生效。

## [42.21.0-0.13.3] - 2026-10-08

### 更新

- **提基鎮小地圖圖像更新**：原地圖在 2026-10-08 更新了地表與建築，使用的材質包 Drazion's Tilepack 也在 2026-10-07 更新；小地圖圖像已依最新地圖與材質重新產生，範圍與名稱不變。
- **提基鎮新增 2 條街名翻譯**：原作者新增杜瓦爾街、工業街，現在會顯示中文／日文譯名。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：追蹤器 #45：`tikitown_tiles.pack` 與 `.tiles` 變更（`tile_deps.json` 中只有 Tikitown 依賴此包）；當時重渲與已發布版比對，45 個分片中有 5 個不同，全圖共 10 個像素、每個顏色值差 1–3；改用舊版材質包重渲則與已發布版逐檔相同，差異來自材質包。追蹤器 #46：Tikitown B42 目錄 29 個 lotheader、10 個 lotpack 與 `streets.xml` 變更，cell 範圍不變（25–30 × 26–30，bounds 與註冊值一致），mod.info 未改、材質包依賴不變；以 Steam 客戶端副本（新地圖＋新材質包）`rebuild_pyramids.py --only Tikitown` 重渲，與 #45 版比對 45 個分片中 21 個不同，第 0 層約 1.39 萬像素（0.7%）。`streets.xml` 新增 `Duval St`、`Industry St`（現 105 條、無刪除），`street-names/tikitown` 補譯並 `gen --update-hash`。

## [42.21.0-0.13.2] - 2026-10-06

### 修正

- **渡鴉溪（Raven Creek）David Blane 路口**：David Blane Rd 接上 David Blane Way 的那一段，導航路線會在路口走出 1–2 格的 Z 字，照線開的自動駕駛在這裡容易擦撞或卡住；現在路線在路口直接接上，不再拐 Z 字。

> 技術要點：`road-repairs` 的移除轉折點規則擴充為可剪掉街道頭尾端點（必須指定 `trimTo` 接上的那條街，一次只剪一端、不連帶相鄰點，verify 會檢查新端點落在該街半寬內），執行期資料格式不變。

## [42.21.0-0.13.1] - 2026-10-05

### 更新

- **柳溪堡壘 2026 小地圖圖像更新**：原作者 2026-10-05 更新了地圖與自帶材質，小地圖圖像已依最新資料重新產生；範圍與名稱不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：追蹤器 #43：Willowbrook Bastion! 2026 的 cell 34_38、36_38（lotheader／lotpack）與自帶 `dahai.pack`／`dahai.tiles` 變更，steamcmd 同步後 `rebuild_pyramids.py --only` 重渲；lotheader 仍為 15 個 cell（33–37 × 37–39），bounds 不變，mod.info 只加 `version=1.1.0`（`id=`、`require=` 不變）。與已發布版比對有 5 個分片不同，第 0 層共 12 像素（cell 34_38 一棟建築的兩側邊緣），36_38 的變更在俯視圖上看不出來。舊版 Willowbrook Bastion! 只動 mod.info 與 sandbox 選項，重渲結果逐位元組相同。

## [42.21.0-0.13.0] - 2026-10-04

### 新增

- **新增支援烏鴉山市（Mount Crow City）**：啟用該地圖 MOD 後，小地圖會顯示烏鴉山市的地圖圖片、框線與名稱。原作者附有道路資料，可以搜尋與導航；83 個路名都有繁中／簡中／日文翻譯（例如 Crow Avenue 顯示「烏鴉大道」）。這張地圖和卡姆登郡（Camden County）大部分地塊重疊，另與途安里（SafeWayHamlet）、安瑞斯鎮（AnruisiTown）小部分重疊，請擇一使用。感謝玩家申請。

### 更新

- **部分地圖名稱改用遊戲官方地名**：中文介面下，Muldraugh 相關的 4 張圖改稱「馬爾德勞」（馬爾德勞消防局、馬爾德勞 1993、馬爾德勞軍事檢查站－天橋、VaultTec 避難所－馬爾德勞），SecretZ 的 March Ridge 研究設施改稱「三月嶺」、兩座 Riverside 檢查站改稱「河畔鎮」，繁中的 EchoCreek 軍事基地改稱「迴音河軍事基地」，與遊戲世界地圖上的地名一致。英文與日文名稱不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Mount Crow City: (Vanilla) B42（Workshop 3500846812，mod ID `MountCrowCityVanilla`，地圖資料夾 `Mount Crow City`）lotheader 為 cell 50–57 × 37–44（64 個，滿版），bounds `12800,9472 – 14848,11520`；與 CamdenCountyB42 重疊 58 個 cell、SafeWayHamlet 3 個、AnruisiTown 1 個。作者 `streets.xml` 87 條、83 個不重複路名，新增街名 dataset `mount-crow-city`。mod.info 沒有 `require=`，但地圖用到 65 種 `melos_tiles_*` 圖塊（Melos Tiles for Miles 2879745353）；加掛 Melos 重渲比對第 0 層只差 748 像素（0.018%），故照宣告依賴渲染，與 `rebuild_pyramids.py` 重渲結果一致，`tile_deps.json` 不變。`check_map_conflicts.ps1`：全地圖 99 條 `Map=` 與單圖 `Map=Mount Crow City;Muldraugh, KY` 危險組合皆 0。地名以家族本體翻譯包 LangFor42 的城鎮譯名為準（Echo Creek 繁中「迴音河」、簡中「回音河」，簡中原本就一致），只改 CH／CN `UI.json` 的地圖名稱鍵（CH 8 個、CN 7 個），`road-scan --write` 重生 `docs/road-data.md`。

## [42.21.0-0.12.1] - 2026-10-02

### 修正

- **部分地圖的路名在中文／日文介面顯示英文**：雛菊郡（Daisy County）6 條、西點擴張區 6 條、Muldraugh 1993 15 條，以及艾德汽車回收場、小鎮區的 Pony Trot Rd，現在都有繁中／簡中／日文路名（例如雛菊郡的 Meadow Way 改顯示「草甸道」、Pansy Street 改顯示「三色堇街」）。

### 更新

- **柳溪堡壘 2026 小地圖圖像再次更新**：原作者 2026-10-02 又更新了地圖與自帶材質，小地圖圖像已依最新資料重新產生；範圍與名稱不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：0.9.0 改為直接讀作者 `streets.xml` 後，舊版 keep-scan 剔除的街回到路網，但 `names.json` 沿用舊的保留清單，沒有補譯。這次補上 29 個原名；與官方同名或只差縮寫的（如 Pony Trot Rd／Pony Trot Road）沿用 LangFor42 譯名，與官方路名用字一致。Muldraugh 1993 與官方同名的 877 個路網複本列入新欄位 `skip_names`，維持原名。`gen_streets_i18n.py verify` 新增漏譯閘門：有本機上游副本時，上游原名不在 `names` 也不在 `skip_names` 就 fail。追蹤器：本包沒翻路名的地圖，作者新增或變更 `streets.xml` 時改開 🛣️ 待處理（原為 ℹ️）。實機 E2E（`daisy-names-mp`，繁中）6 條譯名可搜尋，雛菊郡範圍內只顯示雛菊郡自己的路名。追蹤器 #40：Willowbrook Bastion! 2026 自帶 `dahai.pack`／`.tiles` 與 10 個 cell 的圖資變更，steamcmd 同步後重渲；lotheader 仍為 15 個 cell，bounds 不變。舊版 Willowbrook Bastion! 本次只動 sandbox 選項，重渲結果逐位元組相同。

## [42.21.0-0.12.0] - 2026-10-02

### 新增

- **新增支援內利斯空軍基地（Nellis Air Force Base）**：啟用該地圖 MOD 後，小地圖會顯示基地的地圖圖片、框線與名稱。原作者沒有附道路資料，所以這張圖沒有路名、搜尋與導航。這張地圖和黑松郡（Blackpine County）、亞特蘭大（Atlanta）有部分地塊重疊，請擇一使用。

### 更新

- **柳溪堡壘 2026 小地圖圖像更新**：原作者 2026-10-01 更新了地圖內容，小地圖圖像已依最新資料重新產生；範圍與名稱不變。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Nellis Air Force Base（Workshop 3783433804，mod ID `NellisAFB`）地表 lotheader 為 cell 41–45 × 55–60（30 個），bounds `10496,14080 – 11776,15616`；上游另有 10 個負座標 lotheader，非地表區域、不渲染。與 BlackpineCounty 重疊 25 個 cell、與 Atlanta 重疊 10 個 cell。新增追蹤材質包依賴 VMZNEW（3436499337）。追蹤器 #39 判定 Willowbrook Bastion! 2026 圖資 hash 變更；steamcmd 同步後 `rebuild_pyramids.py --only` 重渲。lotheader 仍為 15 個 cell（33–37 × 37–39），bounds 與註冊值一致。舊版 Willowbrook Bastion! 圖資未變，免重渲。

## [42.21.0-0.11.4] - 2026-10-02

### 修正

- **渡鴉溪東入口導航穿過中央分隔島樹叢**：從東邊進渡鴉溪（Raven Creek）往西走 David Blane Rd 時，導航路線會在入口處歪到旁邊、穿過分隔島的樹叢，自動駕駛也跟著開出路面。本包修正這段道路資料，現在會沿著實際路面走。感謝玩家回報。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：主 MOD NavCore 的 T 字路口吸附（容差 4＋3＋4.5＝11.5 格）把 David Blane Rd（index 0）的內點 (6585.5,14610) 拖到補充道路 Raven Creek Rd 01 斜段上約 (6587.9,14605)。新增 `road-repairs/raven-creek.json` 只移除這一個內點；`gen_street_repairs.py` 新增經使用者核准的 drop-vertex 規則（`dropVertex` 寫明點序、只准內點、`replacementPoints` 必須逐點等於 expectedPoints 拿掉該點，頭尾端點或點列不符一律拒收）。實機 E2E（東入口西行）離開路面時間 4002 ms → 0 ms。Kardinal 移植版未套用。

## [42.21.0-0.11.3] - 2026-09-29

### 更新

- **同步 2 張地圖的新版圖像**：提基鎮（原地圖與其材質包 Drazion's Tilepack 2026-09-29 更新）與柳溪堡壘 2026（2026-09-28 更新）依最新地表與材質資料重新產生小地圖圖像；範圍與名稱不變。
- **提基鎮新增 4 條街名翻譯**：原作者新增卡羅琳街、北霍普街、南霍普街、舊凱利路，現在會顯示中文／日文譯名。

### 備註

- 更新後請重新啟動遊戲。

> 技術要點：Tikitown `streets.xml` 新增 4 個原名（現 103 條、無刪除），`street-names/tikitown` 補譯並 `gen --update-hash`；Tikitown B42 lotheader 30 個 cell、柳溪堡壘 2026 15 個 cell，bounds 與註冊值一致。RaccoonCityB42（2026-09-28 更新）只動腳本等非圖資，免重渲。

## [42.21.0-0.11.2] - 2026-09-29

### 更新

- **對應遊戲 42.21.0**：42.21 沒有改動地圖圖像用到的遊戲資料，本包的地圖圖像、街名翻譯、道路修正與補充道路內容都不變，照常使用。

### 備註

- 建議一起更新小地圖主 MOD 到 42.21.0-0.32.0：42.21 官方改了 Flaherty Road 中段的路線，新版主 MOD 會把 Muldraugh 1993 內附的舊版 Flaherty Road 換算成新路線再判斷是否為重複街名；舊版主 MOD 仍可使用，只是這一條在「官方地圖先載入」的設定下會和官方街名重疊。
- 更新後請重新啟動遊戲。

> 技術要點：Daisy County 與 Muldraugh 1993 道路修正的來源追蹤改釘 42.21 官方 `Muldraugh, KY/streets.xml`（sha256 `af02b646…`）；重新生成的道路修正資料位元組不變。42.21 官方只改 Oak St（index 0）與 Flaherty Road（index 540），Muldraugh 1993 的 op 509 reference 仍是 42.20.4 Flaherty 幾何（`8106,11124.5`），pin 不動，由主 MOD 42.21.0-0.32.0 以 `patch.legacy` 換算成現行點列後比對；`gen_street_repairs.py verify` 對此筆的 reference 不符警告為預期。免重渲：42.21 的 `lotheader`／`lotpack`／`texturepacks` 未改，圖像不需重做。

## [42.20.4-0.11.1] - 2026-09-28

### 修正

- **渡鴉溪北邊的 KY-79 導航繞遠路**：KY-79 從原版地圖轉進渡鴉溪（Raven Creek）的那段彎道，路面一直都在，但沒有導航用的道路資料，導航與自動駕駛到這裡只能繞一大圈（例：從彎道西側到 David Blane Way 要繞約 18,700 格）。本包補上這段彎道，現在會直接轉進去（同一段約 2,900 格）。地圖上這段路名顯示為「渡鴉溪 01 號路（小地圖補）」（英文「Raven Creek Rd 01 (MiniMap)」），可以搜尋。感謝玩家回報。

### 備註

- 需要小地圖主 MOD 42.20.4-0.30.0 以上（與上一版相同）；原作者之後補上或改動渡鴉溪的道路資料時，這段補充道路會自動停用、改用原作者的版本。
- 更新後請重新啟動遊戲。

> 技術要點：原版 KY-79 在 300 格街道格 (21,48) 內，該格由 Raven Creek B42（Map= 優先於 Muldraugh, KY）覆蓋，原版段依優先序裁掉，而 Raven Creek 的 streets.xml 沒有對應道路。新增 `road-supplements/raven-creek.json`（1 條，沿原版 KY-79 幾何，pzmap 路面取樣 380/380 paved），註冊於 `RavenCreekB42` 條目；Kardinal 移植版未套用。全 Raven Creek 稽核：原版道路被該地圖裁掉且無作者道路替代的只有這一段。`road_status.py` 單條補充道路不再顯示成「01～01」範圍。

## [42.20.4-0.11.0] - 2026-09-28

### 新增

- **康斯鎮補上道路資料**：原作者沒有提供導航用的道路資料，這張圖原本搜尋不到路名，導航與自動駕駛只能走鎮外的原版公路，穿過鎮上的 KY-60 還會被截斷、繞一大圈。本包依原作者自己的世界地圖補上 37 條路：地圖上會顯示「康斯鎮 01 號路（小地圖補）」這類路名（英文為「Constown Rd 01 (MiniMap)」），可以用搜尋找到，導航與自動駕駛也能沿著走。路名帶「小地圖補」＝不是原作者取的名字。
- **原作者更新時自動退場**：原作者之後自己補上或改動康斯鎮的道路資料時，補上的路會自動停用、改用原作者的版本，不會和作者的路重疊。
- **公開道路資料清單**：GitHub 新增[道路資料清單](https://github.com/Minidoracat/MinidoracatMiniMapModMapsFor42/blob/main/docs/road-data.md)，列出每張支援地圖有沒有原作者的道路資料，以及本包翻譯、修正、補上了哪些，方便查詢哪張圖可以導航。

### 修正

- **卡姆登郡 3 處道路接不上**：諸聖廣場（連同天堂景街、克萊爾廳大道）、漫林廣場、水晶湖路（連同街道）這幾段的原作者道路資料停在路口前幾十格，導航和自動駕駛到不了；現在沿實際路面接上。

### 更新

- **同步 2 張地圖的新版圖像**：小鎮區與柳溪堡壘 2026 依原地圖 2026-09-27 最新地表與材質資料重新產生小地圖圖像；範圍、名稱與街名翻譯維持不變。

### 備註

- **需要一起更新小地圖主 MOD**：補上的道路需要小地圖主 MOD 42.20.4-0.30.0 以上才會生效；舊版主 MOD 會略過它，圖像與其他功能不受影響。
- 柳溪堡壘原版以新版來源重建後與現有圖像完全相同，不需更新；42 號地堡本次上游更新未改動地圖圖資。
- 更新後請重新啟動遊戲，載入新版圖像與道路資料。
- 本次在全地圖多人組合（97 張地圖同時載入）實機驗證：康斯鎮 37 條補充道路都能顯示、搜尋（繁中路名正確），穿過康斯鎮的 KY-60 導航從原本繞 15,068 格縮短為 2,224 格，卡姆登郡 3 處接線後的街道都能導航到達。

## [42.20.4-0.10.3] - 2026-09-26

### 更新

- **柳溪堡壘 2026 圖像更新**：依原地圖 2026-09-25 最新地表與材質資料重新產生小地圖圖像；範圍與名稱維持不變。

### 備註

- 柳溪堡壘原版以新版來源重建後與現有圖像完全相同，不需更新。
- 更新後請重新啟動遊戲，載入新版圖像。
- 本次完成離線掛載與圖像比對；未新增遊戲內或多人組合驗收。

## [42.20.4-0.10.2] - 2026-09-25

### 更新

- **同步 3 張地圖的新版圖像**：提基鎮、小鎮區與柳溪堡壘 2026 依原地圖最新地表與材質資料重新產生小地圖圖像；範圍、名稱與街名翻譯維持不變。

### 備註

- 柳溪堡壘原版以新版來源重建後與現有圖像完全相同，不需更新；楊湖鎮本次上游更新未改動地圖圖資。
- 更新後請重新啟動遊戲，載入新版圖像。
- 本次完成離線掛載與圖像比對；未新增遊戲內或多人組合驗收。

## [42.20.4-0.10.1] - 2026-09-22

### 變更

- **移除肯塔基中央莊園（翻新）的小地圖支援**：原地圖再次無法從 Workshop 公開存取，收錄調整為 **78 個地圖 MOD／101 張地圖**。本包不會刪除原地圖或玩家存檔。

### 更新

- **艾德汽車回收場圖像更新**：依原地圖最新地表資料重新產生小地圖圖像，範圍與街名翻譯維持不變。

### 修正

- **補齊提基鎮 4 個路名的繁中、簡中與日文對照**：163 號公路、河步道、河畔路及馬車小徑路不再缺譯；保留最新版仍存在的老磨坊路。街名對照增至 **16 組資料／364 個名稱**，不更動道路位置。

### 備註

- 更新後請重新啟動遊戲，載入新版圖像與街名翻譯。
- 本次完成離線掛載、翻譯與圖像比對；未新增遊戲內或多人組合驗收。

## [42.20.4-0.10.0] - 2026-09-22

### 新增

- **狐步軍事倉庫（Foxtrot Warehouse）**：新增小地圖圖像與四語名稱。地塊與亞特蘭大完全重疊，請二選一。
- **阿特拉斯地下複合設施（Atlas Underground Complex）**：新增地表頂視圖與四語名稱；不提供地下樓層平面圖，亦不保證與同區其他地圖共用相容。
- 收錄增至 **79 個地圖 MOD／102 張地圖**；兩張新增圖都沒有上游街名資料，不因此新增導航路網。

### 更新

- **材質更新後重建 10 張地圖圖像**：唐人街擴張區、雛菊郡、巡之丘市、貓又嶺、日落湖鎮、VaultTec 四張圖與楊湖鎮。
- **同步既有地圖新版圖像**：SecretZ 全部 15 個據點、柳溪堡壘兩版、濱水堡壘、班寧堡及提基鎮。
- **肯塔基中央莊園維持支援**：確認原地圖已恢復上架，依新版重新產生圖像並恢復更新追蹤。

### 備註

- 已完成離線掛載與圖像檢查；不宣稱新增遊戲內或多人組合驗收。原地圖未提供的材質與資料問題不由本包修復。

## [42.20.4-0.9.0] - 2026-09-10

### 變更

- **街名翻譯改為只提供名稱對照**：不再附帶另一份道路座標，地圖作者更新道路後，各語系都直接使用目前安裝的原始道路。**需要主 MOD 0.27.0 或更新版本**，兩包請一起更新並重啟遊戲。
- **原名與譯名的街道搜尋指向同一個地點**：兩邊都改用即時道路位置；未收錄的新街名保持原名，不影響道路載入。
- **道路修正改走與語系無關的資料**：恢復雛菊郡 44 條已知輪廓道路的中心線，各語系一致；原始幾何或路寬與收錄時不符就跳過該筆修正，不盲套舊座標。
- **馬爾德勞 1993 的重複路名只抑制顯示、不刪路**：913 筆完整道路複本列為候選，只在同張地圖已載入可用的參照、且幾何精確符合時才隱藏重複顯示，導航道路完整保留；參照尚未載入或不確定的重疊仍會保留兩個名稱。

### 備註

- 本包只提供名稱與已核准的道路修正：沒有道路資料的地圖不會因此獲得導航路網，官方路網與未核准的錯路維持原樣。
- 路口相接處等部分重疊仍可能看到兩個路名；離線的道路資料與路線驗證不等於遊戲內完整駕駛驗收。

## [42.20.4-0.8.0] - 2026-09-03

### 新增

- **唐人街**（Chinatown B42 version）：先前只收錄「唐人街擴張區」，但那兩者其實是
  **同區重疊的兩張獨立地圖**、互不依賴——只裝本體的玩家一直沒有小地圖，而本體的訂閱數
  是擴張區的 1.8 倍。本版補上：裝哪一張就顯示哪一張，兩張都裝也各自顯示。
- **貓又嶺**（Nekomata Ridge，玩家申請）：以動漫展會場為主題的大型市鎮，橫跨 6×4 個
  地圖格。
- **玩家申請的另外 6 張地圖**（Steam 討論區 8/14 許願）：
  - **楓木林鎮**（Maplewood）——本批訂閱數最高的一張；路名同步提供繁中／簡中／日文
  - **特雷萊 4x4**（Kardinal 移植版）——本批最大，橫跨 6×6 個地圖格
  - **日落湖鎮**（Sunset Lake Town）
  - **日落塔**（Sunset Tower）——West Point 附近的 17 層住宅樓，申請者特別指名優先
  - **鏽堡鎮**（RustBury）
  - **獵人基地**（Hunter's Base）——完整版與小型版各一張圖，裝哪版顯示哪版
- 累計 **77 個地圖 MOD／100 張地圖**；路名翻譯累計 **16 張地圖、360 條**。

### 修正

- **唐人街擴張區的框線不再出現在沒有載入它的伺服器上**：多人伺服器只載入唐人街本體時，
  擴張區的範圍框線原本仍會畫出來（圖像本身沒有，只有框）。三個唐人街條目現在都改為
  「該地圖資料夾確實載入才顯示」。

### 更新

- **柳溪堡壘圖像更新**：原作者在 8/28 更新了城鎮內容與 MOD 自帶素材，**柳溪堡壘**與
  **柳溪堡壘 2026**（重製版）兩張圖都依最新版重新產生。範圍框線不變，裝哪一版就顯示
  哪一版的圖。

### 備註

- 已在 Project Zomboid **42.20.4** 上核對：本體這次更新沒有變動世界圖資，其餘收錄地圖
  的圖像無須重新產生。
- **提基鎮＆發電廠**與**楊湖鎮**的上游更新只動了腳本／物品設定，圖像不受影響。

## [42.20.3-0.7.0] - 2026-08-26

### 新增

- **MOD 地圖街名多語化**（繁體中文／簡體中文／日文）：小地圖與世界地圖上，收錄地圖的
  **路名**不再只有英文原文。玩家回報「雛菊郡的道路還是顯示英文」（2026-08-25）後全面清查，
  一次涵蓋 **15 張有路名資料的地圖、355 條路名**：提基鎮、安瑞斯鎮、渡鴉溪（本體與 Kardinal
  移植版各自一套）、雛菊郡、坎登郡、西點擴張、綠港、小鎮、狂鋼、黑迷宮、艾德汽車回收場、
  三葉湖、目黑丘、馬爾德勞 1993 重製版。
  - 與官方地圖同名的路（如 `Main St`、`KY-60`、`Fiddler's Trail`）直接沿用官方譯名，
    確保跨地圖用詞一致。
  - 英文與其他語言維持地圖作者原本的英文路名，不受影響。
  - **需要主 MOD 0.21.0 或更新版本**；舊版主 MOD 會自動忽略本功能（顯示英文，不會出錯）。
- **地圖搜尋（尋）同步支援翻譯後的路名**：中文／日文路名可直接搜（引擎索引即譯名）；
  英文原名也搜得到——街名換成中文後引擎索引只剩譯名，本版另烘焙一份 MOD 地圖英文原名表
  （417 條，含座標）補回，兩邊互補、同一條街不會重複列出。
- **修正部分地圖的路名重複顯示成上下兩行**：有些地圖作者把街道畫成矩形輪廓（雛菊郡 44 條
  全是），而寬度本來就由另一個欄位決定，等於重複；遊戲沿著矩形的上下兩邊各畫一次路名。
  本版在生成時自動把這類輪廓壓成中心線，路名只顯示一次，街道粗細與導航路線都不受影響。
- 街名資料的上游追蹤：地圖作者改動路名時，追蹤器會提示「街名翻譯需更新」。

### 備註

- **浣熊市等地圖仍然沒有路名**：那些地圖的作者本來就沒有製作路名資料（不是翻譯缺漏），
  補做等於替作者重畫路網，不在本包範圍。
- **只翻譯地圖作者自己畫的路**：部分地圖的路名檔裡混著官方地圖的路——有的整條照抄
  （SecretZ 的檢查站據點全部如此）、有的把官方的路重畫一遍換個寫法（`Pony Trot Rd`
  對上官方 `Pony Trot Road`）、也有直接蓋在官方路上換個名字（雛菊郡把官方浣熊路的
  路段改名為常春藤路、草甸道等 6 條）。這些路的中文本來就由本體漢化提供，本包再翻
  一次會兩份中文疊在同一條路上。本版逐條比對官方路網後只翻譯作者真正新增的路：
  馬爾德勞 1993 重製版 1,092 條裡只取獨有的 52 條，雛菊郡剔除 6 條，SecretZ 的 6 處
  據點因為整份都是官方路網複本而不再列入。重疊的部分交還官方漢化顯示。
- **路口相接處仍可能看到兩個路名**：只有一小段壓在官方路上的新增路（例如 30 square
  的路口）仍會兩份都畫。要全部消除得改動官方路網、會影響車輛導航路線，本包不介入。

## [42.20.3-0.6.0] - 2026-08-25

### 新增

- **柳溪堡壘 2026**（Willowbrook Bastion! 2026）：原作者在同一個 Workshop 項目裡推出的
  重製版城鎮，與原版**二選一**（同時啟用會互相衝突）；範圍與原版相同，裝哪一版就顯示
  哪一版的圖。累計 **69 個地圖 MOD／91 張地圖**。

### 更新

- **提基鎮＆發電廠**（Tikitown）**重渲**：上游 8/18、8/20、8/23 三度更新地圖圖資，配套
  材質包也在 8/20 更新；小地圖圖像已同步至最新內容，地圖範圍未變。
- **柳溪堡壘**（Willowbrook Bastion）**重渲**：上游更新了地圖自帶材質，圖像已跟著重新
  渲染；地圖範圍未變，框線與名稱維持原樣。
- 遊戲本體 42.20.3 更新經逐檔核對未動世界圖資與材質，其餘地圖無須重渲，現有圖像即為最新。

> 技術要點：座標驗證改以上游 lotheader 檔名的 cell min/max 直接量測——渲染工具的
> `--region` 由註冊 bounds 反推，輸出 bounds 必然等於註冊值，拿它「驗證」bounds 是循環
> 論證；只有 lotheader 能獨立證明範圍沒變（兩張圖實測值與註冊表、追蹤器基準三方一致）。
> 2026 版刻意不做成同 zip 的 ID alias（Chinatown 式互斥變體處理）：兩者 59 個 cell 檔有
> 50 個內容不同、作者描述由 2x2 改為 3x2，渲出的兩顆 zip 24 張影像分片全數不同，共用
> 會讓啟用重製版的玩家看到舊城鎮的圖；各自一顆 zip、各自 nameKey，bounds 恰好相同。
> 本體免重渲的判定＝遊戲安裝目錄 50047 個檔案中僅主程式 jar 變動，世界圖資 17325 檔
> 與材質包 26 檔皆 0 變動（追蹤器只比 buildid，動到什麼要自己查）。新增地圖依賴
> Roccos_Tiles，材質包追蹤表已重掃（16 個材質包、覆蓋 22 張地圖）。

## [42.20.0-0.5.1] - 2026-08-13

### 更新

- **提基鎮＆發電廠**（Tikitown）**重渲**：上游 8/12 更新地圖圖資，小地圖圖像已同步
  至最新內容；地圖範圍未變，框線與名稱維持原樣。
- **汐汐的靜謐小屋**（Xixi's Serene Cottage）**重渲**：上游 8/12 同時更新地圖圖資與
  自帶材質，小地圖圖像已同步；地圖範圍未變。
- **浣熊市**（RaccoonCity）本次上游更新僅動腳本等非圖資內容，經複核確認無須重渲，
  現有圖像即為最新。

> 技術要點：三張圖來自上游追蹤器 issue #1–#3，已逐一處置。Tikitown 的材質包
> tikitown_tiles（Drazion's Tilepack 3046728955）與地圖本體是同一時間戳配套更新，
> 而追蹤器只監看收藏內的地圖 MOD、不含 tile pack——直接重渲會拿舊材質渲出錯誤圖磚，
> 故改為先同步 tile pack 再渲染；已清點註冊表中僅 Tikitown 依賴此包，無連帶重渲。
> 三項的圖資 hash 均以本地 steamcmd 新鮮副本獨立重算並與追蹤器基準核對一致；輸出
> bounds 與 Lua 註冊表逐張驗證相符，註冊表與四語翻譯零改動。

## [42.20.0-0.5.0] - 2026-08-11

### 新增

- **9 張新地圖**，累計 **69 個地圖 MOD／90 張地圖**。
- **SecretZ 三個新據點**：西點大橋檢查站、河濱鎮一號／二號檢查站
  （二號與六號檢查站同區域、為作者重建版本，依伺服器實際載入自動擇一顯示）。
- **汐汐的靜謐小屋**（Xixi's Serene Cottage，許願串點播）。
- **VaultTec 四座避難所**（Louisville／Muldraugh／聯絡道路／Rosewood，
  許願串點播；逐據點偵測，未載入的避難所不誤畫）。
- **渡鴉溪（Kardinal 移植版）**（Kardinal Raven Creek B42，商店頁點播）：Kardinal 團隊的
  另一個 B42 移植版，範圍比原版往東南各多兩格 cell，已獨立渲染。與原版渡鴉溪
  **二選一**（兩者地圖資料夾同名，勿同時啟用）——裝哪一版就顯示哪一版的圖。
- 問題回報與新地圖申請新增 **GitHub 表單管道**（商店頁與許願串有連結，
  含地圖支援申請與圖像問題回報兩種表單）。

### 更新

- **全量重渲 90 張 pyramid**：17 個地圖 MOD 上游於 7 月底全量重渲後又有更新，
  本版全部吃到最新內容（其中 Tikitown、SecretZ、Haven Fall 有實際圖資變更）。
- **SecretZ 北方檢查站**：上游地圖向北擴張一格 cell，範圍框線與圖像已同步擴展。
- 支援地圖收藏移除兩個已下架項目（美雅鎮、Sector-7——支援已於 0.4.1 移除，
  收藏不再掛訂閱不到的死連結）。

> 技術要點：新增每日上游追蹤器（收藏 watchlist＋圖資 hash 重渲精準判定＋遊戲
> buildid 軸，CI 三 job 權限分離）；rebuild_pyramids 新增 --prefer／--skip-fresh-min
> 並修 require 反斜線前綴解析；安泊戍鎮 mapMod="modid" 查證為上游原樣已加註。

## [42.20.0-0.4.1] - 2026-07-29

### 更新

- **遊戲 42.20 全量重渲 81 張 pyramid（收錄全數）**：42.20 更新了主世界 950 個 cell
  （Muldraugh／Rosewood／Riverside／West Point 城區），MOD 未覆蓋的 cell 會
  透出 vanilla 基底——71 張與更新區有交集；一併吃到渲染工具 42.20 巨樹修正
  （JumboTreesBigs2x 補載＋JUMBOXL/XXL anchor）與 Tiles2x 重打包。全部輸出
  bounds 與 Lua 註冊表逐張驗證一致，註冊表零改動。
- 0.4.0 備忘的 **Frogtown／HavenFall** 亦已重渲。
- **移除 3 張已下架地圖的支援**（Workshop 原項目已下架，無法再重渲且下架項
  會造成伺服器安裝問題）：Meiya'sTown、Sector-7 Breach、Sector-7 Breach
  Highway——Lua 註冊、四語翻譯、pyramid zip 與收錄清單一併移除，收錄降為
  **66 個地圖 MOD／81 張地圖**。
- 新增 `scripts/rebuild_pyramids.py`：讀 Lua 註冊表批次重渲（workshop 定位
  mod 根目錄、bounds→--region 還原、require= 一層 tile pack 依賴、渲後
  bounds 驗證），支援 `--dry-run`／`--only`。
- 支援版本字樣 42.20.0+（mod.info modversion=42.20.0-0.4.1、versionMin=42.20.0）。

## [42.19.0-0.4.0] - 2026-07-20

### 新增

- 新增 **4 張地圖**（4 個 Workshop 項目，baker 於許願串點播）：海棠鎮
  （`Begonia_Town`）、青蛙鎮（`Frogtown`）、海文弗爾（`HavenFall`）、
  梅肯／陰屍路（`Macon`）；對應四語翻譯 4 組。累計 **68 個地圖 MOD／84 張地圖**。
- 注意：Frogtown 與 Haven Fall 原作者仍在施工（Alpha／部分地圖），
  日後地圖更新時需重渲對應 pyramid。

### 修正

- **SecretZ／NewEllroy+Shadyside 逐圖顯示**（玩家 baker 於許願串回報）：
  這兩個「單一 mod 內含多張地圖」的項目，MP 伺服器可在 `Map=` 只挑部分地圖載入，
  原本只看 mod ID 會把未載入的據點也畫出來。14 個條目（SecretZ 12 據點＋
  New Ellroy＋Shadyside）逐條補上 `mapDir`（主 MOD 新增的選配欄位），
  未載入的地圖不再誤畫；單機與其餘單地圖 MOD 行為不變。需搭配主 MOD 對應版本。

## [42.19.0-0.3.0] - 2026-07-17

### 新增

- 新增 **8 張地圖**（7 個 Workshop 項目）：四葉草湖畔農莊、42 號地堡、綠港、
  新艾爾羅伊＋沙德賽德（同項目雙地圖）、西點橋城、白森嶺、楊湖鎮；
  對應四語翻譯 8 組。累計 **64 個地圖 MOD／80 張地圖**。
- 收藏頁描述新增「載入順序提醒」區（Coryerdon/途安里/四葉草湖畔農莊之作者聲明）。
- link_workshop 的 Map= 安全順序表加入 Clover Lake（作者要求高於 7 號淪陷區公路，
  否則湖心小屋地下室消失）與 Coryerdon（bg300 潛在雷，需在 Greenport 前）。
- 三語描述、收藏頁與許願串新增「支援範圍」分流說明：本包只負責小地圖圖像渲染，
  圖像問題回報本包、地圖 MOD 本身的 BUG 回報原作者。

## [42.19.0-0.2.0] - 2026-07-17

### 新增

- 一口氣新增 **69 張地圖**註冊（54 個 Workshop 項目，含 SecretZ 12 個據點、
  Sector-7／銀杉谷／亞特蘭大的子模組變體、榛果莊園簡樸版），全部由
  pzmap CLI 依 lotheader 佔用 cell 批次渲染（bounds 取自 pyramid.txt，零手算）。
- 對應四語（繁中/簡中/英/日）地圖名稱翻譯 69 組。
- 支援清單同步至 [Steam 收藏 3766382352](https://steamcommunity.com/sharedfiles/filedetails/?id=3766382352)。

### 已知限制

- 少數地圖引用未上架／未安裝的第三方材質包（台北路、特拉帕湖鎮最多），
  或不存在的表名（裸 `roofs_06` 等）——這些在遊戲內同樣不顯示，
  小地圖行為與遊戲一致。（B42.19 新版 ramps／時鐘包缺口已於渲染器端修復，
  全部地圖以修復後版本重渲。）
- White Wolf Ridge（3499861271）已從 Workshop 下架，未收錄。

## [42.19.0-0.1.0] - 2026-07-12

### 新增

- 專案初始版本：主 MOD 的地圖包 addon（`require=MinidoracatMiniMapFor42`），
  經 `MinidoracatMiniMapAPI.registerMaps` 註冊地圖清單。
- 首批三張地圖：Muldraugh 消防局（`beek_muldraugh_firedept`，overlay 型）、
  Estate 39（獨立區域）、唐人街擴張區（`Chinatown Expansion B42 version`，
  含 Less Traffic Jam 互斥變體 alias）。
- 四語（繁中/簡中/英/日）地圖名稱翻譯。
