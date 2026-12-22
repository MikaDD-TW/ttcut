# ttcut

桌球比賽剪輯工具：標發球與得分 → 自動剪掉撿球 → 燒上計分板。
一支 Python 檔就能跑（只用標準函式庫＋ffmpeg），介面是內嵌在同一支檔案裡的網頁。

## 只改這裡
- **`src/ttcut.src.py` 是唯一的原始碼。** 根目錄的 `ttcut_v*.py` 都是產生出來的，不要直接改。
- 改完一定要跑：

```
python3 build.py                        # 產生中文版與 _EN 版
python3 -W ignore -m unittest           # 約 15 秒；有 ffmpeg 才會跑實際算圖的測試
```

`python3 build.py --check` 只比對、不寫檔。

## 中英文的寫法
- 一行之內：`⟦中文¦English⟧`
- 斷行不同的整段：`#@zh` … `#@en` … `#@end`（各自獨立一行）
- 記號以外的內容兩版共用，所以**邏輯只寫一次**。新增任何看得到的字，兩種語言都要寫。
- 記號裡只放文字，不放程式邏輯。測試會比對兩版的程式結構與網頁元素 id，不一致就失敗。
- `⟦ ⟧ ¦` 這三個字元只能當記號用。

## 出新版
1. 小改 +0.1（V2.6 → V2.7），架構或輸出格式改變才進整數。改 `src` 裡的 `VERSION`，檔名會跟著變。
2. `python3 build.py` → 跑測試。
3. `CHANGELOG.md` 最上面加一節（英文，照現有的 Changed／Added／Fixed／Unchanged）。
4. `README.md` 和 `README.zh-TW.md` 裡的檔名與指令換成新版號，兩份內容要對得上。
5. 影響計分、剪接的改動，先補一個會失敗的測試再改程式。
6. 推上 `main` 之後建立 Release（以 V2.7 為例）。標籤和標題都用小寫 `v2.7`，說明貼 `CHANGELOG.md` 的那一節，附上六個檔案：

```
awk '/^## V2\.7 /{f=1;next} /^## /{f=0} f' CHANGELOG.md > /tmp/notes.md
gh release create v2.7 --target main --title v2.7 --latest --notes-file /tmp/notes.md \
  ttcut_v2_7.py ttcut_v2_7_EN.py ttcut.bat ttcut_EN.bat README.md README.zh-TW.md
```

7. 要從根目錄刪掉舊版檔案時，先確認那一版的 Release 有附上，下載回來比對 sha256 一致才刪。

推上 GitHub、刪舊版檔案之前先問 Mika。

## 程式怎麼分（由上到下）
| 區塊 | 重點 |
| --- | --- |
| `fold_full` | **全專案唯一的計分實作**。介面、計分板、統計都用它；網頁的 JS 不算分 |
| `match_stats` | 片尾統計看板的數字 |
| `build_cuts`、`keeps_from_cuts`、`make_mapper` | 要剪掉的區間 → 要保留的區間 → 原片時間換算成成片時間 |
| `build_highlights` | 星號球的片段範圍 |
| `build_ass` | 計分板與統計看板（ASS 字幕） |
| `probe`、`video_encoder_args`、`build_render` | 讀片源規格、組 ffmpeg 指令 |
| `plan` | 標記檔＋選項 → 完整的剪接計畫，介面和命令列的共同入口 |
| `Job`、`run_job` | 分階段算圖、進度、取消 |
| `HTML` | 整個網頁介面（一個 raw string） |
| `Handler`、`serve`、`main` | 本機伺服器與命令列 |

## 不要改壞的事
- 局末比分留在畫面上，**新局第一個發球才歸零**；歸零時間往前推到剪接點，但不早於上一分。漏標發球時，下一分才歸零。
- 換發球照實際打過的分數算，讓分不計入輪次；雙方都到「局點前一分」後改成每分換發。
- 輸出檔（含片段、合輯）不可以和原片同名：ffmpeg 帶 `-y`，會把原片蓋掉。`out_clash` 負責擋。
- 剪接用 `select`，不用 `trim`＋`concat`：後者會把整段解碼結果放進記憶體，長片會爆。
- 編碼參數第一組一定是 `-c:v`。V1.1 漏了它，ffmpeg 就悄悄改用預設編碼器。
- 檔名可能有空白、單引號、中文；選手名可能有 `{}`、反斜線。都要經過現有的跳脫函式。
- 伺服器只聽 127.0.0.1，POST 會擋其他網站來的請求。
- 支援 Python 3.8：不用 `match`、`X | Y` 型別、f-string 裡的同種引號。
- 不加第三方套件；維持單一檔案、下載就能用。

## Windows 啟動器
- `ttcut.bat` 和 `ttcut_EN.bat` 內容必須完全相同，靠檔名判斷語言。
- 存檔是 UTF-8（無 BOM）＋CRLF。訊息文字只用全形標點。
- 它依檔名 `ttcut_v<主>_<次>(_EN).py` 挑最新版，所以產生的檔名格式不能改。

## 測試
| 檔案 | 內容 |
| --- | --- |
| `tests/test_build.py` | 產物是最新的、兩版邏輯相同、網頁 JS 語法、英文版沒有中文、記號錯誤會被擋 |
| `tests/test_logic.py` | 計分（含 300 場隨機比賽對照另一套獨立寫的計分）、剪接、片段、檔名 |
| `tests/test_app.py` | 網頁介面的 API、影片拖曳讀取、命令列與網頁各實際剪一支影片 |

測試直接讀 `src`，不讀根目錄的產物。
