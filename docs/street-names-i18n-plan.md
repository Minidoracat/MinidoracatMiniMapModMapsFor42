# MOD 地圖街名、獨立道路修正與補充道路

名稱翻譯不再替換整份語系 XML；已確認的道路修正改為另一組與語言無關的 pins；
作者沒放進 `streets.xml` 的路由本包另補（補充道路）。
公開介面的單一來源為 [小地圖 Addon API](../../MinidoracatMiniMapFor42/docs/addon-api.md)。
每張地圖的現況給玩家查的清單在 [道路資料清單](road-data.md)（生成檔）。

## 目標與分工

- 地圖原作者的 `streets.xml` 是來源；翻譯只決定名字，獨立修正決定已核准的幾何調整。
- 本包提供 `street-names/` 名稱對照、`road-repairs/` 修正 pins、`road-supplements/` 補充道路，
  三支生成器各自運作。
- 小地圖本體負責來源核對、顯示副本的暫時套用／還原，以及讓導航使用相同修正。
- 不修改 AutoDrive 控制邏輯；本輪不調整 LangFor42 的原版中文街道來源。

## 資料來源與生成物

`names.json` 的 `names` 為原始街名到 `{ch, cn, jp}` 的對照。鍵保留上游原字串，包含空格；
例如 AnruisiTown 的 `Forest  St` 有兩個空格，不能只保存一個空格的版本。
來源 `workshop_id`、`map_mod`、`map_dir`、hash 等中繼資料用於上游追蹤，不限制執行期道路。
舊 `keep_geometry` 若仍留在歷史來源中，不再參與生成或載入。
`skip_names`（選填）列出上游原名中**刻意不翻**的街，執行期顯示原名；目前只有
Muldraugh 1993 收錄時與官方同名的 877 個路網複本（42.23.0 官方把其中兩段鐵路改名，作者原名照舊）。`verify` 找得到本機上游副本時，要求每個上游
原名都在 `names` 或 `skip_names`，兩邊都沒有就 fail：0.9.0 改用上游原件時，舊版剔除的
29 個路名沒補進字典，就這樣在中日文介面顯示英文。

生成器輸出：

1. `shared/MinidoracatMiniMapModMapsStreetNames.lua`：
   `MinidoracatMiniMapModMapsStreetNames[dataset][原名] = UI鍵`，不含座標與譯文。
2. `shared/Translate/{EN,CH,CN,JP}/UI.json`：名稱譯文；保留其餘既有 UI 鍵。
   EN 與缺譯語言保持原名，三語全缺的街名不建立翻譯鍵。字面 `%` 依 PZ 規則轉為 `%%`。
3. client registry 的 `streetNames` 引用對應 dataset 字典；保留 `mapMod` 與 `mapDir`。

Lua 字串中的非 ASCII 原名以 UTF-8 十進位位元組跳脫，避免 Kahlua 字面量編碼問題。
本包不再 append 主 MOD 的 `MinidoracatMiniMapStreetNames`；MOD 地圖的原名搜尋由即時路網索引提供。

`road-repairs/<dataset>.json` 是另一組顯式核准資料，不從譯名推導：

- `scripts/gen_street_repairs.py` 只編譯 pins，輸出
  `shared/MinidoracatMiniMapModMapsStreetRepairs.lua`；registry 用 `streetRepairs` 引用。
- 每筆保存來源 ID／目錄、0-based 街道 index、原始完整點列及路寬。執行期不符就略過；
  不會在 `gen` 時自動接受上游新座標。
- 現有核准內容：Daisy County 44 條輪廓→中心線；Camden County 3 條斷點接線（gap-bridge，
  原點列不動、只在一端多接最多 4 點、接線 ≤ 48 格並寫明接到同圖哪條街）；
  Raven Creek 1 條移除多餘轉折點（drop-vertex，`dropVertex` 寫明點序、其餘點不動；內點 2026-10-01
  核准，頭尾端點須寫 `trimTo` 且新端點在該街半寬內，2026-10-06 擴充待核准）；
  Camden County 1 條換路寬（width-fix，2026-10-17 核准：點列不動、只寫整數 `replacementWidth`，
  `widthEvidence` 的 road-surfaces 橫截面每個都量到同一總寬、中線穿過且離路面中心 ≤ 1 格；
  需主 MOD 認得 `replacementWidth`，舊主 MOD 略過該筆、照作者路寬）；
  Muldraugh 1993 913 筆完整複本標籤候選。
- 名稱、points 與 width 的來源追蹤可以各自更新；原版道路修補仍由主 MOD 既有 RoadPatches 管理。

## 補充道路（作者沒放進 streets.xml 的路）

作者的 `worldmap.xml`（遊戲 M 鍵地圖畫路用的那份）常有完整道路多邊形，但不能代替導航用的 `streets.xml`。
`scripts/derive_road_supplements.py` 的骨架是候選線，不是整份 `road-supplements/<dataset>.json` 的重建指令。
同一份資料也可能有依原版補回的路段、沿實際路面手繪的接線、避障改線和分隔車道。更新時先比對舊號與退役號，
用實際鋪面核對中線及左右各四分之一路寬、全寬路障，檢查疊圖與雙向導航，不可直接用骨架覆蓋。
`scripts/gen_road_supplements.py` 只編譯：

1. `media/minimap/streets/<dataset>.xml`（同 `streets.xml` 格式，英文原名）。
2. `shared/MinidoracatMiniMapModMapsStreetSupplements.lua`；registry 以 `streetSupplement` 引用。
3. 四語 `UI.json` 的 `UI_MinidoracatMiniMapModMaps_Road_<dataset>_<NN>`。

- 路名格式（2026-09-27 使用者選定）：`Constown Rd 07 (MiniMap)`／`康斯鎮 07 號路（小地圖補）`／
  `康斯镇 07 号路（小地图补）`／`コンスタウン 07号線（ミニマップ補完）`。號碼一經發出就固定，
  重跑推導時幾何重疊的路沿用舊號，消失的號碼記進 `retired` 不再重用。
- 退場：`source.upstream_street_count` 綁定推導當時作者的街道數（沒有檔＝0），主 MOD 數到不同
  就整份停用、改回作者資料；數目相同的內容改動由追蹤器比對 sha256 開 issue。
- `highway=trail`（土徑）預設不推導：路面訊號弱、過不了九成落在路面的證據門檻。
- 補線 `width` 限 1–64 的整數格。座標可含小數；路寬寫小數時遊戲會讀成 5 格，讓窄車道隔欄相接。
- 德克丹的 `alternate.roads` 只收 34–1033 的新線；生成時與 01–33 合成 `dirkerdam-standalone.xml`。
  1034 號（Mauri Ave 檢查站車道）另成 `dirkerdam-map-fix`，掛在 Map Fix 的地圖目錄，沒載 Fix 就不會載入。
  主 MOD 確認世界有載入本體、沒有載入 `alternate.absent_map_dir` 指定的 Fix 目錄才選整份替代檔。
  有載入 Fix 或舊主 MOD 只讀 `dirkerdam.xml` 的 01–33。兩檔不可同掛，既有路號沿用同一組譯名。
- 各圖目前的道路、來源及補線數量見[道路資料清單](road-data.md)。

## 來源辨識

以 `mapDir` 找候選，再依啟用 `mapMod` 選唯一字典。Raven Creek 的兩個移植版共用目錄名，
必須分別提供字典；兩版同時命中則保留原名，不按註冊順序任選。真正 alias 可引用同一張字典。
未知來源或未知街名（包含第三方已改過而無法辨認的名稱）保持原樣，不做譯名反查猜測。

## 引擎流程

```text
原作者 streets.xml
    ↓ 原生載入
分別查名稱對照與符合原始幾何的修正 pins
    ↓ 顯示窗口暫時套用名稱／修正／安全的重複顯示抑制
原生 combine 建立獨立顯示副本，之後還原 raw
    ├─ 玩家地圖顯示修正結果與譯名
    └─ 導航讀 raw，再套同一份幾何修正；搜尋共用修正後錨點
```

主要實作為主 MOD `_StreetData.lua`（載入協調）與 `_StreetRepairs.lua`（獨立修正）：

- `WorldMap.addStreetData` 同步把來源 `splitStreets` 複製到地圖的 `combinedStreets`
  （`WorldMap.java:193-218`、`WorldMapStreets.java:419-431`）。單改 raw 名稱不會改既有顯示副本。
- 一次性、未加入 UIManager 的 `UIWorldMap` 取得 raw 來源；以原生 `setPoint`／
  `addPoint`／`removePoint` 與 `setUntranslatedText`、`clipToObscuredCells` 暫時準備副本，
  不用會通知 dirty 的 editor setter。原 loader 結束後還原 raw 原名與點列，再 clip。
  42.21 起 raw 名稱是 untranslated（`WorldMapStreet.java:178-188`）：原名一律讀
  `getUntranslatedText()`；`getTranslatedText()` 會經 `Translator.getText`，debug 開
  translationPrefix 時還會加 `!`／`*` 前綴，不能當原名。
- replacement 共用 preflight 限制為有效、非零長度、float32 可精確表示且至多 383 點；
  不能讓 Java 寫入量化後無法還原，也不能讓顯示與 Nav 單側接受超大點列。
- 巢狀新 map 載入會暫停外層 owned 修改，內層依自己的參照狀態重新判斷，結束再恢復外層；
  不能讓有參照的外層 mask 借到沒有參照的內層，或把暫存譯名再翻一次。
- 最後只清一次性 scratch 解除 listener，並丟棄它；絕不清玩家地圖。scratch 的死 lookup
  不再被使用，因此不會踩到 `WorldMapStreets.clear` 不清 lookup 的玩家地圖幽靈問題。
- 已有該來源的玩家地圖不重建；第三方提前載入、繞過／覆寫 loader 仍可能影響顯示。
- raw 原名用於鐵路辨識；搜尋同時匹配原名與譯名，兩者使用同一個即時道路錨點。

這是載入時的名稱處理，不是檔案熱更新。更新 XML／MOD 後應完整重啟遊戲。

## 取捨與邊界

翻譯不負責修路，必要的舊修正則獨立保留：

- Daisy County 44 條已確認的細長輪廓使用固定原始幾何 pins 改成中心線，所有語系一致。
- Muldraugh 1993 的 913 筆 exact-copy 僅是候選：同張 map 必須已載入幾何／路寬相同的
  canonical 或 carrier，且參照不被地圖優先序遮蔽，才抑制重複顯示。
- 不以空名稱留下可被 hover 選中的空框；在顯示窗口暫縮為兩重合點，native Clipper 不產生
  這個重複副本，隨即還原 raw。導航保留這條路，不用刪路藏字。
- 不同名字且該區由原 MOD 地圖勝出時，保留該 MOD 的名稱。原版尚未載入時也保留，
  不預測未來載入、不反向修改較晚加入的原版資料；部分 EN 同名疊繪仍可能存在。
- 舊 near、60% overlay、oob 剔除不搬回；19 筆只有 full-cover 的標籤候選也已撤回，
  因為幾何覆蓋不證明另一個標籤真的可用。部分重疊與未核准錯路維持來源行為。
- 舊版剔除的路已補回翻譯。官方街道依地圖優先序被 MOD 地圖裁掉時（例如搭 LangFor42），
  雛菊郡範圍只剩雛菊郡自己的路名（2026-10-02 `daisy-names-mp` 遊戲內截圖）。玩家截圖的
  「浣熊路／Meadow Way」交錯，三個中文字串都與統一漢化（B42Trans_CN）自帶的
  `Riverside, KY/streets.xml` 一致，推測是那份整包中文街道不受 MOD 地圖裁切（未在遊戲內重現）。
  與官方同名或只差縮寫的沿用 LangFor42 譯名；Muldraugh 1993 與 SecretZ 的同名複本仍顯示原名。
- 沒有 `streets.xml` 的地圖也可能有補充道路。各地圖從 01 編號，最少兩位，超過 99、999 繼續編到 100、1000，最高 9999；
  公共道路只通到園區、基地與私人院落入口，不包含內部車道。
- Tikitown 的本機多人初始化阻礙與名稱處理無關；離線道路測試不等於伺服器成功啟動或實機駕駛驗收。

## 維護與驗證

```sh
python scripts/gen_streets_i18n.py gen
python scripts/gen_streets_i18n.py verify
python scripts/gen_streets_i18n.py --selftest
python scripts/gen_street_repairs.py gen
python scripts/gen_street_repairs.py verify
python scripts/gen_street_repairs.py --selftest
uv run scripts/verify_mod.py
```

`gen` 不要求已安裝上游副本：名稱資料可獨立生成。若找到上游，`gen` 會非阻擋地提示未收錄原名，
`verify` 則直接擋（`skip_names` 例外）；
`--update-hash` 可更新來源追蹤中繼資料。`map_tracker.py road-scan` 與每日追蹤器獨立追蹤上游
道路資料變更（`tracker-state/road_status.json`），不要把街名更新誤判成圖片必須重渲。

主 MOD 的 `test_street_names.lua` 驗來源分離、幾何保留、缺譯、第三方改名、例外還原與重入；
`test_nav_kick.lua` 比較原名／譯名下的路線與鐵路排除；`test_search_logic.lua` 驗雙語共用錨點。
`test_street_repairs.lua` 驗共同幾何、upstream 漂移、reference 缺席／被裁、重入、
float32／native buffer 邊界與 byIndex 去重。真實 42.20.4 jar＋Clipper＋Kahlua 另驗：
Daisy 四語 44 條中線與同一路線；Muldraugh 1993 在參照已載的條件下抑制 913 個副本但
保留全部 1092 raw 街道；內層無參照保留自己的顯示；native MapFiles 將參照裁光時不誤藏。
這些是原生資料與路線冒煙，不代表已完成遊戲字型排版或實際駕駛驗收。

## 譯名慣例

沿用既有譯文，不因這次機制切換重譯：St→街、Road→路、Lane→巷、Ave/Dr/Blvd→大道、
Way→道（避免與 Road 撞名）；與官方同名者優先沿用既定譯名。日文片假名專名使用片假名後綴，
漢字／和語專名用漢字後綴。不同原名的譯文應避免造成不必要的同名歧義。
