#!/usr/bin/env python3
"""
#@zh
ttcut V2 — 桌球比賽影片：標記、剪去撿球、疊上常駐計分板，一個工具做完。
#@en
ttcut V2 — table tennis match video: tag rallies, cut the ball-chasing, burn in a
persistent scoreboard. One tool, start to finish.
#@end

#@zh
版本規則
    小改動 +0.1（V1 → V1.1 → V1.2 …）
    架構或輸出格式的重大變更才進位到 V2
#@en
Versioning
    small changes +0.1 (V1 -> V1.1 -> V1.2 ...)
    architectural or output-format changes bump the whole number (V2)
#@end

#@zh
更新紀錄
#@en
Changelog
    V2.6-EN 2026-11-30
        - English interface build of V2.6. Same behaviour throughout; only
          user-facing text and comments differ.
#@end
    V2.6 2026-11-30
#@zh
        · 換局改在新的一局第一個發球時歸零。之前上一局的比分（例如 11:8）會
          一直留到新局打完第一分才跳成 1:0；現在畫面一進到新的一局就是 0:0
          （有讓分就是起始分），介面上的「第 N 局」也同時前進
        · 局數仍然在局末那一分當下 +1；最後一局後面沒有發球，終場比分照舊
          留到片尾。漏標發球時退回舊行為，不會卡住
        · 精彩片段跟著修正：新局第一球的片段一開始就是新局比分
        · 按「製作成片」會先問輸出檔名：預設帶入 <影片名>.cut.mp4，可以直接改；
          沒打 .mp4 會自動補上，同名檔案已存在會先警告
        · 輸出檔名不能跟來源影片相同（ffmpeg 會邊讀邊覆寫，把原始影片毀掉），
          介面與命令列 -o 都會擋下來
        · 修正：檔名含有單引號（'）時 ffmpeg 濾鏡會解析失敗
        · 換局以外的比分、剪接計畫、統計數字與 V2.5 完全相同
#@en
        - A new game now resets on its first serve. Before, the previous game's
          score (say 11:8) stayed up until the new game's first point landed and
          then jumped to 1:0; now the board reads 0:0 (or the handicap start)
          as soon as the film reaches the new game, and "Game N" in the
          interface moves on at the same moment
        - Games won still goes up on the point that ends the game; no serve
          follows the last game, so the final score holds to the end as before.
          A missed serve tag falls back to the old behaviour
        - Highlight clips follow: a clip of a new game's first rally opens on
          the new game's score
        - Pressing "Render video" asks for the output file name first, prefilled
          with <video>.cut.mp4 and editable; a missing .mp4 is added, and an
          existing file with that name is flagged before it is overwritten
        - The output can no longer share the source video's name (ffmpeg would
          overwrite the original while reading it); blocked in the interface
          and for -o on the command line
        - Fixed: an apostrophe in the file name broke the ffmpeg filter
        - Outside game changes, scores, cut plans and stats match V2.5 exactly
    V2.5-EN 2026-09-20
        - English interface build of V2.5. Same behaviour throughout; only
          user-facing text and comments differ.
#@end
    V2.5 2026-09-20
#@zh
        · 修正：讀入標記檔時星號會遺失，重算就不會產出精彩片段，資料夾裡
          留著上一次的舊片段，看起來像是秒數和品質都改不動
        · 勾了精彩好球卻沒有任何星號時，介面和算圖紀錄都會明確警告
        · 品質現在會存進標記檔（render.quality），讀回來不再跳回「標準」；
          命令列沒給 --quality 時也改讀標記檔
        · 自動碼率改成先封頂再乘品質倍率：4K60 的「快」從 104M 降到 84M，
          跟「標準」的 120M 才分得開；其餘解析度與影格率完全不受影響
        · 修正事件列表每一筆被擠成兩行（★ 和 × 掉到下一行）
        · 算圖面板的標籤不再從中間斷字；重新整理頁面後仍會顯示輸出路徑
#@en
        - Fixed: stars were dropped when a tags file was loaded, so a re-render
          made no highlight clips and the old ones from the previous render were
          left in the folder, which made padding and quality look unchangeable
        - With highlights ticked and nothing starred, the interface and the
          render log now say so plainly
        - Quality is now saved in the tags file (render.quality) and restored on
          load; the command line falls back to it when --quality is not given
        - Auto bitrate now caps first and applies the quality multiplier after:
          at 4K60 "fast" drops from 104M to 84M, clearly apart from "standard"
          at 120M; every other resolution and frame rate is unchanged
        - Fixed event-list rows wrapping onto two lines (star and delete buttons
          falling to a second line)
        - Render-panel labels no longer break mid-word; the output path still
          shows after a page refresh
    V2.4-EN 2026-09-14
        - English interface build of V2.4. Same behaviour throughout; only
          user-facing text and comments differ.
#@end
    V2.4 2026-09-14
#@zh
        · 新增「精彩好球」：標記時按 H 把剛剛那一分標星號，成片之外另外
          產出每顆星號球的獨立片段，檔名是 <成片名>-1.mp4、-2、-3 依此類推
        · 片段範圍＝最後一次發球 → 得分。中間的重發不算，那是沒打起來的球
        · 片段的前後留白跟成片分開設定（預設前 1.5s、後 2.5s），單獨上傳時
          看得到準備動作與賽後反應
        · 片段一樣燒計分板，顯示進入這球的比分，球結束時跳一格
        · 兩顆以上時再多產一支 <成片名>-highlights.mp4 合輯，用 concat 直接
          串接不重新編碼，所以是瞬間完成、零畫質損失
        · 片段用 -ss 從輸入端 seek，只解碼那十幾秒，不必掃過整支檔案
        · 算圖改成多階段，進度條會顯示目前在做成片還是第幾顆精彩球
        · 漏標發球時往前抓 10 秒當起點並在紀錄裡警告，不會整段消失
        · 沒勾選精彩好球時，產出的指令與 V2.3 完全相同
#@en
        - New "highlights": press H while tagging to star the rally that just
          finished, and each starred rally is exported as its own clip named
          <output>-1.mp4, -2, -3 and so on, alongside the main film
        - A clip runs from the last serve to the point. Lets in between are
          left out -- those are rallies that never got going
        - Clip padding is set separately from the film's (1.5s before, 2.5s
          after by default), so a standalone clip shows the wind-up and the
          reaction
        - Clips carry the same scoreboard, showing the score going into the
          rally and updating when the point lands
        - With two or more clips, a <output>-highlights.mp4 reel is also made by
          concatenating them without re-encoding: instant, and lossless
        - Clips seek on the input with -ss, so only those few seconds are
          decoded rather than the whole file
        - Rendering is now multi-stage; the progress bar says whether it is on
          the film or on highlight N
        - A missed serve tag falls back to 10 seconds before the point, with a
          warning in the log, rather than dropping the clip
        - With highlights off, the generated commands are identical to V2.3
    V2.3-EN 2026-09-13
        - English interface build of V2.3. Identical scoring, cutting, stats and
          rendering behaviour; only user-facing text and comments differ.
#@end
    V2.3 2026-09-13
#@zh
        · 新增「數據統計」：勾選後片尾凍結最後一格畫面，疊上置中的統計看板
        · 上半部是各局比分表（名字 → 總局數 → 各局分數），贏的一方用強調色標出
        · 下半部左右分欄，各自列出總得分數、發球得分率、最多連續得分
        · 最多連續得分跨局累計：連兩局 11:0 就是 22 分
        · 停留秒數可調（預設 1 秒），凍結期間音軌補靜音，聲畫長度一致
        · 設定存進標記 JSON 的 stats，命令列另有 --stats / --no-stats / --stats-hold
        · 沒勾選時產出的 .ass 與 filter 與 V2.2 逐字相同
        · 順手修正：Homebrew 沒有 ffmpeg 這個 formula，說明改成 brew install ffmpeg
#@en
        - New "stats board": tick it and the last frame is frozen at the end of
          the film with a centred summary board drawn over it
        - Top half is the per-game score table (name -> games won -> each game),
          with the winning number in the accent colour
        - Bottom half splits left/right and lists points won, service win rate
          and longest streak for each player
        - The longest streak carries across games: two 11:0 games in a row is 22
        - Hold duration is adjustable (1s by default); the audio is padded with
          silence over the freeze so picture and sound stay the same length
        - Stored in the tags JSON under stats; the CLI adds --stats / --no-stats
          / --stats-hold
        - With the box unticked, the generated .ass and filter graph are
          byte-identical to V2.2
        - Also fixed: Homebrew has no ffmpeg formula, so the instructions
          now say brew install ffmpeg
    V2.2-EN 2026-08-30
        - English interface build of V2.2. Same scoring, cutting and rendering
          behaviour; only user-facing text and comments changed.
        - Default player names are now "Player A" / "Player B"
#@end
    V2.2 2026-08-30
#@zh
        · 加寬數字輸入欄位：緩衝秒數（0.5、1.0）與影格率（29.97）原本會被截掉
#@en
        - Wider number fields: pad seconds (0.5, 1.0) and frame rate (29.97)
          used to get clipped
#@end
    V2.1 2026-08-30
#@zh
        · 計分板強調色可調：得分數字與名字左側裝飾條連動改色，兩處一起換
        · 顏色存進標記 JSON 的 scoreboard.accent，跟著檔案跨機器
        · 命令列新增 --accent，優先於 JSON 裡的設定
        · 未指定顏色時產出的 .ass 與 V2 逐字相同，其餘顏色不受影響
#@en
        - Scoreboard accent colour is configurable: the point digits and the
          bar to the left of the names change together
        - The colour is stored in the tags JSON as scoreboard.accent, so it
          travels with the file across machines
        - New --accent flag on the command line, which wins over the JSON value
        - With no colour given, the generated .ass is byte-identical to V2;
          every other colour is untouched
#@end
    V2  2026-08-24
#@zh
        · 整合成單一工具：直接執行就開伺服器並打開瀏覽器，標記完按鈕即可產出成片
        · 計分邏輯統一由 Python 提供（/fold），tagger 的 JS 版本已移除
          —— 以後改規則只要改一處，不必再做 JS／Python 雙邊交叉驗證
        · 換發球輪次邏輯從 JS 移進 Python，納入同一份 fold()
        · 修正 tagger 與 ttcut 的最短剪點不一致（顯示用 0.15s、實際剪 2.0s）
          現在兩邊都用同一個值，且可在介面上調整
        · 影片改由 Python 提供並支援 HTTP Range，滑桿拖曳與 Safari 播放才正常
        · 影片路徑由 Python 開原生檔案對話框取得（瀏覽器拿不到真實路徑）
        · ffmpeg -progress 進度條，背景執行不卡 UI
        · 保留：匯出／讀入 JSON、命令列渲染路徑，兩者行為與 V1.22 相同
#@en
        - Merged into a single tool: run it and it starts a server, opens the
          browser, and one button turns your tags into a finished video
        - Scoring lives in Python only (/fold); the tagger's JS copy is gone
          -- rule changes now happen in one place, no JS/Python cross-checking
        - Serve-rotation logic moved out of JS into the same fold()
        - Fixed the mismatch between tagger and ttcut on the minimum cut length
          (0.15s shown, 2.0s actually cut). Both now use one value, adjustable
          in the interface
        - Video is served by Python with HTTP Range support, so scrubbing and
          Safari playback work
        - The video path comes from a native file dialog opened by Python
          (browsers never hand over the real path)
        - ffmpeg -progress drives a real progress bar; rendering runs in the
          background and does not block the UI
        - Unchanged: JSON export/import and the command-line render path both
          behave exactly as in V1.22
#@end
    V1.22 2026-08-20
#@zh
        · 支援起始局數（一局一支影片、接續前面局數時用）
        · 支援起始分數／讓分，可選每局套用或僅第一局
        · 新增封頂制：10:10 後先到第 12 分者勝，不必贏兩分
#@en
        - Starting game count (for one video per game, continuing a match)
        - Starting score / handicap, applied every game or first game only
        - Capped mode: after 10:10 the first to 12 wins, no need to win by two
#@end
        ⟦· JSON 新增¦- JSON gains⟧ format / start ⟦兩個區塊；舊檔缺欄位會自動退回預設值¦blocks; older files fall back to defaults⟧
    V1.2 2026-08-20
#@zh
        · 修正致命 bug：V1.1 重構時漏掉 -c:v，ffmpeg 一直默默用預設的 libx264
        · 新增 --hwaccel，Mac 預設開 videotoolbox 硬體解碼
        · --hdr keep 遇到非 HDR 片源會自動退回
        · libx264/libx265 給了 --bitrate 就改走碼率模式
#@en
        - Fixed a fatal bug: the V1.1 refactor dropped -c:v, so ffmpeg had been
          silently falling back to the default libx264
        - Added --hwaccel; videotoolbox hardware decoding is on by default on Mac
        - --hdr keep falls back automatically on non-HDR sources
        - libx264/libx265 switch to bitrate mode when --bitrate is given
#@end
    V1.1 2026-08-20
#@zh
        · 計分板：局數改成「填色底板 + 深色數字」
        · 畫質：影格率跟著片源、碼率依 解析度×影格率 換算、--quality 三檔、HDR 偵測
    V1  2026-08-20  首個可用版本
#@en
        - Scoreboard: game count became "filled chip + dark digits"
        - Quality: frame rate follows the source, bitrate derived from
          resolution x frame rate, three --quality tiers, HDR detection
    V1  2026-08-20  first working version
#@end

#@zh
用法:
#@en
Usage:
#@end
    python3 ⟦ttcut_v2_6.py                                   ← 開介面（一般用這個）¦ttcut_v2_6_EN.py                                    <- open the UI (the usual way)⟧
    python3 ⟦ttcut_v2_6¦ttcut_v2_6_EN⟧.py IMG_1496.tags.json IMG_1496.MOV⟦   ← 命令列直接渲染¦    <- render from the command line⟧
    python3 ⟦ttcut_v2_6¦ttcut_v2_6_EN⟧.py tags.json video.MOV --quality max --dry-run

#@zh
需求:
#@en
Requirements:
#@end
    Python 3.8+ ⟦與¦and⟧ ffmpeg⟦（本版本不打包，請自行安裝）¦ (not bundled, install it yourself)⟧
    Mac    : brew install ffmpeg     ⟦（¦(the ⟧subtitles ⟦濾鏡需要¦filter needs⟧ libass⟦）¦)⟧
    Windows: ⟦下載¦drop⟧ ffmpeg.exe ⟦放在本腳本旁邊，或用¦next to this script, or point⟧ --ffmpeg ⟦指定資料夾¦at its folder⟧
"""

import argparse, json, mimetypes, os, platform, re, shutil, socket
import subprocess, sys, threading, time, webbrowser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse

VERSION = "V2.6⟦¦-EN⟧"

IS_MAC = platform.system() == "Darwin"
IS_WIN = platform.system() == "Windows"

# ─────────────────────────────────────────── ⟦版面（以 1920×1080 為基準，會自動縮放）¦Layout (authored at 1920x1080, scales automatically)⟧

BASE_W, BASE_H = 1920, 1080
PAD_L, PAD_B   = 64, 64
PANEL_W        = 480
ROW_H          = 54
COL_GAMES_X    = 312          # ⟦局數欄左邊界（相對 panel 左緣）¦left edge of the games column (relative to the panel)⟧
COL_POINTS_X   = 392          # ⟦得分欄左邊界¦left edge of the points column⟧
FS_NUM         = 44           # ⟦局數與得分共用同一個字級¦games and points share one type size⟧

C_PANEL    = "&H40250A&"      # ⟦深藍底（ASS 是 BGR）¦deep blue panel (ASS is BGR)⟧
C_ACCENT   = "&H187AFF&"      # ⟦橘¦orange⟧ #FF7A18
C_NAME     = "&HF9F2EA&"      # ⟦近白¦near white⟧
C_GAMES_BG = "&HEDE3D6&"      # ⟦局數欄底色：亮色塊，跟深底做反差¦games chip: a light block against the dark panel⟧
C_GAMES    = "&H40250A&"      # ⟦局數字：深藍壓在亮底上¦games digits: dark blue on the light chip⟧
C_POINTS   = "&H187AFF&"      # ⟦得分：橘字壓在深底上¦points: orange digits on the dark panel⟧
C_RULE     = "&H6E4820&"      # ⟦分隔線¦divider lines⟧

A_PANEL, A_CHIP, A_RULE = 0x1E, 0x00, 0x40    # 0x00 ⟦全不透明 → 0xFF 全透明¦fully opaque -> 0xFF fully transparent⟧

DEFAULT_ACCENT = "#FF7A18"    # ⟦得分數字與名字左側裝飾條共用的強調色¦accent shared by the point digits and the bar beside the names⟧


C_DIM      = "&HCEB28F&"      # ⟦次要文字：偏暗的藍灰¦secondary text: muted blue-grey⟧

# ─────────────────────────────────────────── ⟦數據統計看板（同樣以 1920×1080 為基準）¦Stats board (also authored at 1920x1080)⟧

SB_PAD         = 54           # ⟦看板內距¦board inner padding⟧
SB_RULE        = 2            # ⟦分隔線粗細¦divider thickness⟧
SB_HEAD_H      = 42           # ⟦比分表的 局數／比分 表頭列高¦GAMES / PTS header of the score table⟧
SB_ROW_H       = 86           # ⟦比分表每位選手一列¦one row per player in the score table⟧
SB_GAP         = 36           # ⟦比分表與統計區之間的留白¦breathing room between the table and the metrics⟧
SB_TITLE_H     = 66           # ⟦統計區標題列高¦metrics section heading⟧
SB_NAMES_H     = 54           # ⟦統計區的左右選手名列高¦the left/right player-name row above the metrics⟧
SB_STAT_ROW_H  = 78           # ⟦統計區每個指標一列¦one row per metric⟧
SB_NAME_W      = 420          # ⟦比分表名字欄的保留寬度¦width reserved for names in the score table⟧
SB_GAMES_W     = 124          # ⟦總局數欄寬（跟轉播一樣放在各局比分前面）¦games-won column (before the per-game scores, as on TV)⟧
SB_COL_W       = 74           # ⟦每一局的欄寬，局數多時會自動縮¦per-game column; shrinks automatically for long matches⟧
SB_MIN_W       = 1180         # ⟦看板最小寬度¦minimum board width⟧
A_BOARD        = 0x0C         # ⟦看板底色比角落計分板更實，數字才讀得清楚¦more solid than the corner scoreboard, for legibility⟧

DEFAULT_STATS_HOLD = 1.0      # ⟦片尾停留秒數¦seconds the board is held at the end⟧

STATS_TITLE  = "⟦數據統計¦MATCH STATS⟧"
STATS_GAMES  = "⟦局數¦GAMES⟧"
STATS_PTS    = "⟦各局比分¦PTS⟧"
STATS_LABELS = ("⟦總得分數", "發球得分率", "最多連續得分¦Total points", "Service win rate", "Longest point streak⟧")


def ass_colour(hex_rgb, fallback=C_ACCENT):
#@zh
    """把 #RRGGBB 轉成 ASS 的 &HBBGGRR&。ASS 是 BGR 順序，寫反了顏色會整個跑掉。"""
#@en
    """Convert #RRGGBB to ASS &HBBGGRR&. ASS is BGR; get the order wrong and
    every colour comes out wrong."""
#@end
    m = re.fullmatch(r"#?([0-9a-fA-F]{6})", (hex_rgb or "").strip())
    if not m:
        return fallback
    s = m.group(1).upper()
    return f"&H{s[4:6]}{s[2:4]}{s[0:2]}&"


def ass_text(s):
    """ASS ⟦沒有跳脫字元，大括號與反斜線會被當成標籤起頭，選手名含這些字時直接換掉。¦has no escape character and treats braces and backslashes as tag syntax, so swap them out of player names.⟧"""
    return (str(s).replace("\\", "/").replace("{", "(").replace("}", ")")
            .replace("\n", " ").strip())

#@zh
# 各平台實際裝得到的中文字型
#@en
# Fonts that actually ship on each platform (CJK-capable, so Chinese names
# in the tags JSON still render correctly)
#@end
FONT_NAME = ("PingFang TC" if IS_MAC else
             "Microsoft JhengHei" if IS_WIN else "Noto Sans CJK TC")
FONT_NUM  = ("Helvetica Neue" if IS_MAC else
             "Segoe UI" if IS_WIN else "DejaVu Sans")

#@zh
# 各平台的硬體編碼器
#@en
# Hardware encoder per platform
#@end
HW_ENCODER = "h264_videotoolbox" if IS_MAC else "libx264"

#⟦¦ Three⟧ --quality ⟦三檔：碼率倍率¦tiers: bitrate multiplier⟧ / CRF / x264 preset / ⟦是否強制走純軟體編碼¦force software encoding⟧
QUALITY = {
    "fast": dict(scale=0.70, crf=21, preset="veryfast", force_sw=False),
    "high": dict(scale=1.00, crf=18, preset="medium",   force_sw=False),
    "max":  dict(scale=1.40, crf=16, preset="slow",     force_sw=True),
}

HL_FALLBACK_LEAD = 10.0       # ⟦漏標發球時，往前抓這麼久當片段起點¦how far back to start a clip when the serve tag is missing⟧
DEFAULT_HL_LEAD  = 1.5        # ⟦精彩片段：發球前留白，比成片寬，看得到準備動作¦highlight clips: wider than the film, so the wind-up is visible⟧
DEFAULT_HL_TAIL  = 2.5        # ⟦精彩片段：得分後留白，留得到賽後反應¦highlight clips: long enough to catch the reaction⟧

DEFAULT_MIN_CUT = 2.0         # ⟦短於此秒數就不剪，避免無意義的跳接¦anything shorter than this is left alone, to avoid pointless jump cuts⟧


# ─────────────────────────────────────────── ⟦比分推導（唯一權威版本）¦Scoring (the single source of truth)⟧

def fold_full(events, fmt, start, first_server=0, reset_lead=0.0):
#@zh
    """把事件流摺成計分狀態。這是全專案唯一的計分實作，介面與命令列共用。
#@en
    """Fold the event stream into scoreboard states. This is the only scoring
    implementation in the project; the UI and the CLI both go through it.
#@end

    fmt   = dict(target, deuce='standard'|'capped', cap)
    start = dict(games=(gA, gB), points=(a, b), scope='every'|'first')
    first_server = 0(A) / 1(B)
#@zh
    reset_lead   換局歸零的畫面要比新局第一個發球早幾秒出現（＝發球前留白）
#@en
    reset_lead   how many seconds before the new game's first serve the reset
                 should appear (= the pre-serve padding)
#@end

#@zh
    回傳 dict:
        states  [(來源時間, gA, gB, a, b), ...]   給 ASS 計分板用，第一筆時間為 None
        snaps   與 events 等長；point 事件給 dict，其餘為 None，給介面事件列表用
        cur     目前狀態，含下一球該誰發
#@en
    Returns dict:
        states  [(source time, gA, gB, a, b), ...]  for the ASS scoreboard;
                the first entry has time None
        snaps   same length as events; a dict for point events, None otherwise,
                used by the event list in the UI
        cur     current state, including who serves next
#@end

#@zh
    換發球以「實際打過的分數」計算，讓分的起始分不計入輪次；
    雙方都到達 target-1 之後（deuce）改成每分換發。
#@en
    Serve rotation counts only points actually played, so handicap starting
    points do not shift the rotation; once both sides reach target-1 (deuce)
    the serve changes every point.
#@end

#@zh
    局末比分（例如 11:8）先留在畫面上，局數當下就 +1；等新的一局標了第一個
    發球，比分才歸零、進到下一局。最後一局後面沒有發球，所以終場比分會留到片尾。
    歸零的時間點往前推 reset_lead 秒，剛好落在剪接點上：畫面一跳到新的一局，
    計分板就已經是新局的比分，不會讓上一局的比分壓在新局的準備動作上。
#@en
    The final score of a game (say 11:8) stays on screen and the games count
    goes up straight away; the points reset and the next game begins when the
    new game's first serve is tagged. No serve follows the last game, so the
    final score holds to the end of the film. The reset is stamped reset_lead
    seconds early so it lands exactly on the cut: the moment the picture jumps
    to the new game the board already shows the new game's score, instead of
    the old score sitting over the new game's wind-up.
#@end
    """
    T, mode, cap = fmt["target"], fmt["deuce"], fmt["cap"]
    gA, gB = start["games"]
    sp, scope = list(start["points"]), start["scope"]

    def init_pts(gi):
        return list(sp) if (scope == "every" or gi == 0) else [0, 0]

    gi = 0
    a, b = init_pts(0)
    server, served_in_turn = first_server, 0
    pending = False                        # ⟦局末：先把比分留在畫面上，新局第一個發球才歸零¦end of game: keep the score on screen until the next game's first serve⟧
    won_t = 0.0                            # ⟦上一局最後一分的時間，歸零不能早於它¦time of the previous game's last point; the reset never precedes it⟧
    states = [(None, gA, gB, a, b)]        # ⟦開頭狀態，時間稍後補¦opening state; its timestamp is filled in later⟧
    snaps = []
    plays = []                             # ⟦每一分的細節，供片尾統計看板使用¦per-point detail, used by the end-of-film stats board⟧

    def is_deuce():
        return a >= T - 1 and b >= T - 1

    def game_over():
        hi, lo = max(a, b), min(a, b)
        if mode == "capped" and hi >= cap:      # ⟦10:10 後先到 cap 者勝，不必贏兩分¦after 10:10 the first to cap wins, no win-by-two⟧
            return True
        return hi >= T and hi - lo >= 2          # ⟦標準：11 分且領先 2 分¦standard: 11 points and two clear⟧

    for e in events:
        if e["type"] == "game":
            gi += 1
            a, b = init_pts(gi)
            server, served_in_turn = (first_server + gi) % 2, 0
            pending = False
            states.append((e["t"], gA, gB, a, b))
            snaps.append(None)
            continue
        if e["type"] == "serve" and pending:    # ⟦新的一局開始：歸零、進下一局¦a new game begins: reset and move on⟧
            gi += 1
            a, b = init_pts(gi)
            pending = False
            states.append((max(won_t, e["t"] - reset_lead), gA, gB, a, b))
            snaps.append(None)
            continue
        if e["type"] != "point":
            snaps.append(None)
            continue
        if pending:                             # ⟦漏標發球：退回舊行為，這一分才歸零¦serve tag missing: fall back to resetting on this point⟧
            gi += 1
            a, b = init_pts(gi)
            pending = False
        srv = server                       # ⟦這一分是誰發的球（輪換在本次迴圈稍後才更新）¦who served this point (rotation is updated later in this loop)⟧
        if e["winner"] == "A":
            a += 1
        else:
            b += 1
        won = game_over()
        snaps.append(dict(a=a, b=b, won=won,
                          gA=gA + (1 if won and a > b else 0),
                          gB=gB + (1 if won and b > a else 0)))
        plays.append(dict(t=e["t"], gi=gi, winner=0 if e["winner"] == "A" else 1,
                          server=srv, a=a, b=b, won=won))
        if won:
            if a > b:
                gA += 1
            else:
                gB += 1
            pending = True
            won_t = e["t"]
            server, served_in_turn = (first_server + gi + 1) % 2, 0   # ⟦下一局換人先發¦other player serves first next game⟧
        else:
            served_in_turn += 1
            if served_in_turn >= (1 if is_deuce() else 2):
                server, served_in_turn = 1 - server, 0
        states.append((e["t"], gA, gB, a, b))

    cur = dict(a=a, b=b, gA=gA, gB=gB, gi=gi, server=server, pending=pending,
               gameNo=gA + gB + 1 - (1 if pending else 0))
    return dict(states=states, snaps=snaps, plays=plays, cur=cur)


def fold(events, fmt, start):
    """⟦給 ASS 計分板用的狀態序列（與 V1.22 的 ¦State sequence for the ASS scoreboard (identical output to V1.22 ⟧fold()⟦ 輸出完全相同）。¦).⟧"""
    return fold_full(events, fmt, start)["states"]


def read_format(doc):
#@zh
    """從 JSON 讀賽制與起始比分，舊檔缺欄位時退回預設值。"""
#@en
    """Read match format and starting score from JSON; older files without
    these fields fall back to defaults."""
#@end
    f = doc.get("format", {}) or {}
    target = int(f.get("pointsPerGame", doc.get("pointsPerGame", 11)))
    mode = f.get("deuce", "standard")
    cap = int(f.get("cap", target + 1))
    st = doc.get("start", {}) or {}
    g = st.get("games", {}) or {}
    p = st.get("points", {}) or {}
    fmt = dict(target=target, deuce=mode, cap=cap)
    start = dict(games=[int(g.get("A", 0)), int(g.get("B", 0))],
                 points=[int(p.get("A", 0)), int(p.get("B", 0))],
                 scope=st.get("handicapScope", "every"))
    return fmt, start


def _better(x, y):
    """⟦回傳數值較大的那一邊（0/1），一樣大回 None。¦Return the side (0/1) with the larger value, or None if level.⟧"""
    return 0 if x > y else 1 if y > x else None


def match_stats(sc, start, players):
#@zh
    """把 fold 的結果整理成片尾統計看板要的數字。
#@en
    """Turn the fold result into the numbers the stats board needs.
#@end

#@zh
    games     每一局的比分與勝方；手動換局造成的空局以 None 補位
    points    實際贏下的分數（讓分的起始分不算）
    serveRate 自己發球時的得分率＝發球局贏的分 ÷ 發球的分
    streak    最長連續得分，跨局累計（連兩局 11:0 就是 22）
#@en
    games     score and winner of each game; a manual game change with no points
              leaves a None placeholder
    points    rallies actually won (handicap starting points do not count)
    serveRate points won on own serve / points served
    streak    longest run of consecutive points, carried across games (two 11:0
              games in a row is 22)
#@end
    """
    plays = sc["plays"]
    off = start["games"][0] + start["games"][1]

    last_gi = max((p["gi"] for p in plays), default=-1)
    games = []
    for gi in range(last_gi + 1):
        ps = [p for p in plays if p["gi"] == gi]
        if ps:
            lp = ps[-1]
            games.append(dict(no=off + gi + 1, a=lp["a"], b=lp["b"], done=lp["won"],
                              winner=(0 if lp["a"] > lp["b"] else 1) if lp["won"] else None))
        else:
            games.append(dict(no=off + gi + 1, a=None, b=None, done=False, winner=None))

    points = [sum(1 for p in plays if p["winner"] == i) for i in (0, 1)]
    served = [sum(1 for p in plays if p["server"] == i) for i in (0, 1)]
    won_srv = [sum(1 for p in plays if p["server"] == i and p["winner"] == i)
               for i in (0, 1)]
    rate = [round(won_srv[i] / served[i], 4) if served[i] else None for i in (0, 1)]

    streak, who, run = [0, 0], None, 0
    for p in plays:
        run = run + 1 if p["winner"] == who else 1
        who = p["winner"]
        streak[who] = max(streak[who], run)

    return dict(players=[str(players[0]), str(players[1])], games=games,
                gamesWon=[sc["cur"]["gA"], sc["cur"]["gB"]],
                points=points, served=served, servedWon=won_srv,
                serveRate=rate, streak=streak)


# ─────────────────────────────────────────── ⟦剪接區間¦Cut ranges⟧

def build_cuts(events, tail, lead, min_cut, cut_lets, let_tail):
#@zh
    """得分→下次發球 = 剪。發球→發球（重發）= 預設保留，可選擇也剪。"""
#@en
    """point -> next serve = cut. serve -> serve (a let) = kept by default,
    optionally cut as well."""
#@end
    cuts = []
    for i, e in enumerate(events):
        if e["type"] == "point":
            nxt = next((x for x in events[i + 1:] if x["type"] == "serve"), None)
            if nxt:
                cuts.append((e["t"] + tail, nxt["t"] - lead, "⟦得分後撿球¦ball retrieval after point⟧"))
        elif e["type"] == "serve" and cut_lets:
            nxt = events[i + 1] if i + 1 < len(events) else None
            if nxt and nxt["type"] == "serve":
                cuts.append((e["t"] + let_tail, nxt["t"] - lead, "⟦重發後撿球¦ball retrieval after let⟧"))

    kept, dropped = [], []
    for f, t, why in cuts:
        (kept if t - f >= min_cut else dropped).append((f, t, why))
    return sorted(kept), sorted(dropped)


def build_highlights(events, lead, tail):
#@zh
    """星號得分 → 各自獨立的片段。
#@en
    """Starred points -> one standalone clip each.
#@end

#@zh
    一顆球從最後一次發球算起：中間的重發是沒打起來的球，放進去只會拖長。
    回傳 [dict(start, end, t, i, guessed), ...]，依時間排序。"""
#@en
    A rally starts at the last serve before it: the lets in between are rallies
    that never got going, and including them only pads the clip.
    Returns [dict(start, end, t, i, guessed), ...] in time order."""
#@end
    out = []
    for i, e in enumerate(events):
        if e["type"] != "point" or not e.get("star"):
            continue
        serve_t, guessed = None, False
        for j in range(i - 1, -1, -1):
            if events[j]["type"] == "serve":
                serve_t = events[j]["t"]
                break
            if events[j]["type"] in ("point", "game"):
                break
        if serve_t is None:                    # ⟦漏標發球：寧可範圍抓寬，也不要整段消失¦missed serve tag: better too wide than losing the clip entirely⟧
            serve_t, guessed = e["t"] - HL_FALLBACK_LEAD, True
        out.append(dict(start=round(max(0.0, serve_t - lead), 3),
                        end=round(e["t"] + tail, 3),
                        t=e["t"], i=i, guessed=guessed))
    return out


def keeps_from_cuts(head, end, cuts):
    """⟦剪點的補集 = 要保留的片段。¦The complement of the cuts is what we keep.⟧"""
    segs, cur = [], head
    for f, t, _ in cuts:
        if f > cur:
            segs.append((cur, min(f, end)))
        cur = max(cur, t)
        if cur >= end:
            break
    if cur < end:
        segs.append((cur, end))
    return [(s, e) for s, e in segs if e - s > 0.04]


def make_mapper(keeps):
#@zh
    """來源時間 → 成片時間。落在剪掉區間內的時間點會貼到下一段的起點。"""
#@en
    """Source time -> output time. Times inside a cut snap to the start of
    the next kept segment."""
#@end
    acc, table = 0.0, []
    for s, e in keeps:
        table.append((s, e, acc))
        acc += e - s
    total = acc

    def src2out(t):
        for s, e, base in table:
            if t < s:
                return base
            if t <= e:
                return base + (t - s)
        return total

    return src2out, total


# ─────────────────────────────────────────── ASS ⟦計分板¦scoreboard⟧

def ts(t):
    t = max(0.0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def rect(x, y, w, h, colour, alpha, layer=0):
    """⟦實心矩形。注意¦Filled rectangle.⟧ \\alpha ⟦必須寫在 \\1a 前面，否則會把 \\1a 蓋掉。¦must come before \\1a, otherwise it overrides it.⟧"""
    tags = (f"\\an7\\pos({x},{y})\\p1\\bord0\\shad0"
            f"\\alpha&H00&\\1c{colour}\\1a&H{alpha:02X}&")
    return layer, f"{{{tags}}}m 0 0 l {w} 0 l {w} {h} l 0 {h}"


def stats_lines(stats, k, width, height, c_accent):
    """⟦片尾數據統計看板，回傳¦End-of-film stats board; returns a list of⟧ (layer, style, ⟦文字) 的串列。¦text).⟧

#@zh
    上半部是各局比分表：名字 → 總局數 → 各局分數，每局贏的數字用亮色、輸的壓暗；
    下半部是左右對照，左邊數字是 A、右邊是 B，指標名稱置中，較好的一邊用強調色。"""
#@en
    The top half is the per-game score table: name, games won, then each game's
    score, with the winning number bright and the losing one dimmed. The bottom
    half is a side-by-side comparison, A's figure on the left and B's on the
    right with the metric name between them, the better side in the accent."""
#@end
    S = lambda v: round(v * k)
    DASH, EMDASH = "\u2013", "\u2014"
    out = []

    def box(x, y, w, h, colour, alpha):
        out.append((0, "Gfx", rect(x, y, w, h, colour, alpha)[1]))

    def txt(layer, style, body):
        out.append((layer, style, body))

    games = stats["games"] or [dict(no=1, a=None, b=None, done=False, winner=None)]
    n = len(games)
    room = BASE_W - 160 - 2 * SB_PAD - SB_NAME_W - SB_GAMES_W
    col_w = min(SB_COL_W, max(40, room // n))
    blk = SB_GAMES_W + n * col_w
    bw = max(SB_MIN_W, 2 * SB_PAD + SB_NAME_W + blk)
    bh = (2 * SB_PAD + SB_HEAD_H + 2 * SB_ROW_H + 3 * SB_RULE + SB_GAP
          + SB_TITLE_H + SB_NAMES_H + 3 * (SB_RULE + SB_STAT_ROW_H))

    pw, ph = S(bw), S(bh)
    x0, y0 = (width - pw) // 2, (height - ph) // 2
    pad = S(SB_PAD)
    lx, rx = x0 + pad, x0 + pw - pad              # ⟦內容的左右邊界¦content margins⟧
    cx, cw = x0 + pw // 2, pw - 2 * pad
    rule_h = max(1, S(SB_RULE))

    def rule(y):
        box(lx, y, cw, rule_h, C_RULE, A_RULE)

    box(x0, y0, pw, ph, C_PANEL, A_BOARD)
    box(x0, y0, S(6), ph, c_accent, 0x00)

#@zh
    # 上半部：各局比分表
#@en
    # Top half: per-game score table
#@end
    y = y0 + pad
    gx = rx - S(blk)
    gcx = gx + S(SB_GAMES_W) // 2
    ccx = lambda i: gx + S(SB_GAMES_W) + i * S(col_w) + S(col_w) // 2
    pcx = gx + S(SB_GAMES_W) + S(n * col_w) // 2

    hcy = y + S(SB_HEAD_H) // 2
    txt(1, "Nm", f"{{\\an5\\pos({gcx},{hcy})\\fs{S(20)}\\fsp{S(3)}"
                 f"\\1c{C_DIM}}}{ass_text(STATS_GAMES)}")
    txt(1, "Nm", f"{{\\an5\\pos({pcx},{hcy})\\fs{S(20)}\\fsp{S(3)}"
                 f"\\1c{C_DIM}}}{ass_text(STATS_PTS)}")
    y += S(SB_HEAD_H)

    lead = _better(stats["gamesWon"][0], stats["gamesWon"][1])
    for r in (0, 1):
        rule(y)
        y += rule_h
        rcy = y + S(SB_ROW_H) // 2
        txt(1, "Nm", f"{{\\an4\\pos({lx},{rcy})\\fs{S(36)}\\b1"
                     f"\\1c{C_NAME}}}{ass_text(stats['players'][r])}")
        txt(2, "Nu", f"{{\\an5\\pos({gcx},{rcy})\\fs{S(46)}\\b1"
                     f"\\1c{c_accent if lead == r else C_NAME}}}{stats['gamesWon'][r]}")
        for i, g in enumerate(games):
            v = g["a"] if r == 0 else g["b"]
            cell = DASH if v is None else str(v)
            txt(2, "Nu", f"{{\\an5\\pos({ccx(i)},{rcy})\\fs{S(30)}\\b1"
                         f"\\1c{C_NAME if g['winner'] == r else C_DIM}}}{cell}")
        y += S(SB_ROW_H)
    rule(y)
    y += rule_h + S(SB_GAP)

#@zh
    # 下半部：左右對照的個人指標
#@en
    # Bottom half: side-by-side metrics
#@end
    txt(1, "Nm", f"{{\\an4\\pos({lx},{y + S(SB_TITLE_H) // 2})\\fs{S(38)}"
                 f"\\b1\\fsp{S(2)}\\1c{C_NAME}}}{ass_text(STATS_TITLE)}")
    y += S(SB_TITLE_H)

    ncy = y + S(SB_NAMES_H) // 2
    for side, (ax, al) in enumerate(((lx, 4), (rx, 6))):
        txt(1, "Nm", f"{{\\an{al}\\pos({ax},{ncy})\\fs{S(26)}\\b1\\fsp{S(3)}"
                     f"\\1c{C_NAME}}}{ass_text(stats['players'][side])}")
    y += S(SB_NAMES_H)

    pts, rate, streak = stats["points"], stats["serveRate"], stats["streak"]
    pct = lambda i: EMDASH if rate[i] is None else f"{round(rate[i] * 100)}%"
    shown = [-1 if rate[i] is None else round(rate[i] * 100) for i in (0, 1)]
    sub = lambda i: (f"{stats['servedWon'][i]}/{stats['served'][i]}"
                     if stats["served"][i] else "")
    rows = [(str(pts[0]), str(pts[1]), _better(pts[0], pts[1]), "", ""),
            (pct(0), pct(1), _better(shown[0], shown[1]), sub(0), sub(1)),
            (str(streak[0]), str(streak[1]), _better(streak[0], streak[1]), "", "")]

    small = f"\\fs{S(19)}\\b0\\1c{C_DIM}"
    for j, (va, vb, best, sa, sb) in enumerate(rows):
        rule(y)
        y += rule_h
        scy = y + S(SB_STAT_ROW_H) // 2
        txt(1, "Nm", f"{{\\an5\\pos({cx},{scy})\\fs{S(29)}"
                     f"\\1c{C_NAME}}}{ass_text(STATS_LABELS[j])}")
        ca = c_accent if best == 0 else C_NAME
        cb = c_accent if best == 1 else C_NAME
        txt(2, "Nu", f"{{\\an4\\pos({lx},{scy})\\fs{S(44)}\\b1\\1c{ca}}}{va}"
                     + (f"{{{small}}}  {sa}" if sa else ""))
        txt(2, "Nu", f"{{\\an6\\pos({rx},{scy})}}"
                     + (f"{{{small}}}{sb}  " if sb else "")
                     + f"{{\\fs{S(44)}\\b1\\1c{cb}}}{vb}")
        y += S(SB_STAT_ROW_H)
    return out


def build_ass(states, src2out, total, names, width, height,
              font_name=FONT_NAME, font_num=FONT_NUM, accent=None,
              stats=None, hold=0.0):
#@zh
    # 得分數字與名字左側的裝飾條共用同一個色，一起換
#@en
    # The point digits and the bar beside the names share one colour
#@end
    c_accent = c_points = accent or C_ACCENT
    k = min(width / BASE_W, height / BASE_H)
    S = lambda v: round(v * k)                        # ⟦縮放¦scale⟧
    x0 = S(PAD_L)
    y0 = height - S(PAD_B) - S(ROW_H * 2)
    pw, rh = S(PANEL_W), S(ROW_H)
    row_y = (y0 + rh // 2, y0 + rh + rh // 2)
    name_x = x0 + S(28)
    gx, gw = x0 + S(COL_GAMES_X), S(COL_POINTS_X) - S(COL_GAMES_X)
    games_cx = gx + gw // 2
    points_cx = x0 + S(COL_POINTS_X) + (pw - S(COL_POINTS_X)) // 2
    fs = S(FS_NUM)

    head = f"""[Script Info]
; ttcut {VERSION}
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Nm,{font_name},{S(29)},{C_NAME},{C_NAME},&H00000000&,&H00000000&,0,0,0,0,100,100,0,0,1,0,0,4,0,0,0,1
Style: Nu,{font_num},{fs},{c_points},{c_points},&H00000000&,&H00000000&,1,0,0,0,100,100,0,0,1,0,0,5,0,0,0,1
Style: Gfx,Arial,20,&H00FFFFFF&,&H00FFFFFF&,&H00000000&,&H00000000&,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    lines = []
    add = lambda layer, style, a, b, txt: lines.append(
        f"Dialogue: {layer},{ts(a)},{ts(b)},{style},,0,0,0,,{txt}")

#@zh
    # ── 底板、局數色塊、橘色側邊、分隔線（整片常駐）
    # 同一 layer 內依出現順序疊，所以分隔線放最後才會壓在色塊上面
#@en
    # ── Panel, games chips, accent bar, dividers (on screen for the whole film)
    # Within one layer things stack in the order written, so the dividers come
    # last in order to sit on top of the chips
#@end
    for layer, d in [
        rect(x0, y0, pw, rh * 2, C_PANEL, A_PANEL),                    # ⟦底板¦panel⟧
        rect(gx, y0, gw, rh, C_GAMES_BG, A_CHIP),                      # ⟦局數色塊（上）¦games chip (top)⟧
        rect(gx, y0 + rh, gw, rh, C_GAMES_BG, A_CHIP),                 # ⟦局數色塊（下）¦games chip (bottom)⟧
        rect(x0, y0, S(5), rh * 2, c_accent, 0x00),                    # ⟦側邊裝飾條¦accent bar⟧
        rect(x0, y0 + rh, pw, max(1, S(2)), C_RULE, A_RULE),           # ⟦橫向分隔¦horizontal divider⟧
        rect(gx, y0, max(1, S(2)), rh * 2, C_RULE, A_RULE),
        rect(x0 + S(COL_POINTS_X), y0, max(1, S(2)), rh * 2, C_RULE, A_RULE),
    ]:
        add(layer, "Gfx", 0, total, d)

    # ── ⟦選手名（常駐）¦Player names (always on screen)⟧
    for i, nm in enumerate(names):
        add(1, "Nm", 0, total,
            f"{{\\an4\\pos({name_x},{row_y[i]})\\1c{C_NAME}}}{ass_text(nm)}")

#@zh
    # ── 局數與該局得分（隨事件變動）：同字級、同字重，靠底色分辨
#@en
    # ── Games and points (change with events): same size and weight, told
    # apart by the background behind them
#@end
    stamped = [(0.0, *states[0][1:])] if states[0][0] is None else []
    stamped += [(src2out(t), gA, gB, a, b) for t, gA, gB, a, b in states if t is not None]

    for i, (t, gA, gB, a, b) in enumerate(stamped):
        end = stamped[i + 1][0] if i + 1 < len(stamped) else total
        if end - t < 0.02:
            continue
        for row, (g, p) in enumerate(((gA, a), (gB, b))):
            add(2, "Nu", t, end,
                f"{{\\an5\\pos({games_cx},{row_y[row]})\\fs{fs}\\b1\\1c{C_GAMES}}}{g}")
            add(2, "Nu", t, end,
                f"{{\\an5\\pos({points_cx},{row_y[row]})\\fs{fs}\\b1\\1c{c_points}}}{p}")

#@zh
    # 片尾統計看板：角落計分板在 total 就結束，看板接著獨占畫面
#@en
    # Stats board: the corner scoreboard ends at total, then the board has the screen
#@end
    if stats and hold > 0:
        for layer, style, body in stats_lines(stats, k, width, height, c_accent):
            add(layer, style, total, total + hold, body)

    return head + "\n".join(lines) + "\n"


# ─────────────────────────────────────────── ffmpeg

def find_ffmpeg(explicit, *hint_dirs):
#@zh
    """依序找 ffmpeg：指定路徑 → PATH → 腳本／影片旁邊 → Windows 常見安裝位置。"""
#@en
    """Look for ffmpeg in order: explicit path -> PATH -> next to the script
    or the video -> common Windows install locations."""
#@end
    exe = "ffmpeg.exe" if IS_WIN else "ffmpeg"
    if explicit:
        p = os.path.abspath(explicit)
        if os.path.isdir(p):
            p = os.path.join(p, exe)
        return p if os.path.isfile(p) else None
    found = shutil.which("ffmpeg")
    if found:
        return found
    cands = [os.path.dirname(os.path.abspath(__file__)), *hint_dirs]
    if IS_WIN:
        cands += [r"C:\ffmpeg\bin", r"C:\Program Files\ffmpeg\bin",
                  os.path.expanduser(r"~\ffmpeg\bin"),
                  os.path.expanduser(r"~\scoop\shims")]
    for d in cands:
        if not d:
            continue
        p = os.path.join(d, exe)
        if os.path.isfile(p):
            return p
    return None


def probe(path, ff="ffprobe"):
    """⟦回傳片源規格 dict，讀不到就回 None。¦Return a dict of source specs, or None if it cannot be read.⟧"""
    try:
        out = subprocess.run(
            [ff, "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height,avg_frame_rate,r_frame_rate,pix_fmt,codec_name,"
             "color_transfer,color_primaries,bit_rate:format=bit_rate,duration",
             "-of", "json", path],
            capture_output=True, text=True, check=True).stdout
        d = json.loads(out)
        s = d["streams"][0]

        def rate(x):
            try:
                n, den = str(x).split("/")
                return float(n) / float(den) if float(den) else 0.0
            except Exception:
                return 0.0

        frac = s.get("avg_frame_rate") or "0/0"
        if rate(frac) <= 0:
            frac = s.get("r_frame_rate") or "0/0"
        br = s.get("bit_rate") or d.get("format", {}).get("bit_rate")
        dur = d.get("format", {}).get("duration")
        return {
            "w": int(s["width"]), "h": int(s["height"]),
            "fps": rate(frac), "fps_frac": frac if rate(frac) > 0 else None,
            "pix_fmt": s.get("pix_fmt", ""), "codec": s.get("codec_name", ""),
            "trc": s.get("color_transfer", ""), "prim": s.get("color_primaries", ""),
            "bitrate": int(br) if br and str(br).isdigit() else None,
            "duration": float(dur) if dur else None,
        }
    except Exception:
        return None


def is_hdr(info):
    return bool(info) and info.get("trc") in ("arib-std-b67", "smpte2084")


def is_10bit(info):
    pf = (info or {}).get("pix_fmt", "")
    return "10" in pf or "p010" in pf or "12" in pf


def auto_bitrate(w, h, fps, scale=1.0):
#@zh
    """依像素率換算碼率。桌球是高動態畫面，抓得比一般影片寬。"""
#@en
    """Derive a bitrate from the pixel rate. Table tennis is high-motion, so
    this runs more generous than a general-purpose figure."""
#@end
    mpix_s = w * h * max(fps, 1) / 1e6          # 1080p30 ≈ 62 Mpix/s
    mbps = min(120.0, mpix_s * 0.30) * scale    # ⟦先封頂再乘倍率，4K60 的快／標準才分得開¦cap first, then the tier multiplier⟧
    return f"{max(8.0, mbps):.0f}M"


def video_encoder_args(enc, crf, preset, bitrate, pix_fmt, use_bitrate=False):
#@zh
    """不同編碼器的品質參數長得都不一樣，這裡統一翻譯。
    注意第一組一定是 -c:v——V1.1 就是漏了它，害 ffmpeg 默默退回預設的 libx264。"""
#@en
    """Every encoder spells its quality knobs differently; this translates them.
    The first pair must always be -c:v -- V1.1 dropped it and ffmpeg silently
    fell back to the default libx264."""
#@end
    c = ["-c:v", enc]
    if enc in ("libx264", "libx265"):
        q = (["-b:v", bitrate, "-maxrate", bitrate,
              "-bufsize", f"{float(bitrate[:-1]) * 2:.0f}M"] if use_bitrate
             else ["-crf", str(crf)])
        return c + ["-preset", preset, *q, "-pix_fmt", pix_fmt]
    if "videotoolbox" in enc:      # VideoToolbox ⟦沒有 CRF，只能給碼率¦has no CRF, bitrate only⟧
        return c + ["-b:v", bitrate, "-maxrate", bitrate,
                    "-bufsize", f"{float(bitrate[:-1]) * 2:.0f}M", "-pix_fmt", pix_fmt]
    if "nvenc" in enc:
        return c + ["-preset", "p6", "-tune", "hq", "-rc", "vbr", "-cq", str(crf),
                    "-b:v", "0", "-maxrate", bitrate, "-pix_fmt", pix_fmt]
    if "qsv" in enc:
        return c + ["-preset", "veryslow", "-global_quality", str(crf), "-pix_fmt", pix_fmt]
    if "amf" in enc:
        return c + ["-quality", "quality", "-rc", "cqp",
                    "-qp_i", str(crf), "-qp_p", str(crf), "-pix_fmt", pix_fmt]
    return c + ["-b:v", bitrate, "-pix_fmt", pix_fmt]


TONEMAP = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
           "tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p")


def filter_script(keeps, ass_name, fps, tonemap=False, hold=0.0):
#@zh
    """用 select 串流篩選，而不是 trim+concat——後者會把整段解碼結果緩衝在記憶體裡。
    先 fps 強制固定影格率，避免 iPhone VFR 造成聲畫不同步。
    tone-map 放在字幕之前，計分板顏色才不會被一起壓縮動態範圍。"""
#@en
    """Filter the stream with select rather than trim+concat -- the latter
    buffers whole decoded segments in memory.
    fps first, to force a constant frame rate, otherwise iPhone VFR drifts audio
    out of sync.
    tone-map before subtitles, so the scoreboard colours are not dragged through
    the dynamic-range compression."""
#@end
    expr = "+".join(f"between(t,{s:.3f},{e:.3f})" for s, e in keeps)
    esc = ass_name.replace("\\", "/").replace(":", r"\:").replace("'", r"\'\''")
    v = [f"[0:v]fps={fps}", f"select='{expr}'", "setpts=N/FRAME_RATE/TB"]
    if tonemap:
        v.append(TONEMAP)
    a = [f"[0:a]aselect='{expr}'", "asetpts=N/SR/TB"]
    if hold > 0:                        # ⟦凍結最後一格，音軌補等長靜音，免得聲畫長度對不上¦Freeze the last frame and pad the audio to match, or the streams drift apart⟧
        v.append(f"tpad=stop_mode=clone:stop_duration={hold:.3f}")
        a.append(f"apad=pad_dur={hold:.3f}")
    return "".join([
        ",".join(v) + "[vc];",
        ",".join(a) + "[ac];",
        f"[vc]subtitles='{esc}'[vout]",
    ])


def filter_clip(ass_name, fps, tonemap=False):
    """⟦單一片段用的濾鏡：不需要¦Filter for a single clip: no⟧ select⟦，因為範圍已經由¦, because⟧ -ss / -t ⟦決定。¦already bound it.⟧

#@zh
    仍然強制固定影格率並重算 PTS，讓片段的時間軸從 0 開始，計分板才對得上。"""
#@en
    Still forces a constant frame rate and rebuilds PTS so the clip's timeline
    starts at zero, which is what the scoreboard timings assume."""
#@end
    esc = ass_name.replace("\\", "/").replace(":", r"\:").replace("'", r"\'\''")
    v = [f"[0:v]fps={fps}", "setpts=N/FRAME_RATE/TB"]
    if tonemap:
        v.append(TONEMAP)
    return "".join([
        ",".join(v) + "[vc];",
        "[0:a]asetpts=N/SR/TB[ac];",
        f"[vc]subtitles='{esc}'[vout]",
    ])


def human_bitrate(b):
    return f"{b / 1e6:.1f} Mbps" if b else "⟦未知¦unknown⟧"


# ─────────────────────────────────────────── ⟦規劃（介面與命令列共用）¦Planning (shared by UI and CLI)⟧

class PlanError(Exception):
    pass


def plan(doc, opt):
#@zh
    """從標記 JSON 算出剪接計畫。不碰 ffmpeg，介面即時預覽也用這個。"""
#@en
    """Work out the cut plan from the tags JSON. Touches no ffmpeg, so the UI
    uses it for live preview too."""
#@end
    events = sorted(doc.get("events", []), key=lambda e: e["t"])
    pads = doc.get("pads", {}) or {}
    lead = opt.get("lead") if opt.get("lead") is not None else pads.get("lead", 1.4)
    tail = opt.get("tail") if opt.get("tail") is not None else pads.get("tail", 1.0)
    min_cut = opt.get("min_cut", DEFAULT_MIN_CUT)
    cut_lets = bool(opt.get("cut_lets", False))
    let_tail = opt.get("let_tail", 1.5)
    fmt, start = read_format(doc)
    first_server = 1 if doc.get("firstServer") == "B" else 0

    sc = fold_full(events, fmt, start, first_server, lead)

    # ⟦數據統計：命令列的設定優先，其次讀標記¦Stats board: command-line settings win, then the tags⟧ JSON
    sb = doc.get("stats", {}) or {}
    stats_on = (bool(sb.get("enabled", False)) if opt.get("stats") is None
                else bool(opt.get("stats")))
    raw_hold = (sb.get("hold", DEFAULT_STATS_HOLD) if opt.get("stats_hold") is None
                else opt.get("stats_hold"))
    try:
        hold = max(0.0, min(30.0, float(raw_hold)))
    except (TypeError, ValueError):
        hold = DEFAULT_STATS_HOLD
    if not stats_on:
        hold = 0.0
    players = [doc.get("players", {}).get("A") or "A",
               doc.get("players", {}).get("B") or "B"]
    stats = match_stats(sc, start, players)

    # ⟦精彩好球：命令列的設定優先，其次讀標記¦Highlights: command-line settings win, then the tags⟧ JSON
    hb = doc.get("highlights", {}) or {}
    hl_on = (bool(hb.get("enabled", False)) if opt.get("highlights") is None
             else bool(opt.get("highlights")))
    hl_reel = (bool(hb.get("reel", True)) if opt.get("hl_reel") is None
               else bool(opt.get("hl_reel")))

    def _pad(*vals):
        for v in vals[:-1]:
            if v is not None:
                try:
                    return max(0.0, min(30.0, float(v)))
                except (TypeError, ValueError):
                    pass
        return vals[-1]

    hl_lead = _pad(opt.get("hl_lead"), hb.get("lead"), DEFAULT_HL_LEAD)
    hl_tail = _pad(opt.get("hl_tail"), hb.get("tail"), DEFAULT_HL_TAIL)
    highlights = build_highlights(events, hl_lead, hl_tail)
#@zh
    # 精彩片段的發球前留白比成片寬，換局歸零也要跟著提早，片段一開始就是新局比分
#@en
    # clips have a wider pre-serve pad than the film, so their reset moves earlier too:
    # a clip of a new game's first rally opens on the new game's score
#@end
    hl_states = fold_full(events, fmt, start, first_server, hl_lead)["states"]

    serves = [e for e in events if e["type"] == "serve"]
    points = [e for e in events if e["type"] == "point"]
    if not serves or not points:
        return dict(ok=False, reason="⟦事件裡沒有發球或得分，無法剪接。¦No serve or point events, nothing to cut.⟧",
                    scoring=sc, events=events, fmt=fmt, start=start,
                    stats=stats, stats_on=stats_on, hold=0.0,
                    highlights=highlights, hl_on=hl_on, hl_reel=hl_reel,
                    hl_states=hl_states,
                    hl_lead=hl_lead, hl_tail=hl_tail,
                    cuts=[], dropped=[], keeps=[], total=0.0, span=0.0)

    head = serves[0]["t"] - lead
    end = points[-1]["t"] + tail
    cuts, dropped = build_cuts(events, tail, lead, min_cut, cut_lets, let_tail)
    keeps = keeps_from_cuts(head, end, cuts)
    src2out, total = make_mapper(keeps)

    return dict(ok=True, reason=None, scoring=sc, events=events,
                fmt=fmt, start=start, lead=lead, tail=tail,
                cuts=cuts, dropped=dropped, keeps=keeps,
                src2out=src2out, total=total,
                stats=stats, stats_on=stats_on, hold=hold,
                highlights=highlights, hl_on=hl_on, hl_reel=hl_reel,
                hl_states=hl_states,
                hl_lead=hl_lead, hl_tail=hl_tail,
                head=head, end=end, span=end - head,
                serves=len(serves), points=len(points))


def build_render(doc, plan_d, video, out, opt, ffmpeg, ffprobe, log=print,
                 progress=False):
    """⟦寫出各階段的 .ass 與¦Write each stage's .ass and⟧ filter⟦，組出¦ graph and assemble its⟧ ffmpeg ⟦指令。¦command.⟧

#@zh
    回傳 (stages, workdir, info)。stages 依序是成片、各精彩片段、合輯，
    每個都是 dict(label, cmd, seconds, out)，由呼叫端依序執行。"""
#@en
    Returns (stages, workdir, info). The stages are the film, then each
    highlight clip, then the reel; each is a dict(label, cmd, seconds, out) for
    the caller to run in order."""
#@end
    qname = (opt.get("quality")
             or (doc.get("render", {}) or {}).get("quality") or "high")
    if qname not in QUALITY:
        qname = "high"
    q = QUALITY[qname]
    crf = opt.get("crf") if opt.get("crf") is not None else q["crf"]
    preset = opt.get("preset") or q["preset"]
    stem = os.path.splitext(out)[0]
    names = [doc.get("players", {}).get("A", "A"), doc.get("players", {}).get("B", "B")]

    info = probe(video, ffprobe)
    if opt.get("size"):
        w, h = (int(x) for x in str(opt["size"]).lower().split("x"))
    elif info:
        w, h = info["w"], info["h"]
    else:
        w, h = BASE_W, BASE_H
        log("⟦⚠ 讀不到影片解析度，計分板以 1920×1080 排版。¦! Could not read the video resolution; laying out the scoreboard for 1920x1080.⟧")

#@zh
    # ── 影格率：預設跟著片源，桌球快動作不要隨便砍成 30
#@en
    # ── Frame rate: follows the source by default. Fast table tennis motion
    # should not be casually dropped to 30.
#@end
    fps_opt = opt.get("fps", "source")
    if fps_opt and fps_opt != "source":
        fps_val, fps_arg = float(fps_opt), str(fps_opt)
    elif info and info["fps_frac"]:
        fps_val, fps_arg = info["fps"], info["fps_frac"]
    else:
        fps_val, fps_arg = float(doc.get("fps", 30)), str(doc.get("fps", 30))

    # ── ⟦編碼器與¦Encoder and⟧ HDR
    enc = opt.get("encoder") or ("libx264" if q["force_sw"] else HW_ENCODER)
    hdr = is_hdr(info)
    mode = opt.get("hdr", "auto")
    if mode == "auto":
        mode = "keep" if (hdr and "hevc" in enc) else ("tonemap" if hdr else "ignore")
    if mode == "keep" and not hdr:
        log("⟦⚠ 片源不是 HDR，¦! Source is not HDR, so ⟧--hdr keep ⟦沒有意義，已忽略。¦means nothing; ignored.⟧")
        mode = "ignore"
    if mode == "keep" and "hevc" not in enc:
        log("⟦⚠¦!⟧ --hdr keep ⟦需要 HEVC 編碼器，改用¦needs an HEVC encoder; falling back to⟧ tone-map⟦。¦.⟧")
        mode = "tonemap"
    tonemap = mode == "tonemap" and hdr
    pix_fmt = "p010le" if mode == "keep" else "yuv420p"

    bitrate = opt.get("bitrate") or auto_bitrate(w, h, fps_val, q["scale"])
    sw_bitrate = bool(opt.get("bitrate")) and enc in ("libx264", "libx265")

    hw = opt.get("hwaccel", "auto")
    if hw == "auto":
        hw = "videotoolbox" if IS_MAC else "none"

#@zh
    # ── 畫質診斷：一眼看出瓶頸在片源還是在轉檔
#@en
    # ── Quality readout: tells you at a glance whether the source or the
    # transcode is the bottleneck
#@end
    if info:
        depth = "10-bit" if is_10bit(info) else "8-bit"
        hdr_tag = f" · {info['trc']} HDR" if hdr else ""
        log(f"⟦片源      ¦Source    ⟧{info['w']}⟦×¦x⟧{info['h']} · {info['fps']:.2f} fps · "
            f"{info['codec']} · {depth}{hdr_tag} · {human_bitrate(info['bitrate'])}")
    log(f"⟦輸出      {w}×¦Output    {w}x⟧{h} · {fps_val:.2f} fps · {enc} · {pix_fmt}"
        f"{' · ⟦已 tone-map 成¦tone-mapped to⟧ SDR' if tonemap else ''}")
    log(f"⟦品質      ¦Quality   ⟧{qname} · "
        + ("CRF " + str(crf) + f" · preset {preset}"
           if enc in ("libx264", "libx265") and not sw_bitrate
           else "⟦目標碼率¦target bitrate⟧ " + bitrate)
        + (f" · ⟦硬體解碼¦hw decode⟧ {hw}" if hw != "none" else ""))
    if info and info["bitrate"]:
        src_mbps = info["bitrate"] / 1e6
        if enc not in ("libx264", "libx265") or sw_bitrate:
            tgt = float(bitrate.rstrip("M"))
            if tgt < src_mbps * 0.8:
                log(f"⟦⚠ 目標碼率低於片源（¦! Target bitrate is below the source (⟧{tgt:.0f}M < {src_mbps:.0f}M⟦），¦); ⟧"
                    f"⟦想保畫質可改¦to preserve quality try⟧ --bitrate {src_mbps * 1.2:.0f}M ⟦或品質選¦or quality⟧ max")
        if src_mbps < 12 and w * h >= 1920 * 1080:
            log(f"⟦⚠ 片源碼率只有¦! Source is only⟧ {src_mbps:.0f} Mbps⟦，畫質上限本來就受限於拍攝端。¦, so quality is capped by the recording itself.⟧")

#@zh
    # ffmpeg 在輸出資料夾裡執行，濾鏡只吃檔名——Windows 的 C:\ 不必跳脫
#@en
    # ffmpeg runs inside the output folder and the filter only sees a bare
    # filename, so a Windows C:\ drive letter needs no escaping
#@end
    workdir = os.path.dirname(os.path.abspath(out)) or "."
    base = os.path.basename(stem)
    ass_name, flt_name = base + ".ass", base + ".filter.txt"
    hold = plan_d.get("hold", 0.0)

    # ⟦強調色：命令列¦Accent:⟧ --accent ⟦優先，其次讀標記 JSON，都沒有就用預設橘¦wins, then the tags JSON, then the default orange⟧
    accent = ass_colour(opt.get("accent")
                        or (doc.get("scoreboard", {}) or {}).get("accent")
                        or DEFAULT_ACCENT)
    font = opt.get("font") or FONT_NAME

    with open(os.path.join(workdir, ass_name), "w", encoding="utf-8") as f:
        f.write(build_ass(plan_d["scoring"]["states"], plan_d["src2out"],
                          plan_d["total"], names, w, h, font, FONT_NUM, accent,
                          stats=plan_d["stats"] if hold > 0 else None, hold=hold))
    fgraph = filter_script(plan_d["keeps"], ass_name, fps_arg, tonemap, hold)
    with open(os.path.join(workdir, flt_name), "w", encoding="utf-8") as f:
        f.write(fgraph)          # ⟦留一份純供除錯查看¦kept purely for debugging⟧

    colour_tags = (["-color_primaries", "bt2020", "-color_trc", info["trc"],
                    "-colorspace", "bt2020nc"] if mode == "keep" else
                   ["-color_primaries", "bt709", "-color_trc", "bt709",
                    "-colorspace", "bt709"])
    enc_args = [*video_encoder_args(enc, crf, preset, bitrate, pix_fmt, sw_bitrate),
                *colour_tags, *(["-tag:v", "hvc1"] if "hevc" in enc else []),
                "-c:a", "aac", "-b:a", "256k",
                "-metadata", f"comment=ttcut {VERSION}", "-movflags", "+faststart"]
    src = os.path.abspath(video)
    prog = ["-progress", "pipe:1", "-nostats"] if progress else []
    hwa = ["-hwaccel", hw] if hw != "none" else []

#@zh
    # 成片
#@en
    # The film itself
#@end
    stages = [dict(label="⟦成片¦Film⟧", seconds=plan_d["total"] + hold,
                   out=os.path.abspath(out),
                   cmd=[ffmpeg, "-y", *prog, *hwa,
                        "-to", f"{plan_d['keeps'][-1][1] + 1:.3f}", "-i", src,
                        "-filter_complex", fgraph,
                        "-map", "[vout]", "-map", "[ac]", *enc_args,
                        os.path.basename(out)])]

#@zh
    # 每顆星號球一支獨立片段
#@en
    # One standalone clip per starred rally
#@end
    hls = plan_d.get("highlights", []) if plan_d.get("hl_on") else []
    if plan_d.get("hl_on") and not hls:
        log("⟦⚠ 勾了精彩好球，但沒有任何一分標星號，這次不會產出精彩片段。¦! Highlights are on, but no rally is starred, so no clips will be made.⟧")
    clips = []
    for k, hl in enumerate(hls, 1):
        span = hl["end"] - hl["start"]
        clip, clip_ass = f"{base}-{k}.mp4", f"{base}-{k}.ass"
        mapper, _ = make_mapper([(hl["start"], hl["end"])])
        with open(os.path.join(workdir, clip_ass), "w", encoding="utf-8") as f:
            f.write(build_ass(plan_d.get("hl_states") or plan_d["scoring"]["states"],
                              mapper, span,
                              names, w, h, font, FONT_NUM, accent))
        if hl["guessed"]:
            log("⟦⚠ 第 %d 顆精彩球前面找不到發球，改用往前 %.0f 秒當起點。¦! Highlight %d has no serve tagged before it; starting %.0fs earlier instead.⟧" % (k, HL_FALLBACK_LEAD))
        clips.append(clip)
        stages.append(dict(label="⟦精彩球¦Highlight⟧ %d/%d" % (k, len(hls)), seconds=span,
                           out=os.path.join(workdir, clip),
                           cmd=[ffmpeg, "-y", *prog, *hwa,
                                "-ss", f"{hl['start']:.3f}", "-t", f"{span:.3f}",
                                "-i", src,
                                "-filter_complex",
                                filter_clip(clip_ass, fps_arg, tonemap),
                                "-map", "[vout]", "-map", "[ac]", *enc_args,
                                clip]))

    # ⟦合輯：片段都是同一組參數編出來的，所以¦Reel: the clips share one set of encoder settings, so⟧ concat ⟦直接串接就好¦is enough⟧
    if len(clips) >= 2 and plan_d.get("hl_reel"):
        lst, reel = base + ".reel.txt", f"{base}-highlights.mp4"
        with open(os.path.join(workdir, lst), "w", encoding="utf-8") as f:
            for c in clips:
                f.write("file '%s'\n" % c.replace("'", "'\\''"))
        stages.append(dict(label="⟦精彩球合輯¦Highlights reel⟧", seconds=1.0,
                           out=os.path.join(workdir, reel),
                           cmd=[ffmpeg, "-y", *prog, "-f", "concat", "-safe", "0",
                                "-i", lst, "-c", "copy",
                                "-metadata", f"comment=ttcut {VERSION}",
                                "-movflags", "+faststart", reel]))

    return stages, workdir, flt_name


def summary_lines(plan_d, opt, video):
    """⟦命令列與介面共用的摘要文字。¦Summary text shared by the CLI and the UI.⟧"""
    fmt, start = plan_d["fmt"], plan_d["start"]
    out = [f"⟦來源      ¦Source    ⟧{os.path.basename(video)}",
           f"⟦標記範圍  ¦Tagged    ⟧{ts(plan_d['head'])} ⟦→¦->⟧ {ts(plan_d['end'])}   {plan_d['span']:.1f}s"]
    rule = ("⟦標準 deuce（勝 2 分）¦standard deuce (win by 2)⟧" if fmt["deuce"] == "standard"
            else f"⟦封頂制（10:10 後先到¦capped (after 10:10, first to⟧ {fmt['cap']} ⟦分者勝）¦wins)⟧")
    bits = [f"⟦每局 ¦⟧{fmt['target']} ⟦分¦points per game⟧", rule]
    if any(start["games"]):
        bits.append(f"⟦起始局數¦starting games⟧ {start['games'][0]}:{start['games'][1]}")
    if any(start["points"]):
        sc = "⟦每局¦every game⟧" if start["scope"] == "every" else "⟦僅第一局¦first game only⟧"
        bits.append(f"⟦讓分¦handicap⟧ {start['points'][0]}:{start['points'][1]}⟦（{sc}）¦ ({sc})⟧")
    out.append(f"⟦賽制      ¦Format    ⟧{' · '.join(bits)}")
    out.append(f"⟦事件      ¦Events    ⟧{plan_d['points']} ⟦分¦points⟧ · {plan_d['serves']} ⟦發球¦serves⟧ · "
               f"{plan_d['serves'] - plan_d['points']} ⟦次重發¦lets⟧")
    out.append(f"⟦參數      得分後留 ¦Padding   ⟧{plan_d['tail']}s ⟦· 發球前留¦after point ·⟧ {plan_d['lead']}s ⟦¦before serve ⟧· "
               f"⟦最短剪點¦min cut⟧ {opt.get('min_cut', DEFAULT_MIN_CUT)}s"
               f"{' · ⟦重發也剪¦lets cut too⟧' if opt.get('cut_lets') else ''}")
    span, total = plan_d["span"], plan_d["total"]
    if plan_d.get("hold"):
        out.append(f"⟦數據統計  片尾停留¦Stats     board held for⟧ {plan_d['hold']:.1f}s⟦¦ at the end⟧")
    if plan_d.get("hl_on") and plan_d.get("highlights"):
        hl = plan_d["highlights"]
        secs = sum(h["end"] - h["start"] for h in hl)
        out.append(f"⟦精彩好球  ¦Highlights ⟧{len(hl)} ⟦段 · 共¦clips ·⟧ {secs:.1f}s ⟦¦total ⟧· "
                   f"⟦前 ¦⟧{plan_d['hl_lead']}s ⟦後¦before,⟧ {plan_d['hl_tail']}s⟦¦ after⟧"
                   f"{' · ⟦含合輯¦plus reel⟧' if plan_d.get('hl_reel') and len(hl) >= 2 else ''}")
    out.append(f"⟦剪去      ¦Removed   ⟧{len(plan_d['cuts'])} ⟦段¦segments⟧ · {span - total:.1f}s")
    out.append(f"⟦成片      ¦Result    ⟧{total:.1f}s   ⟦壓縮 ¦⟧{(span - total) / span * 100:.0f}%⟦¦ shorter⟧"
               if span > 0 else "⟦成片      ¦Result    ⟧0s")
    return out


# ─────────────────────────────────────────── ⟦原生檔案對話框¦Native file dialog⟧

_MAC_PICK = ('POSIX path of (choose file with prompt "⟦選擇比賽影片¦Choose match video⟧"'
             ' of type {"public.movie","public.video"})')

_TK_PICK = (
    "import sys,tkinter,tkinter.filedialog as fd\n"
    "r=tkinter.Tk();r.withdraw();r.attributes('-topmost',True)\n"
    "p=fd.askopenfilename(title='⟦選擇比賽影片¦Choose match video⟧',filetypes=["
    "('⟦影片¦Video⟧','*.mp4 *.mov *.MOV *.MP4 *.m4v *.avi *.mkv'),('⟦全部¦All files⟧','*.*')])\n"
    "sys.stdout.write(p or '')\n")


def native_pick_video():
#@zh
    """開系統原生檔案對話框，回傳絕對路徑；使用者取消回 None。
    瀏覽器的 <input type=file> 拿不到真實路徑，而 ffmpeg 需要路徑，所以走這裡。"""
#@en
    """Open the OS file dialog and return an absolute path, or None if the user
    cancels. A browser <input type=file> never exposes the real path, and ffmpeg
    needs one, hence this detour."""
#@end
    try:
        if IS_MAC:
            r = subprocess.run(["osascript", "-e", _MAC_PICK],
                               capture_output=True, text=True, timeout=300)
            if r.returncode != 0:
                return None                      # ⟦使用者按取消¦user cancelled⟧
            p = r.stdout.strip()
        else:
            r = subprocess.run([sys.executable, "-c", _TK_PICK],
                               capture_output=True, text=True, timeout=300)
            p = r.stdout.strip()
        return p if p and os.path.isfile(p) else None
    except Exception:
        return None


# ─────────────────────────────────────────── ⟦伺服器狀態¦Server state⟧

STATE = {
    "video": None,          # ⟦目前載入的影片絕對路徑¦absolute path of the loaded video⟧
    "ffmpeg": None,
    "ffprobe": "ffprobe",
    "job": None,            # ⟦進行中的渲染¦render in progress⟧
}
STATE_LOCK = threading.Lock()


class Job:
    def __init__(self, out, stages):
        self.out = out
        self.stages = stages        # [dict(label, cmd, seconds, out), ...] ⟦依序執行¦run in order⟧
        self.total = max(sum(s["seconds"] for s in stages), 0.001)
        self.done = 0.0             # ⟦已完成階段的秒數總和，用來換算整體進度¦seconds of finished stages, for the overall percentage⟧
        self.stage_i = 0
        self.pct = 0.0
        self.state = "running"      # running / done / error / cancelled
        self.message = "⟦準備中¦Preparing⟧…"
        self.log = []
        self.proc = None
        self.started = time.time()
        self.speed = ""

    def snapshot(self):
        el = time.time() - self.started
        eta = None
        if self.state == "running" and self.pct > 2:
            eta = el * (100 - self.pct) / self.pct
        return dict(state=self.state, pct=round(self.pct, 1),
                    message=self.message, out=self.out,
                    stage=self.stage_i + 1, stages=len(self.stages),
                    outputs=[s["out"] for s in self.stages],
                    elapsed=round(el), eta=round(eta) if eta else None,
                    speed=self.speed, log=self.log[-12:])


_TIME_RE = re.compile(r"out_time=(\d+):(\d\d):(\d\d(?:\.\d+)?)")


def run_stage(job, stage, workdir):
    """⟦跑單一階段的¦Run one stage's⟧ ffmpeg ⟦並解析¦and parse its⟧ -progress⟦。回傳是否成功。¦. Returns success.⟧"""
    try:
        job.proc = subprocess.Popen(
            stage["cmd"], cwd=workdir, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, encoding="utf-8",
            errors="replace", bufsize=1)
    except Exception as ex:
        job.state, job.message = "error", f"⟦啟動¦Could not start⟧ ffmpeg⟦ 失敗：¦: ⟧{ex}"
        return False

    err_tail = []

    def drain_err():
        for line in job.proc.stderr:
            line = line.rstrip()
            if line:
                err_tail.append(line)
                del err_tail[:-40]
    t = threading.Thread(target=drain_err, daemon=True)
    t.start()

    span = max(stage["seconds"], 0.001)
    for line in job.proc.stdout:
        line = line.strip()
        m = _TIME_RE.search(line)
        if m:
            secs = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
            job.pct = min(99.5, (job.done + min(secs, span)) / job.total * 100)
        elif line.startswith("speed="):
            job.speed = line.split("=", 1)[1].strip()

    job.proc.wait()
    t.join(timeout=2)

    if job.state == "cancelled":
        return False
    if job.proc.returncode != 0:
        job.state = "error"
        job.message = f"ffmpeg ⟦結束碼¦exited with code⟧ {job.proc.returncode}"
        job.log = err_tail[-12:]
        return False
    return True


def run_job(job, workdir):
    """⟦依序跑完所有階段。在背景執行緒中執行。¦Run every stage in order. Runs on a background thread.⟧"""
    for i, stage in enumerate(job.stages):
        if job.state == "cancelled":
            break
        job.stage_i = i
        job.message = stage["label"]
        if not run_stage(job, stage, workdir):
            return
        job.done += stage["seconds"]
        job.pct = min(99.5, job.done / job.total * 100)

    if job.state == "cancelled":
        job.message = "⟦已取消¦Cancelled⟧"
        return
    job.state, job.pct, job.message = "done", 100.0, "⟦完成¦Done⟧"


# ─────────────────────────────────────────── ⟦內嵌介面¦Embedded interface⟧

HTML = r"""<meta charset="utf-8">
<title>ttcut __VERSION__ — ⟦桌球回合標記與剪輯¦table tennis rally tagging &amp; cutting⟧</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  :root{
    --table:#08203A; --table-2:#0F3055; --panel:#0C2A49;
    --line:#3D6B96; --line-soft:#20486E;
    --ink:#E9F2FA; --ink-dim:#8FB2CE;
    --ball:#FF7A18; --warn:#FFC24D; --good:#4ADE80; --bad:#FF6B6B;
    --score:#FF7A18;   /* ⟦計分板強調色，跟著選色器走¦scoreboard accent, follows the colour picker⟧ */
    --disp:"Avenir Next Condensed","Helvetica Neue Condensed","PingFang TC",system-ui,sans-serif;
    --body:"Helvetica Neue","PingFang TC",system-ui,sans-serif;
    --mono:ui-monospace,"SF Mono",Menlo,monospace;
  }
  *{box-sizing:border-box}
  html,body{height:100%}
  body{margin:0;background:var(--table);color:var(--ink);
    font-family:var(--body);font-size:14px;-webkit-font-smoothing:antialiased}
  button,input,select{font:inherit;color:inherit}

  .shell{display:grid;grid-template-columns:1fr 336px;grid-template-rows:auto auto 1fr;height:100vh}
  header,.setbar{grid-column:1/-1;display:flex;gap:16px;align-items:center;flex-wrap:wrap;
    padding:9px 16px;background:var(--panel);border-bottom:1px solid var(--line-soft)}
  .setbar{padding:7px 16px;gap:14px;background:var(--table-2)}
  .setbar .grp{display:flex;align-items:center;gap:7px;padding-right:14px;
    border-right:1px solid var(--line-soft)}
  .setbar .grp:last-child{border-right:0}
  .setbar .tag{font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-dim)}

  .brand{font-family:var(--disp);font-size:19px;letter-spacing:.12em;text-transform:uppercase;
    display:flex;align-items:center;gap:9px;white-space:nowrap}
  .brand i{width:9px;height:9px;border-radius:50%;background:var(--ball);display:block}
  .brand small{font-family:var(--mono);font-size:10px;letter-spacing:0;color:var(--ink-dim)}
  .ctl{display:flex;align-items:center;gap:6px;color:var(--ink-dim);font-size:12px}
  input[type=text],input[type=number],select{
    background:var(--table);border:1px solid var(--line-soft);border-radius:3px;
    padding:5px 7px;color:var(--ink);font-family:var(--mono);font-size:12px}
  input[type=text]{width:92px;font-family:var(--body)}
  input[type=number]{width:64px}
  #fps{width:78px}   /* ⟦自動偵測會填入¦auto-detect fills in values like⟧ 29.97 / 119.88⟦ 這類值，需要更寬¦, needs the room⟧ */
  select{font-family:var(--body)}
  input:disabled{opacity:.35}
  input[type=color]{width:34px;height:26px;padding:2px;background:var(--table);
    border:1px solid var(--line-soft);border-radius:3px;cursor:pointer}
  .btn{background:transparent;border:1px solid var(--line);border-radius:3px;
    padding:6px 11px;cursor:pointer;font-size:12px;letter-spacing:.04em;transition:background .12s}
  .btn:hover{background:var(--line-soft)}
  .btn:disabled{opacity:.4;cursor:default}
  .btn:disabled:hover{background:transparent}
  .btn:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--ball);outline-offset:1px}
  .btn.hot{border-color:var(--ball);color:var(--ball)}
  .btn.hot:hover:not(:disabled){background:rgba(255,122,24,.14)}
  label.file{position:relative;overflow:hidden}
  label.file input{position:absolute;inset:0;opacity:0;cursor:pointer}
  .srcname{font-family:var(--mono);font-size:11.5px;color:var(--ink-dim);
    max-width:230px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

  .stage{display:flex;flex-direction:column;min-width:0;min-height:0;padding:14px 16px;gap:12px}
  .screen{flex:1;min-height:0;background:#04121F;border:1px solid var(--line-soft);
    border-radius:4px;display:flex;align-items:center;justify-content:center}
  video{max-width:100%;max-height:100%;display:block}
  .empty{color:var(--ink-dim);text-align:center;padding:30px;line-height:1.8;max-width:430px}
  .empty b{color:var(--ink);font-weight:500}

  .transport{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
  .tc{font-family:var(--mono);font-size:20px;font-variant-numeric:tabular-nums}
  .tc small{font-size:12px;color:var(--ink-dim);margin-left:7px}
  .scrub{flex:1;min-width:160px;accent-color:var(--ball)}
  .speed{display:flex;gap:3px}
  .speed button{padding:4px 8px;font-family:var(--mono);font-size:11px}
  .speed button[aria-pressed=true]{border-color:var(--ball);color:var(--ball)}

  .legend{display:flex;gap:8px;flex-wrap:wrap;font-size:11.5px;color:var(--ink-dim)}
  .legend span{border:1px solid var(--line-soft);border-radius:3px;padding:3px 8px}
  .legend kbd{font-family:var(--mono);color:var(--ink);margin-right:5px}

  .rail{border-left:1px solid var(--line-soft);display:flex;flex-direction:column;
    min-height:0;background:var(--panel);overflow-y:auto}   /* short windows: scroll the sidebar, not the page */
  .board{padding:16px 16px 12px;border-bottom:1px solid var(--line-soft)}
  .cards{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .card{position:relative;background:var(--table);border:1px solid var(--line-soft);
    border-radius:4px;padding:8px 0 10px;text-align:center}
  .card.serving{border-color:var(--ball)}
  .card .who{font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-dim);
    white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 8px}
  .card .nums{display:flex;align-items:baseline;justify-content:center;gap:12px;margin-top:2px}
  .card .g{font-family:var(--disp);font-size:30px;line-height:1;color:var(--ink-dim)}
  .card .pts{font-family:var(--disp);font-size:58px;line-height:.98;font-variant-numeric:tabular-nums}
  .card.serving .pts{color:var(--score)}
  .card .cap{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-dim);opacity:.7}
  .boardmeta{display:flex;justify-content:space-between;margin-top:10px;font-size:11.5px;color:var(--ink-dim)}
  .boardmeta b{color:var(--ink);font-weight:500}
  .boardmeta .rule{color:var(--warn)}

  .streamhead{display:flex;justify-content:space-between;align-items:center;padding:9px 14px;
    border-bottom:1px solid var(--line-soft);font-size:11px;letter-spacing:.13em;
    text-transform:uppercase;color:var(--ink-dim)}
  .stream{flex:1;overflow-y:auto;min-height:80px}
  .ev{display:grid;grid-template-columns:56px minmax(0,1fr) auto auto 18px 18px;gap:6px;align-items:center;
    padding:6px 14px;border-bottom:1px solid rgba(32,72,110,.5);cursor:pointer;font-size:12.5px}
  .ev:hover{background:var(--table-2)}
  .ev time{font-family:var(--mono);font-size:11.5px;color:var(--ink-dim)}
  .ev .lbl{display:flex;align-items:center;gap:7px;min-width:0}
  .ev .lbl .tx{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .ev .dot{width:6px;height:6px;border-radius:50%;background:var(--line);flex:none}
  .ev.serve .dot{background:var(--ball)}
  .ev.game .dot{background:var(--warn)}
  .ev .sc{font-family:var(--mono);font-size:11.5px;color:var(--ink-dim)}
  .ev .sc em{color:var(--warn);font-style:normal}
  .ev .kill{border:0;background:none;color:var(--ink-dim);cursor:pointer;padding:0 3px;font-size:15px}
  .ev .kill:hover{color:var(--ball)}
  .ev .star{border:0;background:none;color:var(--line);cursor:pointer;
    padding:0 1px;font-size:12px;line-height:1}
  .ev:hover .star{color:var(--ink-dim)}
  .ev .star.on,.ev:hover .star.on{color:var(--score)}
  .streamempty{padding:22px 14px;color:var(--ink-dim);font-size:12.5px;line-height:1.7}

  .cutout{border-top:1px solid var(--line-soft);padding:11px 14px;font-size:12px;
    color:var(--ink-dim);display:flex;flex-direction:column;gap:5px}
  .cutout .row{display:flex;justify-content:space-between}
  .cutout b{color:var(--ink);font-family:var(--mono);font-weight:400}
  .cutout .save{color:var(--ball)}
  .pads{display:flex;gap:8px 10px;margin-top:4px;flex-wrap:wrap}
  .pads .ctl{font-size:11px}

  .statbox{border-top:1px solid var(--line-soft);padding:11px 14px;
    font-size:12px;color:var(--ink-dim)}   /* ⟦數據統計看板的即時預覽¦live preview of the stats board⟧ */
  .statbox .hd{display:flex;justify-content:space-between;margin-bottom:7px;
    font-size:11px;letter-spacing:.13em;text-transform:uppercase}
  .statbox .hd span:last-child{font-family:var(--mono);color:var(--score)}
  .statbox table{width:100%;border-collapse:collapse;font-family:var(--mono);
    font-size:11.5px;table-layout:fixed}
  .statbox th{font-weight:400;color:var(--ink-dim);text-align:right;
    padding:1px 0;font-size:10px;letter-spacing:.06em}
  .statbox td{padding:2px 0;text-align:right;color:var(--ink)}
  .statbox td.nm,.statbox th.nm{text-align:left;font-family:var(--body);
    color:var(--ink-dim);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .statbox td.win{color:var(--score)}
  .statbox td.sub{font-size:9.5px;color:var(--ink-dim)}
  .statbox table.ind{margin-top:8px;border-top:1px solid var(--line-soft);
    padding-top:6px}

  .render{border-top:1px solid var(--line-soft);padding:11px 14px;display:flex;
    flex-direction:column;gap:8px;background:var(--table-2)}
  .render .line{display:flex;align-items:center;gap:8px;font-size:12px;color:var(--ink-dim);
    flex-wrap:wrap;row-gap:6px}
  .render .ctl,.render label{white-space:nowrap}
  #hlLead,#hlTail{width:56px}
  .render .line.sub{padding-left:22px;margin-top:-2px}
  .render .out{font-family:var(--mono);font-size:11px;color:var(--ink-dim);
    overflow:hidden;text-overflow:ellipsis;white-space:nowrap;direction:rtl;text-align:left}
  #hlInfo{direction:ltr;white-space:normal}   /* the rtl path trick reorders numbers */
  #hlInfo.warn{color:var(--warn)}
  .go{width:100%;padding:9px;font-size:13px;letter-spacing:.06em}
  .bar{height:5px;background:var(--table);border-radius:3px;overflow:hidden}
  .bar i{display:block;height:100%;width:0;background:var(--ball);
    transition:width .3s linear}
  .bar.done i{background:var(--good)}
  .bar.bad i{background:var(--bad)}
  .pmeta{display:flex;justify-content:space-between;font-size:11px;
    font-family:var(--mono);color:var(--ink-dim)}
  .plog{font-family:var(--mono);font-size:10.5px;color:var(--ink-dim);
    max-height:76px;overflow-y:auto;line-height:1.55;white-space:pre-wrap;word-break:break-all}
  .plog.bad{color:var(--bad)}
  .note{font-size:11px;color:var(--warn);line-height:1.5}

  .modal{position:fixed;inset:0;z-index:20;display:flex;align-items:center;
    justify-content:center;padding:20px;background:rgba(4,18,31,.74)}
  .modal[hidden]{display:none}
  .sheet{width:min(540px,100%);background:var(--panel);border:1px solid var(--line);
    border-radius:6px;padding:18px 20px 16px;display:flex;flex-direction:column;gap:10px;
    box-shadow:0 18px 50px rgba(0,0,0,.5)}
  .sheet h2{margin:0;font-family:var(--disp);font-size:17px;font-weight:500;letter-spacing:.1em}
  .sheet .where{font-size:11.5px;color:var(--ink-dim);line-height:1.55;word-break:break-all}
  .sheet .where b{font-family:var(--mono);font-weight:400;color:var(--ink)}
  #outName{width:100%;font-family:var(--mono);font-size:14px;padding:8px 9px}
  .sheet .msg{min-height:34px;font-size:11.5px;color:var(--ink-dim);line-height:1.5;
    word-break:break-all}
  .sheet .msg.warn{color:var(--warn)}
  .sheet .msg.bad{color:var(--bad)}
  .sheet .acts{display:flex;gap:8px;align-items:center;flex-wrap:wrap}

  @media (max-width:960px){
    .shell{grid-template-columns:1fr;grid-template-rows:auto auto auto 1fr;height:auto}
    .rail{border-left:0;border-top:1px solid var(--line-soft)}
    .stage{height:54vh}
  }
  @media (prefers-reduced-motion:reduce){*{transition:none !important}}
</style>

<div class="shell">
  <header>
    <div class="brand"><i></i>ttcut<small>__VERSION__</small></div>
    <button class="btn" id="pick">⟦載入影片¦Load video⟧</button>
    <span class="srcname" id="srcname">⟦尚未載入¦nothing loaded⟧</span>
    <div class="ctl">A<input type="text" id="nameA" value="⟦選手¦Player⟧ A"></div>
    <div class="ctl">B<input type="text" id="nameB" value="⟦選手¦Player⟧ B"></div>
    <div class="ctl">⟦首發¦First serve⟧<select id="firstServer"><option value="0">A</option><option value="1">B</option></select></div>
    <span style="flex:1"></span>
    <label class="btn file">⟦讀入標記¦Load tags⟧<input type="file" id="load" accept=".json"></label>
    <button class="btn" id="save">⟦匯出¦Export⟧ JSON</button>
  </header>

  <div class="setbar">
    <div class="grp"><span class="tag">⟦影格¦fps⟧</span>
      <input type="number" id="fps" value="30" min="1" max="240" step="1"></div>
    <div class="grp"><span class="tag">⟦每局¦game to⟧</span>
      <input type="number" id="target" value="11" min="1" step="1"><span class="tag">⟦分¦pts⟧</span></div>
    <div class="grp"><span class="tag">⟦賽制¦format⟧</span>
      <select id="deuce">
        <option value="standard">⟦標準 · 勝 2 分¦Standard · by 2⟧</option>
        <option value="capped">⟦封頂 · 先到即勝¦Capped · first to cap⟧</option>
      </select>
      <span class="tag">⟦封頂¦cap⟧</span><input type="number" id="cap" value="12" min="2" step="1" disabled></div>
    <div class="grp"><span class="tag">⟦起始局數¦games⟧</span>
      <input type="number" id="sgA" value="0" min="0" step="1">
      <span class="tag">:</span>
      <input type="number" id="sgB" value="0" min="0" step="1"></div>
    <div class="grp"><span class="tag">⟦起始分數¦handicap⟧</span>
      <input type="number" id="spA" value="0" min="0" step="1">
      <span class="tag">:</span>
      <input type="number" id="spB" value="0" min="0" step="1">
      <select id="scope">
        <option value="every">⟦每局套用¦Every game⟧</option>
        <option value="first">⟦僅第一局¦First game⟧</option>
      </select></div>
    <div class="grp"><span class="tag">⟦計分板色¦accent⟧</span>
      <input type="color" id="accent" value="#FF7A18"
             title="⟦得分數字與名字左側裝飾條共用這個顏色¦Shared by the point digits and the bar beside the names⟧">
      <button class="btn" id="accentReset" title="⟦回到預設橘色">重設¦Back to the default orange">Reset⟧</button></div>
  </div>

  <div class="stage">
    <div class="screen" id="screen">
      <div class="empty" id="empty">
        ⟦按左上角 <b>載入影片</b> 選擇比賽影片。¦Click <b>Load video</b> at the top left to choose a match recording.⟧<br>
#@zh
        影片直接從這台電腦讀取，不會上傳到任何地方。
#@en
        The file is read straight from this computer and is never uploaded anywhere.
#@end
      </div>
    </div>

    <div class="transport">
      <div class="tc"><span id="tc">00:00.00</span><small id="frameno">frame 0</small></div>
      <input type="range" class="scrub" id="scrub" min="0" max="0" step="0.001" value="0" aria-label="⟦播放位置¦Playback position⟧">
      <div class="speed" id="speed">
        <button class="btn" data-r="0.5">.5×</button>
        <button class="btn" data-r="1" aria-pressed="true">1×</button>
        <button class="btn" data-r="1.5">1.5×</button>
        <button class="btn" data-r="2">2×</button>
      </div>
    </div>

    <div class="legend">
      <span><kbd>space</kbd>⟦播放／暫停¦play / pause⟧</span>
      <span><kbd>S</kbd>⟦發球¦serve⟧</span>
      <span><kbd>A</kbd>⟦A 得分¦point A⟧</span>
      <span><kbd>B</kbd>⟦B 得分¦point B⟧</span>
      <span><kbd>N</kbd>⟦換局¦new game⟧</span>
      <span><kbd>Z</kbd>⟦復原¦undo⟧</span>
      <span><kbd>← →</kbd>⟦逐格¦frame⟧</span>
      <span><kbd>⇧← →</kbd>1 ⟦秒¦s⟧</span>
      <span><kbd>⌥← →</kbd>5 ⟦秒¦s⟧</span>
      <span><kbd>1-4</kbd>⟦速度¦speed⟧</span>
    </div>
  </div>

  <div class="rail">
    <div class="board">
      <div class="cards">
        <div class="card" id="cardA">
          <div class="who" id="whoA">⟦選手¦Player⟧ A</div>
          <div class="nums"><span class="g" id="gmA">0</span><span class="pts" id="ptsA">0</span></div>
          <div class="cap">⟦局 · 分¦games · points⟧</div>
        </div>
        <div class="card" id="cardB">
          <div class="who" id="whoB">⟦選手¦Player⟧ B</div>
          <div class="nums"><span class="g" id="gmB">0</span><span class="pts" id="ptsB">0</span></div>
          <div class="cap">⟦局 · 分¦games · points⟧</div>
        </div>
      </div>
      <div class="boardmeta">
        <span>⟦第¦Game⟧ <b id="gameNo">1</b>⟦ 局¦⟧<span id="ruleNote" class="rule"></span></span>
        <span>⟦應由 ¦⟧<b id="expServer">A</b> ⟦發球¦to serve⟧</span>
      </div>
    </div>

    <div class="streamhead"><span>⟦事件¦events⟧</span><span id="evcount">0</span></div>
    <div class="stream" id="stream"></div>

    <div class="cutout">
      <div class="row"><span>⟦可剪去區間¦Cuttable segments⟧</span><b id="cutN">0</b></div>
      <div class="row"><span>⟦剪去長度¦Time removed⟧</span><b class="save" id="cutT">0.0s</b></div>
      <div class="row"><span>⟦成片長度¦Output length⟧</span><b id="outT">0.0s</b></div>
      <div class="pads">
        <div class="ctl">⟦得分後留¦after point⟧<input type="number" id="tailPad" value="1.0" step="0.1" min="0">s</div>
        <div class="ctl">⟦發球前留¦before serve⟧<input type="number" id="leadPad" value="0.3" step="0.1" min="0">s</div>
        <div class="ctl">⟦最短剪點¦min cut⟧<input type="number" id="minCut" value="2.0" step="0.1" min="0">s</div>
      </div>
    </div>

    <div class="statbox" id="statbox" hidden>
      <div class="hd"><span>⟦數據統計¦match summary⟧</span><span id="sbResult">0–0</span></div>
      <table id="sbGames"></table>
      <table id="sbInd" class="ind"></table>
    </div>

    <div class="render">
      <div class="line">
        <span>⟦品質¦Quality⟧</span>
        <select id="quality">
          <option value="fast">⟦快¦Fast⟧</option>
          <option value="high" selected>⟦標準¦Standard⟧</option>
          <option value="max">⟦最好（慢）¦Best (slow)⟧</option>
        </select>
        <label class="ctl" style="margin-left:auto"><input type="checkbox" id="cutLets">⟦重發也剪¦cut lets too⟧</label>
      </div>
      <div class="line">
        <label class="ctl"><input type="checkbox" id="stats">⟦數據統計¦Stats board⟧</label>
        <div class="ctl" style="margin-left:auto">⟦片尾停留¦hold⟧<input type="number"
             id="statsHold" value="1.0" step="0.5" min="0.2" max="30">s</div>
      </div>
      <div class="line">
        <label class="ctl"><input type="checkbox" id="hl">⟦精彩好球¦Highlights⟧</label>
        <label class="ctl" style="margin-left:auto"><input type="checkbox"
               id="hlReel" checked>⟦另產合輯¦also make a reel⟧</label>
      </div>
      <div class="line sub">
        <div class="ctl">⟦發球前留¦before serve⟧<input type="number" id="hlLead" value="1.5"
             step="0.1" min="0" max="30">s</div>
        <div class="ctl">⟦得分後留¦after point⟧<input type="number" id="hlTail" value="2.5"
             step="0.1" min="0" max="30">s</div>
      </div>
      <div class="out" id="hlInfo" hidden>—</div>
      <div class="out" id="outPath">—</div>
      <button class="btn hot go" id="go" disabled>⟦製作成片¦Render video⟧</button>
      <div id="progWrap" hidden>
        <div class="bar" id="bar"><i></i></div>
        <div class="pmeta"><span id="pctTxt">0%</span><span id="etaTxt"></span></div>
      </div>
      <div class="plog" id="plog" hidden></div>
      <div class="note" id="note" hidden></div>
    </div>
  </div>
</div>

<div class="modal" id="nameDlg" hidden>
  <div class="sheet" role="dialog" aria-modal="true" aria-labelledby="nameTitle">
    <h2 id="nameTitle">⟦輸出檔名¦OUTPUT FILE NAME⟧</h2>
    <div class="where">⟦存到來源影片所在的資料夾：¦Saved next to the source video, in ⟧<b id="nameDir"></b></div>
    <input type="text" id="outName" spellcheck="false" autocomplete="off"
           autocapitalize="off" aria-label="⟦輸出檔名¦Output file name⟧">
    <div class="msg" id="nameMsg"></div>
    <div class="acts">
      <button class="btn" id="nameReset" type="button">⟦還原預設¦Use default⟧</button>
      <span style="flex:1"></span>
      <button class="btn" id="nameCancel" type="button">⟦取消¦Cancel⟧</button>
      <button class="btn hot" id="nameOK" type="button">⟦開始製作¦Start render⟧</button>
    </div>
  </div>
</div>

<script>
(() => {
  const VERSION = "__VERSION__";
  const $ = id => document.getElementById(id);
  const screenEl = $('screen'), emptyEl = $('empty');

  let video = null, events = [], mediaTime = 0, srcName = '', srcPath = '';
  let outPath = '', ffmpegOK = false, polling = null;
  let outName = '', defName = '', outDir = '';   // ⟦輸出檔名：預設是 <影片名¦output file name: <video⟧>.cut.mp4⟦，製作前可以改¦ by default, editable before rendering⟧

  const num = (id, d) => { const v = +$(id).value; return isFinite(v) ? v : d; };
  const fps    = () => Math.max(1, num('fps', 30));
  const target = () => Math.max(1, num('target', 11));
  const deuce  = () => $('deuce').value;
  const capVal = () => Math.max(target(), num('cap', target() + 1));
  const scope  = () => $('scope').value;
  const firstServer = () => +$('firstServer').value;
  const names  = () => [$('nameA').value || 'A', $('nameB').value || 'B'];
  const startGames  = () => [Math.max(0, num('sgA', 0)), Math.max(0, num('sgB', 0))];
  const startPoints = () => [Math.max(0, num('spA', 0)), Math.max(0, num('spB', 0))];

  const fmt = t => {
    if (!isFinite(t) || t < 0) t = 0;
    const m = Math.floor(t / 60), s = t - m * 60;
    return String(m).padStart(2,'0') + ':' + s.toFixed(2).padStart(5,'0');
  };
  const frameOf = t => Math.round(t * fps());
  const mmss = s => {
    if (s == null) return '';
    s = Math.round(s);
    return Math.floor(s/60) + ':' + String(s%60).padStart(2,'0');
  };

#@zh
  /* ───────────────────────── 送去 Python 的資料
     計分與剪接統計一律由 Python 算，介面不再自己實作一份。 */
#@en
  /* ───────────────────────── Payload sent to Python
     Scoring and cut statistics are computed in Python only; the interface no
     longer keeps its own copy of that logic. */
#@end
  function docPayload() {
    const nm = names(), sg = startGames(), sp = startPoints();
    return {
      version: 2, generator: 'ttcut ' + VERSION, source: srcName, fps: fps(),
      pointsPerGame: target(),
      players: {A: nm[0], B: nm[1]},
      firstServer: firstServer() === 0 ? 'A' : 'B',
      format: {pointsPerGame: target(), deuce: deuce(), cap: capVal()},
      start: {games: {A: sg[0], B: sg[1]},
              points: {A: sp[0], B: sp[1]},
              handicapScope: scope()},
      pads: {tail: num('tailPad', 1), lead: num('leadPad', 0.3)},
      scoreboard: {accent: $('accent').value},
      stats: {enabled: $('stats').checked, hold: num('statsHold', 1)},
      highlights: {enabled: $('hl').checked, lead: num('hlLead', 1.5),
                   tail: num('hlTail', 2.5), reel: $('hlReel').checked},
      render: {quality: $('quality').value},
      events: events.map(e => ({
        t: +e.t.toFixed(3), frame: frameOf(e.t), type: e.type,
        ...(e.winner === undefined ? {} : {winner: e.winner}),
        ...(e.star ? {star: true} : {})
      }))
    };
  }
  const optPayload = () => ({
    min_cut: num('minCut', 2), cut_lets: $('cutLets').checked,
    quality: $('quality').value,
    stats: $('stats').checked, stats_hold: num('statsHold', 1),
    highlights: $('hl').checked, hl_lead: num('hlLead', 1.5),
    hl_tail: num('hlTail', 2.5), hl_reel: $('hlReel').checked
  });

  /* ───────────────────────── ⟦影片¦Video⟧ */
  $('pick').addEventListener('click', async () => {
    $('pick').disabled = true;
    try {
      const r = await fetch('/pick-video', {method: 'POST'});
      const d = await r.json();
      if (d.cancelled || !d.path) return;
      srcPath = d.path; srcName = d.name; outPath = d.defaultOut;
      outName = defName = d.defaultName || ''; outDir = d.outDir || '';
      $('srcname').textContent = d.name;
      $('srcname').title = d.path;
      $('outPath').textContent = '\u200E' + d.defaultOut + '\u200E';
      if (d.info) {
        if (d.info.fps) $('fps').value = Math.round(d.info.fps * 100) / 100;
        $('srcname').title = `${d.path}\n${d.info.w}×${d.info.h} · ${d.info.fps}fps · ${d.info.codec}`;
      }
      mountVideo();
      updateGo();
      refresh();
    } catch (e) {
      banner('⟦讀取影片失敗：¦Could not load the video: ⟧' + e.message);
    } finally { $('pick').disabled = false; }
  });

  function mountVideo() {
    if (video) { video.pause(); video.remove(); }
    video = document.createElement('video');
    video.src = '/video?t=' + Date.now();
    video.preload = 'auto'; video.playsInline = true;
    emptyEl.style.display = 'none';
    screenEl.appendChild(video);
    video.addEventListener('loadedmetadata', () => {
      $('scrub').max = video.duration || 0; tick();
    });
    video.addEventListener('timeupdate', tick);
    video.addEventListener('seeked', tick);
    video.addEventListener('error', () => banner('⟦影片無法播放，可能是瀏覽器不支援這個編碼。¦This video will not play; the browser may not support its codec.⟧'));
    pumpFrames();
  }

  function pumpFrames() {
    if (!video || !video.requestVideoFrameCallback) return;
    video.requestVideoFrameCallback((now, meta) => {
      mediaTime = meta.mediaTime; tick(); pumpFrames();
    });
  }
  function now() {
    if (!video) return 0;
    const t = (video.requestVideoFrameCallback && !video.seeking) ? mediaTime : video.currentTime;
    return isFinite(t) ? t : video.currentTime;
  }
  function tick() {
    if (!video) return;
    const t = now();
    $('tc').textContent = fmt(t);
    $('frameno').textContent = 'frame ' + frameOf(t);
    if (document.activeElement !== $('scrub')) $('scrub').value = t;
  }
  $('scrub').addEventListener('input', e => { if (video) video.currentTime = +e.target.value; });

  function seekBy(sec) {
    if (!video) return;
    video.pause();
    const t = Math.max(0, Math.min(video.duration || 0, now() + sec));
    video.currentTime = Math.round(t * fps()) / fps();
  }
  function setRate(r) {
    if (video) video.playbackRate = r;
    [...$('speed').children].forEach(b => b.setAttribute('aria-pressed', String(+b.dataset.r === r)));
  }
  $('speed').addEventListener('click', e => {
    const b = e.target.closest('button'); if (b) setRate(+b.dataset.r);
  });

  /* ───────────────────────── ⟦事件¦Events⟧ */
  function add(type, winner) {
    if (!video) return;
    const t = Math.round(now() * fps()) / fps();
    events.push(winner === undefined ? {t, type} : {t, type, winner});
    events.sort((a,b) => a.t - b.t);
    refresh();
  }
  function undo() {
    if (!events.length) return;
    let idx = 0;
    for (let i = 1; i < events.length; i++) if (events[i].t >= events[idx].t) idx = i;
    events.splice(idx, 1); refresh();
  }

  /* ───────────────────────── ⟦向¦Ask⟧ Python ⟦要計分結果¦for the score⟧ */
  let seq = 0, timer = null;
  function refresh() {
    clearTimeout(timer);
    timer = setTimeout(doRefresh, 50);
  }
  async function doRefresh() {
    const mine = ++seq;
    $('cap').disabled = deuce() !== 'capped';
    try {
      const r = await fetch('/fold', {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({doc: docPayload(), opt: optPayload()})
      });
      const st = await r.json();
      if (mine !== seq) return;               // ⟦過期回應直接丟掉¦drop stale responses⟧
      paint(st);
      banner(null);
    } catch (e) {
      banner('⟦連不到本機服務，請確認終端機視窗還開著。¦Cannot reach the local service. Is the terminal window still open?⟧');
    }
  }

  /* ───────────────────────── ⟦畫面¦Painting⟧ */
  function paint(st) {
    const nm = names(), cur = st.cur;
    $('whoA').textContent = nm[0]; $('whoB').textContent = nm[1];
    $('ptsA').textContent = cur.a;  $('ptsB').textContent = cur.b;
    $('gmA').textContent = cur.gA;  $('gmB').textContent = cur.gB;
    $('gameNo').textContent = cur.gameNo;
    $('ruleNote').textContent = deuce() === 'capped' ? ` · ⟦封頂¦cap⟧ ${capVal()}` : '';
    $('expServer').textContent = nm[cur.server];
    $('cardA').classList.toggle('serving', cur.server === 0);
    $('cardB').classList.toggle('serving', cur.server === 1);

    const stream = $('stream');
    $('evcount').textContent = events.length;
    if (!events.length) {
      stream.innerHTML = '<div class="streamempty">⟦還沒有事件。<br>播放影片，在發球觸拍的瞬間按¦No events yet.<br>Play the video and press⟧ <b style="color:var(--ink)">S</b>⟦，得分時按¦ the moment the ball leaves the bat on a serve, then⟧ <b style="color:var(--ink)">A</b> ⟦或¦or⟧ <b style="color:var(--ink)">B</b>⟦。¦ when the point is won.⟧</div>';
    } else {
      let prevServe = false, html = '';
      events.forEach((e, i) => {
        const s = st.snaps[i];
        let label, cls;
        if (e.type === 'serve') { cls = 'serve'; label = prevServe ? '⟦發球 · 重發' : '發球¦Serve · let' : 'Serve⟧'; }
        else if (e.type === 'game') { cls = 'game'; label = '⟦換局¦New game⟧'; }
        else { cls = 'point'; label =⟦¦ 'Point ' +⟧ nm[e.winner === 'A' ? 0 : 1]⟦ + ' 得分'¦⟧; }
        prevServe = e.type === 'serve';
        const sc = s ? (s.won ? `<em>${s.gA}–${s.gB} ⟦局¦games⟧</em>` : `${s.a}–${s.b}`) : '';
        html += `<div class="ev ${cls}" data-i="${i}">
          <time>${fmt(e.t)}</time>
          <span class="lbl"><i class="dot"></i><span class="tx">${esc(label)}</span></span>
          <span class="sc">${s && s.won ? `${s.a}–${s.b}` : ''}</span>
          <span class="sc">${sc}</span>
          ${e.type === 'point' ? `<button class="star${e.star ? ' on' : ''}" data-star="${i}" title="⟦精彩好球（H）¦Highlight (H)⟧">★</button>` : '<span></span>'}
          <button class="kill" data-kill="${i}" title="⟦刪除¦Delete⟧">×</button>
        </div>`;
      });
      stream.innerHTML = html;
      stream.scrollTop = stream.scrollHeight;
    }

    const c = st.cuts || {};
    $('cutN').textContent = c.n || 0;
    $('cutT').textContent = (c.seconds || 0).toFixed(1) + 's';
    $('outT').textContent = (c.outSeconds || 0).toFixed(1) + 's'
      + (c.pct ? `⟦　壓縮¦ ·⟧ ${c.pct}%⟦¦ shorter⟧` : '');
    paintStats(st);
    paintHighlights(st);
    updateGo(st.ok);
  }

  /* ───────────────────────── ⟦數據統計看板：先在介面上看到數字，不必等渲染完¦Stats board: see the numbers in the interface without rendering first⟧ */
  const esc = s => String(s).replace(/[&<>"]/g, c =>
    ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

  function paintHighlights(st) {
    const on = $('hl').checked, hl = st.highlights || [];
    $('hlInfo').hidden = !on;
    if (!on) return;
    $('hlInfo').classList.toggle('warn', !hl.length);
    if (!hl.length) { $('hlInfo').textContent = '⟦⚠ 還沒有任何一分標星號，這次不會產出精彩片段——按 H 標記¦! No rally starred yet, so no clips will be made. Press H to star one.⟧'; return; }
    const secs = hl.reduce((a, h) => a + (h.end - h.start), 0);
    const reel = $('hlReel').checked && hl.length >= 2 ? ' ⟦＋合輯¦+ reel⟧' : '';
    $('hlInfo').textContent = `${hl.length} ⟦段 · 共¦clips ·⟧ ${secs.toFixed(1)}s${reel}`;
  }

  function paintStats(st) {
    const on = $('stats').checked, s = st.stats;
    $('statbox').hidden = !on || !s;
    if (!on || !s) return;
    const nm = names(), L = {"games": "⟦局數¦Games⟧", "l1": "⟦總得分數¦Points won⟧", "l2": "⟦發球得分率¦Service win⟧", "l3": "⟦最多連續¦Longest streak⟧", "dash": "–", "none": "—"};
    const win = (c, v) => `<td class="${c ? 'win' : ''}">${v}</td>`;

    $('sbResult').textContent = s.gamesWon[0] + '\u2013' + s.gamesWon[1];

    let h = '<tr><th class="nm"></th><th>' + L.games + '</th>' +
            s.games.map(g => '<th>G' + g.no + '</th>').join('') + '</tr>';
    [0, 1].forEach(i => {
      h += '<tr><td class="nm">' + esc(nm[i]) + '</td>' +
           win(s.gamesWon[i] > s.gamesWon[1 - i], s.gamesWon[i]) +
           s.games.map(g => win(g.winner === i,
                                (i ? g.b : g.a) === null ? L.dash : (i ? g.b : g.a))).join('') +
           '</tr>';
    });
    $('sbGames').innerHTML = h;

    const pct = i => s.serveRate[i] === null ? L.none
                     : Math.round(s.serveRate[i] * 100) + '%';
    const rows = [
      [L.l1, String(s.points[0]), String(s.points[1]), '', ''],
      [L.l2, pct(0), pct(1),
       s.served[0] ? s.servedWon[0] + '/' + s.served[0] : '',
       s.served[1] ? s.servedWon[1] + '/' + s.served[1] : ''],
      [L.l3, String(s.streak[0]), String(s.streak[1]), '', '']
    ];
    const num = v => v === L.none ? -1 : parseFloat(v);
    $('sbInd').innerHTML =
      '<tr><th class="nm"></th><th>' + esc(nm[0]) + '</th><th>' + esc(nm[1]) + '</th></tr>' +
      rows.map(r => {
        const a = num(r[1]), b = num(r[2]);
        return '<tr><td class="nm">' + r[0] + '</td>' +
          win(a > b, r[1] + (r[3] ? ' <span class="sub">' + r[3] + '</span>' : '')) +
          win(b > a, r[2] + (r[4] ? ' <span class="sub">' + r[4] + '</span>' : '')) +
          '</tr>';
      }).join('');
  }

  function updateGo(planOK) {
    const running = polling !== null;
    const ok = !!srcPath && ffmpegOK && events.length > 0 && planOK !== false;
    $('go').disabled = running || !ok;
    if (!ffmpegOK && srcPath) $('go').textContent = '⟦找不到 ffmpeg¦ffmpeg not found⟧';
    else $('go').textContent = running ? '⟦製作中¦Rendering⟧…' : '⟦製作成片¦Render video⟧';
  }

  function banner(msg) {
    const n = $('note');
    if (!msg) { n.hidden = true; return; }
    n.hidden = false; n.textContent = msg;
  }

  $('stream').addEventListener('click', e => {
    const st = e.target.closest('[data-star]');
    if (st) {
      const j = +st.dataset.star;
      events[j].star = !events[j].star;
      refresh();
      return;
    }
    const k = e.target.closest('[data-kill]');
    if (k) { events.splice(+k.dataset.kill, 1); refresh(); return; }
    const row = e.target.closest('.ev');
    if (row && video) { video.pause(); video.currentTime = events[+row.dataset.i].t; }
  });

  function paintAccent() {
    document.documentElement.style.setProperty('--score', $('accent').value);
  }
  $('accent').addEventListener('input', paintAccent);
  $('accentReset').addEventListener('click', () => {
    $('accent').value = '#FF7A18'; paintAccent();
  });

  ['nameA','nameB','firstServer','target','fps','tailPad','leadPad','minCut',
   'deuce','cap','sgA','sgB','spA','spB','scope','cutLets','stats','statsHold','hl','hlLead','hlTail','hlReel']
    .forEach(id => $(id).addEventListener('input', refresh));

  function starLatest() {
    const t = video ? video.currentTime : 0;
    let j = -1;
    events.forEach((e, i) => { if (e.type === 'point' && e.t <= t + 0.05) j = i; });
    if (j < 0) { banner('⟦播放位置前面還沒有得分可以標記。¦No point tagged at or before the playhead yet.⟧'); return; }
    events[j].star = !events[j].star;
    banner('');
    refresh();
  }

  /* ───────────────────────── ⟦鍵盤¦Keyboard⟧ */
  addEventListener('keydown', e => {
    if (!$('nameDlg').hidden) {               // ⟦檔名視窗開著：標記快捷鍵全部停用¦name dialog open: tagging hotkeys are off⟧
      if (e.key === 'Escape') { closeNameDlg(); e.preventDefault(); }
      return;
    }
    const el = document.activeElement;
    if (el && /^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName)) return;
    if (e.metaKey || e.ctrlKey) return;
    const step = e.altKey ? 5 : e.shiftKey ? 1 : 1 / fps();
    switch (e.key) {
      case ' ':          if (video) video.paused ? video.play() : video.pause(); break;
      case 'ArrowLeft':  seekBy(-step); break;
      case 'ArrowRight': seekBy(step); break;
      case 's': case 'S': add('serve'); break;
      case 'a': case 'A': add('point', 'A'); break;
      case 'b': case 'B': add('point', 'B'); break;
      case 'n': case 'N': add('game'); break;
      case 'h': case 'H': starLatest(); break;
      case 'z': case 'Z': undo(); break;
      case '1': setRate(0.5); break;
      case '2': setRate(1); break;
      case '3': setRate(1.5); break;
      case '4': setRate(2); break;
      default: return;
    }
    e.preventDefault();
  });

#@zh
  /* ───────────────────────── 渲染 */
  /* ───────────────────────── 輸出檔名：按下製作後先確認檔名，預設帶入 <影片名>.cut.mp4，可以直接改。
     檔名規則由 Python 驗證（/out-name），介面只負責顯示結果。 */
#@en
  /* ───────────────────────── Rendering */
  /* ───────────────────────── Output file name: pressing render asks for the name first, prefilled with
     <video>.cut.mp4 and editable. The rules are checked in Python (/out-name);
     the UI only shows the verdict. */
#@end
  const NT = {
    start: '⟦開始製作¦Start render⟧', over: '⟦覆蓋並製作¦Overwrite and render⟧',
    will: n => '⟦將存成¦Will be saved as⟧ ' + n,
    clips: s => '⟦；精彩片段會是¦; highlight clips will be⟧ ' + s + '-1.mp4⟦、¦, ⟧' + s + '-2.mp4…',
    exists: n => '⚠ ' + n + ' ⟦已經存在，製作後會被覆蓋。¦already exists and will be overwritten.⟧',
    offline: '⟦連不到本機服務，請確認終端機視窗還開著。¦Cannot reach the local service. Is the terminal window still open?⟧'
  };
  let nameSeq = 0, nameTimer = null, nameBusy = false, warnedFor = '';   // ⟦已經對這個檔名顯示過「會覆蓋」的警告¦the overwrite warning has been shown for this name⟧

  async function checkName(name) {
    const r = await fetch('/out-name', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({name})
    });
    return r.json();
  }
  function paintName(d) {
    const m = $('nameMsg');
    m.className = 'msg' + (d.error ? ' bad' : d.exists ? ' warn' : '');
    $('nameOK').disabled = !!d.error;
    $('nameOK').textContent = d.exists && !d.error ? NT.over : NT.start;
    if (d.error) { m.textContent = d.error; return; }
    if (d.exists) { warnedFor = d.name; m.textContent = NT.exists(d.name); return; }
    m.textContent = NT.will(d.name) +
      ($('hl').checked ? NT.clips(d.name.replace(/\.mp4$/i, '')) : '');
  }
  function queueNameCheck() {
    clearTimeout(nameTimer);
    nameTimer = setTimeout(async () => {
      const mine = ++nameSeq;
      try {
        const d = await checkName($('outName').value);
        if (mine === nameSeq && !$('nameDlg').hidden) paintName(d);
      } catch (e) { /* confirmName reports it */ }
    }, 120);
  }
  function openNameDlg() {
    const el = $('outName');
    el.value = outName || defName;
    $('nameDir').textContent = outDir;
    $('nameMsg').textContent = ''; $('nameMsg').className = 'msg';
    $('nameOK').disabled = false; $('nameOK').textContent = NT.start;
    warnedFor = '';
    $('nameDlg').hidden = false;
    el.focus();
    el.setSelectionRange(0, /\.mp4$/i.test(el.value) ? el.value.length - 4 : el.value.length);
    queueNameCheck();
  }
  function closeNameDlg() {
    clearTimeout(nameTimer); nameSeq++;
    $('nameDlg').hidden = true;
    $('go').focus();
  }
  async function confirmName() {
    if (nameBusy) return;
    nameBusy = true;
    clearTimeout(nameTimer); nameSeq++;
    let d;
    try { d = await checkName($('outName').value); }
    catch (e) { d = {error: NT.offline, offline: true}; }
    finally { nameBusy = false; }
    if (d.error) { paintName(d); if (d.offline) $('nameOK').disabled = false; $('outName').focus(); return; }
    if (d.exists && warnedFor !== d.name) {   // ⟦還沒看過覆蓋警告就按了確認：先顯示，再按一次才開始¦confirmed before the overwrite warning was seen: show it, start on the next press⟧
      $('outName').value = d.name; paintName(d); return;
    }
    $('nameDlg').hidden = true;
    startRender(d.name);
  }
  $('outName').addEventListener('input', queueNameCheck);
  $('outName').addEventListener('keydown', e => {
    if (e.key !== 'Enter' || e.isComposing || e.keyCode === 229) return;   // ⟦輸入法選字時的 Enter 不算¦Enter that confirms an IME candidate does not count⟧
    e.preventDefault(); confirmName();
  });
  $('nameOK').addEventListener('click', confirmName);
  $('nameCancel').addEventListener('click', closeNameDlg);
  $('nameReset').addEventListener('click', () => {
    const el = $('outName');
    el.value = defName; el.focus();
    el.setSelectionRange(0, /\.mp4$/i.test(defName) ? defName.length - 4 : defName.length);
    queueNameCheck();
  });
  $('nameDlg').addEventListener('mousedown', e => { if (e.target === $('nameDlg')) closeNameDlg(); });

  $('go').addEventListener('click', () => { if (!$('go').disabled) openNameDlg(); });

  async function startRender(name) {
    $('go').disabled = true;
    $('plog').hidden = true; $('plog').classList.remove('bad');
    $('bar').classList.remove('done','bad');
    $('progWrap').hidden = false;
    setBar(0, '⟦啟動¦starting⟧ ffmpeg…');
    try {
      const r = await fetch('/render', {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({doc: docPayload(), opt: optPayload(), outName: name})
      });
      const d = await r.json();
      if (d.error) { fail(d.error); return; }
      if (d.notes && d.notes.length) {
        $('plog').hidden = false; $('plog').textContent = d.notes.join('\n');
      }
      if (d.out) {
        outPath = d.out; outName = d.outName || name;
        $('outPath').textContent = '\u200E' + d.out + '\u200E';
      }
      startPolling();
    } catch (e) { fail(e.message); }
  }

  function setBar(pct, right) {
    $('bar').querySelector('i').style.width = Math.max(0, Math.min(100, pct)) + '%';
    $('pctTxt').textContent = pct.toFixed(0) + '%';
    $('etaTxt').textContent = right || '';
  }
  function fail(msg) {
    $('bar').classList.add('bad');
    $('plog').hidden = false; $('plog').classList.add('bad');
    $('plog').textContent = msg;
    polling = null; updateGo();
  }

  function startPolling() {
    polling = setInterval(async () => {
      try {
        const s = await (await fetch('/render/status')).json();
        if (s.state === 'running') {
          setBar(s.pct, (s.stages > 1 ? s.message + ' · ' : '') +
                        (s.eta != null ? '⟦剩約 ¦~⟧' + mmss(s.eta) ⟦¦+ ' left' ⟧: '') +
                        (s.speed ? ' · ' + s.speed : ''));
          updateGo();
        } else {
          clearInterval(polling); polling = null;
          if (s.state === 'done') {
            setBar(100,⟦ '耗時 ' +¦⟧ mmss(s.elapsed)⟦¦ + ' elapsed'⟧);
            $('bar').classList.add('done');
            $('plog').hidden = false;
            const warn = (s.log || []).filter(l => /^[⚠!]/.test(l));
            $('plog').textContent = [...warn, ...(s.outputs || [s.out])].join('\n');
          } else if (s.state === 'cancelled') {
            setBar(s.pct, '⟦已取消¦cancelled⟧');
          } else {
            fail((s.message || '⟦渲染失敗¦Render failed⟧') + '\n' + (s.log || []).join('\n'));
          }
          updateGo();
        }
      } catch (e) {
        clearInterval(polling); polling = null;
        fail('⟦失去與本機服務的連線。¦Lost the connection to the local service.⟧');
      }
    }, 400);
    updateGo();
  }

  /* ───────────────────────── ⟦存讀¦Save and load⟧ */
  $('save').addEventListener('click', async () => {
    const doc = docPayload();
    try {                       // ⟦讓匯出的 JSON 也帶上剪點，跟 V1.22 格式一致¦include the cut list in the export too, matching the V1.22 format⟧
      const st = await (await fetch('/fold', {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({doc, opt: optPayload()})
      })).json();
      if (st.cutList) doc.cuts = st.cutList;
    } catch (e) { /* ⟦拿不到就不帶，不影響主要資料¦if it fails, leave it out; the main data is unaffected⟧ */ }
    const url = URL.createObjectURL(new Blob([JSON.stringify(doc, null, 2)], {type:'application/json'}));
    const a = document.createElement('a');
    a.href = url;
    a.download = (srcName.replace(/\.[^.]+$/, '') || 'match') + '.tags.json';
    a.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });

  $('load').addEventListener('change', e => {
    const f = e.target.files[0]; if (!f) return;
    const r = new FileReader();
    r.onload = () => {
      try {
        const d = JSON.parse(r.result);
        events = (d.events || []).map(x => ({
          t: x.t, type: x.type,
          ...(x.winner === undefined ? {} : {winner: x.winner}),
          ...(x.star ? {star: true} : {})
        })).sort((a,b) => a.t - b.t);
        if (d.fps) $('fps').value = d.fps;
        if (d.players) { $('nameA').value = d.players.A; $('nameB').value = d.players.B; }
        if (d.firstServer) $('firstServer').value = d.firstServer === 'B' ? '1' : '0';
        if (d.pads) { $('tailPad').value = d.pads.tail; $('leadPad').value = d.pads.lead; }

        const F = d.format || {};
        $('target').value = F.pointsPerGame || d.pointsPerGame || 11;
        $('deuce').value  = F.deuce || 'standard';
        $('cap').value    = F.cap || (+$('target').value + 1);
        const S = d.start || {}, g = S.games || {}, p = S.points || {};
        $('sgA').value = g.A || 0; $('sgB').value = g.B || 0;
        $('spA').value = p.A || 0; $('spB').value = p.B || 0;
        $('scope').value = S.handicapScope || 'every';
        $('accent').value = (d.scoreboard || {}).accent || '#FF7A18';
        const SB = d.stats || {};
        $('stats').checked = !!SB.enabled;
        if (SB.hold) $('statsHold').value = SB.hold;
        const HL = d.highlights || {};
        $('hl').checked = !!HL.enabled;
        $('hlReel').checked = HL.reel !== false;
        if (HL.lead != null) $('hlLead').value = HL.lead;
        if (HL.tail != null) $('hlTail').value = HL.tail;
        const RQ = (d.render || {}).quality;
        if (['fast', 'high', 'max'].includes(RQ)) $('quality').value = RQ;
        paintAccent();
        refresh();
      } catch (err) {
        banner('⟦讀不到這個檔案的標記資料，請確認是本工具匯出的 JSON。¦No usable tag data in that file. Is it a JSON exported by this tool?⟧');
      }
    };
    r.readAsText(f);
    e.target.value = '';
  });

#@zh
  /* ───────────────────────── 起始：接回已載入的狀態（重新整理也不會掉） */
#@en
  /* ───────────────────────── Startup: pick the loaded state back up, so a
     browser refresh does not lose anything */
#@end
  (async () => {
    try {
      const s = await (await fetch('/state')).json();
      ffmpegOK = !!s.ffmpeg;
      if (s.video) {
        srcPath = s.video; srcName = s.videoName;
        $('srcname').textContent = s.videoName;
        $('srcname').title = s.video;
        outPath = s.defaultOut || '';
        outName = defName = s.defaultName || ''; outDir = s.outDir || '';
        $('outPath').textContent = outPath ? '\u200E' + outPath + '\u200E' : '—';
        mountVideo();
      }
      if (!s.ffmpeg) banner('⟦找不到 ffmpeg，可以標記與匯出 JSON，但無法產出成片。¦ffmpeg not found. Tagging and JSON export still work, but rendering does not.⟧');
      if (s.job && s.job.state === 'running') { $('progWrap').hidden = false; startPolling(); }
    } catch (e) { /* ⟦服務還沒起來就算了¦service not up yet, never mind⟧ */ }
    refresh();
  })();
})();
</script>
"""

# ─────────────────────────────────────────── HTTP ⟦伺服器¦server⟧

def guess_type(path):
    t, _ = mimetypes.guess_type(path)
    if not t:
        ext = os.path.splitext(path)[1].lower()
        t = {".mov": "video/quicktime", ".mp4": "video/mp4",
             ".m4v": "video/x-m4v", ".mkv": "video/x-matroska"}.get(ext, "video/mp4")
    return t


class Handler(BaseHTTPRequestHandler):
    server_version = f"ttcut/{VERSION}"

    def log_message(self, *a):
        pass                                    # ⟦別把每個 range 請求都印出來洗版¦do not spam the console with every range request⟧

    # ── ⟦小工具¦Helpers⟧
    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self._write(body)

    def _write(self, data):
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass                                # ⟦瀏覽器中斷 range 請求是常態¦browsers abort range requests all the time⟧

    def _body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    # ── ⟦路由¦Routes⟧
    def do_GET(self):
        p = urlparse(self.path).path
        if p in ("/", "/index.html"):
            return self._html()
        if p == "/video":
            return self._video()
        if p == "/state":
            with STATE_LOCK:
                v = STATE["video"]
                job = STATE["job"]
            return self._json(dict(
                video=v, videoName=os.path.basename(v) if v else None,
                defaultOut=default_out(v) if v else None,
                defaultName=os.path.basename(default_out(v)) if v else None,
                outDir=os.path.dirname(default_out(v)) if v else None,
                ffmpeg=STATE["ffmpeg"],
                job=job.snapshot() if job else None))
        if p == "/render/status":
            with STATE_LOCK:
                job = STATE["job"]
            return self._json(job.snapshot() if job else dict(state="idle"))
        self.send_error(404)

    def _same_origin(self):
#@zh
        """擋掉別的網頁對這個本機服務發請求（例如偷偷叫出檔案對話框）。
        同源的 fetch 一定會帶 Origin，所以「有帶但對不上」就拒絕。"""
#@en
        """Block other web pages from poking this local service (for instance to
        pop up the file dialog). A same-origin fetch always sends Origin, so
        "present but mismatched" is refused."""
#@end
        o = self.headers.get("Origin")
        if o is None:
            return True
        host = self.headers.get("Host", "")
        return o in (f"http://{host}", f"https://{host}")

    def do_POST(self):
        p = urlparse(self.path).path
        if not self._same_origin():
            return self._json(dict(error="cross-origin request rejected"), 403)
        try:
            if p == "/fold":
                return self._fold()
            if p == "/pick-video":
                return self._pick()
            if p == "/out-name":
                return self._out_name()
            if p == "/render":
                return self._render()
            if p == "/render/cancel":
                return self._cancel()
        except Exception as ex:
            return self._json(dict(error=f"{type(ex).__name__}: {ex}"), 500)
        self.send_error(404)

    # ── ⟦首頁¦Index page⟧
    def _html(self):
        body = HTML.replace("__VERSION__", VERSION).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self._write(body)

#@zh
    # ── 影片串流（必須支援 Range，否則滑桿拖不動、Safari 可能不播）
#@en
    # ── Video streaming (Range support is required, or scrubbing breaks and
    # Safari may refuse to play at all)
#@end
    def _video(self):
        with STATE_LOCK:
            path = STATE["video"]
        if not path or not os.path.isfile(path):
            return self.send_error(404, "no video loaded")
        size = os.path.getsize(path)
        ctype = guess_type(path)
        rng = self.headers.get("Range")

        start, end = 0, size - 1
        partial = False
        if rng:
            m = re.match(r"bytes=(\d*)-(\d*)", rng.strip())
            if m:
                s, e = m.group(1), m.group(2)
                if s:
                    start = int(s)
                    end = int(e) if e else size - 1
                elif e:                          # bytes=-N ⟦取尾端 N 位元組¦means the last N bytes⟧
                    start = max(0, size - int(e))
                if start >= size:
                    self.send_response(416)
                    self.send_header("Content-Range", f"bytes */{size}")
                    self.end_headers()
                    return
                end = min(end, size - 1)
                partial = True

        length = end - start + 1
        self.send_response(206 if partial else 200)
        self.send_header("Content-Type", ctype)
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Length", str(length))
        if partial:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

        try:
            with open(path, "rb") as f:
                f.seek(start)
                left = length
                while left > 0:
                    chunk = f.read(min(256 * 1024, left))
                    if not chunk:
                        break
                    self.wfile.write(chunk)
                    left -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass

    # ── ⟦計分（唯一權威）¦Scoring (single source of truth)⟧
    def _fold(self):
        req = self._body()
        doc = req.get("doc") or {}
        opt = req.get("opt") or {}
        pl = plan(doc, opt)
        sc = pl["scoring"]
        res = dict(cur=sc["cur"], snaps=sc["snaps"], ok=pl["ok"], reason=pl["reason"],
                   stats=pl["stats"], statsOn=pl["stats_on"], hold=pl["hold"],
                   highlights=pl["highlights"], hlOn=pl["hl_on"])
        if pl["ok"]:
            span, total = pl["span"], pl["total"]
            res["cuts"] = dict(
                n=len(pl["cuts"]),
                seconds=round(span - total, 1),
                dropped=len(pl["dropped"]),
                outSeconds=round(total, 1),
                pct=round((span - total) / span * 100) if span > 0 else 0)
            res["cutList"] = [{"from": round(f, 3), "to": round(t, 3)}
                              for f, t, _ in pl["cuts"]]
        else:
            res["cuts"] = dict(n=0, seconds=0.0, dropped=0, outSeconds=0.0, pct=0)
        return self._json(res)

    # ── ⟦原生檔案對話框¦Native file dialog⟧
    def _pick(self):
        p = native_pick_video()
        if not p:
            return self._json(dict(cancelled=True))
        with STATE_LOCK:
            STATE["video"] = p
        info = probe(p, STATE["ffprobe"])
        return self._json(dict(
            path=p, name=os.path.basename(p),
            info=dict(w=info["w"], h=info["h"], fps=round(info["fps"], 2),
                      codec=info["codec"], duration=info["duration"],
                      bitrate=info["bitrate"]) if info else None,
            defaultOut=default_out(p),
            defaultName=os.path.basename(default_out(p)),
            outDir=os.path.dirname(default_out(p))))

    # ── ⟦渲染¦Render⟧
    def _render(self):
        with STATE_LOCK:
            job = STATE["job"]
            video = STATE["video"]
            ffmpeg = STATE["ffmpeg"]
        if job and job.state == "running":
            return self._json(dict(error="⟦已經有一個渲染在進行中。¦A render is already running.⟧"), 409)
        if not video:
            return self._json(dict(error="⟦還沒有載入影片。¦No video loaded yet.⟧"), 400)
        if not ffmpeg:
            return self._json(dict(error="⟦找不到 ffmpeg，無法渲染。¦ffmpeg not found, cannot render.⟧"), 400)

        req = self._body()
        doc = req.get("doc") or {}
        opt = req.get("opt") or {}
        if req.get("outName") is not None:       # ⟦介面給的是檔名，存在來源影片旁邊¦the UI sends a file name; it goes next to the source⟧
            name, err = clean_out_name(req.get("outName"))
            if err:
                return self._json(dict(error=err), 400)
            out = os.path.join(os.path.dirname(os.path.abspath(video)), name)
        else:
            out = os.path.abspath(req.get("out") or default_out(video))
        err = out_clash(video, out)
        if err:
            return self._json(dict(error=err), 400)

        pl = plan(doc, opt)
        if not pl["ok"]:
            return self._json(dict(error=pl["reason"]), 400)

#@zh
        # 順手把標記存一份在成片旁邊，之後要重渲染或改參數都還原得回來
#@en
        # Drop a copy of the tags next to the output, so a re-render or a
        # parameter change can always be reproduced
#@end
        try:
            with open(os.path.splitext(out)[0] + ".tags.json", "w",
                      encoding="utf-8") as f:
                json.dump(doc, f, ensure_ascii=False, indent=2)
        except Exception:
            pass

        logs = []
        stages, workdir, _ = build_render(doc, pl, video, out, opt, ffmpeg,
                                          STATE["ffprobe"], log=logs.append,
                                          progress=True)
        new = Job(out, stages)
        new.log = logs
        with STATE_LOCK:
            STATE["job"] = new
        threading.Thread(target=run_job, args=(new, workdir),
                         daemon=True).start()
        return self._json(dict(ok=True, out=out, outName=os.path.basename(out),
                               total=round(pl["total"], 1),
                               outputs=[s["out"] for s in stages],
                               summary=summary_lines(pl, opt, video), notes=logs))

#@zh
    # ── 輸出檔名：介面在使用者打字時問這裡，驗證規則只留 Python 這一份
#@en
    # ── Output file name: the UI asks here as the user types, so the rules
    # live in Python only
#@end
    def _out_name(self):
        with STATE_LOCK:
            video = STATE["video"]
        if not video:
            return self._json(dict(ok=False, error="⟦還沒有載入影片。¦No video loaded yet.⟧"))
        name, err = clean_out_name(self._body().get("name"))
        if not err:
            out = os.path.join(os.path.dirname(os.path.abspath(video)), name)
            err = out_clash(video, out)
        if err:
            return self._json(dict(ok=False, error=err))
        return self._json(dict(ok=True, name=name, out=out,
                               dir=os.path.dirname(out),
                               exists=os.path.exists(out)))

    def _cancel(self):
        with STATE_LOCK:
            job = STATE["job"]
        if job and job.state == "running" and job.proc:
            job.state = "cancelled"
            try:
                job.proc.terminate()
            except Exception:
                pass
        return self._json(dict(ok=True))


def default_out(video):
    return os.path.join(os.path.dirname(os.path.abspath(video)),
                        os.path.splitext(os.path.basename(video))[0] + ".cut.mp4")


#@zh
# 輸出檔名：使用者可以在開始製作前自己改，所以要先驗過才交給 ffmpeg
#@en
# Output file name: the user can change it before rendering, so it is
# validated here before it ever reaches ffmpeg
#@end
_BAD_NAME = re.compile(r'[\\/:*?"<>|\x00-\x1f]')
_WIN_RESERVED = {"CON", "PRN", "AUX", "NUL",
                 *("COM%d" % i for i in range(1, 10)),
                 *("LPT%d" % i for i in range(1, 10))}


def clean_out_name(name):
    """⟦整理使用者輸入的輸出檔名。回傳 (檔名¦Tidy a user-typed output file name. Returns (name⟧, None) ⟦或¦or⟧ (None, ⟦錯誤訊息)。¦error).⟧

#@zh
    只收檔名、不收路徑：成片一律存在來源影片旁邊。沒打 .mp4 會自動補上。"""
#@en
    A file name only, never a path: the film always goes next to the source
    video. A missing .mp4 is added."""
#@end
    name = str(name or "").strip()
    if not name:
        return None, "⟦檔名不能空白。¦The file name cannot be empty.⟧"
    if _BAD_NAME.search(name):
        return None, '⟦檔名不能包含¦The file name cannot contain⟧ \\ / : * ? " < > |⟦ 這些字元。¦⟧'
    if name.lower().endswith(".mp4"):
        name = name[:-4]
    stem = name.rstrip(". ")                 # Windows ⟦不接受結尾的點或空白¦rejects a trailing dot or space⟧
    if not stem:
        return None, "⟦檔名不能空白。¦The file name cannot be empty.⟧"
    if stem.startswith("-"):                 # ffmpeg ⟦會把它當成參數¦would read it as an option⟧
        return None, ⟦"檔名不能用「-」開頭。¦'The file name cannot start with "-⟧"⟦¦.'⟧
    if stem.split(".")[0].strip().upper() in _WIN_RESERVED:
        return None, ⟦"「%s」是¦'"%s" is a reserved name on⟧ Windows⟦ 的保留名稱，請換一個檔名。"¦. Pick another name.'⟧ % stem.split(".")[0].strip()
    if len((stem + "-highlights.mp4").encode("utf-8")) > 240:
        return None, "⟦檔名太長了，請縮短一些。¦That file name is too long.⟧"
    return stem + ".mp4", None


def same_path(a, b):
    try:
        if os.path.exists(a) and os.path.exists(b):
            return os.path.samefile(a, b)
    except OSError:
        pass
    return (os.path.normcase(os.path.abspath(a))
            == os.path.normcase(os.path.abspath(b)))


def out_clash(video, out):
#@zh
    """輸出檔（含精彩片段與合輯）會不會蓋掉來源影片。會的話回傳錯誤訊息。
#@en
    """Would the output (clips and reel included) overwrite the source video?
    Returns an error message if so.
#@end

#@zh
    ffmpeg 一律帶 -y，撞名就是邊讀邊覆寫，原始影片會直接毀掉。"""
#@en
    ffmpeg always runs with -y, so a clash means overwriting the file while it
    is being read: the original footage would be destroyed."""
#@end
    v, o = os.path.abspath(video), os.path.abspath(out)
    if same_path(v, o):
        return ("⟦輸出檔名不能跟來源影片相同，¦The output cannot have the same name as the source video: ⟧"
#@zh
                "否則會把原始影片蓋掉。")
#@en
                "it would overwrite the original.")
#@end
    if same_path(os.path.dirname(v), os.path.dirname(o)):
        stem = os.path.splitext(os.path.basename(o))[0]
        if re.fullmatch(re.escape(stem) + r"-(\d+|highlights)\.mp4",
                        os.path.basename(v), flags=re.I):
            return ("⟦精彩片段的檔名會跟來源影片（%s）撞名，請換一個檔名。¦A highlight clip would get the same name as the source ⟧"
                    ⟦¦"video (%s). Pick another name." ⟧% os.path.basename(v))
    return None


def free_port(preferred=8770):
    for port in (preferred, 0):
        try:
            s = socket.socket()
            s.bind(("127.0.0.1", port))
            p = s.getsockname()[1]
            s.close()
            return p
        except OSError:
            continue
    return 8770


def serve(open_browser=True, port=None, ffmpeg_hint=None):
    ff = find_ffmpeg(ffmpeg_hint)
    STATE["ffmpeg"] = ff
    if ff:
        probe_path = os.path.join(os.path.dirname(ff),
                                  "ffprobe.exe" if IS_WIN else "ffprobe")
        STATE["ffprobe"] = probe_path if os.path.isfile(probe_path) else "ffprobe"

    port = port or free_port()
    httpd = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    httpd.daemon_threads = True
    url = f"http://127.0.0.1:{port}/"

    print(f"\nttcut {VERSION}")
    print(f"⟦介面      ¦UI        ⟧{url}")
    print(f"ffmpeg    {ff or '⟦找不到——可以標記與匯出 JSON，但無法渲染¦not found -- tagging and JSON export work, rendering does not⟧'}")
    if not ff:
        print("          Mac: brew install ffmpeg")
        print("          Windows: ⟦把¦put⟧ ffmpeg.exe ⟦放在本腳本旁邊¦next to this script⟧")
    print("\⟦n只監聽¦nListening on⟧ 127.0.0.1⟦，不對外開放。按¦ only, not reachable from outside.⟧ Ctrl-C ⟦結束。¦to stop.⟧\n")

    if open_browser:
        threading.Thread(target=lambda: (time.sleep(0.6), webbrowser.open(url)),
                         daemon=True).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\⟦n結束。¦nStopped.⟧")


# ─────────────────────────────────────────── ⟦命令列渲染（與 V1.22 行為相同）¦Command-line render (same behaviour as V1.22)⟧

def cli_render(args):
    doc = json.load(open(args.tags, encoding="utf-8"))
    opt = dict(lead=args.lead, tail=args.tail, min_cut=args.min_cut,
               cut_lets=args.cut_lets, let_tail=args.let_tail,
               quality=args.quality, encoder=args.encoder, crf=args.crf,
               preset=args.preset, bitrate=args.bitrate, fps=args.fps,
               hdr=args.hdr, size=args.size, hwaccel=args.hwaccel, font=args.font,
               accent=args.accent, stats=args.stats, stats_hold=args.stats_hold,
               highlights=args.highlights, hl_lead=args.hl_lead,
               hl_tail=args.hl_tail, hl_reel=args.hl_reel)

    pl = plan(doc, opt)
    out = args.out or default_out(args.video)

    print(f"\nttcut {VERSION}")
    if not pl["ok"]:
        sys.exit(pl["reason"])
    if out_clash(args.video, out):
        sys.exit(out_clash(args.video, out))
    for line in summary_lines(pl, opt, args.video)[:5]:
        print(line)
    print()
    for line in summary_lines(pl, opt, args.video)[5:]:
        print(line)
    if pl["dropped"]:
        print(f"\⟦n略過¦nSkipped⟧ {len(pl['dropped'])} ⟦個過短剪點（留著比跳接好）¦cuts that were too short (keeping them beats a jump cut)⟧:")
        for f, t, why in pl["dropped"]:
            print(f"   {ts(f)} → {ts(t)}   {t - f:.2f}s   {why}")

    if args.dry_run:
        print("\⟦n保留片段¦nKept segments⟧:")
        for i, (s, e) in enumerate(pl["keeps"]):
            print(f"   {i + 1:2d}  {ts(s)} → {ts(e)}   {e - s:6.2f}s")
        print()
        return

    ffmpeg = find_ffmpeg(args.ffmpeg, os.path.dirname(os.path.abspath(args.video)))
    if not ffmpeg:
        sys.exit("\⟦n找不到 ffmpeg。¦nffmpeg not found.⟧\n"
                 "  Mac    : brew install ffmpeg\n"
                 "  Windows: ⟦把¦put⟧ ffmpeg.exe ⟦放到這個腳本旁邊，或用¦next to this script, or point at it with⟧ "
                 "--ffmpeg \"C:\\ffmpeg\\bin\"⟦ 指定位置¦⟧")
    ffprobe = os.path.join(os.path.dirname(ffmpeg),
                           "ffprobe.exe" if IS_WIN else "ffprobe")
    if not os.path.isfile(ffprobe):
        ffprobe = "ffprobe"
    print(f"ffmpeg    {ffmpeg}")
    print()

    stages, workdir, flt = build_render(doc, pl, args.video, out, opt,
                                        ffmpeg, ffprobe, log=print)
    for stage in stages:
        print(f"\n[{stage['label']}]")
        print(" ".join(
            (c if len(c) < 60 else f"<⟦濾鏡¦filter graph,⟧ {len(c)} ⟦字元，見¦chars, see⟧ {flt}>") for c in stage["cmd"]))
        subprocess.run(stage["cmd"], check=True, cwd=workdir)
    print(f"\⟦n完成 →¦nDone ->⟧ {out}")
    for stage in stages[1:]:
        print(f"⟦       →¦      ->⟧ {stage['out']}")


def main():
    for stream in (sys.stdout, sys.stderr):      # ⟦¦the ⟧Windows ⟦主控台預設非¦console is not⟧ UTF-8⟦¦ by default⟧
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass

    p = argparse.ArgumentParser(
#@zh
        description=f"ttcut {VERSION} — 桌球標記與剪輯。不給參數就開介面。")
#@en
        description=f"ttcut {VERSION} — table tennis tagging and cutting. "
                    f"With no arguments it opens the interface.")
#@end
    p.add_argument("-v", "--version", action="version", version=f"ttcut {VERSION}")
    p.add_argument("tags", nargs="?", help="⟦標記 JSON（省略則開介面）¦tags JSON (omit to open the interface)⟧")
    p.add_argument("video", nargs="?", help="⟦來源影片（省略則開介面）¦source video (omit to open the interface)⟧")
    p.add_argument("-o", "--out", default=None)
    p.add_argument("--lead", type=float, default=None, help="⟦發球前保留秒數（預設讀 JSON）¦seconds kept before each serve (defaults to the JSON)⟧")
    p.add_argument("--tail", type=float, default=None, help="⟦得分後保留秒數（預設讀 JSON）¦seconds kept after each point (defaults to the JSON)⟧")
    p.add_argument("--min-cut", type=float, default=DEFAULT_MIN_CUT,
                   help="⟦短於此秒數就不剪，避免無意義跳接¦cuts shorter than this are left alone, to avoid pointless jump cuts⟧")
    p.add_argument("--cut-lets", action="store_true", help="⟦重發之間的撿球也剪掉¦also cut the ball retrieval between lets⟧")
    p.add_argument("--let-tail", type=float, default=1.5, help="⟦重發後保留秒數¦seconds kept after a let⟧")

    g = p.add_argument_group("⟦畫質¦quality⟧")
    g.add_argument("--quality", choices=list(QUALITY), default=None,
                   help="fast⟦=快、high=預設、max=最好（走 ¦, high (default), max (⟧libx264 CRF⟦，慢很多）¦, much slower)⟧")
    g.add_argument("--encoder", default=None,
                   help="Mac: h264_videotoolbox / Windows: h264_nvenc, h264_qsv, "
                        "h264_amf / libx264⟦（純 CPU，最好也最慢）¦ (pure CPU, best and slowest)⟧")
    g.add_argument("--crf", type=int, default=None, help="⟦覆寫品質值，越小越好¦override the quality value; lower is better⟧")
    g.add_argument("--preset", default=None, help="libx264 ⟦的 ¦⟧preset")
    g.add_argument("--bitrate", default=None, help="⟦覆寫碼率，例如¦override the bitrate, e.g.⟧ 40M")
    g.add_argument("--fps", default="source", help="source⟦＝跟著片源，或直接給數字¦ = follow the source, or give a number⟧")
    g.add_argument("--hdr", choices=["auto", "tonemap", "keep", "ignore"], default="auto")
    g.add_argument("--size", default=None, help="⟦覆寫解析度，例如¦override the resolution, e.g.⟧ 1920x1080")
    g.add_argument("--hwaccel", default="auto",
                   help="⟦硬體解碼：auto（Mac 用 videotoolbox）¦hardware decoding: auto (videotoolbox on Mac) ⟧/ none / cuda / qsv")

    s = p.add_argument_group("⟦介面¦interface⟧")
    s.add_argument("--port", type=int, default=None, help="⟦指定連接埠¦port to listen on⟧")
    s.add_argument("--no-browser", action="store_true", help="⟦不要自動開瀏覽器¦do not open the browser automatically⟧")

    p.add_argument("--accent", default=None,
                   help=f"⟦計分板強調色（得分數字與側邊裝飾條），例如 \"#FF7A18\"。"¦scoreboard accent colour (point digits and side bar), "⟧
                        f"⟦預設¦e.g. \"#FF7A18\". Default⟧ {DEFAULT_ACCENT}")
    p.add_argument("--stats", dest="stats", action="store_true", default=None,
                   help="⟦片尾凍結最後一格並疊上數據統計看板¦freeze the last frame and draw the stats board over it⟧")
    p.add_argument("--no-stats", dest="stats", action="store_false",
                   help="⟦不要統計看板，覆蓋標記 JSON 裡的設定¦no stats board, overriding the tags JSON⟧")
    p.add_argument("--stats-hold", type=float, default=None,
                   help=f"⟦統計看板停留秒數，預設¦seconds to hold the stats board, default⟧ {DEFAULT_STATS_HOLD}")
    p.add_argument("--highlights", dest="highlights", action="store_true",
                   default=None, help="⟦把標星號的球另外剪成獨立片段¦export each starred rally as its own clip⟧")
    p.add_argument("--no-highlights", dest="highlights", action="store_false",
                   help="⟦不要精彩片段，覆蓋標記 JSON 裡的設定¦no highlight clips, overriding the tags JSON⟧")
    p.add_argument("--hl-lead", type=float, default=None,
                   help=f"⟦精彩片段的發球前留白秒數，預設¦seconds kept before the serve in a clip, default⟧ {DEFAULT_HL_LEAD}")
    p.add_argument("--hl-tail", type=float, default=None,
                   help=f"⟦精彩片段的得分後留白秒數，預設¦seconds kept after the point in a clip, default⟧ {DEFAULT_HL_TAIL}")
    p.add_argument("--no-reel", dest="hl_reel", action="store_false",
                   default=None, help="⟦只要獨立片段，不要合輯¦individual clips only, no reel⟧")
    p.add_argument("--font", default=FONT_NAME, help="⟦計分板中文字型名稱¦font name used for the scoreboard names⟧")
    p.add_argument("--ffmpeg", default=None,
                   help="⟦¦path to ⟧ffmpeg.exe ⟦的路徑或所在資料夾（沒裝進 PATH 時用）¦or its folder (when it is not on PATH)⟧")
    p.add_argument("--dry-run", action="store_true", help="⟦只印剪接表，不渲染¦print the cut list only, do not render⟧")
    args = p.parse_args()

    if args.tags and args.video:
        cli_render(args)
    elif args.tags or args.video:
#@zh
        p.error("命令列渲染需要同時給 標記JSON 與 影片；只想開介面請不要帶參數。")
#@en
        p.error("a command-line render needs both the tags JSON and the video; "
                "to open the interface, pass no arguments.")
#@end
    else:
        serve(open_browser=not args.no_browser, port=args.port,
              ffmpeg_hint=args.ffmpeg)


if __name__ == "__main__":
    main()
