#!/usr/bin/env python3
"""支援地圖更新追蹤器（每日排程；架構沿用 MinidoracatModLangFor42 scripts/tracker.py）。

watchlist＝Steam「支援地圖收藏」3766382352（發現來源，發版流程本來就會維護），
排除自家項目（creator=OWN_CREATOR 者）；state 是附加式帳本（merge、永不 prune），
收藏瞬時異常不會毀基準。兩軸偵測：

MOD 軸（time_updated 變動）→ steamcmd 下載該項 → hash 圖資（media/maps/ 的
  .lotheader/.lotpack/.bin＋mod 自帶 texturepack/.tiles）→ 與基準比對 →
  issue 直接標「需重渲（哪些 mapDir、bounds 是否變動）」或「免重渲（僅腳本/loot）」；
  項目裡新出現的 mod ID 或地圖目錄另標 🆕（要收錄，不是重渲）。
  材質包軸（同一條 MOD 軸，watchlist 多一組來源）：收藏只含地圖 MOD，地圖 require= 的
  tile pack 不在其中——材質包單獨更新時原本零 issue、圖靜默停在舊材質（2026-08-12
  Tikitown＋Drazion's Tilepack 同批更新實案）。清單由本機 `deps-scan` 由註冊表推導成
  tracker-state/tile_deps.json（進版控），命中者 issue 改標「需重渲受影響地圖（N 張）」。
  下架（API result=9，且更新紀錄頁讀不到；不公開項目 API 也回 9，見 probe_unlisted）→
  開「[地圖下架]」issue 一次；自下輪起不再查詢（tombstone 保留），
  重新上架要恢復追蹤＝手動把 state 該項 removed 改回 false。
  不公開項目的更新紀錄頁讀不到（429 等）→ diff 用 steamcmd 匿名下載、讀 acf 的 timeupdated 補判
  （resolve_probe）；兩種都失敗連續 PROBE_FAIL_ISSUE 輪 → 開「[追蹤失敗]」issue（計數記在
  state 該項 probe_fail；讀到或補判成功就歸零），提示本機用 steamcmd acf 補判。
  首次見到（含 --bootstrap 首建）→ 靜默記基準，零 issue。收錄的地圖要在收錄時本機
  `accept` 先記基準：CI 首見時記的是當下版本，收錄到加進收藏之間的上游更新會被吞掉
  （2026-10-29 摩爾修車廠；verify_mod 擋註冊項目不在 timestamps.json）。
  道路資料（同一次下載）：掃 streets.xml／worldmap.xml → 本包 pin（街名翻譯／道路修正／
  補充道路）對不上作者現況、或本包沒翻路名的地圖作者新增／變更道路 → issue 加「🛣️」
  待處理行（關閉前累積保留）；本包沒資料的地圖作者移除道路 → 「ℹ️」行。
  tracker-state/road_status.json 與公開清單 docs/road-data.md 隨 state 一起更新
  （純函式在 road_status.py，verify_mod 共用）。
遊戲軸（public branch buildid 變動，steamcmd app_info_print）→ 開「[遊戲更新]」
  issue 提醒評估全量重渲（42.20 案例：主世界 950 cells 變更）。

CI 三 job（權限逐 job 最小化；diff 下載第三方內容故無 GitHub 寫權限，只靜態 hash 絕不執行）：
  check --out changed.json   查時間戳＋分類（contents:read）
  diff  --in --out --steamcmd  下載變更項＋追蹤失敗補判＋hash 判定＋查遊戲 buildid（contents:read）
  issue --in mapdiff.json    冪等開/更 issue＋commit state（issues+contents:write）
本機：
  run --dry-run       查詢＋印計畫（零 issue、不寫 state）
  run --bootstrap     首建 timestamps 基準（零 issue）
  hash-baseline --steamcmd <exe> [--client-root <dir>]
                      對全部追蹤項建圖資基準（先自行 steamcmd 批次下載）；
                      給 --client-root 時同時報告新舊副本 drift（渲染來源過期偵測）
  deps-scan [--prefer <dir>]
                      掃註冊地圖的材質包依賴 → tile_deps.json（新增/移除地圖後要重跑）
  road-scan [--prefer <dir>] [--write --only <id>… | --write --all]
                      掃全部註冊地圖的作者道路資料，比對 road_status.json 與本包 pin；
                      --write 更新 road_status.json＋重新生成 docs/road-data.md，必須指定範圍：
                      --only 只寫這幾項（其他項目原樣保留）、--all 整份重建
                      （有註冊地圖缺本機副本就拒寫）
  accept <id> --steamcmd <exe> [--time-updated <epoch>]
                      收錄新地圖時建基準，或 CI 還沒開 issue 就先處理掉的上游更新：一次寫入／推進
                      該項的 timestamps／mapdata_hashes／road_status 三份基準（本機副本過期就拒絕）
  self-test           零網路自我測試

state（tracker-state/timestamps.json＋mapdata_hashes.json＋road_status.json）進版控；
gh 任一步失敗即中止、state 不推進，下一輪由 issue body marker 冪等自癒（不會重複開）。
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import random
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Callable
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode

PROJECT_ROOT = Path(__file__).resolve().parents[1]
STATE_JSON = PROJECT_ROOT / "tracker-state" / "timestamps.json"
MAPDATA_JSON = PROJECT_ROOT / "tracker-state" / "mapdata_hashes.json"
TILEDEPS_JSON = PROJECT_ROOT / "tracker-state" / "tile_deps.json"

COLLECTION_ID = "3766382352"  # 支援地圖收藏（含全部地圖 MOD＋自家系列 MOD）
GAME_APPID = "108600"  # Project Zomboid
# Minidoracat 的 steamID64：排除收藏內自家項目用。寫死而非查本包 detail 推導——
# 否則本包被隱藏/暫下架時追蹤器天天死（自傷 kill switch）。日後多帳號改 set 即可。
OWN_CREATOR = "76561198033176898"

COLLECTION_API = "https://api.steampowered.com/ISteamRemoteStorage/GetCollectionDetails/v1/"
DETAILS_API = "https://api.steampowered.com/ISteamRemoteStorage/GetPublishedFileDetails/v1/"
RESULT_OK = 1
RESULT_NOT_FOUND = 9  # 已下架 / 隱藏 / 不公開（unlisted）/ 無效 ID
CHANGELOG_URL = "https://steamcommunity.com/sharedfiles/filedetails/changelog/{}"
_CHANGELOG_TS_RE = re.compile(r'<p id="(\d{9,})"')
_ITEM_TITLE_RE = re.compile(r'<div class="workshopItemTitle">([^<]*)</div>')

# 圖資判定：只 hash 會影響 pyramid 渲染的檔案
RENDER_EXTS = {".lotheader", ".lotpack", ".bin"}  # media/maps/<dir>/ 底下的 cell 圖資
ASSET_EXTS = {".pack", ".tiles"}  # mod 自帶材質/tiles（變了＝該 mod 全部地圖要重渲）
_CELL_RE = re.compile(r"^(\d+)_(\d+)\.lotheader$", re.IGNORECASE)

# issue 冪等：單一共通 label + body 首個 HTML marker（只認第一個，防上游字串偽造）
ISSUE_LABEL = "tracker"
TYPE_UPDATE = "update"
TYPE_REMOVED = "removed"
TYPE_GAME = "game"
TYPE_PROBE = "probe"  # 不公開項目連續讀不到更新紀錄頁（追蹤失敗）
PROBE_FAIL_ISSUE = 2  # 連續失敗幾輪開 issue：一輪 429 很常見（10-28～10-31 四輪三輪），兩輪才升級
_MARKER_RE = re.compile(
    r"<!--\s*map-tracker:type=(?P<type>[^;]+);id=(?P<id>[^;]+);hash=(?P<hash>[^;\s]+)\s*-->"
)


def make_marker(issue_type: str, workshop_id: str, content_hash: str) -> str:
    return f"<!-- map-tracker:type={issue_type};id={workshop_id};hash={content_hash} -->"


def parse_marker(body: str) -> tuple[str, str, str] | None:
    m = _MARKER_RE.search(body)
    return (m["type"], m["id"], m["hash"]) if m else None


def neutralize(text: str) -> str:
    """中和上游字串（地圖標題、mapDir 等）：HTML comment 邊界（防偽 marker）＋換行摺疊
    （防多行 title/log 注入）＋backtick 逸出（供 body 以 code span 包覆防 markdown 注入）。"""
    text = text.replace("<!--", "<!ˍ--").replace("-->", "--ˍ>")
    text = " ".join(text.split())
    return text.replace("`", "ˋ")


def warn(msg: str) -> None:
    """GitHub Actions annotation（浮上 run summary）；本機與 self-test 退化為純文字，
    免得自測的故意觸發案例在 CI 變成 run 註記雜訊。"""
    on_ci = os.environ.get("GITHUB_ACTIONS") == "true" and not os.environ.get("TRACKER_SELF_TEST")
    print(f"::warning::{msg}" if on_ci else f"  ⚠️ {msg}")


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fmt_ts(epoch) -> str:
    if not epoch:
        return "（未知）"
    utc = datetime.fromtimestamp(int(epoch), timezone.utc)
    tw = utc.astimezone(timezone(timedelta(hours=8)))
    return f"{utc:%Y-%m-%d %H:%M} UTC（台灣 {tw:%m-%d %H:%M}）"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write_json(path: Path, data: dict) -> None:
    """原子寫出：同目錄暫存檔再 os.replace（Windows 目標被占用時短重試）。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    tmp = path.with_name(path.name + ".tmp")
    try:
        tmp.write_text(text, encoding="utf-8", newline="\n")
        for attempt in range(3):
            try:
                os.replace(tmp, path)
                break
            except PermissionError:
                if attempt == 2:
                    raise
                time.sleep(0.3)
    finally:
        tmp.unlink(missing_ok=True)


# ============================================================
# Steam Web API（免 key、批次、429/5xx 退避）
# ============================================================
def _post_form(url: str, params: list[tuple[str, str]], timeout: float = 30.0) -> dict:
    data = urlencode(params).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "minimap-map-tracker/1"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _with_retry(
    call: Callable[[], object],
    *,
    max_retries: int = 5,
    base_delay: float = 1.0,
    jitter: float = 0.5,
    sleep: Callable[[float], None] = time.sleep,
):
    """429/5xx 用 Retry-After + 指數退避 + jitter 重試；其他錯誤直接拋。"""
    for attempt in range(max_retries + 1):
        try:
            return call()
        except urllib.error.HTTPError as exc:
            retryable = exc.code == 429 or 500 <= exc.code < 600
            if not retryable or attempt >= max_retries:
                raise
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            if retry_after and retry_after.strip().isdigit():
                delay = float(retry_after.strip())
            else:
                delay = base_delay * (2**attempt)
            sleep(delay + random.uniform(0.0, jitter))
        except OSError:  # URLError 之外還有裸 TimeoutError/ConnectionResetError（皆 OSError）
            if attempt >= max_retries:
                raise
            sleep(base_delay * (2**attempt) + random.uniform(0.0, jitter))
    raise RuntimeError("unreachable")  # pragma: no cover


def fetch_collection_children() -> list[str]:
    """查收藏子項目 ID（依 sortorder；只收一般項目 filetype=0）。失敗/空清單即中止。"""
    params = [("collectioncount", "1"), ("publishedfileids[0]", COLLECTION_ID)]
    resp = _with_retry(lambda: _post_form(COLLECTION_API, params))
    colls = resp.get("response", {}).get("collectiondetails", [])
    if not colls or int(colls[0].get("result", 0)) != RESULT_OK:
        print("❌ 收藏查詢失敗（result != 1），中止。", file=sys.stderr)
        sys.exit(1)
    children = colls[0].get("children") or []
    ids = [
        str(c["publishedfileid"])
        for c in sorted(children, key=lambda c: int(c.get("sortorder", 0)))
        if int(c.get("filetype", 0)) == 0 and str(c.get("publishedfileid", "")).isdigit()
    ]
    if not ids:
        print("❌ 收藏子項目為空（疑似 API 異常或收藏被清空），中止。", file=sys.stderr)
        sys.exit(1)
    return ids


def _details_from_response(resp: dict) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for detail in resp.get("response", {}).get("publishedfiledetails", []):
        pid = str(detail.get("publishedfileid", ""))
        if pid:
            out[pid] = detail
    return out


def _fetch_batch(ids: list[str]) -> dict[str, dict]:
    params: list[tuple[str, str]] = [("itemcount", str(len(ids)))]
    for i, wid in enumerate(ids):
        params.append((f"publishedfileids[{i}]", wid))
    return _details_from_response(_with_retry(lambda: _post_form(DETAILS_API, params)))


def fetch_details(ids: list[str], *, batch: int = 18) -> dict[str, dict]:
    """批次查全部 ID → 缺漏 ID 逐項重試一次。回傳 {id: detail}。"""
    result: dict[str, dict] = {}
    for start in range(0, len(ids), batch):
        result.update(_fetch_batch(ids[start : start + batch]))
    for wid in [w for w in ids if w not in result]:
        try:
            result.update(_fetch_batch([wid]))
        except OSError as exc:  # 含 HTTPError/URLError/TimeoutError
            print(f"  ⚠️ 缺漏重試失敗 {wid}: {exc}", file=sys.stderr)
    return result


def _get_text(url: str, timeout: float = 30.0) -> str:
    """GET 一頁（steamcommunity 常回 429，走同一套退避重試）。"""
    def call() -> str:
        req = urllib.request.Request(url, headers={"User-Agent": "minimap-map-tracker/1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")
    return _with_retry(call)


def probe_unlisted(
    details: dict[str, dict], *, get: Callable[[str], str] = _get_text,
    failed: set[str] | None = None,
) -> dict[str, dict]:
    """API result=9 不一定是下架：不公開（unlisted）的項目 GetPublishedFileDetails 也回 9，
    但頁面、更新紀錄與匿名 steamcmd 下載都照常（Dirkerdam Map Fix #62，2026-10-27）。
    對 result=9 的項目讀更新紀錄頁：有紀錄＝還拿得到，換成 result=1＋最新一筆的時間
    （公開項目的這個值等於 API 的 time_updated）照常追蹤；錯誤頁或認不出的頁面維持 9，
    照舊開下架 issue。讀取失敗（429、逾時）＝本輪不判，從 details 拿掉（state 不推進、
    下輪再試）：下架會 tombstone、從此不再查詢，一次 429 不該留下永久結果。
    給 failed 時把讀取失敗的 id 加進去：classify 據此累計連續失敗輪數，diff 再用 steamcmd
    補判（resolve_probe），補判也失敗才留著計數（追蹤失敗 issue）。"""
    out = dict(details)
    for wid, detail in details.items():
        if int(detail.get("result", 0)) != RESULT_NOT_FOUND:
            continue
        try:
            text = get(CHANGELOG_URL.format(wid))
        except OSError as exc:  # 含 HTTPError（429）/URLError/TimeoutError
            warn(f"id={wid} API result=9，更新紀錄頁讀不到（{exc}）")
            del out[wid]
            if failed is not None:
                failed.add(wid)
            continue
        stamps = [int(s) for s in _CHANGELOG_TS_RE.findall(text)]
        title = _ITEM_TITLE_RE.search(text)
        if stamps and title:
            out[wid] = {"publishedfileid": wid, "result": RESULT_OK, "time_updated": max(stamps),
                        "title": html.unescape(title.group(1)).strip()}
            print(f"  ℹ️ {wid} 不公開（API result=9、更新紀錄頁可讀），照常追蹤")
    return out


def coverage_guard(ids: list[str], details: dict[str, dict]) -> None:
    """API 覆蓋率檢查：有效回應（result=1/9）全空或缺 >50% 視為 API 異常 → 非零退出
    （避免把 rate-limit 之類的系統性怪 result 誤判為「全數無變更」而綠燈失效）。"""
    total = len(ids)
    if total == 0:
        return
    got = sum(
        1 for wid in ids
        if int(details.get(wid, {}).get("result", 0)) in (RESULT_OK, RESULT_NOT_FOUND)
    )
    print(f"  查得 {got}/{total} 筆有效 API 回應")
    if got < total:
        # GitHub Actions annotation：浮上 run summary，排程綠燈也看得到
        warn(f"Steam API 有效回應缺 {total - got}/{total} 筆（缺項 state 不推進，下輪重試）")
    if got == 0:
        print("❌ ids 非空但有效 API 回應全空，中止（疑似 API 故障/封鎖）。", file=sys.stderr)
        sys.exit(1)
    if (total - got) / total > 0.5:
        print("❌ API 有效回應缺項比例 > 50%，中止（疑似 API 異常）。", file=sys.stderr)
        sys.exit(1)


# ============================================================
# 圖資 hash（重渲需求精準判定）
# ============================================================
def _file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


_VERSION_DIR_RE = re.compile(r"^42(\.\d+)*$")  # B42 版本資料夾：42、42.0、42.13…


def _b42_mods(root: Path) -> list[tuple[Path, list[Path]]]:
    """workshop item 根 → [(mod 資料夾, B42 有效內容基底)]。mods/<name>/ 有 42* 版本資料夾 →
    只取 42*＋common（排除 B41 根層副本——雙版本 mod 的根層 media/maps 是 B41 資料，混入會造成
    假「需重渲」與錯誤 bounds）；無版本資料夾 → 取該 mod 根。無 mods/ 佈局時
    以同一規則套用在 item 根（防禦性退路）。"""
    def bases_for(mod: Path) -> list[Path]:
        vers = sorted(d for d in mod.iterdir() if d.is_dir() and _VERSION_DIR_RE.match(d.name))
        if not vers:
            return [mod]
        common = mod / "common"
        return vers + ([common] if common.is_dir() else [])

    mods_dirs = sorted(d for d in root.glob("mods/*") if d.is_dir())
    return [(mod, bases_for(mod)) for mod in (mods_dirs or [root])]


def _b42_mod_id(mod: Path) -> str | None:
    """引擎採用的 mod.info 的 id=：版本資料夾（新→舊）、common、mod 根，取第一份存在的
    （ChooseGameInfo.readModInfoAux）。common／根層的 id 可以和版本資料夾不同
    （柳溪堡壘 Map Only 的 common 照抄 2026 版的 id），不能只讀 common。"""
    vers = sorted((d for d in mod.iterdir() if d.is_dir() and _VERSION_DIR_RE.match(d.name)),
                  key=lambda d: [int(x) for x in d.name.split(".")], reverse=True)
    for d in (*vers, mod / "common", mod):
        try:
            text = (d / "mod.info").read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        m = re.search(r"(?m)^id=(.*)$", text)
        return m[1].strip() if m else None
    return None


def hash_mod_mapdata(root: Path) -> dict:
    """workshop item 根目錄 → {"maps": {mapDir: {"hash", "bounds"}}, "assets": <hash>,
    "mods": {mod id: [它提供的 mapDir]}}。
    只掃 B42 有效內容基底的 media/maps/（錨定固定路徑，不用啟發式找 "maps" 片段——
    上游資料夾名恰為 maps 時啟發式會讓整包圖資隱形）；maps 只含 RENDER_EXTS
    （cell 圖資，僅靜態 hash、絕不執行）；bounds 由 lotheader 檔名 cell 座標推
    （×256、右/下排他，同 Lua 註冊表約定）。路徑以基底為相對根（版本資料夾改名
    不影響 hash）。同名 mapDir 跨 mod 資料夾合併成一份 hash，所以同一項目新增變體資料夾
    時只看 maps／assets 分不出來，靠 mods（只列有圖資的 mod）讓判定找出新出現的 mod ID。"""
    per_map: dict[str, list] = {}
    cells: dict[str, list] = {}
    assets: list = []
    mods: dict[str, set] = {}
    for mod, bases in _b42_mods(root):
        provided: set[str] = set()
        for base in bases:
            maps_dir = base / "media" / "maps"
            if maps_dir.is_dir():
                for d in sorted(p for p in maps_dir.iterdir() if p.is_dir()):
                    for f in sorted(d.rglob("*")):
                        if not f.is_file() or f.suffix.lower() not in RENDER_EXTS:
                            continue
                        rel = f.relative_to(base).as_posix().lower()
                        per_map.setdefault(d.name, []).append((rel, _file_sha256(f)))
                        provided.add(d.name)
                        m = _CELL_RE.match(f.name)
                        if m:
                            cells.setdefault(d.name, []).append((int(m.group(1)), int(m.group(2))))
            for f in sorted(base.rglob("*")):
                if f.is_file() and f.suffix.lower() in ASSET_EXTS:
                    assets.append((f.relative_to(base).as_posix().lower(), _file_sha256(f)))
        mod_id = _b42_mod_id(mod)
        if provided and mod_id:
            mods.setdefault(mod_id, set()).update(provided)
    maps = {}
    for name, entries in per_map.items():
        digest = hashlib.sha256(json.dumps(sorted(entries)).encode("utf-8")).hexdigest()
        box = None
        if cells.get(name):
            xs = [c[0] for c in cells[name]]
            ys = [c[1] for c in cells[name]]
            box = [min(xs) * 256, min(ys) * 256, (max(xs) + 1) * 256, (max(ys) + 1) * 256]
        maps[name] = {"hash": digest, "bounds": box}
    assets_hash = hashlib.sha256(json.dumps(sorted(assets)).encode("utf-8")).hexdigest()
    return {"maps": maps, "assets": assets_hash,
            "mods": {mod_id: sorted(dirs) for mod_id, dirs in sorted(mods.items())}}


def build_verdict(old: dict | None, new: dict) -> dict:
    """新舊圖資 hash → 重渲判定。新出現的 mapDir 進 new_dirs、不算重渲（要照新增地圖處理）；
    new_mods＝基準沒有的 mod ID（舊基準還沒記 mods 時不判，免得整項誤報成新 ID）。"""
    if old is None:
        return {"status": "no_baseline", "changed_maps": sorted(new["maps"]), "bounds_changed": {}}
    old_maps, new_maps = old.get("maps", {}), new["maps"]
    new_dirs = sorted(set(new_maps) - set(old_maps))
    changed = sorted(
        d for d in set(old_maps) | set(new_maps)
        if d not in new_dirs and old_maps.get(d, {}).get("hash") != new_maps.get(d, {}).get("hash")
    )
    bounds_changed = {}
    for d in changed:
        ob = old_maps.get(d, {}).get("bounds")
        nb = new_maps.get(d, {}).get("bounds")
        if ob != nb:  # 含 None 側：移除/無法解析的轉移也要浮出，不可靜默
            bounds_changed[d] = [ob, nb]
    old_mods = old.get("mods")
    new_mods = {} if old_mods is None else {
        m: dirs for m, dirs in new.get("mods", {}).items() if m not in old_mods}
    if old.get("assets") != new["assets"]:
        status = "assets"
    elif changed or new_dirs:
        status = "maps"
    else:
        status = "none"
    return {"status": status, "changed_maps": changed, "bounds_changed": bounds_changed,
            "new_dirs": new_dirs, "new_mods": new_mods}


def verdict_section(verdict: dict | None, *, tilepack_used_by: list | None = None) -> list[str]:
    """issue body 的「圖資判定」段（mapDir 名屬上游可控字串 → neutralize＋code span）。
    tilepack_used_by 給定時＝材質包 issue：判定改以「受影響地圖」表述（材質包自己沒有
    media/maps，套用地圖用語會變成沒有地圖的「全部地圖」空指示）。"""
    if verdict is None:
        return []
    lines = ["", "### 圖資判定（自動）", ""]
    status = verdict.get("status")
    if tilepack_used_by is not None:
        # zip 名來自本 repo 註冊表（非上游），仍統一 neutralize：與地圖路徑同一防注入紀律
        zips = "、".join(f"`{neutralize(str(u.get('zip', '')))}`" for u in tilepack_used_by)
        if status == "none":
            lines.append("- ✅ **免重渲**：本次更新未動材質／tiles（僅腳本、說明等）。"
                         "若下方無「尚未處置的先前判定」即可關閉本 issue。")
        elif status == "no_baseline":
            lines.append(f"- ⚠️ **無基準（本次已建立）**：無法比對，建議重渲以保險 → {zips}")
        elif status in ("maps", "assets"):
            lines.append(f"- 🔴 **需重渲受影響地圖（{len(tilepack_used_by)} 張）**："
                         f"材質包內容變更 → {zips}")
        else:
            note = neutralize(str(verdict.get("note", "")))
            lines.append(f"- ⚠️ **無法判定**：{note}——請依 Workshop 更新紀錄人工判斷。")
        return lines
    names = "、".join(f"`{neutralize(str(d))}`" for d in verdict.get("changed_maps", []))
    if status == "none":
        lines.append("- ✅ **免重渲**：本次更新未動地圖圖資／材質（僅腳本、loot 等）。"
                     "若下方沒有 🛣️ 道路項目與「尚未處置的先前判定」即可關閉本 issue。")
    elif status == "maps":
        if names:  # 只有新地圖目錄時沒有要重渲的，交給下方 🆕
            lines.append(f"- 🔴 **需重渲**：圖資變更 mapDir {names}")
    elif status == "assets":
        lines.append("- 🔴 **需重渲（該 MOD 全部地圖）**：mod 自帶材質/tiles 變更"
                     + (f"；圖資亦變更 {names}" if names else ""))
    elif status == "no_baseline":
        lines.append("- ⚠️ **無基準（本次已建立）**：無法比對，建議重渲以保險。")
    else:
        note = neutralize(str(verdict.get("note", "")))
        lines.append(f"- ⚠️ **無法判定**：{note}——請依 Workshop 更新紀錄人工判斷。")
    for d, pair in sorted(verdict.get("bounds_changed", {}).items()):
        ob = pair[0] if pair[0] else "（無法解析）"
        nb = pair[1] if pair[1] else "（無法解析）"
        lines.append(f"- ⚠️ bounds 變動 `{neutralize(str(d))}`：{ob} → {nb}（**記得同步 Lua 註冊表**）")
    covered: set[str] = set()
    for mod_id, dirs in sorted(verdict.get("new_mods", {}).items()):
        covered.update(dirs)
        where = "、".join(f"`{neutralize(str(d))}`" for d in dirs)
        lines.append(f"- 🆕 **新 mod ID** `{neutralize(str(mod_id))}`（地圖目錄 {where}）：不是重渲——"
                     "照 maps.md「同地圖多 mod ID 變體」逐檔比對，圖像相同就加 alias、不同就照「新增一張地圖」；"
                     "同名地圖目錄與材質的 hash 會跟著變，上方 🔴 先確認原資料夾有沒有動")
    for d in verdict.get("new_dirs", []):
        if d not in covered:
            lines.append(f"- 🆕 **新地圖目錄** `{neutralize(str(d))}`：不是重渲——"
                         "先查是哪個 mod ID 提供，再照 maps.md「新增一張地圖」")
    return lines


# 🛣️＝道路資料待處理（見 road_status.judge）、🆕＝新 mod ID／新地圖目錄待收錄：與需重渲同樣是
# 「還沒做的工作」，關閉前累積保留
_CARRY_LINE_RE = re.compile(r"^- (🔴|⚠️ bounds 變動|🛣️|🆕)")


def road_section(road_lines: list[str]) -> list[str]:
    """issue body 的「道路資料判定」段；road_lines＝已格式化的 `- 🛣️／ℹ️ …` 行。"""
    if not road_lines:
        return []
    lines = ["", "### 道路資料判定（自動）", "", *road_lines]
    if any(ln.startswith("- 🛣️") for ln in road_lines):
        lines += ["", "**🛣️ 項目處理完才能關閉本 issue**（即使上方圖資判定為免重渲）。"]
    return lines


def finalize_update_plan(plan: dict, verdict: dict | None, prev_body: str = "",
                         road_lines: list[str] | None = None) -> dict:
    """圖資判定與道路判定併入 update plan。content_hash 綁 (tu, status, carry 集合,
    🛣️ 行)——判定從 unknown 解決、carry 或道路待處理項變動時 hash 變 → comment 路徑會更新 body。
    carry＝既有 open issue body 內的 🔴/bounds/🛣️ 行（未處置的先前判定）：後續
    「免重渲」增量不得覆寫掉還沒做的重渲／道路工作，關閉 issue 才清空。"""
    if verdict is None:
        return plan
    status = verdict.get("status", "unknown")
    # 材質包 plan 帶 used_by → 判定段改用「受影響地圖」表述（見 verdict_section）
    section = verdict_section(verdict, tilepack_used_by=plan.get("tilepack_used_by"))
    road = road_section(road_lines or [])
    current = {ln for ln in section + road if _CARRY_LINE_RE.match(ln)}
    carried = sorted(
        ln for ln in prev_body.split("\n")
        if _CARRY_LINE_RE.match(ln) and ln not in current
    )
    road_todo = sorted(ln for ln in road if ln.startswith("- 🛣️"))
    new_hash = hashlib.sha256(
        (f"update|{plan['workshop_id']}|{plan['new_tu']}|{status}|{'|'.join(carried)}"
         f"|{_used_by_digest(plan.get('tilepack_used_by'))}|{'|'.join(road_todo)}").encode("utf-8")
    ).hexdigest()
    lines = plan["body"].split("\n")
    lines[0] = make_marker(TYPE_UPDATE, plan["workshop_id"], new_hash)
    body_lines = lines + section + road
    if carried:
        body_lines += ["", "### 尚未處置的先前判定（處理完成後關閉本 issue）", "", *carried]
    comment = plan["comment"] + f"（圖資判定：{status}" + (
        f"；道路待處理 {len(road_todo)} 項" if road_todo else "") + (
        f"；另有 {len(carried)} 項先前判定未處置）" if carried else "）")
    return {**plan, "content_hash": new_hash, "body": "\n".join(body_lines), "comment": comment}


def apply_verdict_state(old_items: dict, meta: dict, verdicts: dict) -> dict:
    """unknown 判定（下載/hash 失敗）→ 撤回該項 timestamp 推進，明日 classify 重新
    偵測到同一更新 → diff 重試（否則 unknown 成終局、失敗項永不重試）。
    首見＋失敗 → 整項撤回（下輪仍視為首見）。"""
    out = dict(meta)
    for wid, v in verdicts.items():
        if v.get("status") != "unknown":
            continue
        if wid not in old_items:
            out.pop(wid, None)
        elif wid in out:
            out[wid] = {**out[wid], "time_updated": old_items[wid].get("time_updated")}
    return out


# ============================================================
# 道路資料（純函式在 road_status.py；延後匯入：check／run 用不到）
# ============================================================
def _code(text: str) -> str:
    """上游字串（地圖目錄）→ issue 內安全的 code span。"""
    return f"`{neutralize(str(text))}`"


def road_judgments(new_roads: dict, status: dict, pins: dict,
                   now: str) -> tuple[dict[str, list[str]], dict]:
    """diff 的 new_roads → ({wid: issue 的 `- 🛣️／ℹ️` 行}, 新 road_status items)。
    只處理本包相關 item（註冊地圖所在或有 pin）：材質包等無關項不進狀態檔。
    new_roads 只含成功下載項 ⇒ 失敗項的 items 原樣保留（同 mapdata 只推進成功子集）。"""
    import road_status as rs

    registered = rs.registered_dirs(status)
    relevant = set(registered) | {wid for wid, _d in pins}
    scanned = {
        wid: v["maps"] for wid, v in new_roads.items()
        if wid in relevant and isinstance(v, dict) and isinstance(v.get("maps"), dict)
    }
    old_items = status.get("items", {})
    lines: dict[str, list[str]] = {}
    for wid, maps in scanned.items():
        old = old_items.get(wid)
        found = rs.judge(wid, old.get("maps") if isinstance(old, dict) else None, maps, pins,
                         registered.get(wid, set()))
        lines[wid] = [f"- {rs.describe(f, _code)}" for f in found]
    return lines, rs.merge_items(old_items, scanned, now)


def write_road_doc(status: dict) -> bool:
    """依狀態重新生成公開清單；內容有變才寫。回傳是否寫入。"""
    import road_status as rs

    doc = PROJECT_ROOT / rs.DOC_REL
    text = rs.render_doc(PROJECT_ROOT, status)
    if doc.is_file() and doc.read_text(encoding="utf-8") == text:
        return False
    doc.parent.mkdir(parents=True, exist_ok=True)
    doc.write_text(text, encoding="utf-8", newline="\n")
    return True



# ============================================================
# 材質包依賴（地圖 require= 的 tile pack）
# ============================================================
def _item_root(root: Path) -> Path | None:
    """mod 根目錄（<content>/108600/<wid>/mods/<name>）→ workshop item 根；認不出回 None。
    錨定 appid 的下一層而非固定往上數幾層——同一 mod 可能來自
    `<wid>/mods/<name>` 或 `<wid>/mods/<name>/42` 兩種深度。"""
    for parent in root.parents:
        if parent.name.isdigit() and parent.parent.name == GAME_APPID:
            return parent
    return None


def _workshop_id_of(root: Path) -> str | None:
    item = _item_root(root)
    return item.name if item else None


def build_tile_deps(
    entries: list[dict], idx: dict, requires: dict, alts: dict | None = None
) -> tuple[dict[str, dict], dict[str, list[str]]]:
    """註冊表 entries＋workshop 索引 → ({tile pack workshop id: {mod_ids, used_by}}, 診斷)。

    診斷三類「掃不到＝清單少一項」的來源，全部必須可見（少一項不會壞掉、只會靜靜
    失去追蹤，正是本功能要消滅的失效模式）：
      unresolved_maps ＝地圖本體無本機副本（該圖的依賴整組看不到）
      missing_deps    ＝require= 指名但本機沒有的 mod（B41 時代的 require 常含
                        B42 用不到、從未安裝的包，故不當硬錯，但要列出來）
      unlocatable_deps＝有本機副本卻推不出 workshop id（不在 workshop 佈局下）

    追蹤範圍刻意等同「渲染時實際餵給 pzmap 的 --mod 集合」（rebuild_pyramids 的
    deps 解析同一份 requires/idx），追蹤器與渲染器才不會對「什麼會影響輸出」有兩套看法。
    同一 Workshop 項目內的 mod 不另外追蹤（本體更新時本來就會偵測到）。
    純函式、不碰檔案系統：workshop id 由路徑推導，故 self-test 可直接餵假 Path。例外是同一 mod id
    由多個 Workshop 項目宣告（alts，Coryerdon 舊移植與 2026 移植版）：要看 media/maps 依 mapDir 挑。"""
    alts = alts or {}

    def resolve(entry: dict) -> tuple[Path, list[str]] | None:
        mid = entry["mapMod"]
        if mid not in idx:
            return None
        if mid not in alts:
            return idx[mid], requires.get(mid, [])
        import rebuild_pyramids as rp  # 延後匯入：CI 的 check/diff/issue 用不到
        hit = rp.entry_root(idx, requires, alts, entry)
        return (hit[0], hit[2]) if hit else None

    items: dict[str, dict] = {}
    seen_zip: set[str] = set()
    unresolved: list[str] = []
    unlocatable: set[str] = set()
    missing_deps: set[str] = set()
    for entry in entries:
        zip_name = entry["zip"]
        if zip_name in seen_zip:
            continue
        resolved = resolve(entry)
        if resolved is None:
            # alias 條目（互斥變體共用同 zip）：換用同 zip 其他 mapMod 再試，同 rebuild_pyramids
            alt = next((x for x in entries if x["zip"] == zip_name and resolve(x)), None)
            if alt is None:
                # 本機沒有該地圖副本 → 它的材質包依賴這輪看不到。必須浮上來：
                # 靜默略過會讓 tile_deps.json 在缺副本的機器上「掃出較少項目」而砍掉追蹤覆蓋
                unresolved.append(zip_name)
                seen_zip.add(zip_name)
                continue
            entry, resolved = alt, resolve(alt)
        root, reqs = resolved
        seen_zip.add(zip_name)
        map_wid = _workshop_id_of(root)
        for dep_mod in reqs:
            dep_root = idx.get(dep_mod)
            if dep_root is None:
                missing_deps.add(dep_mod)   # 本機沒這個包 → 無從推 workshop id，但要看得見
                continue
            if dep_root == root:
                continue
            dep_wid = _workshop_id_of(dep_root)
            if dep_wid is None:
                # 依賴存在於本機但不在 workshop 佈局下（手動安裝／--prefer 指到怪路徑）：
                # 無 workshop id 就無法追蹤，但靜默略過＝清單無聲少一項，必須回報
                unlocatable.add(dep_mod)
                continue
            if dep_wid == map_wid:
                continue
            item = items.setdefault(dep_wid, {"mod_ids": [], "used_by": []})
            if dep_mod not in item["mod_ids"]:
                item["mod_ids"].append(dep_mod)
            item["used_by"].append(
                {"zip": zip_name, "map_mod": entry["mapMod"], "workshop_id": map_wid or ""}
            )
    # 排序穩定化：掃描順序不得造成 state 假 diff（每日 commit 噪音）
    for item in items.values():
        item["mod_ids"].sort()
        item["used_by"].sort(key=lambda u: (u["zip"], u["map_mod"]))
    return items, {
        "unresolved_maps": sorted(unresolved),
        "missing_deps": sorted(missing_deps),
        "unlocatable_deps": sorted(unlocatable),
    }


def load_tile_deps() -> dict[str, dict]:
    """壞檔/讀不到一律降級為「無材質包追蹤」而非拋出：材質包軸是加值，不該讓一個
    壞掉的附屬 state 檔把整個地圖追蹤軸一起打死（warn 會浮上 CI run summary）。"""
    if not TILEDEPS_JSON.exists():
        return {}
    try:
        items = load_json(TILEDEPS_JSON).get("items", {})
    except (json.JSONDecodeError, OSError, UnicodeDecodeError) as exc:
        warn(f"tile_deps.json 無法解析（{exc}）——本輪材質包不追蹤，地圖軸照常")
        return {}
    return items if isinstance(items, dict) else {}


# ============================================================
# steamcmd（匿名下載 Workshop 內容＋查遊戲 buildid；內容只靜態 hash、絕不執行）
# ============================================================
def steamcmd_run(exe: str, args: list[str], *, timeout: float = 900.0) -> tuple[int, str]:
    proc = subprocess.run(
        [exe, "+login", "anonymous", *args, "+quit"],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout,
    )
    return proc.returncode, (proc.stdout or "") + (proc.stderr or "")


def find_workshop_item(exe: str, wid: str) -> Path | None:
    """steamcmd 下載內容落點（Windows：exe 同層；Linux：家目錄 Steam 變體）。"""
    exe_dir = Path(exe).resolve().parent
    home = Path.home()
    for base in (exe_dir, home / "Steam", home / ".steam" / "steam", home / ".local" / "share" / "Steam"):
        p = base / "steamapps" / "workshop" / "content" / GAME_APPID / wid
        if p.is_dir():
            return p
    return None


def steamcmd_download(exe: str, wid: str, *, retries: int = 1, timeout: float = 900.0) -> Path | None:
    """下載單一 Workshop 項目，回傳內容根目錄；失敗回 None（單項失敗不拖垮整輪）。
    逾時/exe 異常皆吞為 None——CI runner 是拋棄式 VM，逾時遺留的孤兒 steamcmd
    隨 job 結束消滅，不做 process-group 清理。"""
    for _attempt in range(retries + 1):
        try:
            rc, out = steamcmd_run(exe, ["+workshop_download_item", GAME_APPID, wid],
                                   timeout=timeout)
        except (subprocess.TimeoutExpired, OSError):
            time.sleep(5)  # 逾時後殘留行程可能還握著鎖，稍候再試
            continue
        if rc == 0 and f"Downloaded item {wid}" in out:
            root = find_workshop_item(exe, wid)
            if root is not None:
                return root
    return None


def fetch_game_build(exe: str) -> str | None:
    """PZ public branch buildid；失敗回 None（遊戲軸缺席一輪無妨，下輪再試）。"""
    try:
        _rc, out = steamcmd_run(
            exe, ["+app_info_update", "1", "+app_info_print", GAME_APPID], timeout=300.0
        )
    except (subprocess.TimeoutExpired, OSError):
        return None
    m = re.search(r'"public"\s*\{\s*"buildid"\s*"(\d+)"', out)
    return m.group(1) if m else None


# ============================================================
# 變更分類與 issue plan
# ============================================================
def classify(
    map_ids: list[str], details: dict[str, dict], state_items: dict,
    *, tilepack_deps: dict[str, dict] | None = None,
    probe_failed: set[str] | frozenset[str] = frozenset(),
) -> tuple[list[dict], dict[str, dict], int]:
    """回傳 (issue plans, 每 id 的新 state entry, 本輪新基準數)。
    首次見到的 id（不在 state）一律靜默記基準、零 issue——--bootstrap 首建與 CI 首見
    走同一條路；收錄的地圖改由本機 accept 先記基準（見檔頭）。
    tilepack_deps＝{材質包 workshop id: {mod_ids, used_by}}：命中的 id 改走材質包
    plan（時間戳追蹤邏輯完全相同，只有 issue 用語與處置不同）。不給＝行為與原本一致。
    probe_failed＝本輪讀不到更新紀錄頁的 id（probe_unlisted 的 failed）：累計進 entry 的
    probe_fail，連續 PROBE_FAIL_ISSUE 輪起開追蹤失敗 plan（diff 的 steamcmd 補判成功時由
    resolve_probe 撤回）；API 回 1／9 就歸零。"""
    plans: list[dict] = []
    meta: dict[str, dict] = {}
    baselined = 0
    for wid in map_ids:
        used_by = (tilepack_deps or {}).get(wid, {}).get("used_by")
        prev = state_items.get(wid)
        first_seen = prev is None
        prev = prev or {}
        detail = details.get(wid)
        title = (detail or {}).get("title") or prev.get("title") or wid
        # 不記 last_attempt/last_success：只寫不讀的欄位會讓每日排程產生純噪音 commit
        entry = {
            "title": title,
            "time_updated": prev.get("time_updated"),
            "last_result": prev.get("last_result"),
            "removed": prev.get("removed", False),
            "removed_at": prev.get("removed_at"),
        }
        if prev.get("probe_fail"):  # 只在 >0 時存在：既有項目不因新欄位產生噪音 diff
            entry["probe_fail"] = prev["probe_fail"]
        if detail is None:
            if first_seen:
                continue  # 首見＋查無回應：不入 state，下輪仍視為首見（避免假「更新」issue）
            if wid in probe_failed:
                entry["probe_fail"] = entry.get("probe_fail", 0) + 1
                if entry["probe_fail"] >= PROBE_FAIL_ISSUE:
                    plans.append(build_probe_plan(wid, title, entry["probe_fail"], entry["time_updated"]))
            meta[wid] = entry
            continue  # 查無回應：state 不推進，下輪再試
        meta[wid] = entry
        result = int(detail.get("result", 0))
        entry["last_result"] = result
        if result in (RESULT_OK, RESULT_NOT_FOUND):
            entry.pop("probe_fail", None)  # 讀到了（API 或更新紀錄頁）＝連續失敗中斷
        if result == RESULT_NOT_FOUND:
            # 材質包首見即不可存取＝「現行必要依賴取不到」，不是「新收錄了一張已下架的圖」——
            # 套地圖的靜默 baseline 會零 issue 直接 tombstone、次輪起永不再查，盲區換個地方復活
            if not prev.get("removed") and (not first_seen or used_by is not None):
                plans.append(build_removed_plan(wid, title, tilepack_used_by=used_by))
            entry["removed"] = True
            entry["removed_at"] = entry["removed_at"] or now_iso()
            if first_seen:
                baselined += 1
            continue
        if result != RESULT_OK:
            warn(f"非預期 Steam API result={result}（id={wid}），本輪略過")
            if first_seen:
                meta.pop(wid)  # 無有效基準可記，下輪仍視為首見
            continue
        new_tu = detail.get("time_updated")
        if not isinstance(new_tu, int) or new_tu <= 0:
            # result=1 但欄位缺失/無效：不得以 0 入庫（會造成假更新 issue 反覆震盪）
            warn(f"time_updated 無效（id={wid}），本輪略過")
            if first_seen:
                meta.pop(wid)
            continue
        old_tu = prev.get("time_updated")
        entry["removed"] = False
        entry["removed_at"] = None  # 重新上架 → 自動恢復追蹤
        entry["time_updated"] = new_tu
        if first_seen:
            baselined += 1
        elif old_tu != new_tu:
            plans.append(build_update_plan(wid, title, old_tu, new_tu, tilepack_used_by=used_by))
    return plans, meta, baselined


def _used_by_digest(used_by: list | None) -> str:
    """受影響地圖集合的短 digest，併入 issue 冪等 hash。沒有它的話：材質包的
    time_updated 沒變、但依賴它的地圖增減時 body 會變而 hash 不變 → apply_issue_plan
    走 skip，issue 永遠停在舊的受影響清單。"""
    if used_by is None:
        return ""
    canon = json.dumps(
        sorted((str(u.get("zip", "")), str(u.get("map_mod", ""))) for u in used_by),
        ensure_ascii=False,
    )
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()[:16]


def _affected_lines(used_by: list) -> list[str]:
    """材質包 issue 的「受影響地圖」清單（zip 名＋該地圖 Workshop 連結）。"""
    lines = [f"**受影響地圖（{len(used_by)} 張）**：", ""]
    for u in used_by:
        zip_name = neutralize(str(u.get("zip", "")))
        map_wid = str(u.get("workshop_id", ""))
        link = (f"（[Workshop {map_wid}]"
                f"(https://steamcommunity.com/sharedfiles/filedetails/?id={map_wid})）"
                if map_wid.isdigit() else "")
        lines.append(f"- `{zip_name}`{link}")
    return lines


def build_update_plan(wid: str, title: str, old_tu, new_tu: int,
                      *, tilepack_used_by: list | None = None) -> dict:
    """地圖更新 plan；tilepack_used_by 給定時改產「材質包更新」plan（受影響地圖需重渲）。"""
    label = neutralize(title)
    content_hash = hashlib.sha256(
        f"update|{wid}|{new_tu}|{_used_by_digest(tilepack_used_by)}".encode("utf-8")
    ).hexdigest()
    common = [
        f"- 上次記錄：{fmt_ts(old_tu)}",
        f"- 本次更新：{fmt_ts(new_tu)}",
        f"- [Workshop 頁面](https://steamcommunity.com/sharedfiles/filedetails/?id={wid})"
        f"｜[更新紀錄](https://steamcommunity.com/sharedfiles/filedetails/changelog/{wid})",
        "",
    ]
    if tilepack_used_by is not None:
        head = [
            f"## 材質包更新：`{label}`（Workshop {wid}）",
            "",
            "追蹤器偵測到**地圖所依賴的材質包**發布了新版本。材質包內容直接影響貼圖渲染結果，",
            "依賴它的地圖必須在**同步新版材質包之後**重渲，否則會拿舊材質渲出錯誤圖磚",
            "（外觀正常但內容過期，靜態驗證抓不到）。",
            "",
            *common,
            *_affected_lines(tilepack_used_by),
            "",
            "**處置**（見下方自動判定；免重渲可直接關閉）：",
            "",
            f"- [ ] 先同步材質包新版：`steamcmd +workshop_download_item {GAME_APPID} {wid}`",
            "- [ ] 再重渲受影響地圖："
            "`python scripts/rebuild_pyramids.py --prefer <steamcmd content 根> --only <zip名>`",
            "- [ ] `python scripts/verify_mod.py` 通過後照常發版",
        ]
        issue_title = f"[材質包更新] {label}（{wid}）"
    else:
        head = [
            f"## 地圖更新：`{label}`（Workshop {wid}）",
            "",
            "追蹤器偵測到上游地圖 MOD 發布了新版本：",
            "",
            *common,
            "**處置**（見下方自動判定；免重渲、而且沒有 🆕 新 mod ID／地圖目錄與 🛣️ 道路項目才可直接關閉）：",
            "",
            "- [ ] pzmap Studio 或 `scripts/rebuild_pyramids.py --only <zip名>` 重渲該地圖",
            "- [ ] `scripts/gen_map_resources.py bake --only <zip名>` 重烘資源點；"
            "列出沒審過的房名就先在 `room-aliases.json` 加別名或 ignored",
            "- [ ] bounds 若變動，同步 `MinidoracatMiniMapModMaps.lua`",
            "- [ ] 地圖名稱／`mapDir` 若變動，同步 Lua 註冊與 `Translate/*/UI.json`",
            "- [ ] `python scripts/verify_mod.py` 通過後照常發版",
        ]
        issue_title = f"[地圖更新] {label}（{wid}）"
    plan = {
        "type": TYPE_UPDATE,
        "workshop_id": wid,
        "content_hash": content_hash,
        "new_tu": new_tu,
        "title": issue_title,
        "body": "\n".join([make_marker(TYPE_UPDATE, wid, content_hash), *head]),
        "comment": f"追蹤器偵測到再次更新：{fmt_ts(new_tu)}（上次記錄 {fmt_ts(old_tu)}）。",
    }
    if tilepack_used_by is not None:
        # 隨 artifact 過到 diff/issue job：判定段要靠它切換用語（見 finalize_update_plan）
        plan["tilepack_used_by"] = tilepack_used_by
    return plan


def build_removed_plan(wid: str, title: str, *, tilepack_used_by: list | None = None) -> dict:
    """地圖下架 plan；tilepack_used_by 給定時改產「材質包下架」plan——處置完全不同：
    材質包下架不必刪任何註冊（已渲圖像不受影響），但受影響地圖從此無法忠實重渲。"""
    label = neutralize(title)
    content_hash = hashlib.sha256(
        f"removed|{wid}|{_used_by_digest(tilepack_used_by)}".encode("utf-8")
    ).hexdigest()
    if tilepack_used_by is not None:
        head = [
            f"## 材質包下架：`{label}`（Workshop {wid}）",
            "",
            "每日檢查發現**地圖所依賴的材質包**已無法存取（Steam API result=9）。",
            "**已渲好的 pyramid 圖像不受影響**（圖像是成品，不會回頭讀材質包），",
            "但受影響地圖自此無法再忠實重渲——上游地圖日後更新時會渲不出正確貼圖。",
            "",
            *_affected_lines(tilepack_used_by),
            "",
            "**處置**：",
            "",
            "- [ ] 保留現有 pyramid zip 與註冊條目（**不要**比照地圖下架去刪）",
            "- [ ] 保留一份材質包本機副本備援（本機 workshop 目錄若還在，勿清）",
            "- [ ] 受影響地圖日後若更新：評估用備援副本重渲，或該圖轉為停止追新",
            "- 自下輪起本項目**停止每日查詢**（記錄保留於 tracker-state）；處置完關閉本 issue 即可。",
        ]
        issue_title = f"[材質包下架] {label} 已無法存取（{wid}）"
    else:
        head = [
            f"## 地圖下架：`{label}`（Workshop {wid}）",
            "",
            "每日檢查發現此 Workshop 項目已無法存取（Steam API result=9，更新紀錄頁也讀不到），",
            "可能為作者隱藏／移除，或遭 Steam 下架。",
            "",
            "**處置**（現行政策：下架即移除支援，見 README「已下架地圖」表）：",
            "",
            f"- [ ] 先確認真的拿不到：Workshop 頁開得起來、或匿名 `steamcmd +login anonymous +workshop_download_item {GAME_APPID} {wid}` 成功＝"
            "只是不公開（更新紀錄頁版面可能改了，`probe_unlisted` 認不出），不要移除支援，把 `tracker-state/timestamps.json` 該項 `removed` 改回 `false` 後關閉本 issue",
            "- [ ] 自 `media/minimap/` 刪 pyramid zip、刪 Lua 註冊條目與四語翻譯鍵",
            "- [ ] README 收錄表移除該列、補進「已下架地圖」表；三語 Steam 描述與許願串數字同步",
            f"- [ ] 自[支援地圖收藏](https://steamcommunity.com/sharedfiles/filedetails/?id={COLLECTION_ID})移除該項目",
            "- 自下輪起本項目**停止每日查詢**（記錄保留於 tracker-state）；處置完關閉本 issue 即可。",
            "- 若日後重新上架且要恢復支援：`tracker-state/timestamps.json` 該項 `removed` 改回 `false`，重渲補回註冊。",
        ]
        issue_title = f"[地圖下架] {label} 已無法存取（{wid}）"
    return {
        "type": TYPE_REMOVED,
        "workshop_id": wid,
        "content_hash": content_hash,
        "title": issue_title,
        "body": "\n".join([make_marker(TYPE_REMOVED, wid, content_hash), *head]),
        "comment": "追蹤器再次確認此項目仍不可存取。",
    }


def build_probe_plan(wid: str, title: str, fails: int, last_tu) -> dict:
    """不公開項目連續 fails 輪讀不到更新紀錄頁（probe_unlisted 失敗，多半 429）、diff 的 steamcmd
    補判也失敗 →「追蹤失敗」plan。這幾輪都沒判更新，作者若有更新就漏開 issue（2026-10-30 德克丹
    Map Fix）。hash 綁輪數：issue 開著時每輪 comment＋換 body，輪數停在最新；讀到或補判成功後
    計數歸零、不再產 plan，issue 手動關。"""
    label = neutralize(title)
    content_hash = hashlib.sha256(f"probe|{wid}|{fails}".encode("utf-8")).hexdigest()
    body = "\n".join([
        make_marker(TYPE_PROBE, wid, content_hash),
        f"## 追蹤失敗：`{label}`（Workshop {wid}）",
        "",
        f"這個項目的 Steam API 回 result=9（不公開），追蹤器靠讀[更新紀錄頁]({CHANGELOG_URL.format(wid)})"
        "判斷有沒有更新，讀不到時 CI 用 steamcmd 匿名下載、讀 acf 的 timeupdated 補判。"
        f"兩種都失敗已**連續 {fails} 輪**（429 限流、逾時或 steamcmd 下載失敗，見 run log 的 warning）。",
        "讀不到的這幾輪都沒判更新：作者這段時間若有更新，不會開「地圖更新」issue。",
        "",
        f"- 最後一次成功判定的版本：{fmt_ts(last_tu)}（time_updated `{last_tu}`）",
        f"- [Workshop 頁面](https://steamcommunity.com/sharedfiles/filedetails/?id={wid})",
        "",
        "**本機補救**：",
        "",
        f"- [ ] 匿名下載：`<steamcmd.exe> +login anonymous +workshop_download_item {GAME_APPID} {wid} +quit`",
        f"- [ ] 看 steamcmd 同層 `steamapps/workshop/appworkshop_{GAME_APPID}.acf` 裡 `{wid}` 的 `timeupdated`",
        "- [ ] 比上面記錄的 time_updated 新＝有更新：先照知識庫 `maps.md`「追蹤器 issue 處置」處置；"
        "相同＝沒更新，不必處置。兩種都跑下面這行推進基準（沒更新時 time_updated 不變、只把計數歸零；"
        "不歸零的話下一輪失敗就再開一張）：",
        f"  `uv run scripts/map_tracker.py accept {wid} --steamcmd <steamcmd.exe> --time-updated <acf 的 timeupdated>`",
        "- [ ] 推進後關閉本 issue",
        "- 之後哪一輪讀到更新紀錄頁或 steamcmd 補判成功，計數自動歸零（state 該項 `probe_fail`），"
        "本 issue 不再更新，直接關閉即可。",
    ])
    return {
        "type": TYPE_PROBE,
        "workshop_id": wid,
        "content_hash": content_hash,
        "title": f"[追蹤失敗] {label} 讀不到更新紀錄（{wid}）",
        "body": body,
        "comment": f"更新紀錄頁與 steamcmd 補判都失敗：已連續 {fails} 輪。",
    }


def resolve_probe(data: dict, wid: str, acf_tu: int | None, used_by: list | None) -> bool | None:
    """diff 的 steamcmd 補判（更新紀錄頁讀不到的不公開項目）：acf 的 timeupdated 當成 API 回 1，
    照 accept_item 的寫法對這一項重跑 classify，就地改寫 artifact 的 plans／meta——計數歸零、
    拿掉追蹤失敗 plan；比 check 記的 time_updated 新（或舊）就補 update plan（材質包帶受影響地圖）。
    回傳 None＝補判失敗（artifact 不動、計數保留）；否則回傳有沒有補 update plan（有＝接著照常 hash 判圖資）。"""
    if not acf_tu:  # 0 也算讀不到：classify 先歸零計數才擋無效值，會被當成沒更新吞掉
        return None
    plans, meta, _ = classify(
        [wid], {wid: {"result": RESULT_OK, "time_updated": acf_tu}}, {wid: data["meta"][wid]},
        tilepack_deps={wid: {"used_by": used_by}} if used_by is not None else None)
    data["meta"][wid] = meta[wid]
    data["plans"] = sorted(
        [p for p in data["plans"] if (p["type"], p["workshop_id"]) != (TYPE_PROBE, wid)] + plans,
        key=lambda p: (p["type"], int(p["workshop_id"])))
    return bool(plans)


def _fresh_acf_tu(root: Path, wid: str) -> int | None:
    """steamcmd 剛下載的項目（content/<appid>/<wid>）→ acf 裡它的 timeupdated。"""
    import gen_streets_i18n as gsi
    # _acf_timeupdated 有 lru_cache：同一輪下載第二項後不清，會讀到第一項時那份 acf（缺第二項）
    gsi._acf_timeupdated.cache_clear()
    return gsi._acf_timeupdated(root.parent).get(wid)


def build_game_plan(old_build: str, new_build: str) -> dict:
    content_hash = hashlib.sha256(f"game|{new_build}".encode("utf-8")).hexdigest()
    body = "\n".join([
        make_marker(TYPE_GAME, GAME_APPID, content_hash),
        f"## Project Zomboid 本體更新：build {old_build} → {new_build}",
        "",
        "追蹤器偵測到遊戲 public branch buildid 變更。本體更新若動到世界 cell／tiles，",
        "MOD 未覆蓋處會透出新 vanilla 基底（42.20 案例：主世界 950 cells 變更 → 全量重渲）。",
        "",
        "**處置**：",
        "",
        "- [ ] 看官方更新說明是否含地圖／世界／tiles 變更（純平衡性、修 bug 可直接關閉）",
        "- [ ] 確認渲染工具（MinidoracatMapRendering）與新版相容（42.20 案例：Atlas 需補載新分支）",
        "- [ ] 需要重渲時：steamcmd 同步訂閱內容 → `python scripts/rebuild_pyramids.py --prefer <steamcmd content 根>`",
        "- [ ] `python scripts/verify_mod.py` 通過後照常發版",
    ])
    return {
        "type": TYPE_GAME,
        "workshop_id": GAME_APPID,
        "content_hash": content_hash,
        "title": f"[遊戲更新] PZ build {old_build} → {new_build}：評估是否需要重渲",
        "body": body,
        "comment": f"追蹤器偵測到再次更新：build → {new_build}。",
    }


# ============================================================
# GitHub issue（gh CLI；冪等開/更）
# ============================================================
class GhClient:
    """真實 GitHub CLI 客戶端（GITHUB_TOKEN 由環境提供）。任一失敗即 raise 中止本輪
    → state 不推進、下輪由 marker 冪等自癒（fail-closed，不會重複開 issue）。"""

    # ponytail: 只查 open issue——若「issue 已開、state commit 失敗、人於下輪前關掉 issue」
    # 三事齊發會重複開一張；屆時升級為 state=all + hash 命中 skip / 不同則 reopen
    def list_tracker_issues(self) -> list[dict]:
        proc = subprocess.run(
            [
                "gh", "api", "--paginate",
                f"repos/:owner/:repo/issues?labels={ISSUE_LABEL}&state=open",
                "--jq", ".[] | {number, body, title}",
            ],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0:
            raise RuntimeError(f"gh api 列 tracker issue 失敗：{proc.stderr.strip()}")
        return [json.loads(s) for s in (line.strip() for line in proc.stdout.splitlines()) if s]

    def ensure_label(self) -> None:
        """確保『tracker』label 存在（冪等；缺 label 時 create_issue 會直接失敗）。"""
        proc = subprocess.run(
            [
                "gh", "label", "create", ISSUE_LABEL,
                "--description", "地圖更新追蹤器自動 issue（地圖更新/下架/遊戲更新）",
                "--color", "1D76DB",
            ],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0 and "already exists" not in (proc.stderr + proc.stdout):
            raise RuntimeError(f"gh label create 失敗：{proc.stderr}")

    def create_issue(self, title: str, body: str) -> int:
        proc = subprocess.run(
            ["gh", "issue", "create", "--label", ISSUE_LABEL, "--title", title, "--body", body],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0:
            raise RuntimeError(f"gh issue create 失敗：{proc.stderr}")
        m = re.search(r"/issues/(\d+)", proc.stdout)
        if not m:
            # issue 已建立但取不到編號：中止（下輪 marker 冪等 skip，不會重複開）
            raise RuntimeError(f"gh issue create 成功但無法解析 issue 編號：{proc.stdout!r}")
        return int(m.group(1))

    def add_comment(self, number: int, body: str) -> None:
        proc = subprocess.run(
            ["gh", "issue", "comment", str(number), "--body", body],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0:
            raise RuntimeError(f"gh issue comment 失敗：{proc.stderr.strip()}")

    def update_body(self, number: int, body: str) -> None:
        proc = subprocess.run(
            ["gh", "issue", "edit", str(number), "--body", body],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0:
            raise RuntimeError(f"gh issue edit 失敗：{proc.stderr.strip()}")


def index_issues(issues: list[dict]) -> dict[tuple[str, str], dict]:
    """open issue 清單 → {(類型, workshop_id): {number, hash, body}}。
    body 供 finalize_update_plan 萃取未處置的先前判定（carry）。"""
    index: dict[tuple[str, str], dict] = {}
    for issue in issues:
        parsed = parse_marker(issue.get("body", ""))
        if parsed:
            issue_type, wid, content_hash = parsed
            index[(issue_type, wid)] = {
                "number": issue["number"], "hash": content_hash, "body": issue.get("body", ""),
            }
    return index


def apply_issue_plan(
    plan: dict, index: dict[tuple[str, str], dict], gh, *, dry_run: bool
) -> str:
    """依 (類型,id) 索引決定 skip / comment / new。回傳實際動作。"""
    ident = (plan["type"], plan["workshop_id"])
    existing = index.get(ident)
    if existing is None:
        action = "new"
    elif existing["hash"] == plan["content_hash"]:
        action = "skip"  # 同 (類型,id) 同 hash → 無事
    else:
        action = "comment"  # 同 (類型,id) 新 hash → 追加 comment + 更新 body
    if dry_run:
        return action
    if action == "new":
        number = gh.create_issue(plan["title"], plan["body"])
        index[ident] = {"number": number, "hash": plan["content_hash"]}
    elif action == "comment":
        assert existing is not None  # action==comment 僅在索引命中時成立
        # comment→edit 非原子：edit 失敗時下輪會重複 comment（有界：每日至多一則、
        # edit 成功即止）。對調順序則變成「靜默丟 comment」，取捨選噪音不選丟信息
        gh.add_comment(existing["number"], plan["comment"])
        gh.update_body(existing["number"], plan["body"])
        index[ident] = {"number": existing["number"], "hash": plan["content_hash"]}
    return action


# ============================================================
# git state commit（fetch → rebase → push；只對可 rebase 解的拒絕重試）
# ============================================================
GitRunner = Callable[[list[str]], tuple[int, str, str]]


def _real_git(args: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(["git", *args], capture_output=True, text=True, cwd=str(PROJECT_ROOT))
    return proc.returncode, proc.stdout, proc.stderr


COMMIT_OK = "committed"
COMMIT_NOCHANGE = "nochange"
COMMIT_FAILED = "failed"


def _is_non_fast_forward(stderr: str) -> bool:
    """只認可靠 rebase 重推解決的拒絕；裸 'rejected' 太寬（protected branch 等
    不可恢復拒絕會被無效重試 3 次），刻意不收。"""
    s = stderr.lower()
    return "non-fast-forward" in s or "fetch first" in s


def commit_state_with_retry(
    add_paths: list[str],
    message: str,
    *,
    branch: str | None = None,
    max_retries: int = 3,
    git: GitRunner = _real_git,
    sleep: Callable[[float], None] = time.sleep,
) -> str:
    if branch is None:
        branch = os.environ.get("TRACKER_BRANCH") or "main"
    rc, _out, err = git(["add", *add_paths])
    if rc != 0:
        print(f"  ⚠️ git add 失敗：{err.strip()}", file=sys.stderr)
        return COMMIT_FAILED
    rc, _out, _err = git(["diff", "--cached", "--quiet"])
    if rc == 0:
        return COMMIT_NOCHANGE
    rc, _out, err = git(["commit", "-m", message])
    if rc != 0:
        print(f"  ⚠️ git commit 失敗：{err.strip()}", file=sys.stderr)
        return COMMIT_FAILED
    for attempt in range(max_retries + 1):
        rc, _out, err = git(["fetch", "origin", branch])
        if rc != 0:
            print(f"  ⚠️ git fetch 失敗：{err.strip()}", file=sys.stderr)
            return COMMIT_FAILED
        # --autostash：CI checkout 可能因行尾正規化出現幻影未暫存變更（實案：workshop.txt
        # CRLF blob），不能讓它擋掉 state commit；拋棄式 runner 上 autostash 無副作用
        rc, _out, err = git(["rebase", "--autostash", f"origin/{branch}"])
        if rc != 0:
            print(f"  ⚠️ git rebase 失敗，abort 復原：{err.strip()}", file=sys.stderr)
            git(["rebase", "--abort"])
            return COMMIT_FAILED
        prc, _po, perr = git(["push", "origin", f"HEAD:{branch}"])
        if prc == 0:
            return COMMIT_OK
        if not _is_non_fast_forward(perr):
            print(f"  ⚠️ git push 失敗（非 non-fast-forward，不重試）：{perr.strip()}", file=sys.stderr)
            return COMMIT_FAILED
        if attempt < max_retries:
            sleep(1.0 + random.uniform(0.0, 0.5))
    print("  ⚠️ git push 重試耗盡仍為 non-fast-forward。", file=sys.stderr)
    return COMMIT_FAILED


# ============================================================
# 主流程
# ============================================================
def ci_baseline_guard(*, bootstrap: bool = False) -> bool:
    """CI（TRACKER_CI=1）缺 baseline fail-fast。回傳 True＝通過。"""
    if bootstrap or os.environ.get("TRACKER_CI") != "1":
        return True
    missing = [p.name for p in (STATE_JSON, MAPDATA_JSON) if not p.exists()]
    if missing:
        print(
            f"❌ CI baseline 缺失（{ '、'.join(missing) }）。須先於本機執行 "
            "`run --bootstrap` 與 `hash-baseline` 建立並 commit。",
            file=sys.stderr,
        )
        return False
    return True


def collect() -> dict:
    """共用前段：state → 收藏 → details → classify → plans＋待 diff 補判的 probe_failed（check 與 run 共用）。"""
    state = load_json(STATE_JSON) if STATE_JSON.exists() else {"items": {}}
    old_items = state.get("items", {})

    print("🔎 查詢支援地圖收藏…")
    children = fetch_collection_children()
    # 材質包軸：收藏只含地圖 MOD，地圖 require= 的 tile pack 不在其中——材質包單獨更新
    # （地圖沒動）追蹤器原本完全看不見，圖會靜默停在舊材質。清單由本機 deps-scan 產出。
    tile_deps = load_tile_deps()
    if not tile_deps:
        # CI fail-closed：缺/壞 manifest 就整條材質包軸消失，但排程仍綠燈——那正是本功能
        # 要消滅的靜默盲區換個地方復活。本機（dry-run/bootstrap）才允許降級繼續。
        if os.environ.get("TRACKER_CI") == "1":
            print("❌ tile_deps.json 缺失／無法解析／為空，材質包軸會整條消失，中止。"
                  "本機執行 `python scripts/map_tracker.py deps-scan` 重建並 commit。",
                  file=sys.stderr)
            sys.exit(1)
        warn("tile_deps.json 缺失或為空——地圖依賴的材質包未納入追蹤"
             "（本機跑 `python scripts/map_tracker.py deps-scan` 重建並 commit）")
    # 已標記下架的項目：記錄保留（tombstone）、每日追蹤不再查詢。
    # 重新上架要恢復追蹤＝把 state 該項 removed 改回 false（或刪該 entry）
    tracked = list(children) + [w for w in sorted(tile_deps) if w not in children]
    skipped_removed = [wid for wid in tracked if old_items.get(wid, {}).get("removed")]
    if skipped_removed:
        print(f"  ℹ️ 已下架、不查詢：{', '.join(skipped_removed)}")
    query_ids = [wid for wid in children if wid not in skipped_removed]
    tile_ids = [wid for wid in tracked if wid not in children and wid not in skipped_removed]
    probe_failed: set[str] = set()
    details = probe_unlisted(fetch_details(query_ids + tile_ids), failed=probe_failed)

    # creator 缺失（下架項目不回 creator）→ 當作外人保留追蹤：第三方地圖要下架 issue；
    # 自家項目誤中只是可關閉的噪音，方向刻意 fail-open
    map_ids = [
        wid for wid in query_ids
        if details.get(wid, {}).get("creator") != OWN_CREATOR
    ]
    print(f"  收藏 {len(children)} 項 → 追蹤地圖 {len(map_ids)} 項"
          f"（排除自家 {len(query_ids) - len(map_ids)} 項、已下架 {len(skipped_removed)} 項）"
          f"＋材質包 {len(tile_ids)} 項")
    # < 10 的健全性檢查只看地圖：材質包數量本來就少，混入會讓收藏被清空的異常漏網
    if len(map_ids) < 10:
        print("❌ 追蹤地圖項目 < 10（疑似 API 異常或收藏被清空），中止。", file=sys.stderr)
        sys.exit(1)
    track_ids = map_ids + tile_ids
    coverage_guard(track_ids, details)

    dropped = sorted(set(old_items) - set(track_ids) - set(skipped_removed))
    if dropped:
        print(f"  ℹ️ 本輪不在收藏（基準保留、暫停查詢）：{', '.join(dropped)}")
    # 同時是收藏內地圖、又被別的地圖當材質包依賴的項目：一律以「地圖」語意開單——
    # 地圖處置（重渲該圖＋bounds/翻譯同步）是必要的，材質包用語會把它整段換掉。
    # 目前無實例；出現時 warn 提醒人工確認其他受影響地圖也要一起重渲。
    both = sorted(set(tile_deps) & set(map_ids))
    if both:
        warn(f"下列項目同時是收錄地圖與材質包依賴，以地圖語意開單："
             f"{', '.join(both)}——請一併確認依賴它的其他地圖是否要重渲")
    tilepack_deps = {k: v for k, v in tile_deps.items() if k not in set(map_ids)}
    plans, meta, baselined = classify(
        track_ids, details, old_items, tilepack_deps=tilepack_deps, probe_failed=probe_failed,
    )
    plans.sort(key=lambda p: (p["type"], int(p["workshop_id"])))
    # 更新紀錄頁讀不到的既有項目 → diff job 用 steamcmd 補判（resolve_probe）；值＝材質包的受影響地圖
    probe = {w: tilepack_deps.get(w, {}).get("used_by") for w in sorted(probe_failed) if w in meta}
    print(f"  計畫：更新 {sum(1 for p in plans if p['type'] == TYPE_UPDATE)} 筆、"
          f"下架 {sum(1 for p in plans if p['type'] == TYPE_REMOVED)} 筆、"
          f"追蹤失敗 {sum(1 for p in plans if p['type'] == TYPE_PROBE)} 筆、"
          f"待 diff 用 steamcmd 補判 {len(probe)} 項、新基準 {baselined} 筆")
    for plan in plans:
        print(f"    - {plan['title']}")
    # 首見且非下架的 id → diff job 建圖資基準（零 issue）
    baseline_new = [w for w in meta if w not in old_items and not meta[w].get("removed")]
    return {"plans": plans, "meta": meta, "baseline_new": baseline_new, "probe_failed": probe}


def cmd_run(args) -> int:
    if not ci_baseline_guard(bootstrap=args.bootstrap):
        return 1
    data = collect()
    if args.dry_run:
        print("✅ dry-run 完成（零 issue、state 未寫入；圖資判定由 CI diff job 執行）。")
        return 0
    if args.bootstrap:
        state = load_json(STATE_JSON) if STATE_JSON.exists() else {"items": {}}
        # state＝附加式帳本：merge、永不 prune——收藏瞬時異常（誤刪/API 抖動）不毀基準
        new_items = {**state.get("items", {}), **data["meta"]}
        dead = sorted(wid for wid, e in new_items.items() if e.get("removed"))
        if dead:
            print(f"  ⚠️ 基準內含已下架項目（收藏仍列但 Workshop 已無法存取）：{', '.join(dead)}")
        out = {"items": new_items, "generated_at": now_iso()}
        if state.get("game"):
            out["game"] = state["game"]
        write_json(STATE_JSON, out)
        print(f"✅ bootstrap 完成：基準 {len(new_items)} 項寫入 {STATE_JSON.relative_to(PROJECT_ROOT)}"
              "（零 issue；請 commit 該檔）。")
        return 0
    print("ℹ️ 本機真跑請走 CI（check → diff → issue），或依序執行三個子命令。", file=sys.stderr)
    return 2


ARTIFACT_SCHEMA = 5  # check→diff→issue 的 artifact 契約版本；不符即 fail-closed
# v3：update plan 可帶 tilepack_used_by（材質包 issue 的受影響地圖清單）
# v4：diff 產出 new_roads（成功下載項的道路資料掃描，issue 階段判定＋更新 road_status）
# v5：check 產出 probe_failed（{id: 材質包 used_by 或 None}），diff 用 steamcmd 補判後改寫 plans／meta


def _schema_guard(data: dict, stage: str) -> bool:
    if data.get("schema") != ARTIFACT_SCHEMA:
        print(f"❌ {stage}：artifact schema {data.get('schema')!r} != {ARTIFACT_SCHEMA}"
              "（producer/consumer 版本錯配，中止）。", file=sys.stderr)
        return False
    return True


def cmd_check(args) -> int:
    if not ci_baseline_guard():
        return 1
    data = collect()
    data["schema"] = ARTIFACT_SCHEMA
    data["source_sha"] = os.environ.get("GITHUB_SHA", "")
    write_json(Path(args.out), data)
    print(f"✅ check 完成 → {args.out}")
    return 0


def cmd_diff(args) -> int:
    data = load_json(Path(args.infile))
    if not _schema_guard(data, "diff"):
        return 1
    # deadline 在遊戲軸之前起算：buildid 查詢最多 300 秒，排除在預算外的話整體上限
    # 會變成 300+budget+單項超時，可能撞穿 workflow 的 30 分鐘 hard timeout——job 被殺
    # ＝artifact 不產出＝unknown 撤回不執行＝下一輪整批重跑（永遠收斂不了）
    deadline = time.monotonic() + float(os.environ.get("TRACKER_DIFF_BUDGET", "1200"))
    # 遊戲軸先跑：不受後面 MOD 項目吃光時間預算影響
    game_build = fetch_game_build(args.steamcmd)
    if game_build is None:
        warn("取得遊戲 buildid 失敗（本輪略過遊戲軸，下輪再試）")

    update_ids = [p["workshop_id"] for p in data.get("plans", []) if p.get("type") == TYPE_UPDATE]
    probe = data.get("probe_failed", {})
    todo = list(dict.fromkeys(update_ids + data.get("baseline_new", []) + list(probe)))
    random.shuffle(todo)  # 每輪隨機序：單一慢項不會永久餓死其他項（unknown 明日重試）
    baseline = load_json(MAPDATA_JSON) if MAPDATA_JSON.exists() else {"items": {}}
    # 全域時間預算：超支項目以 unknown 收場（timestamp 會被 issue 階段撤回，明日重試），
    # artifact 仍產出、其他項目與 issue job 不陪葬。單項超時與重試次數都夾在剩餘預算內——
    # 只在「開始前」檢查 deadline 是不夠的：一個項目開跑後仍可燒掉 2×420s＋sleep，
    # 幾個慢項就能推爆 job 上限（材質包進追蹤後大包變多，這條路徑更容易踩到）
    MIN_ITEM_BUDGET = 90.0   # 剩不到這個秒數就別開新項目：只夠逾時、拿不到結果
    verdicts: dict[str, dict] = {}
    new_hashes: dict[str, dict] = {}
    new_roads: dict[str, dict] = {}
    import road_status as rs  # 延後匯入：check／run 用不到
    for wid in todo:
        if not str(wid).isdigit():  # artifact 防禦：id 必為數字才進 argv
            warn(f"非法 workshop id（{wid!r}），略過")
            continue
        remaining = deadline - time.monotonic()
        if remaining <= MIN_ITEM_BUDGET:
            if wid in probe:  # 補判沒跑：artifact 不動、計數保留；不記 unknown（不是 update 項目）
                warn(f"{wid} steamcmd 補判失敗（時間預算用盡），追蹤失敗計數保留")
                continue
            verdicts[wid] = {"status": "unknown", "note": "時間預算用盡（明日重試）",
                             "changed_maps": [], "bounds_changed": {}}
            print(f"  ⏱️ {wid} 時間預算用盡，本輪略過")
            continue
        # 單項超時夾在剩餘預算內；重試（含 5 秒 sleep）只在裝得下第二次嘗試時才開
        item_timeout = min(420.0, remaining)
        retries = 1 if remaining > 2 * 420.0 + 30.0 else 0
        print(f"  ⬇️ steamcmd 下載 {wid}…（上限 {item_timeout:.0f}s、重試 {retries}）", flush=True)
        try:
            root = steamcmd_download(args.steamcmd, str(wid),
                                     retries=retries, timeout=item_timeout)
            if wid in probe:  # 更新紀錄頁讀不到的不公開項目：用 acf 的 timeupdated 補判
                updated = resolve_probe(data, wid, _fresh_acf_tu(root, wid) if root is not None else None,
                                        probe[wid])
                if updated is None:
                    acf = root.parents[2] / f"appworkshop_{GAME_APPID}.acf" if root is not None else None
                    warn(f"{wid} steamcmd 補判失敗（"
                         + ("下載失敗或逾時" if acf is None else
                            f"下載成功但 {acf}（{'存在' if acf.is_file() else '不存在'}）沒有該項有效的 timeupdated")
                         + "），追蹤失敗計數保留")
                    continue
                print(f"    steamcmd 補判：acf timeupdated {fmt_ts(data['meta'][wid]['time_updated'])}，"
                      + ("有更新，接著判圖資" if updated else "沒更新，計數歸零"))
                if not updated:
                    continue
            new = hash_mod_mapdata(root) if root is not None else None
        except OSError as exc:  # 單項壞檔/IO 例外隔離，不拖垮其他項與遊戲軸
            root, new = None, None
            warn(f"處理 {wid} 例外：{exc}")
        if new is None:
            verdicts[wid] = {"status": "unknown", "note": "steamcmd 下載/讀取失敗",
                             "changed_maps": [], "bounds_changed": {}}
            print("    下載失敗（本輪以無法判定處理，timestamp 將撤回、明日重試）")
            continue
        verdicts[wid] = build_verdict(baseline.get("items", {}).get(wid), new)
        new_hashes[wid] = new
        print(f"    判定：{verdicts[wid]['status']}"
              + (f"（{ '、'.join(verdicts[wid]['changed_maps']) }）" if verdicts[wid]["changed_maps"] else ""))
        try:  # 道路掃描與圖資判定分開隔離：道路讀檔失敗不該讓圖資判定變 unknown
            new_roads[wid] = {"maps": rs.scan_roads(root)}
        except OSError as exc:
            warn(f"{wid} 道路資料掃描例外（本輪該項道路狀態不更新）：{exc}")
    data["verdicts"] = verdicts
    data["new_hashes"] = new_hashes
    data["new_roads"] = new_roads
    data["game_build"] = game_build
    write_json(Path(args.out), data)
    print(f"✅ diff 完成：判定 {len(verdicts)} 項、遊戲 build {game_build or '（未知）'} → {args.out}")
    return 0


def cmd_issue(args) -> int:
    data = load_json(Path(args.infile))
    if not _schema_guard(data, "issue"):
        return 1
    plans = list(data.get("plans", []))
    verdicts = data.get("verdicts", {})
    meta = data.get("meta", {})

    # 道路軸：成功下載項的掃描 → 🛣️／ℹ️ 行＋road_status items（失敗項原樣保留）
    import road_status as rs
    road_path = PROJECT_ROOT / rs.STATUS_REL
    road_state, road_err = rs.load_status(road_path)
    if road_err:
        warn(f"{road_err}——本輪道路狀態不更新，道路判定只比對本包 pin")
    road_data, road_errs = rs.load_road_data(PROJECT_ROOT)
    for err in road_errs:
        warn(f"本包道路資料讀取失敗（該組 pin 本輪不判定）：{err}")
    road_lines, road_items = road_judgments(
        data.get("new_roads", {}), road_state, rs.pin_index(road_data), now_iso())

    state = load_json(STATE_JSON) if STATE_JSON.exists() else {"items": {}}
    old_items = state.get("items", {})
    old_game = state.get("game") or {}

    # 遊戲軸：build 變更 → plan；首見（無基準）靜默記錄
    game_state = old_game
    new_build = data.get("game_build")
    if new_build:
        prev_build = old_game.get("build")
        if prev_build and prev_build != new_build:
            plans.append(build_game_plan(prev_build, new_build))
        if prev_build != new_build:
            game_state = {"build": new_build, "detected_at": now_iso()}

    # MOD 軸：unknown 撤回 timestamp 推進（明日重試）
    meta = apply_verdict_state(old_items, meta, verdicts)

    gh = GhClient()
    gh.ensure_label()
    index = index_issues(gh.list_tracker_issues())
    # 判定併入 plan（hash 綁 verdict＋carry＋🛣️；prev_body 供未處置判定累積）
    plans = [
        finalize_update_plan(
            p, verdicts.get(p["workshop_id"]),
            index.get((TYPE_UPDATE, p["workshop_id"]), {}).get("body", ""),
            road_lines.get(p["workshop_id"]),
        ) if p.get("type") == TYPE_UPDATE else p
        for p in plans
    ]
    for plan in plans:
        action = apply_issue_plan(plan, index, gh, dry_run=False)
        print(f"    {action}: {plan['title']}")

    # 持久化：timestamps merge＋game；mapdata 只推進成功判定子集（下載失敗者保留舊基準）
    new_items = {**old_items, **meta}
    mapdata = load_json(MAPDATA_JSON) if MAPDATA_JSON.exists() else {"items": {}}
    md_items = {**mapdata.get("items", {}), **data.get("new_hashes", {})}

    paths: list[str] = []
    if new_items != old_items or game_state != old_game:
        out = {"items": new_items, "generated_at": now_iso()}
        if game_state:
            out["game"] = game_state
        write_json(STATE_JSON, out)
        paths.append(str(STATE_JSON.relative_to(PROJECT_ROOT)).replace("\\", "/"))
    if md_items != mapdata.get("items", {}):
        write_json(MAPDATA_JSON, {"items": md_items, "generated_at": now_iso()})
        paths.append(str(MAPDATA_JSON.relative_to(PROJECT_ROOT)).replace("\\", "/"))
    if road_items != road_state["items"]:
        if road_err or not road_state["entries"]:
            warn("road_status.json 無法解析或缺 entries（本機跑 road-scan --write --all 重建並 commit）"
                 "——道路狀態與公開清單本輪不更新")
        else:
            new_road_state = {**road_state, "items": road_items, "generated_at": now_iso()}
            write_json(road_path, new_road_state)
            paths.append(rs.STATUS_REL.as_posix())
            if write_road_doc(new_road_state):
                paths.append(rs.DOC_REL.as_posix())
    if not paths:
        print("✅ 完成（state 無變更、不 commit——排程停用風險見 workflow 註解）。")
        return 0
    if os.environ.get("TRACKER_CI") == "1":
        status = commit_state_with_retry(
            paths,
            f"chore(tracker): 地圖追蹤 state 更新（{datetime.now(timezone.utc):%Y-%m-%d}）",
        )
        print(f"  state commit: {status}")
        if status == COMMIT_FAILED:
            return 1
    else:
        print("  ℹ️ 本機模式：state 已寫入，請自行 commit。")
    print("✅ 完成。")
    return 0


def cmd_hash_baseline(args) -> int:
    """本機建圖資基準：對 state 內全部追蹤項 hash 圖資寫 MAPDATA_JSON
    （內容請先自行 steamcmd 批次下載）。給 --client-root 時同時比對 Steam 客戶端
    副本，報告 drift（渲染來源過期偵測）。"""
    state = load_json(STATE_JSON)
    wids = [w for w, e in sorted(state.get("items", {}).items()) if not e.get("removed")]
    client_root = Path(args.client_root) if args.client_root else None
    items: dict[str, dict] = {}
    drift: list[tuple[str, dict]] = []
    missing: list[str] = []
    for i, wid in enumerate(wids, 1):
        root = find_workshop_item(args.steamcmd, wid)
        if root is None:
            # steamcmd 無副本 → 退用客戶端副本（基準仍可建，但無 drift 比對意義）
            root = client_root / wid if client_root and (client_root / wid).is_dir() else None
        if root is None:
            missing.append(wid)
            print(f"  ⚠️ [{i}/{len(wids)}] {wid} 無本機副本，跳過")
            continue
        new = hash_mod_mapdata(root)
        items[wid] = new
        if client_root and str(root).startswith(str(Path(args.steamcmd).resolve().parent)):
            c = client_root / wid
            if c.is_dir():
                v = build_verdict(hash_mod_mapdata(c), new)
                if v["status"] != "none":
                    drift.append((wid, v))
        print(f"  [{i}/{len(wids)}] {wid} maps={len(new['maps'])}")
    write_json(MAPDATA_JSON, {"items": items, "generated_at": now_iso()})
    print(f"✅ 基準寫入 {MAPDATA_JSON.relative_to(PROJECT_ROOT)}：{len(items)}/{len(wids)} 項"
          + (f"（缺 {', '.join(missing)}）" if missing else ""))
    if drift:
        print("⚠️ steamcmd 新副本與客戶端副本不一致（該圖渲染來源可能過期，建議 --prefer 重渲）：")
        for wid, v in drift:
            print(f"  {wid}: {v['status']} {'、'.join(v['changed_maps'])}")
    return 0 if not missing else 1


def cmd_deps_scan(args) -> int:
    """本機：由 Lua 註冊表＋本機 workshop 副本推導各地圖的材質包依賴 → tile_deps.json。

    須在有完整 workshop 副本的渲染機執行（依賴解析與 rebuild_pyramids 共用同一份
    idx/requires，追蹤範圍才等同實際餵給 pzmap 的 --mod 集合）。有地圖無法定位時
    以非零碼結束且**不寫檔**——缺副本的機器掃出來的清單會少項，覆寫進版控等於
    無聲砍掉追蹤覆蓋。"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import rebuild_pyramids as rp  # 延後匯入：CI 的 check/diff/issue 用不到

    entries = rp.parse_registrations(rp.LUA.read_text(encoding="utf-8"))
    idx, requires, alts = rp.index_workshop([Path(p) for p in args.prefer])
    items, diag = build_tile_deps(entries, idx, requires, alts)
    for label, key in (("依賴推不出 workshop id（本機副本不在 workshop 佈局下？）", "unlocatable_deps"),
                       ("require= 指名但本機沒有的 mod（B41 時代 require 常含 B42 用不到的包）",
                        "missing_deps")):
        if diag[key]:
            warn(f"{len(diag[key])} 個依賴未納入追蹤——{label}：{', '.join(diag[key])}")
    if diag["unresolved_maps"]:
        print(f"❌ {len(diag['unresolved_maps'])} 張註冊地圖在本機找不到 workshop 副本，不寫檔"
              "（清單會少項，覆寫等於砍掉追蹤覆蓋）：", file=sys.stderr)
        for z in diag["unresolved_maps"]:
            print(f"     {z}", file=sys.stderr)
        print("   訂閱／steamcmd 下載缺項後重跑，或用 --prefer 指向含該副本的 content 根。",
              file=sys.stderr)
        return 1

    old = load_tile_deps()
    # 覆蓋回歸閘門：本機少一份材質包副本就會讓它從清單消失並被 commit 進版控，
    # 之後永遠不再追蹤且沒有任何跡象。合法的移除（地圖退出支援、上游改依賴）走 --allow-drop。
    would_drop = sorted(set(old) - set(items))
    if would_drop and not args.allow_drop:
        print(f"❌ 本次掃描會讓 {len(would_drop)} 個既有材質包脫離追蹤，不寫檔："
              f"{', '.join(would_drop)}", file=sys.stderr)
        print("   多半是本機缺該材質包副本（補下載後重跑）；確認是上游改依賴／地圖退出支援"
              "造成的合法移除，才加 --allow-drop。", file=sys.stderr)
        return 1
    added = sorted(set(items) - set(old))
    gone = sorted(set(old) - set(items))
    total_maps = len({u["zip"] for it in items.values() for u in it["used_by"]})
    if items == old and TILEDEPS_JSON.exists():
        # 內容沒變就不重寫：generated_at 每跑必動會製造只有時間戳的假 diff
        #（同 issue job「state 無變更不 commit」的紀律）
        print(f"✅ 材質包依賴無變更（{len(items)} 個材質包、覆蓋 {total_maps} 張地圖），不重寫檔案。")
        return 0
    write_json(TILEDEPS_JSON, {"items": items, "generated_at": now_iso()})
    print(f"✅ 材質包依賴寫入 {TILEDEPS_JSON.relative_to(PROJECT_ROOT)}："
          f"{len(items)} 個材質包、覆蓋 {total_maps} 張地圖")
    for wid in sorted(items):
        it = items[wid]
        print(f"   {wid}  {'／'.join(it['mod_ids'])}  ← {len(it['used_by'])} 張")
    if added:
        print(f"   ➕ 新增追蹤：{', '.join(added)}")
    if gone:
        # 地圖移除支援或上游改依賴都會走到這裡；state 帳本本身永不 prune，只是不再查詢
        print(f"   ➖ 不再依賴（timestamps 基準保留、停止查詢）：{', '.join(gone)}")
    print("   請 commit tracker-state/tile_deps.json。")
    return 0


def scope_road_status(old: dict, new: dict, only: set[str] | None) -> dict:
    """road-scan --write 的寫入範圍。only=None（--all）＝整份換成新掃描；否則只換 only 項目的
    items 與解析到 only 項目的 entries，其他項目原樣保留（已不在註冊清單的 zip 照樣移除）。
    整份重寫會把別張圖還沒處理的上游變更寫成基準，CI 就不再為它開 issue
    （2026-10-26 Nekomata Ridge、2026-10-28 收錄摩爾修車廠時帶進德克丹 Map Fix）。"""
    if only is None:
        return new
    entries = {z: e if e["workshop_id"] in only else old["entries"][z]
               for z, e in new["entries"].items()
               if e["workshop_id"] in only or z in old["entries"]}
    items = {**old["items"], **{w: v for w, v in new["items"].items() if w in only}}
    return {"entries": entries, "items": items}


def cmd_road_scan(args) -> int:
    """本機：掃全部註冊地圖的作者道路資料（streets.xml／worldmap.xml），與
    tracker-state/road_status.json 及本包 pin（街名翻譯／道路修正／補充道路）比對。

    zip → workshop item／地圖目錄的解析與 deps-scan／rebuild_pyramids 同一套。--write 更新
    road_status.json（內容沒變不重寫）並重新生成 docs/road-data.md，範圍必須明講：--only 只寫
    指定項目（scope_road_status）、--all 整份重建。有註冊地圖在本機找不到副本時拒寫——缺副本的
    機器掃出來的狀態會少項，覆寫等於砍掉清單覆蓋（同 deps-scan）。"""
    only = set(args.only) or None
    if args.write and only is None and not args.all:
        print("❌ road-scan --write 要指定範圍：`--only <Workshop ID>`（可重複）只寫你處理的項目。"
              "整份重寫會把別張圖還沒處理的上游變更寫成基準，CI 就不再為它開 issue；"
              "road_status.json 損毀或改格式、要整批重建時才用 `--all`。", file=sys.stderr)
        return 2
    import gen_streets_i18n as gsi
    import rebuild_pyramids as rp
    import road_status as rs

    entries = rp.parse_registrations(rp.LUA.read_text(encoding="utf-8"))
    idx, requires, alts = rp.index_workshop([Path(p) for p in args.prefer])
    resolved: dict[str, dict] = {}
    item_roots: dict[str, Path] = {}
    unresolved: list[str] = []
    for zip_name in dict.fromkeys(e["zip"] for e in entries):
        hit = None
        # alias 條目（互斥變體共用同 zip）：依序換用同 zip 其他條目，同 rebuild_pyramids
        for e in (x for x in entries if x["zip"] == zip_name):
            got = rp.entry_root(idx, requires, alts, e)
            item = _item_root(got[0]) if got else None
            if item is not None:
                hit = (item, got[1])
                break
        if hit is None:
            unresolved.append(zip_name)
            continue
        resolved[zip_name] = {"workshop_id": hit[0].name, "map_dir": hit[1]}
        item_roots.setdefault(hit[0].name, hit[0])

    road_data, road_errs = rs.load_road_data(PROJECT_ROOT)
    for err in road_errs:
        warn(f"本包道路資料讀取失敗（該組 pin 不判定）：{err}")
    pins = rs.pin_index(road_data)
    content_roots = [Path(p) for p in args.prefer] + [rp.WORKSHOP]
    for wid in sorted({w for w, _d in pins} - set(item_roots)):
        found = next(iter(gsi.item_dirs(content_roots, wid)), None)
        if found is None:
            warn(f"道路資料 pin 指向的 Workshop {wid} 無本機副本，該組 pin 不判定")
        else:
            item_roots[wid] = found

    status_path = PROJECT_ROOT / rs.STATUS_REL
    old, err = rs.load_status(status_path)
    if err:
        print(f"❌ {err}", file=sys.stderr)
        return 1
    scanned = {wid: rs.scan_roads(root) for wid, root in sorted(item_roots.items())}
    if only and (unknown := sorted(only - set(scanned))):
        print(f"❌ --only {', '.join(unknown)} 不是註冊地圖或道路資料 pin 的 Workshop 項目"
              "（或本機沒有副本）。", file=sys.stderr)
        return 1
    registered = rs.registered_dirs({"entries": resolved})
    actions = 0
    for wid, maps in scanned.items():
        if only and wid not in only:
            continue
        prev = old["items"].get(wid)
        for f in rs.judge(wid, prev.get("maps") if isinstance(prev, dict) else None, maps, pins,
                          registered.get(wid, set())):
            actions += f["level"] == rs.ACTION
            print(f"  {wid}  {rs.describe(f, lambda s: f'`{s}`')}")

    now = now_iso()
    merged = rs.merge_items(old["items"], scanned, now)
    if only and (held := sorted(w for w in scanned
                                if w not in only and merged[w] != old["items"].get(w))):
        print(f"  ℹ️ 範圍外 {len(held)} 項的作者道路資料有變更，不寫入（上游更新留給追蹤器開 issue；"
              f"CI 開 issue 前就處理完的用 `accept <id>`）：{', '.join(held)}")
    new = scope_road_status(old, {"entries": resolved, "items": {w: merged[w] for w in scanned}}, only)
    for label, before, after in (("註冊地圖", old["entries"], new["entries"]),
                                 ("Workshop 項目", old["items"], new["items"])):
        added = sorted(set(after) - set(before))
        gone = sorted(set(before) - set(after))
        changed = sorted(k for k in set(after) & set(before) if after[k] != before[k])
        for mark, keys in (("➕ 新增", added), ("➖ 移除", gone), ("✏️ 變更", changed)):
            if keys:
                print(f"  {mark}{label} {len(keys)}：{', '.join(keys)}")
    status_changed = new["entries"] != old["entries"] or new["items"] != old["items"]
    with_streets = sum(1 for maps in scanned.values() for m in maps.values() if m["streets_sha256"])
    print(f"  註冊地圖 {len(resolved)}/{len(resolved) + len(unresolved)} 張已定位、"
          f"Workshop 項目 {len(scanned)} 個、其中 {with_streets} 個地圖目錄有作者 streets.xml")

    if unresolved:
        print(f"❌ {len(unresolved)} 張註冊地圖在本機找不到 workshop 副本或地圖目錄"
              + ("，不寫檔（狀態會少項）" if args.write else "") + "：", file=sys.stderr)
        for z in unresolved:
            print(f"     {z}", file=sys.stderr)
        print("   訂閱／steamcmd 下載缺項後重跑，或用 --prefer 指向含該副本的 content 根。",
              file=sys.stderr)
        return 1

    doc_rel = rs.DOC_REL.as_posix()
    if args.write:
        if status_changed:
            write_json(status_path, {**new, "generated_at": now})
            print(f"✅ 寫入 {rs.STATUS_REL.as_posix()}")
        else:
            print("✅ 道路資料狀態無變更，不重寫。")
        print(f"✅ 重新生成 {doc_rel}" if write_road_doc(new) else f"✅ {doc_rel} 無變更。")
    else:
        doc = PROJECT_ROOT / rs.DOC_REL
        doc_stale = (not doc.is_file()
                     or doc.read_text(encoding="utf-8") != rs.render_doc(PROJECT_ROOT, new))
        if status_changed or doc_stale:
            pending = [p for p, flag in ((rs.STATUS_REL.as_posix(), status_changed),
                                         (doc_rel, doc_stale)) if flag]
            print(f"ℹ️ 有變更待寫入（{'、'.join(pending)}）：加 `--write --only <Workshop ID>` 只寫你處理的項目"
                  "（整批重建才用 `--write --all`）")
        else:
            print("✅ 道路資料狀態與公開清單無變更。")
    if actions:
        print(f"❌ 有 {actions} 項道路資料待處理（見上方 🛣️），請依指示處理。")
        return 1
    return 0


# 沒有本包 pin 的地圖作者改了道路：一定會出 🛣️（評估補譯），accept＝已評估，只列出不擋
_UNPINNED_ROAD_KINDS = {"author_added", "author_changed"}


def accept_item(wid: str, root: Path, detail: dict, local_ts: int | None, state_items: dict,
                mapdata_items: dict, road_state: dict, pins: dict, now: str):
    """收錄新地圖時建基準，或 CI 還沒開 issue 就先處理掉的上游更新：等同 CI 對這一項跑完
    diff＋issue（不開 issue），一次寫入／推進這一項的 timestamps／mapdata_hashes／road_status
    items，其他項目原樣回傳——只推進其中一份，CI 照樣會為已處理的更新開 issue（2026-10-28
    德克丹 Map Fix 手動推進三份）。新項目不能等 CI 首見：首見會把當下版本靜默記成基準，收錄後
    的上游更新就此吞掉（2026-10-29 摩爾修車廠）。
    拒絕（raise ValueError）：time_updated 無效、本機副本比 Steam 舊（拿過期副本寫基準
    ＝把舊資料當現況，追蹤器從此不再提醒；2026-09-27 SecretZ）、本包道路 pin 還對不上作者現況。
    → (state items, mapdata items, road items, 圖資判定, 道路判定)。"""
    import road_status as rs

    tu = detail.get("time_updated")
    if int(detail.get("result", 0)) != RESULT_OK or not isinstance(tu, int) or tu <= 0:
        raise ValueError(f"{wid} 查不到有效的 time_updated（result={detail.get('result')}）")
    if local_ts is None or local_ts < tu:
        raise ValueError(
            f"本機副本（acf timeupdated {fmt_ts(local_ts)}）比 Steam（{fmt_ts(tu)}）舊：先 "
            f"`<steamcmd.exe> +login anonymous +workshop_download_item {GAME_APPID} {wid} +quit` 再 accept")
    new_hash = hash_mod_mapdata(root)
    maps = rs.scan_roads(root)
    registered = rs.registered_dirs(road_state).get(wid, set())
    prev = road_state["items"].get(wid)
    found = rs.judge(wid, prev.get("maps") if isinstance(prev, dict) else None, maps, pins, registered)
    pending = [f for f in found if f["level"] == rs.ACTION and f["kind"] not in _UNPINNED_ROAD_KINDS]
    if pending:
        raise ValueError("本包道路資料 pin 還對不上作者現況，處理完再 accept：\n" + "\n".join(
            f"  {rs.describe(f, lambda s: f'`{s}`')}" for f in pending))
    _plans, meta, _n = classify([wid], {wid: detail}, state_items)
    road_items = road_state["items"]
    if registered or any(w == wid for w, _d in pins):  # 同 road_judgments：只記本包相關項目
        road_items = rs.merge_items(road_items, {wid: maps}, now)
    return ({**state_items, **meta}, {**mapdata_items, wid: new_hash}, road_items,
            build_verdict(mapdata_items.get(wid), new_hash), found)


def cmd_accept(args) -> int:
    """本機：一次推進單一項目的三份基準（accept_item）。time_updated 取 Steam API（不公開項目
    經 probe_unlisted 讀更新紀錄頁）；限流時用 --time-updated 直接給。副本取 --steamcmd 同層。"""
    import gen_streets_i18n as gsi
    import road_status as rs

    wid = args.workshop_id
    if not wid.isdigit():
        print(f"❌ Workshop ID 必須是數字：{wid!r}", file=sys.stderr)
        return 2
    root = find_workshop_item(args.steamcmd, wid)
    if root is None:
        print(f"❌ steamcmd 沒有 {wid} 的副本：先 `{args.steamcmd} +login anonymous "
              f"+workshop_download_item {GAME_APPID} {wid} +quit`", file=sys.stderr)
        return 1
    if args.time_updated:
        detail = {"result": RESULT_OK, "time_updated": args.time_updated}
    else:
        try:
            detail = probe_unlisted(fetch_details([wid])).get(wid)
        except (OSError, ValueError) as exc:
            warn(f"Steam 查詢失敗：{exc}")
            detail = None
        if detail is None:
            print("❌ 查不到 Steam 的 time_updated；限流（429）時改用 `--time-updated <epoch>`"
                  f"（更新紀錄頁 {CHANGELOG_URL.format(wid)} 最新一筆 `<p id>`）", file=sys.stderr)
            return 1
    road_path = PROJECT_ROOT / rs.STATUS_REL
    road_state, err = rs.load_status(road_path)
    road_data, road_errs = rs.load_road_data(PROJECT_ROOT)
    if err or road_errs:  # pin 讀不到就判不出道路處理完沒，不推進
        for e in ([err] if err else []) + road_errs:
            print(f"❌ {e}", file=sys.stderr)
        return 1
    state, mapdata = load_json(STATE_JSON), load_json(MAPDATA_JSON)
    now = now_iso()
    try:
        items, md_items, road_items, verdict, found = accept_item(
            wid, root, detail, gsi._acf_timeupdated(root.parent).get(wid), state["items"],
            mapdata["items"], road_state, rs.pin_index(road_data), now)
    except ValueError as exc:
        print(f"❌ {exc}", file=sys.stderr)
        return 1
    print(f"  {wid}  time_updated {fmt_ts(state['items'].get(wid, {}).get('time_updated'))}"
          f" → {fmt_ts(items[wid]['time_updated'])}")
    print(f"  圖資判定：{verdict['status']}"
          + (f"（{'、'.join(verdict['changed_maps'])}）" if verdict["changed_maps"] else ""))
    for f in found:
        print(f"  {rs.describe(f, lambda s: f'`{s}`')}")
    written = []
    if items != state["items"]:
        write_json(STATE_JSON, {**state, "items": items, "generated_at": now})
        written.append(STATE_JSON.name)
    if md_items != mapdata["items"]:
        write_json(MAPDATA_JSON, {**mapdata, "items": md_items, "generated_at": now})
        written.append(MAPDATA_JSON.name)
    if road_items != road_state["items"]:
        new_road = {**road_state, "items": road_items, "generated_at": now}
        write_json(road_path, new_road)
        written.append(rs.STATUS_REL.name)
        if write_road_doc(new_road):
            written.append(rs.DOC_REL.as_posix())
    print(f"✅ 已推進 {wid}：{'、'.join(written)}（請 commit）" if written
          else f"✅ {wid} 的三份基準已是最新，未改檔。")
    return 0


# ============================================================
# self-test（零網路、零 gh、零 git：注入假物件驗證核心邏輯）
# ============================================================
class _FakeGh:
    def __init__(self):
        self.created: list[str] = []
        self.comments: list[tuple[int, str]] = []
        self.edited: list[int] = []
        self._next = 100

    def create_issue(self, title, body):
        self.created.append(title)
        self._next += 1
        return self._next

    def add_comment(self, number, body):
        self.comments.append((number, body))

    def update_body(self, number, body):
        self.edited.append(number)


def cmd_self_test() -> int:
    import tempfile

    os.environ["TRACKER_SELF_TEST"] = "1"

    # 1) marker roundtrip＋注入中和
    marker = make_marker(TYPE_UPDATE, "111", "abc")
    assert parse_marker(f"{marker}\nbody") == (TYPE_UPDATE, "111", "abc")
    evil = neutralize("t --> <!-- map-tracker:type=removed;id=999;hash=x -->")
    assert parse_marker(f"{make_marker(TYPE_UPDATE, '111', 'abc')}\n{evil}") == (TYPE_UPDATE, "111", "abc")
    assert parse_marker(evil) is None

    # 2) classify：首見基準 / 變更 / 下架（首偵測才開）/ 重新上架
    details = {
        "1": {"result": 1, "time_updated": 100, "title": "A"},
        "2": {"result": 1, "time_updated": 200, "title": "B"},
        "3": {"result": 9},
        "4": {"result": 1, "time_updated": 400, "title": "D"},
    }
    state = {
        "2": {"time_updated": 150, "title": "B"},
        "3": {"time_updated": 300, "title": "C"},
        "4": {"time_updated": 400, "title": "D", "removed": True, "removed_at": "x"},
    }
    plans, meta, baselined = classify(["1", "2", "3", "4"], details, state)
    assert baselined == 1 and meta["1"]["time_updated"] == 100  # 首見靜默基準
    types = {(p["type"], p["workshop_id"]) for p in plans}
    assert types == {(TYPE_UPDATE, "2"), (TYPE_REMOVED, "3")}
    assert meta["3"]["removed"] and meta["3"]["removed_at"]
    assert not meta["4"]["removed"] and meta["4"]["removed_at"] is None  # 重新上架自動恢復
    # 已標記下架者再次 result=9 → 不再開新 plan
    plans2, _meta2, _ = classify(["3"], {"3": {"result": 9}}, {"3": dict(meta["3"])})
    assert plans2 == []
    # probe_unlisted：result=9 但更新紀錄頁可讀＝不公開，照常追蹤；錯誤頁維持 9；讀取失敗本輪不判
    page = '<div class="workshopItemTitle">A &amp; B</div><p id="1792348357"></p><p id="1792236999">x</p>'

    def fake_get(url):
        if url.endswith("/91"):
            return page
        if url.endswith("/92"):
            return '<div class="error_ctn">There was a problem accessing the item.</div>'
        raise urllib.error.URLError("boom")

    probed = probe_unlisted({"90": {"result": 1, "time_updated": 5}, "91": {"result": 9},
                             "92": {"result": 9}, "93": {"result": 9}}, get=fake_get)
    assert probed["90"] == {"result": 1, "time_updated": 5}
    assert probed["91"]["result"] == 1 and probed["91"]["time_updated"] == 1792348357
    assert probed["91"]["title"] == "A & B"
    assert probed["92"]["result"] == 9 and "93" not in probed  # 讀取失敗＝本輪不判
    plans_p, meta_p, _ = classify(["91", "92"], probed, {"91": {"time_updated": 1792348357, "title": "A"},
                                                        "92": {"time_updated": 1, "title": "B"}})
    assert [p["workshop_id"] for p in plans_p] == ["92"] and not meta_p["91"]["removed"]
    # 首見＋查無回應 → 不入 state（下輪仍視為首見，避免假「更新」issue）
    plans3, meta3, base3 = classify(["5"], {}, {})
    assert plans3 == [] and meta3 == {} and base3 == 0
    # result=1 但 time_updated 缺失/無效 → 不推進；首見不入 state、既有基準不污染
    plans4, meta4, _ = classify(["6"], {"6": {"result": 1, "title": "F"}}, {})
    assert plans4 == [] and meta4 == {}
    plans5, meta5, _ = classify(
        ["2"], {"2": {"result": 1, "title": "B"}}, {"2": {"time_updated": 150, "title": "B"}}
    )
    assert plans5 == [] and meta5["2"]["time_updated"] == 150

    # 3) apply_issue_plan：new / skip / comment
    gh = _FakeGh()
    plan = build_update_plan("2", "B", 150, 200)
    index: dict = {}
    assert apply_issue_plan(plan, index, gh, dry_run=False) == "new"
    assert apply_issue_plan(plan, index, gh, dry_run=False) == "skip"
    plan_newer = build_update_plan("2", "B", 200, 250)
    assert apply_issue_plan(plan_newer, index, gh, dry_run=False) == "comment"
    assert len(gh.created) == 1 and len(gh.comments) == 1

    # 4) coverage_guard：全空中止
    try:
        coverage_guard(["1"], {})
        raise AssertionError("coverage_guard 未中止")
    except SystemExit:
        pass

    # 5) commit_state_with_retry：無變更 / non-fast-forward 重試後成功
    def git_nochange(args):
        return (0, "", "")  # add ok；diff --cached --quiet rc=0 → 無變更

    assert commit_state_with_retry(["x"], "m", git=git_nochange, sleep=lambda _s: None) == COMMIT_NOCHANGE

    pushes = {"n": 0}

    def git_race(args):
        if args[0] == "diff":
            return (1, "", "")  # 有 staged 變更
        if args[0] == "push":
            pushes["n"] += 1
            return (1, "", "rejected (fetch first)") if pushes["n"] == 1 else (0, "", "")
        return (0, "", "")

    assert commit_state_with_retry(["x"], "m", git=git_race, sleep=lambda _s: None) == COMMIT_OK
    assert pushes["n"] == 2
    # 不可恢復拒絕（protected branch 等）不得誤判為可重試
    assert not _is_non_fast_forward("! [rejected] protected branch hook declined")

    # 6) 圖資 hash：真實 workshop 佈局、檔案過濾、bounds 推導、B41 排除、判定分支
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        mp = root / "mods" / "TestMod" / "42" / "media" / "maps" / "TestTown"
        mp.mkdir(parents=True)
        (mp / "10_20.lotheader").write_bytes(b"H1")
        (mp / "10_20.lotpack").write_bytes(b"P1")
        (mp / "11_20.lotheader").write_bytes(b"H2")
        (mp / "spawnpoints.lua").write_bytes(b"L1")  # 非圖資：不參與 hash
        tp = root / "mods" / "TestMod" / "42" / "media" / "texturepacks"
        tp.mkdir(parents=True)
        (tp / "x.pack").write_bytes(b"T1")
        # B41 根層副本：有 42 版本資料夾時必須被排除（否則假需重渲＋錯誤 bounds）
        b41 = root / "mods" / "TestMod" / "media" / "maps" / "TestTown"
        b41.mkdir(parents=True)
        (b41 / "37_40.lotheader").write_bytes(b"OLD")
        base = hash_mod_mapdata(root)
        assert set(base["maps"]) == {"TestTown"}
        assert base["maps"]["TestTown"]["bounds"] == [2560, 5120, 3072, 5376]  # 無 B41 cell 混入
        (b41 / "37_40.lotheader").write_bytes(b"OLD2")  # B41-only 變更 → 免重渲
        assert build_verdict(base, hash_mod_mapdata(root))["status"] == "none"
        # 改 .lua → 免重渲；改 .lotpack → maps；改 .pack → assets；無基準 → no_baseline
        (mp / "spawnpoints.lua").write_bytes(b"L2")
        assert build_verdict(base, hash_mod_mapdata(root))["status"] == "none"
        (mp / "10_20.lotpack").write_bytes(b"P2")
        v = build_verdict(base, hash_mod_mapdata(root))
        assert v["status"] == "maps" and v["changed_maps"] == ["TestTown"] and not v["bounds_changed"]
        (tp / "x.pack").write_bytes(b"T2")
        assert build_verdict(base, hash_mod_mapdata(root))["status"] == "assets"
        assert build_verdict(None, base)["status"] == "no_baseline"
        # bounds 變動偵測：新增 cell
        (mp / "12_20.lotheader").write_bytes(b"H3")
        v2 = build_verdict(base, hash_mod_mapdata(root))
        assert v2["bounds_changed"]["TestTown"][1] == [2560, 5120, 3328, 5376]
        # mapDir 移除 → bounds 轉移含 None 側也要浮出
        cur = hash_mod_mapdata(root)
        v3 = build_verdict(cur, {"maps": {}, "assets": cur["assets"]})
        assert v3["changed_maps"] == ["TestTown"] and v3["bounds_changed"]["TestTown"][1] is None
    # mod 資料夾名恰為 maps（啟發式錨定的地雷佈局）→ 圖資仍須被看見
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        trap = root / "mods" / "maps" / "42" / "media" / "maps" / "RealTown"
        trap.mkdir(parents=True)
        (trap / "5_5.lotpack").write_bytes(b"X1")
        assert set(hash_mod_mapdata(root)["maps"]) == {"RealTown"}
    # 無版本資料夾的 mod → 根層內容即 B42 有效內容
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        flat = root / "mods" / "FlatMod" / "media" / "maps" / "FlatTown"
        flat.mkdir(parents=True)
        (flat / "1_1.lotheader").write_bytes(b"F1")
        assert set(hash_mod_mapdata(root)["maps"]) == {"FlatTown"}

    # 新 mod ID／新地圖目錄（2026-10-17 柳溪堡壘 Map Only：同項目新增變體資料夾、地圖目錄同名、
    # common/mod.info 照抄 2026 版 id）→ 判定列 🆕；舊基準沒記 mods 時不判
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)

        def _variant(folder: str, ver_id: str, common_id: str, town: str) -> None:
            mod = root / "mods" / folder
            (mod / "42" / "media" / "maps" / town).mkdir(parents=True)
            (mod / "42" / "media" / "maps" / town / "1_1.lotheader").write_bytes(b"H")
            (mod / "42" / "mod.info").write_text(f"name=x\r\nid={ver_id}\r\n", encoding="utf-8")
            (mod / "common").mkdir()
            (mod / "common" / "mod.info").write_text(f"id={common_id}\n", encoding="utf-8")

        _variant("Town 2026", "Town 2", "Town 2", "Town 2026")
        base = hash_mod_mapdata(root)
        assert base["mods"] == {"Town 2": ["Town 2026"]}
        _variant("Town 2026 map only", "Town MO", "Town 2", "Town 2026")
        cur = hash_mod_mapdata(root)
        assert cur["mods"] == {"Town 2": ["Town 2026"], "Town MO": ["Town 2026"]}  # 採 42/mod.info 的 id
        v = build_verdict(base, cur)
        assert v["new_mods"] == {"Town MO": ["Town 2026"]} and v["new_dirs"] == []
        sec = "\n".join(verdict_section(v))
        assert "🆕 **新 mod ID** `Town MO`" in sec and "新地圖目錄" not in sec
        assert build_verdict({"maps": base["maps"], "assets": base["assets"]}, cur)["new_mods"] == {}
        # 既有 mod 多一個地圖目錄 → 🆕 新地圖目錄，不列需重渲、不報 bounds 變動
        spawn = root / "mods" / "Town 2026" / "42" / "media" / "maps" / "Spawn"
        spawn.mkdir(parents=True)
        (spawn / "9_9.lotheader").write_bytes(b"S")
        v2 = build_verdict(cur, hash_mod_mapdata(root))
        assert v2["status"] == "maps" and v2["new_dirs"] == ["Spawn"] and v2["changed_maps"] == []
        sec2 = verdict_section(v2)
        assert any(ln.startswith("- 🆕 **新地圖目錄** `Spawn`") for ln in sec2)
        assert not any(ln.startswith(("- 🔴", "- ⚠️ bounds")) for ln in sec2)
        # 🆕 是待辦：之後的免重渲更新不得把它從 issue 吞掉
        prev = "\n".join(build_update_plan("6", "T", 1, 2)["body"].split("\n") + sec2)
        later = finalize_update_plan(build_update_plan("6", "T", 2, 3),
                                     {"status": "none", "changed_maps": [], "bounds_changed": {}}, prev)
        assert "尚未處置的先前判定" in later["body"] and "🆕 **新地圖目錄** `Spawn`" in later["body"]

    # 同一 Workshop 項目多份副本（steamcmd／客戶端）：取 acf WorkshopItemsInstalled 的 timeupdated
    # 最新者，不看 --prefer 順序、不看 WorkshopItemDetails；沒有 acf 紀錄時照 roots 順序
    import gen_streets_i18n as gsi
    import rebuild_pyramids as rp
    with tempfile.TemporaryDirectory() as td:
        roots = []
        for name, installed, details in (("old", 100, 999), ("new", 200, 200)):
            content = Path(td) / name / "steamapps" / "workshop" / "content" / GAME_APPID
            info = content / "990001" / "mods" / "M" / "42" / "mod.info"
            info.parent.mkdir(parents=True)
            info.write_text("id=FreshCopyTestMod\n", encoding="utf-8")
            (content.parent.parent / f"appworkshop_{GAME_APPID}.acf").write_text(
                '"AppWorkshop"\n{\n\t"WorkshopItemsInstalled"\n\t{\n\t\t"990001"\n\t\t{\n'
                f'\t\t\t"size"\t\t"1"\n\t\t\t"timeupdated"\t\t"{installed}"\n\t\t}}\n\t}}\n'
                '\t"WorkshopItemDetails"\n\t{\n\t\t"990001"\n\t\t{\n'
                f'\t\t\t"timeupdated"\t\t"{details}"\n\t\t}}\n\t}}\n}}\n', encoding="utf-8")
            roots.append(content)
        # 不同 Workshop 項目宣告同一 mod id（Coryerdon 舊移植 3502623745 與 2026 移植版 3821470553 都是
        # CoryerdonB42）：依 mapDir 挑對項目，require= 也要用那一份的（新版才依賴 Melos Tiles）
        for wid, folder, req in (("990003", "Old Port", ""), ("990004", "New Port", "require=TilesX\n")):
            mod_dir = roots[1] / wid / "mods" / folder
            (mod_dir / "common" / "media" / "maps" / folder).mkdir(parents=True)
            (mod_dir / "42").mkdir()
            (mod_dir / "42" / "mod.info").write_text(f"id=DupIdTestMod\n{req}", encoding="utf-8")
        # 根目錄（B41）與 42/ 各有一份 mod.info：只在 42/ 列的材質包也要渲、要追蹤（LV 國際機場的 Community Tile Pack）
        both = roots[1] / "990005" / "mods" / "Both"
        (both / "42").mkdir(parents=True)
        (both / "mod.info").write_text("id=B41B42TestMod\nrequire=B41Tiles\n", encoding="utf-8")
        (both / "42" / "mod.info").write_text("id=B41B42TestMod\nrequire=\\B42Tiles\n", encoding="utf-8")
        # 同一 id 有 B41 原版（只有根目錄 mod.info）與 B42 移植版：B41 先被掃到也以 B42 那份為主，B41 進 alts
        # （Dylan's Tile Pack 2599752664 與 [B42] Dylan's tiles 3754850359；肯塔基中央莊園要的是後者）
        for wid, sub in (("990006", None), ("990007", "42")):
            tiles = roots[1] / wid / "mods" / "DupTiles"
            (tiles / (sub or "")).mkdir(parents=True, exist_ok=True)
            (tiles / (sub or "") / "mod.info").write_text("id=DupTilesTestMod\n", encoding="utf-8")
        idx_f, req_f, alts_f = rp.index_workshop(roots)  # 舊副本排在前面（同 --prefer 先列）
        assert Path(td) / "new" in idx_f["FreshCopyTestMod"].parents
        assert req_f["B41B42TestMod"] == ["B41Tiles", "B42Tiles"], req_f["B41B42TestMod"]
        assert idx_f["DupTilesTestMod"].parent.parent.name == "990007", idx_f["DupTilesTestMod"]
        assert [a[0].parent.parent.name for a in alts_f["DupTilesTestMod"]] == ["990006"], alts_f["DupTilesTestMod"]
        for folder, wid, want_req in (("New Port", "990004", ["TilesX"]), ("Old Port", "990003", [])):
            got = rp.entry_root(idx_f, req_f, alts_f, {"zip": f"{folder}.pyramid.zip",
                                                         "mapMod": "DupIdTestMod", "mapDir": folder})
            assert got is not None and got[0].parent.parent.name == wid and got[1] == folder, got
            assert got[2] == want_req, got
        bare = [Path(td) / "a", Path(td) / "b"]
        for r in bare:
            (r / "990002").mkdir(parents=True)
        assert gsi.item_dirs(bare, "990002") == [r / "990002" for r in bare]

    # 8) 管線契約：unknown 撤回 timestamp／首見失敗撤回整項／成功推進
    old_items = {"2": {"time_updated": 150, "title": "B"}}
    meta8 = {"2": {"time_updated": 200, "title": "B"}, "9": {"time_updated": 50, "title": "N"}}
    vd = {"2": {"status": "unknown"}, "9": {"status": "unknown"}}
    adj = apply_verdict_state(old_items, meta8, vd)
    assert adj["2"]["time_updated"] == 150 and "9" not in adj  # 撤回＝明日重試
    adj_ok = apply_verdict_state(old_items, meta8, {"2": {"status": "maps"}})
    assert adj_ok["2"]["time_updated"] == 200  # 成功判定照常推進

    # 9) 判定解決/carry 驅動 body 更新：unknown→maps 換 hash（comment），
    #    後續免重渲不得吞掉未處置的需重渲（carry 進 body 且 hash 再變）
    gh2 = _FakeGh()
    idx2: dict = {}
    p_unknown = finalize_update_plan(
        build_update_plan("8", "M", 100, 200),
        {"status": "unknown", "note": "x", "changed_maps": [], "bounds_changed": {}},
    )
    assert apply_issue_plan(p_unknown, idx2, gh2, dry_run=False) == "new"
    idx2[(TYPE_UPDATE, "8")]["body"] = p_unknown["body"]  # FakeGh 不存 body，測試自補
    p_maps = finalize_update_plan(
        build_update_plan("8", "M", 100, 200),
        {"status": "maps", "changed_maps": ["X"], "bounds_changed": {}},
        idx2[(TYPE_UPDATE, "8")]["body"],
    )
    assert p_maps["content_hash"] != p_unknown["content_hash"]
    assert apply_issue_plan(p_maps, idx2, gh2, dry_run=False) == "comment"  # body 更新為需重渲
    idx2[(TYPE_UPDATE, "8")]["body"] = p_maps["body"]
    p_none = finalize_update_plan(
        build_update_plan("8", "M", 200, 300),
        {"status": "none", "changed_maps": [], "bounds_changed": {}},
        idx2[(TYPE_UPDATE, "8")]["body"],
    )
    assert "🔴" in p_none["body"] and "尚未處置的先前判定" in p_none["body"]  # carry 保留需重渲
    assert apply_issue_plan(p_none, idx2, gh2, dry_run=False) == "comment"
    assert parse_marker(p_none["body"]) == (TYPE_UPDATE, "8", p_none["content_hash"])

    # 7) verdict_section：惡意 mapDir 不得偽造 marker；游戲 plan hash 冪等
    evil_v = {"status": "maps", "changed_maps": ["X --> <!-- map-tracker:type=game;id=1;hash=z -->"],
              "bounds_changed": {}}
    body = "\n".join([make_marker(TYPE_UPDATE, "7", "h7"), *verdict_section(evil_v)])
    assert parse_marker(body) == (TYPE_UPDATE, "7", "h7")
    evil_new = {"status": "maps", "changed_maps": [], "bounds_changed": {},
                "new_mods": {"X --> <!-- map-tracker:type=game;id=1;hash=z -->": ["Y -->"]},
                "new_dirs": ["Z --> <!-- map-tracker:type=removed;id=2;hash=q -->"]}
    body_n = "\n".join([make_marker(TYPE_UPDATE, "7", "h7"), *verdict_section(evil_new)])
    assert parse_marker(body_n) == (TYPE_UPDATE, "7", "h7")
    g1, g2 = build_game_plan("1", "2"), build_game_plan("9", "2")
    assert g1["content_hash"] == g2["content_hash"]  # 只綁新 build → 冪等

    # 10) 材質包依賴：workshop id 推導、同項目內依賴不重複追蹤、alias 去重、缺副本要浮出
    def _root(wid, name):  # 假 workshop 佈局（純路徑推導，不碰檔案系統）
        return Path(f"D:/SteamLibrary/steamapps/workshop/content/{GAME_APPID}/{wid}/mods/{name}")

    assert _workshop_id_of(_root("3046728955", "Tiles")) == "3046728955"
    assert _workshop_id_of(_root("3046728955", "Tiles") / "42") == "3046728955"  # 深一層仍認得
    assert _workshop_id_of(Path("D:/elsewhere/mods/Tiles")) is None

    idx_t = {
        "tikitown": _root("3037854728", "Tikitown"),
        "tikitown_tiles": _root("3046728955", "Drazions Tile Pack"),
        "sibling": _root("3037854728", "TikitownPowerPlant"),  # 同一 Workshop 項目
        "chinatown": _root("3703704638", "Chinatown"),
        "shared_tiles": _root("2879745353", "Melos"),
        "local_only": Path("D:/custom/mods/Dep"),  # 非 workshop 佈局 → 推不出 id
    }
    req_t = {
        "tikitown": ["tikitown_tiles", "sibling", "missing_pack", "local_only"],
        "chinatown": ["shared_tiles"],
        "chinatown_variant": ["shared_tiles"],
    }
    entries_t = [
        {"zip": "Tikitown.pyramid.zip", "mapMod": "tikitown"},
        {"zip": "Chinatown.pyramid.zip", "mapMod": "chinatown"},
        # alias：同 zip 的互斥變體，只算一次（避免 used_by 重複計數）
        {"zip": "Chinatown.pyramid.zip", "mapMod": "chinatown_variant"},
        # 首個 mapMod 未安裝但 alias 可解析 → 仍要掃到依賴，且不得計入 unresolved
        {"zip": "Alias.pyramid.zip", "mapMod": "not_installed"},
        {"zip": "Alias.pyramid.zip", "mapMod": "chinatown"},
        {"zip": "Gone.pyramid.zip", "mapMod": "also_missing"},
    ]
    deps_t, diag_t = build_tile_deps(entries_t, idx_t, req_t)
    assert set(deps_t) == {"3046728955", "2879745353"}          # sibling 同項目 → 不追蹤
    assert "missing_pack" not in str(deps_t)                     # 本機沒有的依賴不入清單
    assert deps_t["3046728955"]["mod_ids"] == ["tikitown_tiles"]
    assert deps_t["3046728955"]["used_by"] == [
        {"zip": "Tikitown.pyramid.zip", "map_mod": "tikitown", "workshop_id": "3037854728"}
    ]
    assert [u["zip"] for u in deps_t["2879745353"]["used_by"]] == [
        "Alias.pyramid.zip", "Chinatown.pyramid.zip"]           # alias 各算一次、排序穩定
    # 三類「清單少一項」的來源都必須可見——靜默縮水正是本功能要消滅的失效模式
    assert diag_t["unresolved_maps"] == ["Gone.pyramid.zip"]     # 地圖無本機副本
    assert diag_t["unlocatable_deps"] == ["local_only"]          # 有副本但推不出 workshop id
    assert diag_t["missing_deps"] == ["missing_pack"]            # require= 指名但本機沒有

    # 11) 材質包 issue：走 update/removed 同一條路但用語與處置不同；判定改「受影響地圖」
    used_by_t = deps_t["3046728955"]["used_by"]
    tp_plan = build_update_plan("3046728955", "Drazion's Tilepack", 100, 200,
                                tilepack_used_by=used_by_t)
    assert tp_plan["title"].startswith("[材質包更新]")
    assert "受影響地圖（1 張）" in tp_plan["body"] and "Tikitown.pyramid.zip" in tp_plan["body"]
    assert tp_plan["tilepack_used_by"] == used_by_t
    map_plan = build_update_plan("3037854728", "Tikitown", 100, 200)
    assert map_plan["title"].startswith("[地圖更新]") and "tilepack_used_by" not in map_plan
    tp_fin = finalize_update_plan(tp_plan, {"status": "assets", "changed_maps": [],
                                            "bounds_changed": {}})
    assert "需重渲受影響地圖（1 張）" in tp_fin["body"]
    # 材質包沒有 media/maps → changed_maps 恆空；套地圖用語會變成沒有地圖的空指示
    assert "該 MOD 全部地圖" not in tp_fin["body"]
    tp_none = finalize_update_plan(tp_plan, {"status": "none", "changed_maps": [],
                                             "bounds_changed": {}})
    assert "免重渲" in tp_none["body"] and "材質／tiles" in tp_none["body"]
    tp_rm = build_removed_plan("3046728955", "Drazion's Tilepack", tilepack_used_by=used_by_t)
    assert tp_rm["title"].startswith("[材質包下架]")
    assert "不要" in tp_rm["body"] and "刪 pyramid zip" not in tp_rm["body"]
    assert "刪 pyramid zip" in build_removed_plan("1", "M")["body"]  # 地圖下架處置不受影響

    # 12) classify 掛上材質包：時間戳邏輯不變，只有 plan 型態換人
    plans_t, meta_t, _ = classify(
        ["3037854728", "3046728955"],
        {"3037854728": {"result": 1, "time_updated": 200, "title": "Tikitown"},
         "3046728955": {"result": 1, "time_updated": 200, "title": "Tilepack"}},
        {"3037854728": {"time_updated": 100}, "3046728955": {"time_updated": 100}},
        tilepack_deps=deps_t,
    )
    kinds = {p["workshop_id"]: p["title"].split("]")[0] + "]" for p in plans_t}
    assert kinds == {"3037854728": "[地圖更新]", "3046728955": "[材質包更新]"}
    assert meta_t["3046728955"]["time_updated"] == 200
    # 不給 tilepack_deps → 與原本行為逐字相同（HIGH risk 迴歸護欄）
    plans_legacy, _, _ = classify(
        ["3046728955"], {"3046728955": {"result": 1, "time_updated": 200, "title": "Tilepack"}},
        {"3046728955": {"time_updated": 100}},
    )
    assert plans_legacy[0]["title"].startswith("[地圖更新]")
    # 13) 材質包首見即已下架＝現行必要依賴取不到 → 必須開單，不得靜默 tombstone
    plans_gone, meta_gone, _ = classify(
        ["3046728955"], {"3046728955": {"result": 9}}, {}, tilepack_deps=deps_t)
    assert len(plans_gone) == 1 and plans_gone[0]["title"].startswith("[材質包下架]")
    assert meta_gone["3046728955"]["removed"]
    # 地圖首見即下架仍維持原本的靜默 baseline（新收錄一張已下架的圖不必吵）
    plans_map_gone, _, _ = classify(["777"], {"777": {"result": 9}}, {}, tilepack_deps=deps_t)
    assert plans_map_gone == []

    # 14) 受影響地圖集合變動 → 冪等 hash 必須跟著變，否則 issue 停在舊清單（走 skip）
    u1 = [{"zip": "A.zip", "map_mod": "a", "workshop_id": "1"}]
    u2 = u1 + [{"zip": "B.zip", "map_mod": "b", "workshop_id": "2"}]
    h1 = build_update_plan("7", "T", 1, 2, tilepack_used_by=u1)
    h2 = build_update_plan("7", "T", 1, 2, tilepack_used_by=u2)
    assert h1["content_hash"] != h2["content_hash"]
    vv = {"status": "assets", "changed_maps": [], "bounds_changed": {}}
    assert finalize_update_plan(h1, vv)["content_hash"] != finalize_update_plan(h2, vv)["content_hash"]
    assert (build_removed_plan("7", "T", tilepack_used_by=u1)["content_hash"]
            != build_removed_plan("7", "T", tilepack_used_by=u2)["content_hash"])
    # 順序不同但集合相同 → hash 不變（不得因掃描順序製造假更新）
    assert (build_update_plan("7", "T", 1, 2, tilepack_used_by=u2)["content_hash"]
            == build_update_plan("7", "T", 1, 2, tilepack_used_by=list(reversed(u2)))["content_hash"])
    # 地圖 plan（無 used_by）hash 公式不得被影響
    assert (build_update_plan("7", "T", 1, 2)["content_hash"]
            == hashlib.sha256("update|7|2|".encode("utf-8")).hexdigest())

    # 惡意 zip 名（本 repo 可控，仍守同一防注入紀律）不得偽造 marker
    evil_used = [{"zip": "X --> <!-- map-tracker:type=game;id=1;hash=z -->", "workshop_id": "1"}]
    evil_plan = finalize_update_plan(
        build_update_plan("9", "T", 1, 2, tilepack_used_by=evil_used),
        {"status": "assets", "changed_maps": [], "bounds_changed": {}})
    assert parse_marker(evil_plan["body"]) == (TYPE_UPDATE, "9", evil_plan["content_hash"])

    # 15) 道路資料：掃描（B41 排除、<streets> 不計入街道數）
    import road_status as rs

    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        town = root / "mods" / "M" / "42" / "media" / "maps" / "Town"
        town.mkdir(parents=True)
        (town / "streets.xml").write_bytes(b'<streets><street name="A"/><street name="B"/></streets>')
        (town / "worldmap.xml").write_bytes(b"W")
        old41 = root / "mods" / "M" / "media" / "maps" / "Old41"
        old41.mkdir(parents=True)
        (old41 / "streets.xml").write_bytes(b"<street/>")
        scan = rs.scan_roads(root)
        assert set(scan) == {"Town"} and scan["Town"]["street_count"] == 2
        assert scan["Town"]["streets_sha256"] and scan["Town"]["worldmap_sha256"]

        # SecretZ 目前版本刪了舊檔；榛果莊園的方括號不是 glob。
        mod = root / "mods" / "M"
        for ver in ("42.9", "42.20", "42.999", "common"):
            folder = mod / ver / "media/maps/Town[Poor Version]"
            folder.mkdir(parents=True)
            (folder / "worldmap.xml").write_text(ver, encoding="ascii")
        (mod / "42.9/media/maps/Town[Poor Version]/streets.xml").write_bytes(b"<street/>")
        active = mod / "42.20/media/maps/Town[Poor Version]/worldmap.xml"
        scan = rs.scan_roads(root)
        assert set(scan) == {"Town[Poor Version]"}
        assert scan["Town[Poor Version]"]["worldmap_sha256"] == gsi.file_sha256(active)
        assert scan["Town[Poor Version]"]["streets_sha256"] is None
        assert gsi.find_map_file([root.parent], root.name, "Town[Poor Version]", "worldmap.xml", None) == active
        active.unlink()
        assert rs.scan_roads(root)["Town[Poor Version]"]["worldmap_sha256"] == hashlib.sha256(b"common").hexdigest()
        (mod / "42.20/mod.info").write_text("id=MapOnly", encoding="ascii")
        (mod / "common/mod.info").write_text("id=Full", encoding="ascii")
        full = root / "mods/A/42/media/maps/Town[Poor Version]"
        full.mkdir(parents=True)
        (full.parents[2] / "mod.info").write_text("id=Full", encoding="ascii")
        (full / "worldmap.xml").write_bytes(b"full")
        assert gsi.find_map_file([root.parent], root.name, full.name, "worldmap.xml", "MapOnly").read_bytes() == b"common"
        assert gsi.find_map_file([root.parent], root.name, full.name, "worldmap.xml", "Full").read_bytes() == b"full"

    sa, sb, wm = "a" * 64, "b" * 64, "c" * 64

    def roads(sha, n, w=None):
        return {"streets_sha256": sha, "street_count": n, "worldmap_sha256": w}

    pins_r = {
        ("50", "Sup Town"): {"names": [], "repairs": [], "supplements": [("sup", None, 0, wm)]},
        ("51", "Fix Town"): {"names": [("fix", sa)], "repairs": [("fix", sa)], "supplements": []},
    }
    # 補充道路 pin 被作者新增 streets.xml 打破 → 🛣️，街道數不同＝遊戲內已自動停用
    f_sup = rs.judge("50", {"Sup Town": roads(None, 0, wm)}, {"Sup Town": roads(sb, 5, wm)},
                     pins_r, {"Sup Town"})
    assert [(f["level"], f["kind"]) for f in f_sup] == [(rs.ACTION, "supplement_streets")]
    assert "新增" in rs.describe(f_sup[0], _code) and "已自動停用" in rs.describe(f_sup[0], _code)
    # worldmap.xml（推導來源）變了 → 重跑 derive
    f_wm = rs.judge("50", None, {"Sup Town": roads(None, 0, "d" * 64)}, pins_r, {"Sup Town"})
    assert [f["kind"] for f in f_wm] == ["supplement_worldmap"]
    assert "derive_road_supplements.py" in rs.describe(f_wm[0], _code)
    # 修正 pin 的 sha 變了 → 修正覆核＋補譯各一條 🛣️；pin 對得上 → 無事
    f_fix = rs.judge("51", {"Fix Town": roads(sa, 3)}, {"Fix Town": roads(sb, 4)}, pins_r, {"Fix Town"})
    assert sorted(f["kind"] for f in f_fix) == ["names", "repairs"]
    assert all(f["level"] == rs.ACTION for f in f_fix)
    assert rs.judge("51", {"Fix Town": roads(sa, 3)}, {"Fix Town": roads(sa, 3)}, pins_r, {"Fix Town"}) == []
    # 本包沒翻路名的註冊地圖：作者新增／變更道路 → 🛣️ 評估補譯；移除 → ℹ️；
    # 無上次紀錄或非註冊目錄 → 不出
    f_new = rs.judge("52", {"Plain": roads(None, 0)}, {"Plain": roads(sa, 7)}, pins_r, {"Plain"})
    assert [(f["level"], f["kind"]) for f in f_new] == [(rs.ACTION, "author_added")]
    assert "評估補譯" in rs.describe(f_new[0], _code)
    f_chg = rs.judge("52", {"Plain": roads(sa, 7)}, {"Plain": roads(sb, 8)}, pins_r, {"Plain"})
    assert [(f["level"], f["kind"]) for f in f_chg] == [(rs.ACTION, "author_changed")]
    f_info = rs.judge("52", {"Plain": roads(sa, 7)}, {"Plain": roads(None, 0)}, pins_r, {"Plain"})
    assert [(f["level"], f["kind"]) for f in f_info] == [(rs.INFO, "author_removed")]
    assert rs.judge("52", None, {"Plain": roads(sa, 7)}, pins_r, {"Plain"}) == []
    assert rs.judge("52", {"Plain": roads(None, 0)}, {"Plain": roads(sa, 7)}, pins_r, set()) == []
    # 替代補線釘在追蹤 absent_map_dir 的 pin 上；那個目錄從作者項目消失 → 🛣️（載了改名後目錄的世界也會改用完整檔）
    sup_alt = rs.grs.Supplement("sup", "50", "SupMod", "Sup Town", None, 0, wm, {}, [], [],
                                rs.grs.Alternate("Fix Town", []))
    idx_alt = rs.pin_index({"names": {"fix": {"workshop_id": "51", "map_dir": "Fix Town", "sha": sa, "count": 3}},
                            "repairs": {}, "supplements": {"sup": sup_alt}})
    assert idx_alt[("51", "Fix Town")]["alternates"] == ["sup"] and idx_alt[("50", "Sup Town")]["alternates"] == []
    f_alt = rs.judge("51", {"Fix Town": roads(sa, 3)}, {"Fix Town 2": roads(sa, 3)}, idx_alt, {"Fix Town"})
    alt_found = [f for f in f_alt if f["kind"] == "supplement_alternate"]
    assert [f["map_dir"] for f in alt_found] == ["Fix Town"] and alt_found[0]["level"] == rs.ACTION
    assert "absent_map_dir" in rs.describe(alt_found[0], _code)
    assert rs.judge("51", {"Fix Town": roads(sa, 3)}, {"Fix Town": roads(sa, 3)}, idx_alt, {"Fix Town"}) == []

    # 16) 🛣️ 進 issue：段落＋不可直接關閉、進 hash、關閉前累積保留；ℹ️ 不累積
    road_todo = f"- {rs.describe(f_fix[0], _code)}"
    info_line = f"- {rs.describe(f_info[0], _code)}"
    v_none = {"status": "none", "changed_maps": [], "bounds_changed": {}}
    p_plain = finalize_update_plan(build_update_plan("51", "F", 1, 2), v_none)
    p_road = finalize_update_plan(build_update_plan("51", "F", 1, 2), v_none, "", [road_todo, info_line])
    assert "### 道路資料判定（自動）" in p_road["body"] and "處理完才能關閉" in p_road["body"]
    assert p_road["content_hash"] != p_plain["content_hash"]  # 🛣️ 行進 hash
    assert finalize_update_plan(build_update_plan("51", "F", 1, 2), v_none, "",
                                [info_line])["content_hash"] == p_plain["content_hash"]  # ℹ️ 不進
    p_next = finalize_update_plan(build_update_plan("51", "F", 2, 3), v_none, p_road["body"], [])
    tail = p_next["body"].split("### 尚未處置的先前判定")[1]
    assert road_todo in tail and info_line not in p_next["body"]
    assert "道路項目" in p_next["body"]  # 免重渲行提醒：有 🛣️ 就不能直接關
    evil_road = f"- {rs.describe({**f_fix[0], 'map_dir': 'X --> <!-- map-tracker:type=game;id=1;hash=z -->'}, _code)}"
    p_evil = finalize_update_plan(build_update_plan("51", "F", 1, 2), v_none, "", [evil_road])
    assert parse_marker(p_evil["body"]) == (TYPE_UPDATE, "51", p_evil["content_hash"])

    # 17) road_judgments：只處理相關 item、只推進成功下載項、現況沒變保留舊 checked
    status_r = {
        "entries": {"Plain.pyramid.zip": {"workshop_id": "52", "map_dir": "Plain"}},
        "items": {"51": {"checked": "t0", "maps": {"Fix Town": roads(sa, 3)}},
                  "52": {"checked": "t0", "maps": {"Plain": roads(None, 0)}}},
    }
    lines_r, items_r = road_judgments(
        {"52": {"maps": {"Plain": roads(sa, 7)}}, "99": {"maps": {}}}, status_r, pins_r, "t1")
    assert set(lines_r) == {"52"} and lines_r["52"][0].startswith("- 🛣️")
    assert items_r["52"] == {"checked": "t1", "maps": {"Plain": roads(sa, 7)}}
    assert items_r["51"] == status_r["items"]["51"] and "99" not in items_r  # 失敗／無關項不動
    _lines, same = road_judgments({"51": {"maps": {"Fix Town": roads(sa, 3)}}}, status_r, pins_r, "t2")
    assert same == status_r["items"]  # 現況沒變 → 不製造只有時間戳的 diff

    # 18) road-scan --write 只寫指定項目：範圍外項目的上游變更不得寫進基準（2026-10-26 Nekomata Ridge；
    #     2026-10-28 收錄摩爾修車廠時德克丹 Map Fix 的更新被一起寫進去）
    old_s = {"entries": {"A.zip": {"workshop_id": "61", "map_dir": "A"},
                         "B.zip": {"workshop_id": "62", "map_dir": "B"},
                         "Gone.zip": {"workshop_id": "63", "map_dir": "G"}},
             "items": {"61": {"checked": "t0", "maps": {"A": roads(sa, 1)}},
                       "62": {"checked": "t0", "maps": {"B": roads(sa, 1)}}}}
    scan_s = {"entries": {"A.zip": {"workshop_id": "61", "map_dir": "A"},
                          "B.zip": {"workshop_id": "62", "map_dir": "B2"},
                          "New.zip": {"workshop_id": "64", "map_dir": "N"},
                          "Other.zip": {"workshop_id": "65", "map_dir": "O"}},
              "items": {"61": {"checked": "t1", "maps": {"A": roads(sb, 2)}},
                        "62": {"checked": "t1", "maps": {"B": roads(sb, 2)}},
                        "64": {"checked": "t1", "maps": {"N": roads(sa, 3)}}}}
    scoped = scope_road_status(old_s, scan_s, {"61", "64"})
    assert scoped["items"]["62"] == old_s["items"]["62"]              # 範圍外的上游變更不寫
    assert scoped["entries"]["B.zip"] == old_s["entries"]["B.zip"]
    assert scoped["items"]["61"] == scan_s["items"]["61"] and scoped["items"]["64"] == scan_s["items"]["64"]
    assert set(scoped["entries"]) == {"A.zip", "B.zip", "New.zip"}   # 退出註冊的移除、範圍外新 zip 不加
    assert scope_road_status(old_s, scan_s, None) == scan_s           # --all＝整份重建
    # 不帶範圍的 --write 要在掃描前擋下。刻意不給 prefer：擋不住時在讀 args.prefer 就炸，不會寫到真檔
    import contextlib
    import io
    err_buf = io.StringIO()
    with contextlib.redirect_stderr(err_buf):
        assert cmd_road_scan(argparse.Namespace(write=True, only=[], all=False)) == 2
    assert "--only <Workshop ID>" in err_buf.getvalue()

    # 19) accept：一次推進單一項目的三份基準、其他項目不動；本機副本比 Steam 舊或道路 pin 沒處理就拒絕
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "71"
        town = root / "mods" / "M" / "42" / "media" / "maps" / "Town"
        town.mkdir(parents=True)
        (town / "1_1.lotheader").write_bytes(b"H")
        (town / "streets.xml").write_bytes(b'<streets><street name="A"/></streets>')
        st = {"71": {"title": "T", "time_updated": 100, "last_result": 9, "removed": False, "removed_at": None},
              "72": {"title": "U", "time_updated": 100, "last_result": 1, "removed": False, "removed_at": None}}
        md = {"71": {"maps": {}, "assets": None}, "72": {"maps": {}, "assets": "x"}}
        rst = {"entries": {"T.zip": {"workshop_id": "71", "map_dir": "Town"},
                           "U.zip": {"workshop_id": "72", "map_dir": "U"}},
               "items": {"71": {"checked": "t0", "maps": {"Town": roads(None, 0)}},
                         "72": {"checked": "t0", "maps": {"U": roads(sa, 1)}}}}
        fresh = {"result": RESULT_OK, "time_updated": 200}
        got_st, got_md, got_rd, _verdict, found_a = accept_item(
            "71", root, fresh, 200, st, md, rst, {}, "t1")
        assert got_st["71"]["time_updated"] == 200 and got_st["71"]["last_result"] == RESULT_OK
        assert got_md["71"] == hash_mod_mapdata(root)
        assert got_rd["71"] == {"checked": "t1", "maps": rs.scan_roads(root)}
        assert got_st["72"] == st["72"] and got_md["72"] == md["72"] and got_rd["72"] == rst["items"]["72"]
        assert st["71"]["time_updated"] == 100 and rst["items"]["71"]["checked"] == "t0"  # 輸入不被改
        assert [f["kind"] for f in found_a] == ["author_added"]  # 沒 pin 的作者新增道路：列出、不擋
        for local_ts in (150, None):  # 副本比 Steam 舊／acf 沒紀錄
            try:
                accept_item("71", root, fresh, local_ts, st, md, rst, {}, "t1")
                raise AssertionError("過期副本沒被 accept 拒絕")
            except ValueError as exc:
                assert "workshop_download_item" in str(exc)
        stale_pin = {("71", "Town"): {"names": [("town", sa)], "repairs": [], "supplements": []}}
        try:
            accept_item("71", root, fresh, 200, st, md, rst, stale_pin, "t1")
            raise AssertionError("道路 pin 沒處理就被 accept")
        except ValueError as exc:
            assert "街名翻譯需補譯" in str(exc)
        # 19b) 新收錄項目（不在 timestamps.json）也要能 accept 建三份基準，副本過期照樣拒
        #      （2026-10-29 摩爾修車廠：CI 首見把收錄後的新版靜默記成基準）
        st_n, md_n = {"72": st["72"]}, {"72": md["72"]}
        rst_n = {"entries": rst["entries"], "items": {"72": rst["items"]["72"]}}
        got_st_n, got_md_n, got_rd_n, verdict_n, _ = accept_item(
            "71", root, fresh, 200, st_n, md_n, rst_n, {}, "t1")
        assert got_st_n["71"]["time_updated"] == 200 and got_st_n["71"]["last_result"] == RESULT_OK
        assert got_md_n["71"] == hash_mod_mapdata(root) and verdict_n["status"] == "no_baseline"
        assert got_rd_n["71"] == {"checked": "t1", "maps": rs.scan_roads(root)}
        for local_ts in (150, None):
            try:
                accept_item("71", root, fresh, local_ts, st_n, md_n, rst_n, {}, "t1")
                raise AssertionError("新項目的過期副本沒被 accept 拒絕")
            except ValueError as exc:
                assert "workshop_download_item" in str(exc)
        # 20) accept 過的新項目，之後上游更新 → CI 的 classify 開更新 issue（不再走首見靜默基準）
        plans_n, _, base_n = classify(["71"], {"71": {"result": 1, "time_updated": 300, "title": "T"}}, got_st_n)
        assert [(p["type"], p["workshop_id"]) for p in plans_n] == [(TYPE_UPDATE, "71")] and base_n == 0
    # 20b) verify_mod 閘門：註冊項目缺 timestamps 基準要列出
    st_gate = {"entries": {"A.zip": {"workshop_id": "81", "map_dir": "A"},
                           "B.zip": {"workshop_id": "82", "map_dir": "B"},
                           "B2.zip": {"workshop_id": "82", "map_dir": "B2"}}}
    assert rs.untracked_ids(st_gate, {"81": {}}) == ["82"] and rs.untracked_ids(st_gate, {"81": {}, "82": {}}) == []

    # 21) 不公開項目連續讀不到更新紀錄頁：第 1 輪只記數、第 2 輪起開「追蹤失敗」、讀到就歸零、
    #     開著的 issue 不重複開（2026-10-30 德克丹 Map Fix：429 只留 warning，更新漏開 issue）
    failed: set[str] = set()
    probed21 = probe_unlisted({"93": {"result": 9}, "91": {"result": 9}}, get=fake_get, failed=failed)
    assert failed == {"93"} and "93" not in probed21
    st21 = {"93": {"title": "X", "time_updated": 500, "last_result": 1, "removed": False, "removed_at": None}}
    p1, m1, _ = classify(["93"], probed21, st21, probe_failed=failed)
    assert p1 == [] and m1["93"]["probe_fail"] == 1 and m1["93"]["time_updated"] == 500
    # 計數經 artifact（check→diff→issue 的 meta）到 issue job 寫進 timestamps.json
    with tempfile.TemporaryDirectory() as td:
        art = Path(td) / "changed.json"
        write_json(art, {"meta": m1})
        rt = apply_verdict_state(st21, load_json(art)["meta"], {})
    assert {**st21, **rt}["93"]["probe_fail"] == 1
    p2, m2, _ = classify(["93"], probed21, {**st21, **rt}, probe_failed=failed)
    assert [(p["type"], p["workshop_id"]) for p in p2] == [(TYPE_PROBE, "93")] and m2["93"]["probe_fail"] == 2
    assert "連續 2 輪" in p2[0]["body"] and fmt_ts(500) in p2[0]["body"]
    assert "--time-updated <acf 的 timeupdated>" in p2[0]["body"]
    assert parse_marker(p2[0]["body"])[:2] == (TYPE_PROBE, "93")
    p_api, m_api, _ = classify(["93"], {}, m2)  # API 漏項（不是 probe 失敗）：不計數、不開
    assert p_api == [] and m_api["93"]["probe_fail"] == 2
    for ok_detail in ({"result": 1, "time_updated": 500}, {"result": 9}):  # 讀到（API 1／頁面可讀但仍 9）＝歸零
        p_ok, m_ok, _ = classify(["93"], {"93": ok_detail}, m2)
        assert "probe_fail" not in m_ok["93"] and not [p for p in p_ok if p["type"] == TYPE_PROBE]
    _p0, m0, _ = classify(["93"], {}, {"93": m_ok["93"]}, probe_failed={"93"})  # 歸零後重新從 1 起算
    assert m0["93"]["probe_fail"] == 1 and _p0 == []
    gh21, idx21 = _FakeGh(), {}
    assert apply_issue_plan(p2[0], idx21, gh21, dry_run=False) == "new"
    p3, _m3, _ = classify(["93"], {}, m2, probe_failed={"93"})
    assert apply_issue_plan(p3[0], idx21, gh21, dry_run=False) == "comment"  # 第 3 輪：留言＋換 body
    assert apply_issue_plan(p3[0], idx21, gh21, dry_run=False) == "skip"
    assert len(gh21.created) == 1 and gh21.comments[0][1] == "更新紀錄頁與 steamcmd 補判都失敗：已連續 3 輪。"
    # accept（本機補判後推進）也把計數歸零
    assert "probe_fail" not in classify(["93"], {"93": {"result": 1, "time_updated": 600}}, m2)[1]["93"]
    # 21b) diff 的 steamcmd 補判（resolve_probe）：沒更新＝拿掉追蹤失敗 plan、計數歸零、state 不變；
    #      有更新＝補 update plan（材質包帶受影響地圖）；hash 失敗照 unknown 撤回 time_updated
    d_same = {"plans": [p2[0], build_update_plan("94", "Y", 1, 2)], "meta": {"93": dict(m2["93"])}}
    assert resolve_probe(d_same, "93", 500, None) is False
    assert [(p["type"], p["workshop_id"]) for p in d_same["plans"]] == [(TYPE_UPDATE, "94")]
    assert {**st21, **apply_verdict_state(st21, d_same["meta"], {})}["93"] == st21["93"]
    d_first = {"plans": [], "meta": {"93": dict(m1["93"])}}  # 第 1 輪：還沒有追蹤失敗 plan
    assert resolve_probe(d_first, "93", 500, None) is False
    assert d_first["plans"] == [] and "probe_fail" not in d_first["meta"]["93"]
    for bad in (0, None):  # acf 讀不到或值為 0＝補判失敗，不得當成沒更新把計數歸零
        d_bad = {"plans": [p2[0]], "meta": {"93": dict(m2["93"])}}
        assert resolve_probe(d_bad, "93", bad, None) is None
        assert d_bad["plans"] == [p2[0]] and d_bad["meta"]["93"]["probe_fail"] == 2
    for acf_tu in (600, 400):  # acf 比 state 舊也照 time_updated 變動開單，不特判
        d_new = {"plans": [p2[0]], "meta": {"93": dict(m2["93"])}}
        assert resolve_probe(d_new, "93", acf_tu, None) is True
        assert [(p["type"], p["workshop_id"], p["new_tu"]) for p in d_new["plans"]] == [(TYPE_UPDATE, "93", acf_tu)]
        assert d_new["meta"]["93"]["time_updated"] == acf_tu and "probe_fail" not in d_new["meta"]["93"]
        assert apply_verdict_state(st21, d_new["meta"], {"93": {"status": "unknown"}})["93"]["time_updated"] == 500
    used21 = [{"zip": "A.pyramid.zip", "workshop_id": "95"}]
    d_tile = {"plans": [p2[0]], "meta": {"93": dict(m2["93"])}}
    assert resolve_probe(d_tile, "93", 600, used21) is True
    assert d_tile["plans"][0]["tilepack_used_by"] == used21 and d_tile["plans"][0]["title"].startswith("[材質包更新]")
    # acf 的 lru_cache：同一輪下載第二項後要讀得到第二項
    with tempfile.TemporaryDirectory() as td:
        content = Path(td) / "steamapps" / "workshop" / "content" / GAME_APPID
        acf21 = content.parent.parent / f"appworkshop_{GAME_APPID}.acf"

        def write_acf(items: dict[str, int]) -> None:
            body = "".join(f'\t\t"{w}"\n\t\t{{\n\t\t\t"timeupdated"\t\t"{t}"\n\t\t}}\n' for w, t in items.items())
            acf21.write_text(f'"AppWorkshop"\n{{\n\t"WorkshopItemsInstalled"\n\t{{\n{body}\t}}\n}}\n', encoding="utf-8")
        for w in ("990011", "990012"):
            (content / w).mkdir(parents=True)
        write_acf({"990011": 100})
        assert _fresh_acf_tu(content / "990011", "990011") == 100
        write_acf({"990011": 100, "990012": 200})
        assert _fresh_acf_tu(content / "990012", "990012") == 200

    print("✅ self-test 全數通過")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    run = sub.add_parser("run", help="本機：dry-run 印計畫 / bootstrap 首建 timestamps 基準")
    run.add_argument("--dry-run", action="store_true", help="只印計畫，零 issue、不寫 state")
    run.add_argument("--bootstrap", action="store_true", help="首建基準：寫 state、零 issue")
    check = sub.add_parser("check", help="CI：查時間戳＋分類 → changed.json")
    check.add_argument("--out", required=True)
    diff = sub.add_parser("diff", help="CI：steamcmd 下載變更項＋圖資 hash 判定＋遊戲 buildid")
    diff.add_argument("--in", dest="infile", required=True)
    diff.add_argument("--out", required=True)
    diff.add_argument("--steamcmd", required=True)
    issue = sub.add_parser("issue", help="CI：冪等開/更 issue＋commit state")
    issue.add_argument("--in", dest="infile", required=True)
    hb = sub.add_parser("hash-baseline", help="本機：對全部追蹤項建圖資基準（先 steamcmd 下載）")
    hb.add_argument("--steamcmd", required=True)
    hb.add_argument("--client-root", default="", help="Steam 客戶端 workshop content 根（供 drift 比對）")
    ds = sub.add_parser("deps-scan", help="本機：掃地圖的材質包依賴 → tile_deps.json")
    ds.add_argument("--prefer", action="append", default=[],
                    help="額外的 workshop content 根目錄（例：steamcmd 下載處；同一項目多份副本取 acf 最新者）")
    ds.add_argument("--allow-drop", action="store_true",
                    help="允許既有材質包脫離追蹤（僅限確認是上游改依賴／地圖退出支援）")
    rs_ = sub.add_parser("road-scan", help="本機：掃註冊地圖的作者道路資料 → road_status.json＋公開清單")
    rs_.add_argument("--prefer", action="append", default=[],
                     help="額外的 workshop content 根目錄（例：steamcmd 下載處；同一項目多份副本取 acf 最新者）")
    rs_.add_argument("--write", action="store_true",
                     help="更新 tracker-state/road_status.json 並重新生成 docs/road-data.md（要配 --only 或 --all）")
    scope = rs_.add_mutually_exclusive_group()
    scope.add_argument("--only", action="append", default=[], metavar="WORKSHOP_ID",
                       help="只寫這個 Workshop 項目（可重複）；其他項目的基準原樣保留")
    scope.add_argument("--all", action="store_true",
                       help="整份重建（會把每張圖還沒處理的上游變更一起寫成基準；只在狀態檔損毀／改格式時用）")
    ac = sub.add_parser("accept", help="本機：收錄新地圖建基準，或 CI 還沒開 issue 就處理掉的上游更新 → 寫入／推進該項三份基準")
    ac.add_argument("workshop_id")
    ac.add_argument("--steamcmd", required=True, help="steamcmd 執行檔（副本在它同層的 steamapps，同 hash-baseline）")
    ac.add_argument("--time-updated", type=int, default=0,
                    help="Steam 限流（429）時直接給 time_updated（epoch 秒；更新紀錄頁最新一筆 <p id>）")
    sub.add_parser("self-test", help="零網路自我測試")
    args = parser.parse_args()
    dispatch = {
        "run": cmd_run,
        "check": cmd_check,
        "diff": cmd_diff,
        "issue": cmd_issue,
        "hash-baseline": cmd_hash_baseline,
        "deps-scan": cmd_deps_scan,
        "road-scan": cmd_road_scan,
        "accept": cmd_accept,
    }
    if args.cmd == "self-test":
        sys.exit(cmd_self_test())
    sys.exit(dispatch[args.cmd](args))


if __name__ == "__main__":
    main()
