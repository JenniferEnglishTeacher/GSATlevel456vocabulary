"""會考英聽 8 年（cap-listening/）與聽力模擬題 18 回（cap-mock/）的頁面產生器。

用法：python3 tools/cap_listen/build_pages.py
內容的唯一來源是 cap-listening/data/<年>.js 與 cap-mock/data/mockNN.js（題目、逐字稿、中譯、時間、解析）。
改內容：直接改 data 檔，把下面的 V 改成新日期，再執行本檔。頁面 HTML 不要手改。
題目行為在 listen-app/listen.js；單字中譯在 listen-app/lexicon.js。說明見同資料夾 README.md。
"""
import glob, html, json, os, re

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
V = '20261231a'
TRACK = '20261231a'
TIPS = {
 's1': ['播放前先看三張圖，找出哪裡不同：人物、動作、地點、東西的位置。', '只要聽「圖片不同的地方」。常考介系詞（behind、next to）、動作、情緒、比較級。', '三張圖通常各對一半，聽到一個字符合先別急著選，要全部條件都對。'],
 's2': ['開頭最重要：Which、How long、How often、How much 決定答案的類型。', '聽到請求或邀請（Can you…、Will you…、Let’s…），找答應或拒絕。', '選項重複題目裡的字，常常是陷阱。要看整句有沒有回答到問題。', '有兩句話時，真正的問題多半在第二句。'],
 's3': ['先讀三個選項，猜題目會問什麼：地點、數字、下一步、心情、主旨。', '問題在最後才唸。第一遍抓大意，第二遍帶著問題找答案。', '問 next 聽最後兩句；問主旨聽第一句；問地點或職業要從關鍵字推論。', 'but、however、actually、sorry 後面常會改變答案。'],
}


def load(path):
    s = open(path, encoding='utf-8').read()
    return json.loads(s[s.index('{'):].rstrip().rstrip(';'))


def dump(path, d):
    js = 'window.LISTEN=' + json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('},{"n"', '},\n{"n"') + ';\n'
    open(path, 'w', encoding='utf-8').write(js)


def check(d, folder, name):
    ns = []
    for s in d['sections']:
        for u in s['units']:
            w = f'{name} 第 {u["n"]} 題'
            ns.append(u['n'])
            assert u['ans'] in 'ABC' and u['key'] and u['wrong'] and u['ear'] and u['words'], w
            assert bool(u.get('img')) != bool(u.get('opts')) and len(u.get('opts', 'ABC')) == 3, w
            assert os.path.exists(os.path.join(REPO, folder, u['audio'].split('?')[0])), w
            assert not u.get('img') or os.path.exists(os.path.join(REPO, folder, 'img', u['img'])), w
            t = 0
            for l in u['lines']:
                assert len(l) == 5 and l[1] and l[2] and t - .01 <= l[3] < l[4] <= u['dur'] + .5, (w, l)
                t = l[3]
    assert ns == list(range(1, len(ns) + 1)), name
    return len(ns)


def page(folder, name):
    d = load(os.path.join(REPO, folder, 'data', name + '.js'))
    n = check(d, folder, name)
    mock = folder == 'cap-mock'
    e = html.escape
    if mock:
        k = int(name[4:])
        title, head = f'會考聽力模擬題 第{k}回', f'會考聽力模擬題 第 {k} 回'
        eyebrow = f'會考聽力模擬題 · {d["range"]}範圍 · 🎧 原音'
        back, crumb = '<a class="back" href="../index.html#xcm">← 回 Vocabulary Board 會考聽力模擬題</a>', f'<span>會考聽力模擬題</span><span>／</span><span>第 {k} 回</span>'
        src = f'資料出處：會考英語聽力模擬試題 第 {k} 回（題本、錄音、答案與逐字稿依出版社教材）。中譯與解析為本站自行撰寫。本頁為非營利教學使用。'
    else:
        title = head = f'會考英聽 {name} 年'
        eyebrow = '國中教育會考 英語（聽力） · 🎧 會考原音'
        back, crumb = '<a class="back" href="../index.html#xcl">← 回 Vocabulary Board 會考英聽</a>', f'<span>國中會考英聽</span><span>／</span><span>{name} 年</span>'
        src = f'資料出處：國中教育會考 {name} 年英語（聽力）試題；題目、選項、答案依試題本與公布答案，逐字稿參考翰林出版會考解析整理。中譯與解析為本站自行撰寫。錄音為會考官方音檔。試題著作權屬國立臺灣師範大學心理與教育測驗研究發展中心；本頁為非營利教學使用。'
    ans = ' '.join(f'{u["n"]}.{u["ans"]}' for s in d['sections'] for u in s['units'])
    phr = '<details class="ref"><summary>測驗情報站（本回常用片語）</summary><div class="notes" id="phr" style="border:0;margin:0"></div></details>\n' if d.get('phrases') else ''
    return f'''<!doctype html>
<html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}｜逐題聽・逐句字幕・立即批改</title>
<meta name="description" content="{e(head)} 英語聽力 {n} 題：逐題播放、逐句字幕、中譯、選完立即批改與中文解析。">
<!-- 本頁由 tools/cap_listen/build_pages.py 產生，內容在 data/{name}.js -->
<link rel="stylesheet" href="../listen-app/mock.css?v={V}"><link rel="stylesheet" href="../listen-app/listen.css?v={V}"><link rel="stylesheet" href="../listen-app/vocab-hover.css?v={V}"></head><body>
<div class="shell topbar">{back}<div class="crumbs">{crumb}</div></div>
<header class="shell hero"><p class="eyebrow">{e(eyebrow)}</p><h1>{e(head)}</h1>
<p>共 {n} 題，每題念兩遍，字幕跟著原音逐句亮起。選完立即批改，並打開字幕、中譯和解析。</p></header>
<div class="bar ls-bar"><span class="seg" role="group" aria-label="播放速度"><button type="button" data-rate="0.75">0.75×</button><button type="button" data-rate="0.9">0.9×</button><button type="button" data-rate="1">1×</button></span><span class="seg" role="group" aria-label="字幕"><button type="button" data-sub="hide">字幕：作答後</button><button type="button" data-sub="show">一律顯示</button></span><button type="button" class="mini" id="zh">中譯：開</button><span class="now" id="now">尚未播放</span><span class="score" id="tally"></span></div>
<main class="shell ls"><section class="panel"><details class="ref"><summary>怎麼練習</summary><ol class="ls-how"><li>按 ▶ 只播這一題，念兩遍後自動停。空白鍵可以播放或暫停。</li><li>選答案後立刻批改，字幕和解析會打開。</li><li>聽不清楚的句子，點字幕那一行就從那句重播；「只播這句」可以一句一句練。</li><li>字幕和選項裡有底線的單字：滑過或點一下，可以看中譯、聽發音、開字卡。</li><li>點 ☆ 標記不熟的題目和單字，之後可以下載成 DOCX。</li><li>全部做完會自動把成績送給老師；沒做完也可以按「📤 送出成績給老師」。</li></ol><p class="gw-legend hint">底線顏色：<span class="gw gw-lj">基礎2000字</span> <span class="gw gw-lh">進階800字</span> <span class="gw gw-l3">Level 3</span> <span class="gw gw-l4">Level 4</span> <span class="gw gw-lx">補充</span></p></details>
{phr}<div class="ls-tools"><button type="button" class="btn" id="playall">▶ 整份連續播放</button><select id="view" aria-label="顯示題目"><option value="all">顯示：全部題目</option><option value="todo">顯示：未作答</option><option value="wrong">顯示：答錯的</option><option value="star">顯示：★ 標記的</option></select><button type="button" class="btn secondary" id="redo">重做錯題</button><button type="button" class="btn secondary" id="reset">全部重做</button><button type="button" class="btn secondary" id="hover">滑鼠朗讀：開</button><button type="button" class="btn dl" id="dl">下載錯題 DOCX</button><button type="button" class="btn dl" id="dlstar">下載 ★ 標記 DOCX</button></div>
<nav class="qmap" id="qmap" aria-label="題號一覽"></nav></section>
<p class="hint" id="empty" hidden>這個分類目前沒有題目。</p>
<div id="app"></div>
<details class="ref"><summary>看答案總表</summary><p class="hint">{ans}</p></details>
<footer class="hint"><p>{e(src)}</p><p>作答紀錄只存在這台裝置的瀏覽器裡。</p></footer>
</main><audio id="aud" preload="none"></audio>
<script src="../listen-app/mistake-docx.js?v={V}"></script><script src="data/{name}.js?v={V}"></script><script src="../listen-app/listen.js?v={V}"></script>
<script src="../listen-app/lexicon.js?v={V}"></script><script src="../listen-app/vocab-hover.js?v={V}"></script>
<script src="../tracker-config.js?v=20261201a"></script><script src="../tracker.js?v=20261201a"></script><script src="../exam-tracker.js?v={TRACK}"></script>
</body></html>
'''


def main():
    total = 0
    for folder in ('cap-listening', 'cap-mock'):
        for f in sorted(glob.glob(os.path.join(REPO, folder, 'data', '*.js'))):
            name = os.path.basename(f)[:-3]
            d = load(f)
            for s in d['sections']: s['tips'] = TIPS[s['id']]
            dump(f, d)
            out = page(folder, name)
            open(os.path.join(REPO, folder, name + '.html'), 'w', encoding='utf-8').write(out)
            total += sum(len(s['units']) for s in d['sections'])
    print('題數', total)


if __name__ == '__main__': main()
