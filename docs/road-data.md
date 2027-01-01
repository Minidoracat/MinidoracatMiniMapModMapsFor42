<!-- 生成檔，請勿手改。重新生成：uv run scripts/map_tracker.py road-scan --prefer <steamcmd content 根> --write --only <該圖 Workshop ID>（每日追蹤器也會在作者更新後自動更新） -->

# 道路資料清單（Road data）

地圖作者會在地圖 MOD 內附上道路資料（`streets.xml`）。小地圖的這些功能都靠它：

- 地圖上的**路名**顯示與滑鼠移上去的**路名提示**
- **路名搜尋**
- **導航**與**自動駕駛**的路網

作者沒有附道路資料時，仍可搜尋本包補上的編號道路並導航。同圖不同版本分開列出補線，統計只算一張；園區、基地與私人院落原則上只補到入口。

## 圖例（Legend）

| 標示 | 意思 |
|------|------|
| ✅ N 條 | 作者附有道路資料，共 N 條街（Author provides N streets） |
| ❌ 無 | 作者沒有附道路資料（No road data from the author） |
| ❔ 未確認 | 尚未取得作者目前版本的資料（Not checked yet） |
| — | 本包沒有這項資料（None） |

- **路名翻譯**：作者原本的英文路名，本包提供繁中／簡中／日文翻譯（英文與其他語言維持原名）。
- **本包修正**：作者道路資料有問題的地方，本包另外修正；作者改版後對不上的修正會自動略過。
- **本包補充道路**：作者沒放進道路資料的路，本包補上並標明「小地圖補」；作者街道數改變時，該圖的補充道路自動停用。

## 統計（Summary）

- 收錄地圖（Maps）：**155** 張
- 作者附道路資料（Author road data）：**38** 張；沒有 **117** 張
- 本包路名翻譯（Translated names）：**27** 張
- 本包道路修正（Fixes）：**18** 張
- 本包補充道路（Added roads）：**113** 張

## 本包補過道路資料的地圖（Maps we fixed or extended）

- **馬爾德勞消防局（Muldraugh Fire Dept）**
  - 補充道路 4 條，可搜尋 `馬爾德勞消防局 01 號路（小地圖補）`～`馬爾德勞消防局 04 號路（小地圖補）`（英文 `Muldraugh Fire Dept Rd 01 (MiniMap)`～`Muldraugh Fire Dept Rd 04 (MiniMap)`）
- **Estate 39 莊園（Estate 39）**
  - 補充道路 1 條，可搜尋 `Estate 39 莊園 01 號路（小地圖補）`（英文 `Estate 39 Rd 01 (MiniMap)`）
- **唐人街擴張區（Chinatown Expansion）**
  - 補充道路 12 條，可搜尋 `唐人街擴張區 01 號路（小地圖補）`～`唐人街擴張區 12 號路（小地圖補）`（英文 `Chinatown Expansion Rd 01 (MiniMap)`～`Chinatown Expansion Rd 12 (MiniMap)`）
- **唐人街（Chinatown）**
  - 補充道路 54 條，可搜尋 `唐人街 01 號路（小地圖補）`～`唐人街 54 號路（小地圖補）`（英文 `Chinatown Rd 01 (MiniMap)`～`Chinatown Rd 54 (MiniMap)`）
- **安瑞斯鎮（軍事堡壘）（AnruisiTown (Military Bastion)）**
  - 封路或錯位路段 1 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 3 條，可搜尋 `安瑞斯鎮（軍事堡壘） 01 號路（小地圖補）`～`安瑞斯鎮（軍事堡壘） 03 號路（小地圖補）`（英文 `AnruisiTown (Military Bastion) Rd 01 (MiniMap)`～`AnruisiTown (Military Bastion) Rd 03 (MiniMap)`）
- **淺草湖畔小鎮（Asakusa Lake Town）**
  - 補充道路 5 條，可搜尋 `淺草湖畔小鎮 01 號路（小地圖補）`～`淺草湖畔小鎮 05 號路（小地圖補）`（英文 `Asakusa Lake Town Rd 01 (MiniMap)`～`Asakusa Lake Town Rd 05 (MiniMap)`）
- **灰木鎮（Ashenwood）**
  - 補充道路 25 條，可搜尋 `灰木鎮 01 號路（小地圖補）`～`灰木鎮 25 號路（小地圖補）`（英文 `Ashenwood Rd 01 (MiniMap)`～`Ashenwood Rd 25 (MiniMap)`）
- **亞特蘭大安全區（華人社區）（Atlanta Safe Zone）**
  - 補充道路 5 條，可搜尋 `亞特蘭大安全區（華人社區） 01 號路（小地圖補）`～`亞特蘭大安全區（華人社區） 05 號路（小地圖補）`（英文 `Atlanta Safe Zone Rd 01 (MiniMap)`～`Atlanta Safe Zone Rd 05 (MiniMap)`）
- **亞特蘭大大廈生存（Atlanta Tower Survival）**
  - 補充道路 10 條，可搜尋 `亞特蘭大大廈生存 01 號路（小地圖補）`～`亞特蘭大大廈生存 10 號路（小地圖補）`（英文 `Atlanta Tower Survival Rd 01 (MiniMap)`～`Atlanta Tower Survival Rd 10 (MiniMap)`）
- **亞特蘭大（Atlanta）**
  - 補充道路 621 條，可搜尋 `亞特蘭大 01 號路（小地圖補）`～`亞特蘭大 621 號路（小地圖補）`（英文 `Atlanta Rd 01 (MiniMap)`～`Atlanta Rd 621 (MiniMap)`）
- **大熊湖（Big Bear Lake）**
  - 斷點接線 6 處：作者的路停在路口前，導航／自動駕駛到不了；接回路網後可以走
  - 路寬校正 2 條：作者標的路寬和實際路面不符（例如有分隔島的林蔭大道只標一條車道，或標得比路面寬），自動駕駛的靠右位置會落到分隔島或路邊；改成實際路面寬後靠右行駛落在車道上
  - 道路中線平移到路面中心 1 條：作者畫的道路中線偏到路邊（甚至畫在路外），路寬也標得比路面寬，自動駕駛靠右行駛時車身會壓出路面、擦路邊；把線逐點平移到實際路面中心並改成實際路寬後，靠右落在車道上
  - 分隔路拆成兩條車道線 1 條：作者把有中央分隔帶的路只畫一條中線、線落在分隔帶上或其中一側車道上；改成兩側車道各一條線（對向車道由本包補充道路提供），自動駕駛不再沿分隔帶的樹走、也不再壓到對向車道
  - 補充道路 12 條，可搜尋 `大熊湖 01 號路（小地圖補）`～`大熊湖 12 號路（小地圖補）`（英文 `Big Bear Lake Rd 01 (MiniMap)`～`Big Bear Lake Rd 12 (MiniMap)`）
- **黑松郡（Blackpine County）**
  - 補充道路 4 條，可搜尋 `黑松郡 01 號路（小地圖補）`～`黑松郡 04 號路（小地圖補）`（英文 `Blackpine County Rd 01 (MiniMap)`～`Blackpine County Rd 04 (MiniMap)`）
- **卡姆登郡（Camden County）**
  - 斷點接線 3 處：作者的路停在路口前，導航／自動駕駛到不了；接回路網後可以走
  - 路寬校正 1 條：作者標的路寬和實際路面不符（例如有分隔島的林蔭大道只標一條車道，或標得比路面寬），自動駕駛的靠右位置會落到分隔島或路邊；改成實際路面寬後靠右行駛落在車道上
  - 補充道路 4 條，可搜尋 `卡姆登郡 01 號路（小地圖補）`～`卡姆登郡 04 號路（小地圖補）`（英文 `Camden County Rd 01 (MiniMap)`～`Camden County Rd 04 (MiniMap)`）
- **銀杉谷 2.0－公路（Cathaya Valley 2.0 Highway）**
  - 補充道路 4 條，可搜尋 `銀杉谷 2.0－公路 01 號路（小地圖補）`～`銀杉谷 2.0－公路 04 號路（小地圖補）`（英文 `Cathaya Valley 2.0 Highway Rd 01 (MiniMap)`～`Cathaya Valley 2.0 Highway Rd 04 (MiniMap)`）
- **銀杉谷 2.0（Cathaya Valley 2.0）**
  - 補充道路 13 條，可搜尋 `銀杉谷 2.0 01 號路（小地圖補）`～`銀杉谷 2.0 13 號路（小地圖補）`（英文 `Cathaya Valley 2.0 Rd 01 (MiniMap)`～`Cathaya Valley 2.0 Rd 13 (MiniMap)`）
- **康斯鎮（Constown, KY）**
  - 補充道路 38 條，可搜尋 `康斯鎮 01 號路（小地圖補）`～`康斯鎮 38 號路（小地圖補）`（英文 `Constown Rd 01 (MiniMap)`～`Constown Rd 38 (MiniMap)`）
- **科里爾登（Coryerdon）**
  - 補充道路 95 條，可搜尋 `科里爾登 01 號路（小地圖補）`～`科里爾登 95 號路（小地圖補）`（英文 `Coryerdon Rd 01 (MiniMap)`～`Coryerdon Rd 95 (MiniMap)`）
- **科里爾登（2026 移植版）（Coryerdon (2026 port)）**
  - 補充道路 103 條，可搜尋 `科里爾登 01 號路（小地圖補）`～`科里爾登 103 號路（小地圖補）`（英文 `Coryerdon Rd 01 (MiniMap)`～`Coryerdon Rd 103 (MiniMap)`）
- **科里爾登（42.22 移植版）（Coryerdon (42.22 port)）**
  - 補充道路 95 條，可搜尋 `科里爾登 01 號路（小地圖補）`～`科里爾登 95 號路（小地圖補）`（英文 `Coryerdon Rd 01 (MiniMap)`～`Coryerdon Rd 95 (MiniMap)`）
- **雛菊郡（Daisy County）**
  - 輪廓道路改中心線 37 條：作者把路畫成外框，路名會上下各顯示一次；改成中心線後顯示與導航都正常
  - 封路或錯位路段 7 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 4 條，可搜尋 `雛菊郡 01 號路（小地圖補）`～`雛菊郡 04 號路（小地圖補）`（英文 `Daisy County Rd 01 (MiniMap)`～`Daisy County Rd 04 (MiniMap)`）
- **拂曉鎮（Dawn Town）**
  - 補充道路 1 條，可搜尋 `拂曉鎮 01 號路（小地圖補）`（英文 `Dawn Town Rd 01 (MiniMap)`）
- **德克丹（Dirkerdam）**
  - 移除多餘轉折點 3 處：作者的路在路口旁多畫了轉折點或尾巴，導航會把路線拉到隔壁路上或走成 Z 字而偏離路面；拿掉這些點後沿實際路面走
  - 路寬校正 66 條：作者標的路寬和實際路面不符（例如有分隔島的林蔭大道只標一條車道，或標得比路面寬），自動駕駛的靠右位置會落到分隔島或路邊；改成實際路面寬後靠右行駛落在車道上
  - 道路中線平移到路面中心 3 條：作者畫的道路中線偏到路邊（甚至畫在路外），路寬也標得比路面寬，自動駕駛靠右行駛時車身會壓出路面、擦路邊；把線逐點平移到實際路面中心並改成實際路寬後，靠右落在車道上
  - 分隔路拆成兩條車道線 5 條：作者把有中央分隔帶的路只畫一條中線、線落在分隔帶上或其中一側車道上；改成兩側車道各一條線（對向車道由本包補充道路提供），自動駕駛不再沿分隔帶的樹走、也不再壓到對向車道
  - 穿過圍籬的路口斷開 3 處：作者的路尾穿過圍籬接到隔壁路，導航以為相通、實際過不去；把路尾退回圍籬前，導航改走真正的路口
  - 穿過分隔圍籬的路段從導航拿掉 2 處：作者的路直直穿過另一條路的中央分隔圍籬，導航把它當成可以穿越的路口；地圖照原樣畫，導航不再從圍籬穿過去（需要主 MOD 新版）
  - 隔著圍籬／分隔帶的兩條路不連 1 條：兩條路在地圖上交叉或碰在一起，中間其實隔著圍籬或種樹的分隔帶；地圖照原樣畫，導航不再把它們當成路口（需要主 MOD 新版）
  - 封路或錯位路段 12 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - `DirkerdamIntegratedB42`：補充道路 33 條，可搜尋 `德克丹 01 號路（小地圖補）`～`德克丹 33 號路（小地圖補）`（英文 `Dirkerdam Rd 01 (MiniMap)`～`Dirkerdam Rd 33 (MiniMap)`）
  - `DirkerdamIntegratedB42`：世界沒有載入 `Dirkerdam Integrated B42 Fix` 時，改用獨立的完整補線 1033 條（上一行的 33 條之外再補 1000 條），可搜尋 `德克丹 01 號路（小地圖補）`～`德克丹 1033 號路（小地圖補）`（英文 `Dirkerdam Rd 01 (MiniMap)`～`Dirkerdam Rd 1033 (MiniMap)`）
  - `DirkerdamMapFix`：補充道路 1 條，可搜尋 `德克丹 1034 號路（小地圖補）`（英文 `Dirkerdam Rd 1034 (MiniMap)`）
- **多多市（DuoDuo City）**
  - 補充道路 643 條，可搜尋 `多多市 01 號路（小地圖補）`～`多多市 643 號路（小地圖補）`（英文 `DuoDuo City Rd 01 (MiniMap)`～`DuoDuo City Rd 643 (MiniMap)`）
- **迴音河軍事基地（EchoCreek Military Base）**
  - 補充道路 1 條，可搜尋 `迴音河軍事基地 01 號路（小地圖補）`（英文 `EchoCreek Military Base Rd 01 (MiniMap)`）
- **艾莉卡家具店（Erika's Furniture Store）**
  - 補充道路 2 條，可搜尋 `艾莉卡家具店 01 號路（小地圖補）`～`艾莉卡家具店 02 號路（小地圖補）`（英文 `Erika's Furniture Store Rd 01 (MiniMap)`～`Erika's Furniture Store Rd 02 (MiniMap)`）
- **陰屍路監獄（The Walking Dead Prison）**
  - 補充道路 2 條，可搜尋 `陰屍路監獄 01 號路（小地圖補）`～`陰屍路監獄 02 號路（小地圖補）`（英文 `The Walking Dead Prison Rd 01 (MiniMap)`～`The Walking Dead Prison Rd 02 (MiniMap)`）
- **狐步軍事倉庫（Foxtrot Warehouse）**
  - 補充道路 1 條，可搜尋 `狐步軍事倉庫 01 號路（小地圖補）`（英文 `Foxtrot Warehouse Rd 01 (MiniMap)`）
- **翠湖堡（Fort JadeLake）**
  - 補充道路 1 條，可搜尋 `翠湖堡 01 號路（小地圖補）`（英文 `Fort JadeLake Rd 01 (MiniMap)`）
- **濱水堡壘（Fort Waterfront）**
  - 補充道路 1 條，可搜尋 `濱水堡壘 01 號路（小地圖補）`（英文 `Fort Waterfront Rd 01 (MiniMap)`）
- **布恩斯伯勒堡（Fort Boonesborough）**
  - 補充道路 1 條，可搜尋 `布恩斯伯勒堡 01 號路（小地圖補）`（英文 `Fort Boonesborough Rd 01 (MiniMap)`）
- **葡萄籽鎮（Grapeseed）**
  - 補充道路 98 條，可搜尋 `葡萄籽鎮 01 號路（小地圖補）`～`葡萄籽鎮 98 號路（小地圖補）`（英文 `Grapeseed Rd 01 (MiniMap)`～`Grapeseed Rd 98 (MiniMap)`）
- **綠葉鎮（Greenleaf）**
  - 補充道路 14 條，可搜尋 `綠葉鎮 01 號路（小地圖補）`～`綠葉鎮 14 號路（小地圖補）`（英文 `Greenleaf Rd 01 (MiniMap)`～`Greenleaf Rd 14 (MiniMap)`）
- **獵人基地（Hunter's Base）**
  - 補充道路 1 條，可搜尋 `獵人基地 01 號路（小地圖補）`（英文 `Hunter's Base Rd 01 (MiniMap)`）
- **獵人基地（小型版）（Hunter's Base (Small)）**
  - 補充道路 1 條，可搜尋 `獵人基地（小型版） 01 號路（小地圖補）`（英文 `Hunter's Base (Small) Rd 01 (MiniMap)`）
- **榛果莊園（Hazelnut Manor）**
  - 補充道路 1 條，可搜尋 `榛果莊園 01 號路（小地圖補）`（英文 `Hazelnut Manor Rd 01 (MiniMap)`）
- **榛果莊園（簡樸版）（Hazelnut Manor (Poor)）**
  - 補充道路 1 條，可搜尋 `榛果莊園（簡樸版） 01 號路（小地圖補）`（英文 `Hazelnut Manor (Poor) Rd 01 (MiniMap)`）
- **鳶尾島（Iris Eyot）**
  - 補充道路 5 條，可搜尋 `鳶尾島 01 號路（小地圖補）`～`鳶尾島 05 號路（小地圖補）`（英文 `Iris Eyot Rd 01 (MiniMap)`～`Iris Eyot Rd 05 (MiniMap)`）
- **肯塔基中央莊園（翻新）（Kentucky Center Manor (Renovation)）**
  - 補充道路 3 條，可搜尋 `肯塔基中央莊園 01 號路（小地圖補）`～`肯塔基中央莊園 03 號路（小地圖補）`（英文 `Kentucky Center Manor Rd 01 (MiniMap)`～`Kentucky Center Manor Rd 03 (MiniMap)`）
- **落明湖（KillMingLake）**
  - 補充道路 1 條，可搜尋 `落明湖 01 號路（小地圖補）`（英文 `KillMingLake Rd 01 (MiniMap)`）
- **金斯茅斯北區（Kingsmouth North）**
  - 補充道路 13 條，可搜尋 `金斯茅斯北區 01 號路（小地圖補）`～`金斯茅斯北區 13 號路（小地圖補）`（英文 `Kingsmouth North Rd 01 (MiniMap)`～`Kingsmouth North Rd 13 (MiniMap)`）
- **白森林（White Forest）**
  - 補充道路 56 條，可搜尋 `白森林 01 號路（小地圖補）`～`白森林 56 號路（小地圖補）`（英文 `White Forest Rd 01 (MiniMap)`～`White Forest Rd 56 (MiniMap)`）
- **楓木林鎮（Maplewood）**
  - 補充道路 1 條，可搜尋 `楓木林鎮 01 號路（小地圖補）`（英文 `Maplewood Rd 01 (MiniMap)`）
- **巡之丘市（學園孤島）（Megurigaoka, Kanagawa）**
  - 封路或錯位路段 1 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 21 條，可搜尋 `巡之丘市（學園孤島） 01 號路（小地圖補）`～`巡之丘市（學園孤島） 21 號路（小地圖補）`（英文 `Megurigaoka, Kanagawa Rd 01 (MiniMap)`～`Megurigaoka, Kanagawa Rd 21 (MiniMap)`）
- **烏鴉山市（Mount Crow City）**
  - 分隔路拆成兩條車道線 1 條：作者把有中央分隔帶的路只畫一條中線、線落在分隔帶上或其中一側車道上；改成兩側車道各一條線（對向車道由本包補充道路提供），自動駕駛不再沿分隔帶的樹走、也不再壓到對向車道
  - 隔著圍籬／分隔帶的兩條路不連 2 條：兩條路在地圖上交叉或碰在一起，中間其實隔著圍籬或種樹的分隔帶；地圖照原樣畫，導航不再把它們當成路口（需要主 MOD 新版）
  - 封路或錯位路段 2 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 6 條，可搜尋 `烏鴉山市 01 號路（小地圖補）`～`烏鴉山市 06 號路（小地圖補）`（英文 `Mount Crow City Rd 01 (MiniMap)`～`Mount Crow City Rd 06 (MiniMap)`）
- **馬爾德勞 1993（Muldraugh 1993）**
  - 重複路名隱藏 913 筆：與官方地圖逐點相同的複本，只藏玩家地圖上重疊的路名，導航不受影響
  - 補充道路 1 條，可搜尋 `馬爾德勞 1993 01 號路（小地圖補）`（英文 `Muldraugh 1993 Rd 01 (MiniMap)`）
- **馬爾德勞軍事檢查站－天橋（Muldraugh Checkpoint - Overpass）**
  - 補充道路 7 條，可搜尋 `馬爾德勞軍事檢查站－天橋 01 號路（小地圖補）`～`馬爾德勞軍事檢查站－天橋 07 號路（小地圖補）`（英文 `Muldraugh Checkpoint - Overpass Rd 01 (MiniMap)`～`Muldraugh Checkpoint - Overpass Rd 07 (MiniMap)`）
- **普雷斯頓堡（Fort Preston）**
  - 補充道路 2 條，可搜尋 `普雷斯頓堡 01 號路（小地圖補）`～`普雷斯頓堡 02 號路（小地圖補）`（英文 `Fort Preston Rd 01 (MiniMap)`～`Fort Preston Rd 02 (MiniMap)`）
- **貓又嶺（Nekomata Ridge）**
  - 補充道路 227 條，可搜尋 `貓又嶺 01 號路（小地圖補）`～`貓又嶺 227 號路（小地圖補）`（英文 `Nekomata Ridge Rd 01 (MiniMap)`～`Nekomata Ridge Rd 227 (MiniMap)`）
- **內利斯空軍基地（Nellis Air Force Base）**
  - 補充道路 2 條，可搜尋 `內利斯空軍基地 01 號路（小地圖補）`～`內利斯空軍基地 02 號路（小地圖補）`（英文 `Nellis Air Force Base Rd 01 (MiniMap)`～`Nellis Air Force Base Rd 02 (MiniMap)`）
- **蕁麻鎮（Nettle Township）**
  - 補充道路 114 條，可搜尋 `蕁麻鎮 01 號路（小地圖補）`～`蕁麻鎮 114 號路（小地圖補）`（英文 `Nettle Township Rd 01 (MiniMap)`～`Nettle Township Rd 114 (MiniMap)`）
- **新哈特堡（New Hartburg, KY）**
  - 移除多餘轉折點 1 處：作者的路在路口旁多畫了轉折點或尾巴，導航會把路線拉到隔壁路上或走成 Z 字而偏離路面；拿掉這些點後沿實際路面走
  - 補充道路 1 條，可搜尋 `新哈特堡 01 號路（小地圖補）`（英文 `New Hartburg Rd 01 (MiniMap)`）
- **新煤田鎮（New Coalfield）**
  - 補充道路 3 條，可搜尋 `新煤田鎮 01 號路（小地圖補）`～`新煤田鎮 03 號路（小地圖補）`（英文 `New Coalfield Rd 01 (MiniMap)`～`New Coalfield Rd 03 (MiniMap)`）
- **浣熊市（Raccoon City）**
  - 補充道路 1 條，可搜尋 `浣熊市 01 號路（小地圖補）`（英文 `Raccoon City Rd 01 (MiniMap)`）
- **渡鴉溪（Raven Creek）**
  - 移除多餘轉折點 1 處：作者的路在路口旁多畫了轉折點或尾巴，導航會把路線拉到隔壁路上或走成 Z 字而偏離路面；拿掉這些點後沿實際路面走
  - 封路或錯位路段 2 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 107 條，可搜尋 `渡鴉溪 01 號路（小地圖補）`～`渡鴉溪 107 號路（小地圖補）`（英文 `Raven Creek Rd 01 (MiniMap)`～`Raven Creek Rd 107 (MiniMap)`）
- **渡鴉溪（Kardinal 移植版）（Raven Creek (Kardinal port)）**
  - 封路或錯位路段 5 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 4 條，可搜尋 `渡鴉溪（Kardinal 移植版） 01 號路（小地圖補）`、`渡鴉溪（Kardinal 移植版） 11 號路（小地圖補）`、`渡鴉溪（Kardinal 移植版） 85 號路（小地圖補）`、`渡鴉溪（Kardinal 移植版） 86 號路（小地圖補）`（英文 `Raven Creek (Kardinal port) Rd 01 (MiniMap)`、`Raven Creek (Kardinal port) Rd 11 (MiniMap)`、`Raven Creek (Kardinal port) Rd 85 (MiniMap)`、`Raven Creek (Kardinal port) Rd 86 (MiniMap)`）
- **鏽堡鎮（RustBury）**
  - 補充道路 7 條，可搜尋 `鏽堡鎮 01 號路（小地圖補）`～`鏽堡鎮 07 號路（小地圖補）`（英文 `RustBury Rd 01 (MiniMap)`～`RustBury Rd 07 (MiniMap)`）
- **安泊戍鎮（Safeharbor Garrison）**
  - 補充道路 15 條，可搜尋 `安泊戍鎮 01 號路（小地圖補）`～`安泊戍鎮 15 號路（小地圖補）`（英文 `Safeharbor Garrison Rd 01 (MiniMap)`～`Safeharbor Garrison Rd 15 (MiniMap)`）
- **途安里（SafeWayHamlet）**
  - 補充道路 6 條，可搜尋 `途安里 01 號路（小地圖補）`～`途安里 06 號路（小地圖補）`（英文 `SafeWayHamlet Rd 01 (MiniMap)`～`SafeWayHamlet Rd 06 (MiniMap)`）
- **社區中心（Community Center）**
  - 補充道路 2 條，可搜尋 `社區中心 01 號路（小地圖補）`～`社區中心 02 號路（小地圖補）`（英文 `Community Center Rd 01 (MiniMap)`～`Community Center Rd 02 (MiniMap)`）
- **日落湖鎮（Sunset Lake Town）**
  - 補充道路 82 條，可搜尋 `日落湖鎮 01 號路（小地圖補）`～`日落湖鎮 82 號路（小地圖補）`（英文 `Sunset Lake Town Rd 01 (MiniMap)`～`Sunset Lake Town Rd 82 (MiniMap)`）
- **日落塔（17 層住宅樓）（Sunset Tower）**
  - 補充道路 2 條，可搜尋 `日落塔（17 層住宅樓） 01 號路（小地圖補）`～`日落塔（17 層住宅樓） 02 號路（小地圖補）`（英文 `Sunset Tower Rd 01 (MiniMap)`～`Sunset Tower Rd 02 (MiniMap)`）
- **SecretZ 一號檢查站（SecretZ Checkpoint 1）**
  - 補充道路 2 條，可搜尋 `SecretZ 一號檢查站 01 號路（小地圖補）`～`SecretZ 一號檢查站 02 號路（小地圖補）`（英文 `SecretZ Checkpoint 1 Rd 01 (MiniMap)`～`SecretZ Checkpoint 1 Rd 02 (MiniMap)`）
- **SecretZ 五號檢查站（SecretZ Checkpoint 5）**
  - 補充道路 3 條，可搜尋 `SecretZ 五號檢查站 01 號路（小地圖補）`～`SecretZ 五號檢查站 03 號路（小地圖補）`（英文 `SecretZ Checkpoint 5 Rd 01 (MiniMap)`～`SecretZ Checkpoint 5 Rd 03 (MiniMap)`）
- **SecretZ 六號檢查站（SecretZ Checkpoint 6）**
  - 封路或錯位路段 2 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
- **SecretZ 八號檢查站（SecretZ Checkpoint 8）**
  - 封路或錯位路段 2 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
- **SecretZ 路易斯維爾軍事複合區（SecretZ Louisville Military Complex）**
  - 補充道路 2 條，可搜尋 `SecretZ 路易斯維爾軍事複合區 01 號路（小地圖補）`～`SecretZ 路易斯維爾軍事複合區 02 號路（小地圖補）`（英文 `SecretZ Louisville Military Complex Rd 01 (MiniMap)`～`SecretZ Louisville Military Complex Rd 02 (MiniMap)`）
- **SecretZ 三月嶺研究設施（SecretZ March Ridge Research Facility）**
  - 封路或錯位路段 2 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
- **SecretZ 火車站難民營（SecretZ Train Depot Refugee Camp）**
  - 補充道路 6 條，可搜尋 `SecretZ 火車站難民營 01 號路（小地圖補）`～`SecretZ 火車站難民營 06 號路（小地圖補）`（英文 `SecretZ Train Depot Refugee Camp Rd 01 (MiniMap)`～`SecretZ Train Depot Refugee Camp Rd 06 (MiniMap)`）
- **SecretZ 十字路口檢查站（SecretZ Crossroads Checkpoint）**
  - 補充道路 4 條，可搜尋 `SecretZ 十字路口檢查站 01 號路（小地圖補）`～`SecretZ 十字路口檢查站 04 號路（小地圖補）`（英文 `SecretZ Crossroads Checkpoint Rd 01 (MiniMap)`～`SecretZ Crossroads Checkpoint Rd 04 (MiniMap)`）
- **SecretZ 北方檢查站（SecretZ North Checkpoint）**
  - 補充道路 2 條，可搜尋 `SecretZ 北方檢查站 01 號路（小地圖補）`～`SecretZ 北方檢查站 02 號路（小地圖補）`（英文 `SecretZ North Checkpoint Rd 01 (MiniMap)`～`SecretZ North Checkpoint Rd 02 (MiniMap)`）
- **SecretZ 購物中心（SecretZ The Mall）**
  - 補充道路 1 條，可搜尋 `SecretZ 購物中心 01 號路（小地圖補）`（英文 `SecretZ The Mall Rd 01 (MiniMap)`）
- **SecretZ 西點大橋檢查站（SecretZ West Point Bridge Checkpoint）**
  - 檢查站路線調整 2 條：依照入口和可行車的車道改線；封鎖處不作為穿越路線
- **SecretZ 河畔鎮一號檢查站（SecretZ Riverside Checkpoint 1）**
  - 封路或錯位路段 1 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 2 條，可搜尋 `SecretZ 河畔鎮一號檢查站 01 號路（小地圖補）`～`SecretZ 河畔鎮一號檢查站 02 號路（小地圖補）`（英文 `SecretZ Riverside Checkpoint 1 Rd 01 (MiniMap)`～`SecretZ Riverside Checkpoint 1 Rd 02 (MiniMap)`）
- **SecretZ 河畔鎮二號檢查站（SecretZ Riverside Checkpoint 2）**
  - 封路或錯位路段 2 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
- **台北路（Taibei Road）**
  - 補充道路 55 條，可搜尋 `台北路 01 號路（小地圖補）`～`台北路 55 號路（小地圖補）`（英文 `Taibei Road Rd 01 (MiniMap)`～`Taibei Road Rd 55 (MiniMap)`）
- **泰勒斯維爾（Taylorsville）**
  - 補充道路 82 條，可搜尋 `泰勒斯維爾 01 號路（小地圖補）`～`泰勒斯維爾 82 號路（小地圖補）`（英文 `Taylorsville Rd 01 (MiniMap)`～`Taylorsville Rd 82 (MiniMap)`）
- **提基鎮＆發電廠（Tikitown & PowerPlant）**
  - 封路或錯位路段 4 條：導航略過有固定障礙、穿水或離開路面的路段，地圖仍保留作者的街名；請從可通行的一側進入
  - 補充道路 2 條，可搜尋 `提基鎮＆發電廠 01 號路（小地圖補）`～`提基鎮＆發電廠 02 號路（小地圖補）`（英文 `Tikitown & PowerPlant Rd 01 (MiniMap)`～`Tikitown & PowerPlant Rd 02 (MiniMap)`）
- **特拉帕湖鎮（Trapala Lake Town）**
  - 補充道路 2 條，可搜尋 `特拉帕湖鎮 01 號路（小地圖補）`～`特拉帕湖鎮 02 號路（小地圖補）`（英文 `Trapala Lake Town Rd 01 (MiniMap)`～`Trapala Lake Town Rd 02 (MiniMap)`）
- **特雷萊 4x4（Kardinal 移植版）（Trelai 4x4 (Kardinal port)）**
  - 補充道路 265 條，可搜尋 `特雷萊 4x4（Kardinal 移植版） 01 號路（小地圖補）`～`特雷萊 4x4（Kardinal 移植版） 265 號路（小地圖補）`（英文 `Trelai 4x4 (Kardinal port) Rd 01 (MiniMap)`～`Trelai 4x4 (Kardinal port) Rd 265 (MiniMap)`）
- **Z 村（Vila Z）**
  - 補充道路 8 條，可搜尋 `Z 村 01 號路（小地圖補）`～`Z 村 08 號路（小地圖補）`（英文 `Vila Z Rd 01 (MiniMap)`～`Vila Z Rd 08 (MiniMap)`）
- **西點擴張區（West Point Expansion）**
  - 補充道路 3 條，可搜尋 `西點擴張區 01 號路（小地圖補）`～`西點擴張區 03 號路（小地圖補）`（英文 `West Point Expansion Rd 01 (MiniMap)`～`West Point Expansion Rd 03 (MiniMap)`）
- **斯皮福堡（WILDSTEEL）（WILDSTEEL - Fort Spiffo）**
  - 補充道路 4 條，可搜尋 `斯皮福堡 01 號路（小地圖補）`～`斯皮福堡 04 號路（小地圖補）`（英文 `Fort Spiffo Rd 01 (MiniMap)`～`Fort Spiffo Rd 04 (MiniMap)`）
- **柳溪堡壘 2026（Willowbrook Bastion 2026）**
  - `Willowbrook Bastion! 2`：補充道路 54 條，可搜尋 `柳溪堡壘 2026 01 號路（小地圖補）`～`柳溪堡壘 2026 54 號路（小地圖補）`（英文 `Willowbrook Bastion 2026 Rd 01 (MiniMap)`～`Willowbrook Bastion 2026 Rd 54 (MiniMap)`）
  - `Willowbrook Bastion! MO`：補充道路 54 條，可搜尋 `柳溪堡壘 2026 01 號路（小地圖補）`～`柳溪堡壘 2026 54 號路（小地圖補）`（英文 `Willowbrook Bastion 2026 Rd 01 (MiniMap)`～`Willowbrook Bastion 2026 Rd 54 (MiniMap)`）
- **四葉草湖畔農莊（Clover Lake Farmhouse）**
  - 補充道路 1 條，可搜尋 `四葉草湖畔 01 號路（小地圖補）`（英文 `Clover Lake Rd 01 (MiniMap)`）
- **42 號地堡（Bunker 42）**
  - 補充道路 2 條，可搜尋 `42 號地堡 01 號路（小地圖補）`～`42 號地堡 02 號路（小地圖補）`（英文 `Bunker 42 Rd 01 (MiniMap)`～`Bunker 42 Rd 02 (MiniMap)`）
- **新艾爾羅伊（New Ellroy）**
  - 補充道路 60 條，可搜尋 `新艾爾羅伊 01 號路（小地圖補）`～`新艾爾羅伊 60 號路（小地圖補）`（英文 `New Ellroy Rd 01 (MiniMap)`～`New Ellroy Rd 60 (MiniMap)`）
- **沙德賽德（Shadyside）**
  - 補充道路 3 條，可搜尋 `沙德賽德 01 號路（小地圖補）`～`沙德賽德 03 號路（小地圖補）`（英文 `Shadyside Rd 01 (MiniMap)`～`Shadyside Rd 03 (MiniMap)`）
- **白森嶺（White Forest Ridge）**
  - 補充道路 46 條，可搜尋 `白森嶺 01 號路（小地圖補）`～`白森嶺 46 號路（小地圖補）`（英文 `White Forest Ridge Rd 01 (MiniMap)`～`White Forest Ridge Rd 46 (MiniMap)`）
- **楊湖鎮（Yanghu Town）**
  - 補充道路 71 條，可搜尋 `楊湖鎮 01 號路（小地圖補）`～`楊湖鎮 71 號路（小地圖補）`（英文 `Yanghu Town Rd 01 (MiniMap)`～`Yanghu Town Rd 71 (MiniMap)`）
- **海棠鎮（Begonia Town）**
  - 補充道路 2 條，可搜尋 `海棠鎮 01 號路（小地圖補）`～`海棠鎮 02 號路（小地圖補）`（英文 `Begonia Town Rd 01 (MiniMap)`～`Begonia Town Rd 02 (MiniMap)`）
- **青蛙鎮（Frogtown）**
  - 補充道路 89 條，可搜尋 `青蛙鎮 01 號路（小地圖補）`～`青蛙鎮 89 號路（小地圖補）`（英文 `Frogtown Rd 01 (MiniMap)`～`Frogtown Rd 89 (MiniMap)`）
- **海文弗爾（Haven Fall）**
  - 補充道路 15 條，可搜尋 `海文弗爾 01 號路（小地圖補）`～`海文弗爾 15 號路（小地圖補）`（英文 `Haven Fall Rd 01 (MiniMap)`～`Haven Fall Rd 15 (MiniMap)`）
- **梅肯（陰屍路）（Macon (TWD)）**
  - 補充道路 29 條，可搜尋 `梅肯（陰屍路） 01 號路（小地圖補）`～`梅肯（陰屍路） 29 號路（小地圖補）`（英文 `Macon (TWD) Rd 01 (MiniMap)`～`Macon (TWD) Rd 29 (MiniMap)`）
- **汐汐的靜謐小屋（Xixi's Serene Cottage）**
  - 補充道路 2 條，可搜尋 `汐汐的靜謐小屋 01 號路（小地圖補）`～`汐汐的靜謐小屋 02 號路（小地圖補）`（英文 `Xixi's Serene Cottage Rd 01 (MiniMap)`～`Xixi's Serene Cottage Rd 02 (MiniMap)`）
- **VaultTec 避難所－路易斯維爾（VaultTec Vault - Louisville）**
  - 補充道路 4 條，可搜尋 `VaultTec 避難所－路易斯維爾 01 號路（小地圖補）`～`VaultTec 避難所－路易斯維爾 04 號路（小地圖補）`（英文 `VaultTec Vault - Louisville Rd 01 (MiniMap)`～`VaultTec Vault - Louisville Rd 04 (MiniMap)`）
- **VaultTec 避難所－馬爾德勞（VaultTec Vault - Muldraugh）**
  - 補充道路 2 條，可搜尋 `VaultTec 避難所－馬爾德勞 01 號路（小地圖補）`～`VaultTec 避難所－馬爾德勞 02 號路（小地圖補）`（英文 `VaultTec Vault - Muldraugh Rd 01 (MiniMap)`～`VaultTec Vault - Muldraugh Rd 02 (MiniMap)`）
- **VaultTec 聯絡道路（VaultTec Road）**
  - 補充道路 4 條，可搜尋 `VaultTec 聯絡道路 01 號路（小地圖補）`～`VaultTec 聯絡道路 04 號路（小地圖補）`（英文 `VaultTec Road Rd 01 (MiniMap)`～`VaultTec Road Rd 04 (MiniMap)`）
- **VaultTec 避難所－羅斯伍德（VaultTec Vault - Rosewood）**
  - 補充道路 5 條，可搜尋 `VaultTec 避難所－羅斯伍德 01 號路（小地圖補）`～`VaultTec 避難所－羅斯伍德 05 號路（小地圖補）`（英文 `VaultTec Vault - Rosewood Rd 01 (MiniMap)`～`VaultTec Vault - Rosewood Rd 05 (MiniMap)`）
- **Snake 工廠（Snake's Factory）**
  - 補充道路 1 條，可搜尋 `Snake 工廠 01 號路（小地圖補）`（英文 `Snake's Factory Rd 01 (MiniMap)`）
- **Snake 軍事複合區（Snake's Military Complex）**
  - 補充道路 1 條，可搜尋 `Snake 軍事複合區 01 號路（小地圖補）`（英文 `Snake's Military Complex Rd 01 (MiniMap)`）
- **貝德福德瀑布（Bedford Falls）**
  - 補充道路 75 條，可搜尋 `貝德福德瀑布 01 號路（小地圖補）`～`貝德福德瀑布 75 號路（小地圖補）`（英文 `Bedford Falls Rd 01 (MiniMap)`～`Bedford Falls Rd 75 (MiniMap)`）
- **JIB 花生醬工廠（JIB Peanut Butter Factory）**
  - 補充道路 4 條，可搜尋 `JIB 花生醬工廠 01 號路（小地圖補）`～`JIB 花生醬工廠 04 號路（小地圖補）`（英文 `JIB Peanut Butter Factory Rd 01 (MiniMap)`～`JIB Peanut Butter Factory Rd 04 (MiniMap)`）
- **奧克郡（Oakshire）**
  - 補充道路 88 條，可搜尋 `奧克郡 01 號路（小地圖補）`～`奧克郡 88 號路（小地圖補）`（英文 `Oakshire Rd 01 (MiniMap)`～`Oakshire Rd 88 (MiniMap)`）
- **摩爾修車廠（Moores Mechanic）**
  - 補充道路 2 條，可搜尋 `摩爾修車廠 01 號路（小地圖補）`～`摩爾修車廠 02 號路（小地圖補）`（英文 `Moores Mechanic Rd 01 (MiniMap)`～`Moores Mechanic Rd 02 (MiniMap)`）
- **摩爾修車廠（舊存檔版）（Moores Mechanic (Old Saves)）**
  - 補充道路 2 條，可搜尋 `摩爾修車廠 01 號路（小地圖補）`～`摩爾修車廠 02 號路（小地圖補）`（英文 `Moores Mechanic Rd 01 (MiniMap)`～`Moores Mechanic Rd 02 (MiniMap)`）
- **德爾塔溪軍火庫（Delta Creek Munitions）**
  - 補充道路 2 條，可搜尋 `德爾塔溪軍火庫 01 號路（小地圖補）`～`德爾塔溪軍火庫 02 號路（小地圖補）`（英文 `Delta Creek Munitions Rd 01 (MiniMap)`～`Delta Creek Munitions Rd 02 (MiniMap)`）
- **最後一刻末日地堡（Bunker: Last Minute Prepper）**
  - 補充道路 4 條，可搜尋 `最後一刻末日地堡 01 號路（小地圖補）`～`最後一刻末日地堡 04 號路（小地圖補）`（英文 `Last Minute Prepper Rd 01 (MiniMap)`～`Last Minute Prepper Rd 04 (MiniMap)`）
- **路易斯維爾國際機場（LV International Airport）**
  - 補充道路 1 條，可搜尋 `路易斯維爾國際機場 01 號路（小地圖補）`（英文 `LV International Airport Rd 01 (MiniMap)`）
- **李詩雅的安全屋（Li Shiya's Safehouse）**
  - 補充道路 1 條，可搜尋 `李詩雅的安全屋 01 號路（小地圖補）`（英文 `Li Shiya's Safehouse Rd 01 (MiniMap)`）
- **麥田鎮（Wheatfield Town）**
  - 補充道路 7 條，可搜尋 `麥田鎮 01 號路（小地圖補）`～`麥田鎮 07 號路（小地圖補）`（英文 `Wheatfield Town Rd 01 (MiniMap)`～`Wheatfield Town Rd 07 (MiniMap)`）
- **路易斯維爾貨運港（Louisville Shipping Port）**
  - 補充道路 7 條，可搜尋 `路易斯維爾貨運港 01 號路（小地圖補）`～`路易斯維爾貨運港 07 號路（小地圖補）`（英文 `Louisville Shipping Port Rd 01 (MiniMap)`～`Louisville Shipping Port Rd 07 (MiniMap)`）
- **三月嶺擴張區（March Ridge Expansion）**
  - 補充道路 6 條，可搜尋 `三月嶺擴張區 01 號路（小地圖補）`～`三月嶺擴張區 06 號路（小地圖補）`（英文 `March Ridge Expansion Rd 01 (MiniMap)`～`March Ridge Expansion Rd 06 (MiniMap)`）
- **常春藤湖鎮（Lake Ivy Township）**
  - 補充道路 98 條，可搜尋 `常春藤湖鎮 01 號路（小地圖補）`～`常春藤湖鎮 98 號路（小地圖補）`（英文 `Lake Ivy Township Rd 01 (MiniMap)`～`Lake Ivy Township Rd 98 (MiniMap)`）
- **常春藤湖鎮（屋頂修正版）（Lake Ivy Township (Roof Fix)）**
  - 補充道路 98 條，可搜尋 `常春藤湖鎮 01 號路（小地圖補）`～`常春藤湖鎮 98 號路（小地圖補）`（英文 `Lake Ivy Township Rd 01 (MiniMap)`～`Lake Ivy Township Rd 98 (MiniMap)`）
- **羅斯伍德錄影帶店與槍店（Rosewood VHS & Gun Stores）**
  - 補充道路 1 條，可搜尋 `羅斯伍德錄影帶店與槍店 01 號路（小地圖補）`（英文 `Rosewood VHS & Gun Stores Rd 01 (MiniMap)`）
- **西點消防局與商場（Westpoint Fire and Mall）**
  - 補充道路 3 條，可搜尋 `西點消防局與商場 01 號路（小地圖補）`～`西點消防局與商場 03 號路（小地圖補）`（英文 `Westpoint Fire and Mall Rd 01 (MiniMap)`～`Westpoint Fire and Mall Rd 03 (MiniMap)`）
- **萊恩的農場（Ryan's Farm）**
  - 補充道路 1 條，可搜尋 `萊恩的農場 01 號路（小地圖補）`（英文 `Ryan's Farm Rd 01 (MiniMap)`）
- **羅騰鎮（Rottentown）**
  - 補充道路 13 條，可搜尋 `羅騰鎮 01 號路（小地圖補）`～`羅騰鎮 13 號路（小地圖補）`（英文 `Rottentown Rd 01 (MiniMap)`～`Rottentown Rd 13 (MiniMap)`）

## 全部地圖（All maps）

| 地圖 Map | Workshop | 作者道路資料<br>Author roads | 路名翻譯<br>Translated names | 本包修正<br>Fixes | 本包補充道路<br>Added roads |
|---|---|---|---|---|---|
| 馬爾德勞消防局<br>Muldraugh Fire Dept | [3585472912](https://steamcommunity.com/sharedfiles/filedetails/?id=3585472912) | ❌ 無 | — | — | ✅ 4 條 |
| Estate 39 莊園<br>Estate 39 | [3606927986](https://steamcommunity.com/sharedfiles/filedetails/?id=3606927986) | ❌ 無 | — | — | ✅ 1 條 |
| 阿特拉斯地下複合設施（地表）<br>Atlas Underground Complex (Surface) | [3717208771](https://steamcommunity.com/sharedfiles/filedetails/?id=3717208771) | ❌ 無 | — | — | — |
| 唐人街擴張區<br>Chinatown Expansion | [3703704638](https://steamcommunity.com/sharedfiles/filedetails/?id=3703704638) | ❌ 無 | — | — | ✅ 12 條 |
| 唐人街<br>Chinatown | [3703704021](https://steamcommunity.com/sharedfiles/filedetails/?id=3703704021) | ❌ 無 | — | — | ✅ 54 條 |
| 安瑞斯鎮（軍事堡壘）<br>AnruisiTown (Military Bastion) | [3659676359](https://steamcommunity.com/sharedfiles/filedetails/?id=3659676359) | ✅ 59 條 | ✅ 32 條 | 封路或錯位路段 1 條 | ✅ 3 條 |
| 淺草湖畔小鎮<br>Asakusa Lake Town | [3482962418](https://steamcommunity.com/sharedfiles/filedetails/?id=3482962418) | ❌ 無 | — | — | ✅ 5 條 |
| 灰木鎮<br>Ashenwood | [3493916941](https://steamcommunity.com/sharedfiles/filedetails/?id=3493916941) | ❌ 無 | — | — | ✅ 25 條 |
| 亞特蘭大安全區（華人社區）<br>Atlanta Safe Zone | [3580819781](https://steamcommunity.com/sharedfiles/filedetails/?id=3580819781) | ❌ 無 | — | — | ✅ 5 條 |
| 亞特蘭大大廈生存<br>Atlanta Tower Survival | [3525104670](https://steamcommunity.com/sharedfiles/filedetails/?id=3525104670) | ❌ 無 | — | — | ✅ 10 條 |
| 亞特蘭大<br>Atlanta | [3580819781](https://steamcommunity.com/sharedfiles/filedetails/?id=3580819781) | ❌ 無 | — | — | ✅ 621 條 |
| 大熊湖<br>Big Bear Lake | [3816175183](https://steamcommunity.com/sharedfiles/filedetails/?id=3816175183) | ✅ 87 條 | ✅ 87 條 | 斷點接線 6 處、路寬校正 2 條、道路中線平移到路面中心 1 條、分隔路拆成兩條車道線 1 條 | ✅ 12 條 |
| 黑迷宮<br>BlackMaze | [3691888819](https://steamcommunity.com/sharedfiles/filedetails/?id=3691888819) | ✅ 4 條 | ✅ 4 條 | — | — |
| 黑松郡<br>Blackpine County | [3565649631](https://steamcommunity.com/sharedfiles/filedetails/?id=3565649631) | ❌ 無 | — | — | ✅ 4 條 |
| 卡姆登郡<br>Camden County | [3504080284](https://steamcommunity.com/sharedfiles/filedetails/?id=3504080284) | ✅ 40 條 | ✅ 40 條 | 斷點接線 3 處、路寬校正 1 條 | ✅ 4 條 |
| 銀杉谷 2.0－公路<br>Cathaya Valley 2.0 Highway | [3576150391](https://steamcommunity.com/sharedfiles/filedetails/?id=3576150391) | ❌ 無 | — | — | ✅ 4 條 |
| 銀杉谷 2.0<br>Cathaya Valley 2.0 | [3576150391](https://steamcommunity.com/sharedfiles/filedetails/?id=3576150391) | ❌ 無 | — | — | ✅ 13 條 |
| 康斯鎮<br>Constown, KY | [3480990544](https://steamcommunity.com/sharedfiles/filedetails/?id=3480990544) | ❌ 無 | — | — | ✅ 38 條 |
| 科里爾登<br>Coryerdon | [3502623745](https://steamcommunity.com/sharedfiles/filedetails/?id=3502623745) | ❌ 無 | — | — | ✅ 95 條 |
| 科里爾登（2026 移植版）<br>Coryerdon (2026 port) | [3821470553](https://steamcommunity.com/sharedfiles/filedetails/?id=3821470553) | ❌ 無 | — | — | ✅ 103 條 |
| 科里爾登（42.22 移植版）<br>Coryerdon (42.22 port) | [3856103098](https://steamcommunity.com/sharedfiles/filedetails/?id=3856103098) | ❌ 無 | — | — | ✅ 95 條 |
| 雛菊郡<br>Daisy County | [3390753141](https://steamcommunity.com/sharedfiles/filedetails/?id=3390753141) | ✅ 44 條 | ✅ 44 條 | 輪廓道路改中心線 37 條、封路或錯位路段 7 條 | ✅ 4 條 |
| 拂曉鎮<br>Dawn Town | [3666180085](https://steamcommunity.com/sharedfiles/filedetails/?id=3666180085) | ❌ 無 | — | — | ✅ 1 條 |
| 德克丹<br>Dirkerdam | [3818766091](https://steamcommunity.com/sharedfiles/filedetails/?id=3818766091) | ✅ 696 條（[3821109144](https://steamcommunity.com/sharedfiles/filedetails/?id=3821109144)） | ✅ 221 條 | 移除多餘轉折點 3 處、路寬校正 66 條、道路中線平移到路面中心 3 條、分隔路拆成兩條車道線 5 條、穿過圍籬的路口斷開 3 處、穿過分隔圍籬的路段從導航拿掉 2 處、隔著圍籬／分隔帶的兩條路不連 1 條、封路或錯位路段 12 條 | ✅ `DirkerdamIntegratedB42`：33 條；未載 `Dirkerdam Integrated B42 Fix` 時 1033 條<br>✅ `DirkerdamMapFix`：1 條 |
| 多多市<br>DuoDuo City | [3710155331](https://steamcommunity.com/sharedfiles/filedetails/?id=3710155331) | ❌ 無 | — | — | ✅ 643 條 |
| 迴音河軍事基地<br>EchoCreek Military Base | [3476333350](https://steamcommunity.com/sharedfiles/filedetails/?id=3476333350) | ❌ 無 | — | — | ✅ 1 條 |
| 艾德汽車回收場<br>Ed's Auto Salvage | [3478900814](https://steamcommunity.com/sharedfiles/filedetails/?id=3478900814) | ✅ 3 條 | ✅ 3 條 | — | — |
| 艾莉卡家具店<br>Erika's Furniture Store | [3363546437](https://steamcommunity.com/sharedfiles/filedetails/?id=3363546437) | ❌ 無 | — | — | ✅ 2 條 |
| 陰屍路監獄<br>The Walking Dead Prison | [3712968614](https://steamcommunity.com/sharedfiles/filedetails/?id=3712968614) | ❌ 無 | — | — | ✅ 2 條 |
| 漂浮烏托邦<br>Floatopia | [3693913206](https://steamcommunity.com/sharedfiles/filedetails/?id=3693913206) | ❌ 無 | — | — | — |
| 狐步軍事倉庫<br>Foxtrot Warehouse | [3600377019](https://steamcommunity.com/sharedfiles/filedetails/?id=3600377019) | ❌ 無 | — | — | ✅ 1 條 |
| 班寧堡<br>Fort Benning | [3490580478](https://steamcommunity.com/sharedfiles/filedetails/?id=3490580478) | ❌ 無 | — | — | — |
| 翠湖堡<br>Fort JadeLake | [3537326669](https://steamcommunity.com/sharedfiles/filedetails/?id=3537326669) | ❌ 無 | — | — | ✅ 1 條 |
| 濱水堡壘<br>Fort Waterfront | [3486814612](https://steamcommunity.com/sharedfiles/filedetails/?id=3486814612) | ❌ 無 | — | — | ✅ 1 條 |
| 布恩斯伯勒堡<br>Fort Boonesborough | [2968421358](https://steamcommunity.com/sharedfiles/filedetails/?id=2968421358) | ❌ 無 | — | — | ✅ 1 條 |
| 葡萄籽鎮<br>Grapeseed | [2463499011](https://steamcommunity.com/sharedfiles/filedetails/?id=2463499011) | ❌ 無 | — | — | ✅ 98 條 |
| 綠葉鎮<br>Greenleaf | [3602388131](https://steamcommunity.com/sharedfiles/filedetails/?id=3602388131) | ❌ 無 | — | — | ✅ 14 條 |
| 獵人基地<br>Hunter's Base | [3664225685](https://steamcommunity.com/sharedfiles/filedetails/?id=3664225685) | ❌ 無 | — | — | ✅ 1 條 |
| 獵人基地（小型版）<br>Hunter's Base (Small) | [3664225685](https://steamcommunity.com/sharedfiles/filedetails/?id=3664225685) | ❌ 無 | — | — | ✅ 1 條 |
| 榛果莊園<br>Hazelnut Manor | [3495993590](https://steamcommunity.com/sharedfiles/filedetails/?id=3495993590) | ❌ 無 | — | — | ✅ 1 條 |
| 榛果莊園（簡樸版）<br>Hazelnut Manor (Poor) | [3495993590](https://steamcommunity.com/sharedfiles/filedetails/?id=3495993590) | ❌ 無 | — | — | ✅ 1 條 |
| 羅斯伍德宅院<br>Rosewood Compound | [3818580211](https://steamcommunity.com/sharedfiles/filedetails/?id=3818580211) | ❌ 無 | — | — | — |
| 鳶尾島<br>Iris Eyot | [3545473388](https://steamcommunity.com/sharedfiles/filedetails/?id=3545473388) | ❌ 無 | — | — | ✅ 5 條 |
| 肯塔基中央莊園（翻新）<br>Kentucky Center Manor (Renovation) | [3494693499](https://steamcommunity.com/sharedfiles/filedetails/?id=3494693499) | ❌ 無 | — | — | ✅ 3 條 |
| 落明湖<br>KillMingLake | [3446958402](https://steamcommunity.com/sharedfiles/filedetails/?id=3446958402) | ❌ 無 | — | — | ✅ 1 條 |
| 金斯茅斯北區<br>Kingsmouth North | [3498573050](https://steamcommunity.com/sharedfiles/filedetails/?id=3498573050) | ❌ 無 | — | — | ✅ 13 條 |
| 白森林<br>White Forest | [3519054686](https://steamcommunity.com/sharedfiles/filedetails/?id=3519054686) | ❌ 無 | — | — | ✅ 56 條 |
| 小鎮區<br>LittleTownship | [3477336014](https://steamcommunity.com/sharedfiles/filedetails/?id=3477336014) | ✅ 4 條 | ✅ 4 條 | — | — |
| 楓木林鎮<br>Maplewood | [3644794945](https://steamcommunity.com/sharedfiles/filedetails/?id=3644794945) | ✅ 12 條 | ✅ 5 條 | — | ✅ 1 條 |
| 路易斯維爾河船<br>Louisville Riverboat | [2963883586](https://steamcommunity.com/sharedfiles/filedetails/?id=2963883586) | ❌ 無 | — | — | — |
| 巡之丘市（學園孤島）<br>Megurigaoka, Kanagawa | [3318210146](https://steamcommunity.com/sharedfiles/filedetails/?id=3318210146) | ✅ 2 條 | ✅ 2 條 | 封路或錯位路段 1 條 | ✅ 21 條 |
| 烏鴉山市<br>Mount Crow City | [3500846812](https://steamcommunity.com/sharedfiles/filedetails/?id=3500846812) | ✅ 87 條 | ✅ 83 條 | 分隔路拆成兩條車道線 1 條、隔著圍籬／分隔帶的兩條路不連 2 條、封路或錯位路段 2 條 | ✅ 6 條 |
| 馬爾德勞 1993<br>Muldraugh 1993 | [3701834205](https://steamcommunity.com/sharedfiles/filedetails/?id=3701834205) | ✅ 1092 條 | ✅ 61 條 | 重複路名隱藏 913 筆 | ✅ 1 條 |
| 馬爾德勞軍事檢查站－天橋<br>Muldraugh Checkpoint - Overpass | [3677600363](https://steamcommunity.com/sharedfiles/filedetails/?id=3677600363) | ❌ 無 | — | — | ✅ 7 條 |
| 普雷斯頓堡<br>Fort Preston | [3496507146](https://steamcommunity.com/sharedfiles/filedetails/?id=3496507146) | ❌ 無 | — | — | ✅ 2 條 |
| 貓又嶺<br>Nekomata Ridge | [3782173659](https://steamcommunity.com/sharedfiles/filedetails/?id=3782173659) | ❌ 無 | — | — | ✅ 227 條 |
| 內利斯空軍基地<br>Nellis Air Force Base | [3783433804](https://steamcommunity.com/sharedfiles/filedetails/?id=3783433804) | ❌ 無 | — | — | ✅ 2 條 |
| 蕁麻鎮<br>Nettle Township | [3391349130](https://steamcommunity.com/sharedfiles/filedetails/?id=3391349130) | ❌ 無 | — | — | ✅ 114 條 |
| 新哈特堡<br>New Hartburg, KY | [3741334453](https://steamcommunity.com/sharedfiles/filedetails/?id=3741334453) | ✅ 13 條 | ✅ 13 條 | 移除多餘轉折點 1 處 | ✅ 1 條 |
| 天頂號郵輪<br>Path of Zenith | [3589905072](https://steamcommunity.com/sharedfiles/filedetails/?id=3589905072) | ❌ 無 | — | — | — |
| 新煤田鎮<br>New Coalfield | [3452917446](https://steamcommunity.com/sharedfiles/filedetails/?id=3452917446) | ❌ 無 | — | — | ✅ 3 條 |
| 浣熊市<br>Raccoon City | [3388468313](https://steamcommunity.com/sharedfiles/filedetails/?id=3388468313) | ❌ 無 | — | — | ✅ 1 條 |
| 渡鴉溪<br>Raven Creek | [3484263516](https://steamcommunity.com/sharedfiles/filedetails/?id=3484263516) | ✅ 45 條 | ✅ 21 條 | 移除多餘轉折點 1 處、封路或錯位路段 2 條 | ✅ 107 條 |
| 渡鴉溪（Kardinal 移植版）<br>Raven Creek (Kardinal port) | [3769577696](https://steamcommunity.com/sharedfiles/filedetails/?id=3769577696) | ✅ 45 條 | ✅ 44 條 | 封路或錯位路段 5 條 | ✅ 4 條 |
| 河畔豪宅（非官方修改版）<br>Riverside Mansion (Unofficial) | [3485388592](https://steamcommunity.com/sharedfiles/filedetails/?id=3485388592) | ❌ 無 | — | — | — |
| 河畔豪宅（非官方空物資版）<br>Riverside Mansion (Unofficial, Empty Start) | [3485388592](https://steamcommunity.com/sharedfiles/filedetails/?id=3485388592) | ❌ 無 | — | — | — |
| 河畔豪宅（非官方木圍欄版）<br>Riverside Mansion (Unofficial, Wooden Fence) | [3485388592](https://steamcommunity.com/sharedfiles/filedetails/?id=3485388592) | ❌ 無 | — | — | — |
| 鏽堡鎮<br>RustBury | [3721711345](https://steamcommunity.com/sharedfiles/filedetails/?id=3721711345) | ❌ 無 | — | — | ✅ 7 條 |
| 安泊戍鎮<br>Safeharbor Garrison | [3522517059](https://steamcommunity.com/sharedfiles/filedetails/?id=3522517059) | ❌ 無 | — | — | ✅ 15 條 |
| 途安里<br>SafeWayHamlet | [3533315055](https://steamcommunity.com/sharedfiles/filedetails/?id=3533315055) | ❌ 無 | — | — | ✅ 6 條 |
| 社區中心<br>Community Center | [3774052732](https://steamcommunity.com/sharedfiles/filedetails/?id=3774052732) | ✅ 10 條 | ✅ 10 條 | — | ✅ 2 條 |
| 日落湖鎮<br>Sunset Lake Town | [3752069346](https://steamcommunity.com/sharedfiles/filedetails/?id=3752069346) | ❌ 無 | — | — | ✅ 82 條 |
| 日落塔（17 層住宅樓）<br>Sunset Tower | [3748141823](https://steamcommunity.com/sharedfiles/filedetails/?id=3748141823) | ❌ 無 | — | — | ✅ 2 條 |
| SecretZ 三號地堡<br>SecretZ Bunker 3 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | — |
| SecretZ 一號檢查站<br>SecretZ Checkpoint 1 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | ✅ 2 條 |
| SecretZ 五號檢查站<br>SecretZ Checkpoint 5 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 1 條 | — | — | ✅ 3 條 |
| SecretZ 六號檢查站<br>SecretZ Checkpoint 6 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 4 條 | — | 封路或錯位路段 2 條 | — |
| SecretZ 八號檢查站<br>SecretZ Checkpoint 8 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 2 條 | — | 封路或錯位路段 2 條 | — |
| SecretZ 鹿頭湖基地<br>SecretZ Deerhead Lake Base | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | — |
| SecretZ 路易斯維爾軍事複合區<br>SecretZ Louisville Military Complex | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | ✅ 2 條 |
| SecretZ 三月嶺研究設施<br>SecretZ March Ridge Research Facility | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 2 條 | — | 封路或錯位路段 2 條 | — |
| SecretZ 火車站難民營<br>SecretZ Train Depot Refugee Camp | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | ✅ 6 條 |
| SecretZ 十字路口檢查站<br>SecretZ Crossroads Checkpoint | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | ✅ 4 條 |
| SecretZ 北方檢查站<br>SecretZ North Checkpoint | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | ✅ 2 條 |
| SecretZ 購物中心<br>SecretZ The Mall | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ❌ 無 | — | — | ✅ 1 條 |
| SecretZ 西點大橋檢查站<br>SecretZ West Point Bridge Checkpoint | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 4 條 | — | 檢查站路線調整 2 條 | — |
| SecretZ 河畔鎮一號檢查站<br>SecretZ Riverside Checkpoint 1 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 2 條 | — | 封路或錯位路段 1 條 | ✅ 2 條 |
| SecretZ 河畔鎮二號檢查站<br>SecretZ Riverside Checkpoint 2 | [3494374578](https://steamcommunity.com/sharedfiles/filedetails/?id=3494374578) | ✅ 4 條 | — | 封路或錯位路段 2 條 | — |
| 台北路<br>Taibei Road | [3401261192](https://steamcommunity.com/sharedfiles/filedetails/?id=3401261192) | ❌ 無 | — | — | ✅ 55 條 |
| 泰勒斯維爾<br>Taylorsville | [3134394569](https://steamcommunity.com/sharedfiles/filedetails/?id=3134394569) | ❌ 無 | — | — | ✅ 82 條 |
| 提基鎮＆發電廠<br>Tikitown & PowerPlant | [3037854728](https://steamcommunity.com/sharedfiles/filedetails/?id=3037854728) | ✅ 105 條 | ✅ 101 條 | 封路或錯位路段 4 條 | ✅ 2 條 |
| 特拉帕湖鎮<br>Trapala Lake Town | [3390327877](https://steamcommunity.com/sharedfiles/filedetails/?id=3390327877) | ❌ 無 | — | — | ✅ 2 條 |
| 特雷萊 4x4（Kardinal 移植版）<br>Trelai 4x4 (Kardinal port) | [3768876083](https://steamcommunity.com/sharedfiles/filedetails/?id=3768876083) | ❌ 無 | — | — | ✅ 265 條 |
| Z 村<br>Vila Z | [3524981481](https://steamcommunity.com/sharedfiles/filedetails/?id=3524981481) | ❌ 無 | — | — | ✅ 8 條 |
| 西點擴張區<br>West Point Expansion | [3475754603](https://steamcommunity.com/sharedfiles/filedetails/?id=3475754603) | ✅ 18 條 | ✅ 18 條 | — | ✅ 3 條 |
| 斯皮福堡（WILDSTEEL）<br>WILDSTEEL - Fort Spiffo | [3691773420](https://steamcommunity.com/sharedfiles/filedetails/?id=3691773420) | ✅ 4 條 | ✅ 4 條 | — | ✅ 4 條 |
| 柳溪堡壘 2026<br>Willowbrook Bastion 2026 | [3479667649](https://steamcommunity.com/sharedfiles/filedetails/?id=3479667649) | ❌ 無 | — | — | ✅ `Willowbrook Bastion! 2`：54 條<br>✅ `Willowbrook Bastion! MO`：54 條 |
| 四葉草湖畔農莊<br>Clover Lake Farmhouse | [3759558202](https://steamcommunity.com/sharedfiles/filedetails/?id=3759558202) | ✅ 1 條 | ✅ 1 條 | — | ✅ 1 條 |
| 四葉草湖 316 號公路<br>Clover Lake Highway KY-316 | [3759558202](https://steamcommunity.com/sharedfiles/filedetails/?id=3759558202) | ✅ 1 條 | ✅ 1 條 | — | — |
| 42 號地堡<br>Bunker 42 | [3762184916](https://steamcommunity.com/sharedfiles/filedetails/?id=3762184916) | ❌ 無 | — | — | ✅ 2 條 |
| 綠港<br>Greenport, KY | [3747595202](https://steamcommunity.com/sharedfiles/filedetails/?id=3747595202) | ✅ 15 條 | ✅ 15 條 | — | — |
| 新艾爾羅伊<br>New Ellroy | [3747339147](https://steamcommunity.com/sharedfiles/filedetails/?id=3747339147) | ❌ 無 | — | — | ✅ 60 條 |
| 沙德賽德<br>Shadyside | [3747339147](https://steamcommunity.com/sharedfiles/filedetails/?id=3747339147) | ❌ 無 | — | — | ✅ 3 條 |
| 西點橋城<br>West Point: The Bridge Citadel | [3711035052](https://steamcommunity.com/sharedfiles/filedetails/?id=3711035052) | ✅ 4 條 | ✅ 4 條 | — | — |
| 白森嶺<br>White Forest Ridge | [3659221974](https://steamcommunity.com/sharedfiles/filedetails/?id=3659221974) | ❌ 無 | — | — | ✅ 46 條 |
| 楊湖鎮<br>Yanghu Town | [3638880637](https://steamcommunity.com/sharedfiles/filedetails/?id=3638880637) | ❌ 無 | — | — | ✅ 71 條 |
| 海棠鎮<br>Begonia Town | [3736155379](https://steamcommunity.com/sharedfiles/filedetails/?id=3736155379) | ❌ 無 | — | — | ✅ 2 條 |
| 青蛙鎮<br>Frogtown | [3449473111](https://steamcommunity.com/sharedfiles/filedetails/?id=3449473111) | ❌ 無 | — | — | ✅ 89 條 |
| 海文弗爾<br>Haven Fall | [3728357493](https://steamcommunity.com/sharedfiles/filedetails/?id=3728357493) | ❌ 無 | — | — | ✅ 15 條 |
| 梅肯（陰屍路）<br>Macon (TWD) | [3701164856](https://steamcommunity.com/sharedfiles/filedetails/?id=3701164856) | ❌ 無 | — | — | ✅ 29 條 |
| 汐汐的靜謐小屋<br>Xixi's Serene Cottage | [3685508479](https://steamcommunity.com/sharedfiles/filedetails/?id=3685508479) | ❌ 無 | — | — | ✅ 2 條 |
| VaultTec 避難所－路易斯維爾<br>VaultTec Vault - Louisville | [3697082724](https://steamcommunity.com/sharedfiles/filedetails/?id=3697082724) | ❌ 無 | — | — | ✅ 4 條 |
| VaultTec 避難所－馬爾德勞<br>VaultTec Vault - Muldraugh | [3697082724](https://steamcommunity.com/sharedfiles/filedetails/?id=3697082724) | ❌ 無 | — | — | ✅ 2 條 |
| VaultTec 聯絡道路<br>VaultTec Road | [3697082724](https://steamcommunity.com/sharedfiles/filedetails/?id=3697082724) | ❌ 無 | — | — | ✅ 4 條 |
| VaultTec 避難所－羅斯伍德<br>VaultTec Vault - Rosewood | [3697082724](https://steamcommunity.com/sharedfiles/filedetails/?id=3697082724) | ❌ 無 | — | — | ✅ 5 條 |
| Snake 廢棄船<br>Snake's Barco Abandonado | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | — |
| Snake 工廠<br>Snake's Factory | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | ✅ 1 條 |
| Snake 軍事複合區<br>Snake's Military Complex | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | ✅ 1 條 |
| Snake Numark 複合區<br>Snake's Numark Complex | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | — |
| Snake 豪宅<br>Snake Mansion | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ✅ 1 條 | — | — | — |
| SnakeVille 零號區<br>SnakeVille (Site 0) | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ✅ 12 條 | ✅ 10 條 | — | — |
| SnakeVille 一號區<br>SnakeVille (Site 1) | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ✅ 7 條 | ✅ 7 條 | — | — |
| Snake 修車廠－路易斯維爾<br>Snake's Auto Shop - Louisville | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | — |
| Snake 修車廠－三月嶺<br>Snake's Auto Shop - March Ridge | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | — |
| Snake 修車廠－山谷站<br>Snake's Auto Shop - Valley Station | [3800233932](https://steamcommunity.com/sharedfiles/filedetails/?id=3800233932) | ❌ 無 | — | — | — |
| 貝德福德瀑布<br>Bedford Falls | [3824438499](https://steamcommunity.com/sharedfiles/filedetails/?id=3824438499) | ❌ 無 | — | — | ✅ 75 條 |
| JIB 花生醬工廠<br>JIB Peanut Butter Factory | [3595453862](https://steamcommunity.com/sharedfiles/filedetails/?id=3595453862) | ❌ 無 | — | — | ✅ 4 條 |
| 地下室 06<br>Basement 06 | [3599769747](https://steamcommunity.com/sharedfiles/filedetails/?id=3599769747) | ❌ 無 | — | — | — |
| 奧克郡<br>Oakshire | [3535422434](https://steamcommunity.com/sharedfiles/filedetails/?id=3535422434) | ❌ 無 | — | — | ✅ 88 條 |
| 摩爾修車廠<br>Moores Mechanic | [3699636604](https://steamcommunity.com/sharedfiles/filedetails/?id=3699636604) | ❌ 無 | — | — | ✅ 2 條 |
| 摩爾修車廠（舊存檔版）<br>Moores Mechanic (Old Saves) | [3699636604](https://steamcommunity.com/sharedfiles/filedetails/?id=3699636604) | ❌ 無 | — | — | ✅ 2 條 |
| 德爾塔溪軍火庫<br>Delta Creek Munitions | [3665994726](https://steamcommunity.com/sharedfiles/filedetails/?id=3665994726) | ❌ 無 | — | — | ✅ 2 條 |
| 最後一刻末日地堡<br>Bunker: Last Minute Prepper | [3428165477](https://steamcommunity.com/sharedfiles/filedetails/?id=3428165477) | ❌ 無 | — | — | ✅ 4 條 |
| 路易斯維爾國際機場<br>LV International Airport | [3045726312](https://steamcommunity.com/sharedfiles/filedetails/?id=3045726312) | ✅ 22 條 | ✅ 19 條 | — | ✅ 1 條 |
| 馬爾德勞軍事基地<br>Muldraugh Military Base | [3783856502](https://steamcommunity.com/sharedfiles/filedetails/?id=3783856502) | ❌ 無 | — | — | — |
| 李詩雅的安全屋<br>Li Shiya's Safehouse | [3761618628](https://steamcommunity.com/sharedfiles/filedetails/?id=3761618628) | ❌ 無 | — | — | ✅ 1 條 |
| 麥田鎮<br>Wheatfield Town | [3835967037](https://steamcommunity.com/sharedfiles/filedetails/?id=3835967037) | ❌ 無 | — | — | ✅ 7 條 |
| 研究設施<br>Research Facility | [3826245228](https://steamcommunity.com/sharedfiles/filedetails/?id=3826245228) | ❌ 無 | — | — | — |
| 路易斯維爾貨運港<br>Louisville Shipping Port | [3149613879](https://steamcommunity.com/sharedfiles/filedetails/?id=3149613879) | ❌ 無 | — | — | ✅ 7 條 |
| 三月嶺擴張區<br>March Ridge Expansion | [3846974567](https://steamcommunity.com/sharedfiles/filedetails/?id=3846974567) | ❌ 無 | — | — | ✅ 6 條 |
| C.O.N. 研究測試設施<br>C.O.N. Research & Testing Facility | [3846974567](https://steamcommunity.com/sharedfiles/filedetails/?id=3846974567) | ❌ 無 | — | — | — |
| 陽光農場<br>Sunshine Farm | [3569932518](https://steamcommunity.com/sharedfiles/filedetails/?id=3569932518) | ❌ 無 | — | — | — |
| 常春藤湖鎮<br>Lake Ivy Township | [3840538897](https://steamcommunity.com/sharedfiles/filedetails/?id=3840538897) | ❌ 無 | — | — | ✅ 98 條 |
| 常春藤湖鎮（屋頂修正版）<br>Lake Ivy Township (Roof Fix) | [3840538897](https://steamcommunity.com/sharedfiles/filedetails/?id=3840538897) | ❌ 無 | — | — | ✅ 98 條 |
| 瑞德叔叔的地堡<br>Uncle Red's Bunker | [3636964628](https://steamcommunity.com/sharedfiles/filedetails/?id=3636964628) | ✅ 1 條 | — | — | — |
| 瑞德叔叔的地堡（重製版）<br>Uncle Red's Bunker (Remaster) | [3636964628](https://steamcommunity.com/sharedfiles/filedetails/?id=3636964628) | ✅ 1 條 | — | — | — |
| 瑞德叔叔的地堡（Redux 版）<br>Uncle Red's Bunker (Redux) | [3636964628](https://steamcommunity.com/sharedfiles/filedetails/?id=3636964628) | ✅ 1 條 | — | — | — |
| 路易斯維爾購物中心基地<br>Louisville Mall Base | [3540209438](https://steamcommunity.com/sharedfiles/filedetails/?id=3540209438) | ❌ 無 | — | — | — |
| 羅斯伍德錄影帶店與槍店<br>Rosewood VHS & Gun Stores | [3756111134](https://steamcommunity.com/sharedfiles/filedetails/?id=3756111134) | ❌ 無 | — | — | ✅ 1 條 |
| 西點消防局與商場<br>Westpoint Fire and Mall | [3673217333](https://steamcommunity.com/sharedfiles/filedetails/?id=3673217333) | ❌ 無 | — | — | ✅ 3 條 |
| 雷克斯木屋<br>Rex Log House | [3845188934](https://steamcommunity.com/sharedfiles/filedetails/?id=3845188934) | ❌ 無 | — | — | — |
| 雷克斯木屋（困難版）<br>Rex Log House (Harder) | [3845188934](https://steamcommunity.com/sharedfiles/filedetails/?id=3845188934) | ❌ 無 | — | — | — |
| 萊恩的農場<br>Ryan's Farm | [3789324845](https://steamcommunity.com/sharedfiles/filedetails/?id=3789324845) | ❌ 無 | — | — | ✅ 1 條 |
| 羅騰鎮<br>Rottentown | [3855235569](https://steamcommunity.com/sharedfiles/filedetails/?id=3855235569) | ❌ 無 | — | — | ✅ 13 條 |
| 三月嶺軍事基地<br>March Ridge Military Base | [3857349352](https://steamcommunity.com/sharedfiles/filedetails/?id=3857349352) | ✅ 6 條 | ✅ 6 條 | — | — |
