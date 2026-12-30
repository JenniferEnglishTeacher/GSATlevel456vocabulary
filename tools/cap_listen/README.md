# 會考英聽（8 年）與聽力模擬題（18 回）

共 26 頁、618 題。做法和 junior-high-school-subjects-review 的模擬考聽力頁相同：選完立即批改、逐句字幕＋中譯、答題關鍵、其他選項為什麼不對、容易聽錯的地方、查單字、★ 標記、重做與下載錯題。

| 內容 | 位置 |
|---|---|
| 題目、逐字稿、中譯、時間、解析（唯一來源） | `cap-listening/data/<年>.js`、`cap-mock/data/mockNN.js` |
| 頁面行為與樣式 | `listen-app/listen.js`、`listen.css`、`mock.css` |
| 查單字的中譯 | `listen-app/lexicon.js`（等級 `x`＝補充，沒有字卡） |
| 產生頁面 | `python3 tools/cap_listen/build_pages.py` |

改內容：改 data 檔 → 把 `build_pages.py` 的 `V` 改成新日期 → 執行 → 提交。頁面 HTML 不要手改。

- `lines` 每句是 `[說話者, 英文, 中譯, 開始秒, 結束秒]`，時間是第一遍的；`off` 是第二遍晚幾秒。
- 圖片題用 `img`（一張圖含 A/B/C），其他題用 `opts`（三個選項）。
- `old` 是舊版的作答紀錄鍵值，學生第一次打開新版時會搬過來。
- 成績回傳靠 `exam-tracker.js`，它讀 `#tally` 和 `#qmap a` 的 `ok`／`bad`，這兩個不能拿掉。
- `tools/cap_listening/`、`tools/cap_mock/` 是舊版產生器，已停用；`cap_mock/build_mock.py` 只剩切音檔的函式可參考。
