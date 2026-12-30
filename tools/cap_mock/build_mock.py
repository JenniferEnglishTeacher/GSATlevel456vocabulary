"""Build one 會考聽力模擬題 unit page (cap-mock/mockNN.html).

Usage:  python3 tools/cap_mock/build_mock.py NN SRC_DIR
  SRC_DIR holds the unit's three section MP3s (names listed in data/uNN.json "tracks")
  and the picture-option crops qN.png for every question whose data has "img": true.
Content (script, answers, options, 解析) lives in tools/cap_mock/data/uNN.json.
Each section track is split into one clip per question by its silences: the book reads every
item twice with ~2 s between readings and ~3 s between items.
"""
import json, os, re, subprocess, sys, glob, shutil

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.join(REPO, 'tools', 'cap_mock')
OUT = os.path.join(REPO, 'cap-mock')
V = '20261202a'
SECS = [('s1', '一、辨識句意', '每題播出一個英文句子，請選出最符合描述的圖片。每題播放兩次。', range(1, 6)),
        ('s2', '二、基本問答', '每題播出一句話或一小段對話，請選出最適合的回應。每題播放兩次。', range(6, 15)),
        ('s3', '三、言談理解', '每題播出一段對話或獨白，以及一個問題，請選出最適合的答案。每題播放兩次。', range(15, 26))]


def silences(path, d):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', f'silencedetect=noise=-35dB:d={d}', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    dur = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', r).expand(r'\1')) * 3600 + \
        float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', r).group(2)) * 60 + float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', r).group(3))
    if len(en) < len(st): en.append(dur)
    return list(zip(st, en)), dur


def split_track(path, n):
    """Return n items: dict(a=start, m1=end of reading 1, m2=start of reading 2, b=end).
    Works backwards from the end of the track. Reading 2 is the same recording as reading 1, so the
    pause between readings is the one whose inner pauses repeat on both sides of it."""
    sil, dur = silences(path, 0.4)
    sil = [s for s in sil if s[1] - s[0] >= 0.4]
    b = sil[-1][0] if sil and sil[-1][1] >= dur - 0.3 else dur
    items = []
    for _ in range(n):
        best = None
        for g in sil:
            if g[1] - g[0] < 1.2 or g[1] >= b - 1.0: continue
            L = b - g[1]
            if g[0] - L < 0: continue
            if any(s[1] - s[0] >= 1.8 and g[0] - L + 0.2 < s[0] < b and s != g for s in sil): continue  # spans another item
            r2 = [b - s[0] for s in sil if g[1] < s[0] and s[1] < b]
            r1 = [g[0] - s[0] for s in sil if g[0] - L + 0.2 < s[0] and s[1] < g[0]]
            if r1 or r2:
                hit = sum(1 for x in r2 if any(abs(x - y) < 0.25 for y in r1))
                score = hit / max(len(r1), len(r2))
            else:
                score = 0.5
            if score < 0.5 and not (r1 or r2): continue
            key = (round(score, 2), g[0])
            if best is None or key > best[0]: best = (key, g, L)
        if best is None: raise SystemExit(f'{path}: cannot find item {n - len(items)}')
        _, g, L = best
        r1s = g[0] - L
        cands = [s for s in sil if r1s - 2.5 <= s[1] <= r1s + 0.3]
        a = min(cands, key=lambda s: s[1])[1] if cands else r1s
        items.append(dict(a=a, m1=g[0], m2=g[1], b=b, small=[s for s in sil if a < s[0] and s[1] < g[0]]))
        prev = [s for s in sil if abs(s[1] - a) < 0.01]
        b = prev[0][0] if prev else a - 1.0
    return items[::-1]


def line_times(it, sub):
    """Spread the subtitle lines over the sentence part of reading 1, snapping to pauses."""
    a, m1 = it['a'], it['m1']
    r2len = it['b'] - it['m2']
    s0 = max(a, m1 - r2len)            # skip the spoken item number
    w = [max(4, len(t)) if sp != '♪' and not t.startswith('(') else 25 for sp, t in sub]
    tot, acc, cuts = sum(w), 0, []
    for x in w[:-1]:
        acc += x
        cuts.append(s0 + (m1 - s0) * acc / tot)
    gaps = [(s + e) / 2 for s, e in it['small'] if s > s0]
    snapped = []
    for c in cuts:
        near = [g for g in gaps if abs(g - c) < 1.5 and (not snapped or g > snapped[-1] + 0.3)]
        snapped.append(min(near, key=lambda g: abs(g - c)) if near else c)
    edges = [s0] + snapped + [m1]
    return [[round(max(0, edges[i] - a - 0.1), 2), round(edges[i + 1] - a + 0.2, 2)] for i in range(len(sub))]


def lexicon(units):
    sys.path.insert(0, os.path.join(REPO, 'tools'))
    cwd = os.getcwd(); os.chdir(REPO)
    from exam_build import build_lexicon, CAP
    corpus = []
    for d in units:
        for q in d['q']:
            corpus += [t for _, t in q['sub']] + q.get('opts', [])
    n, by = build_lexicon(CAP['levels'], corpus, os.path.join(OUT, 'lexicon.js'), True)
    os.chdir(cwd)
    print('lexicon', n, dict(by))


def page(nn, d, data, times):
    tpl = open(os.path.join(REPO, 'cap-listening', '115.html'), encoding='utf-8').read()
    head = tpl[:tpl.index('</style>') + 8]
    js = tpl[tpl.index('(function(){\n"use strict";'):tpl.index('render();setMode(subMode);\n})();') + len('render();setMode(subMode);\n})();')]
    head = re.sub(r'<title>.*?</title>', f'<title>會考聽力模擬題 第{d["unit"]}回｜逐題聽・逐句字幕・解析</title>', head)
    head = re.sub(r'<meta name="description" content=".*?">',
                  f'<meta name="description" content="國中會考英語聽力模擬試題 第{d["unit"]}回 25 題：逐題播放、逐句字幕、對答案與中文解析。">', head)
    ph = ''.join(f'<li>{p}</li>' for p in d.get('phrases', []))
    legend = tpl[tpl.index('<p class="gw-legend"'):tpl.index('</p>', tpl.index('<p class="gw-legend"')) + 4]
    body = f'''
<link rel="stylesheet" href="../gsat-exam/vocab-hover.css?v={V}" data-gw>
<style>.phr{{columns:2;font-size:14px;margin:6px 0 0;padding-left:20px}}@media(max-width:560px){{.phr{{columns:1}}}}</style>
</head>
<body>
<div class="wrap">
<header>
  <p class="crumb"><a href="../index.html#xcm">← 回 Vocabulary Board 會考聽力模擬題</a>　／　會考聽力模擬題　／　第 {d["unit"]} 回</p>
{legend}
  <h1>會考聽力模擬題 第 {d["unit"]} 回：逐題聽・逐句字幕<small>{d.get("book", "")}範圍　三大題 25 題　🎧 原音</small></h1>
  <p class="lede">每題播放鍵播出該題的錄音（每題念兩遍，和考場一樣），字幕跟著錄音逐句亮起。</p>
</header>

<div class="sticky" id="sticky"><div class="row">
  <span class="seg" role="group" aria-label="播放速度"><button type="button" data-rate="0.75">0.75×</button><button type="button" data-rate="0.9">0.9×</button><button type="button" data-rate="1" aria-pressed="true">1×</button></span>
  <span class="seg" role="group" aria-label="字幕模式"><button type="button" data-sub="hide" aria-pressed="true">字幕：作答後</button><button type="button" data-sub="show">字幕：一律顯示</button></span>
  <span class="now" id="now">尚未播放</span>
  <span class="tally" id="tally"></span>
</div></div>

<div class="panel">
  <h2>怎麼練習</h2>
  <ol>
    <li>按題目的 ▶ 播放鍵，只播這一題，念兩遍後自動停。</li>
    <li>聽完選答案，按「對答案」。對完答案字幕和解析會打開。</li>
    <li>聽不清楚的句子，點字幕那一行就從那一句重播；「只播這句」可以一句一句練。</li>
    <li>想先看字幕跟讀，在上方切換成「字幕：一律顯示」。</li>
  </ol>
  {('<h2>測驗情報站</h2><ul class="phr">' + ph + '</ul>') if ph else ''}
  <div class="actions"><button type="button" class="btn" id="resetAll">全部重新作答</button><span id="audioStatus" class="rule"></span></div>
  <div class="qmap" id="qmap" aria-label="題號一覽"></div>
</div>

<nav class="toc" id="toc" aria-label="三大題"></nav>
<main id="app"></main>

<footer>
  <p>資料出處：會考英語聽力模擬試題 第 {d["unit"]} 回（題本、錄音、答案與逐字稿依出版社教材）。中文解析為本站自行撰寫。本頁為非營利教學使用。</p>
  <p>作答紀錄只存在這台裝置的瀏覽器裡。</p>
</footer>
</div>

<audio id="aud" preload="none"></audio>
<script>
window.CAPL_KEY="jennifer-cap-mock-{nn}-v1";window.HAS_AUDIO=true;
var DATA={json.dumps(data, ensure_ascii=False, separators=(',', ':'))};
var TIMES={json.dumps(times, separators=(',', ':'))};
{js}
</script>
<script data-gw>window.GW_TARGETS=["#app"];window.GW_TAP_ONLY=".sub p";</script>
<script src="lexicon.js?v={V}" data-gw></script>
<script src="../gsat-exam/vocab-hover.js?v={V}" data-gw></script>
<script src="../tracker-config.js?v=20261201a"></script>
<script src="../tracker.js?v=20261201a"></script>
<script src="../exam-tracker.js?v={V}"></script>
</body>
</html>
'''
    open(os.path.join(OUT, f'mock{nn}.html'), 'w', encoding='utf-8').write(head + body)


def board():
    units = sorted(int(re.search(r'u(\d+)', f).group(1)) for f in glob.glob(os.path.join(HERE, 'data', 'u*.json'))
                   if os.path.exists(os.path.join(OUT, 'mock%02d.html' % int(re.search(r'u(\d+)', f).group(1)))))
    items = []
    for u in units:
        d = json.load(open(os.path.join(HERE, 'data', 'u%02d.json' % u), encoding='utf-8'))
        items.append({'title': f'第 {u} 回｜會考聽力模擬題', 'sub': f'25 題｜{d.get("book", "")}｜🎧 原音｜0.75×／0.9×／1×｜逐句字幕＋中文解析',
                      'href': 'cap-mock/mock%02d.html' % u, 'year': u})
    open(os.path.join(OUT, 'mock-board-data.js'), 'w', encoding='utf-8').write(
        '// 會考聽力模擬題 — generated by tools/cap_mock/build_mock.py\n'
        'window.CAP_MOCK_BOARD=' + json.dumps({'title': '會考聽力模擬題', 'blurb': f'共 {len(items)} 回｜每回三大題 25 題｜原音逐題播放｜逐句字幕＋中文解析', 'years': items}, ensure_ascii=False) + ';\n')
    return units


def main():
    u = int(sys.argv[1]); src = sys.argv[2]; nn = '%02d' % u
    d = json.load(open(os.path.join(HERE, 'data', f'u{nn}.json'), encoding='utf-8'))
    Q = {q['n']: q for q in d['q']}
    assert sorted(Q) == list(range(1, 26)), 'need questions 1-25'
    os.makedirs(os.path.join(OUT, 'audio'), exist_ok=True); os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
    data, times = [], {}
    for (sid, title, rule, rng), track in zip(SECS, d['tracks']):
        man = d.get('splits', {}).get(sid)   # optional manual [a, m1, m2, b] per item when auto-split fails
        if man:
            sil = [x for x in silences(os.path.join(src, track), 0.4)[0] if x[1] - x[0] >= 0.4]
            items = [dict(a=a, m1=m1, m2=m2, b=b, small=[x for x in sil if a < x[0] and x[1] < m1]) for a, m1, m2, b in man]
            assert len(items) == len(rng), sid
        else:
            items = split_track(os.path.join(src, track), len(rng))
        sec = dict(id=sid, title=title, rule=rule, units=[])
        for n, it in zip(rng, items):
            q = Q[n]; assert q['ans'] in ('A', 'B', 'C'), n
            clip = f'audio/mock{nn}-q{n:02d}.mp3'
            a = max(0, it['a'] - 0.2); b = it['b'] + 0.4
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.2f}', '-to', f'{b:.2f}', '-i', os.path.join(src, track),
                            '-ac', '1', '-b:a', '64k', os.path.join(OUT, clip)], check=True)
            it2 = dict(it, a=a)
            sub = [[('♪' if (not sp and t.startswith('(')) else sp), t] for sp, t in q['sub']]
            qd = {'n': n, 'ans': q['ans']}
            if not q.get('img'): qd['opts'] = q['opts']
            un = {'id': f'q{n}', 'label': f'第 {n} 題', 'qs': [qd], 'sub': sub,
                  'notes': [{'n': n, 'key': q['key'], 'wrong': q.get('wrong', []), 'words': q.get('words', '')}], 'audio': clip}
            if q.get('img'):
                im = f'mock{nn}-q{n}.png'
                shutil.copy(os.path.join(src, f'q{n}.png'), os.path.join(OUT, 'img', im))
                un['img'] = [im]; un['alt'] = ['(A)(B)(C) 三張圖片選項']
            sec['units'].append(un)
            times[un['id']] = {'s': 0, 'e': round(b - a, 2), 'lines': line_times(it2, sub)}
            print(f'q{n:02d} {a:7.2f}-{b:7.2f}  r1 {it["m1"] - it["a"]:5.1f}s r2 {it["b"] - it["m2"]:5.1f}s')
        data.append(sec)
    page(nn, d, data, times)
    done = board()
    lexicon([json.load(open(os.path.join(HERE, 'data', 'u%02d.json' % x), encoding='utf-8')) for x in done])
    print('built', f'cap-mock/mock{nn}.html', 'units on board:', done)


if __name__ == '__main__':
    raise SystemExit('已停用：聽力模擬題頁面改由 tools/cap_listen/build_pages.py 產生，執行本檔會蓋掉新版。')
