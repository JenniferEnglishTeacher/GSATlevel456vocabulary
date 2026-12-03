"""4000 Essential English Words (2nd edition): write one book's pages without running the whole of build.py.
usage (from the repo root):
    python3 tools/ee4000_convert.py /tmp/ee4000.json
    python3 tools/ee4000_emit.py /tmp/ee4000.json 5
    python3 tools/ee4000_emit.py /tmp/ee4000.json 4 --check     (rebuild Book 4 in memory and compare it with the files in the repo)
Book 4's pages are the templates (w4-unit1.html, ee4000-b4-unit1.html, ee4000-b4-unit1-app.js); the data files are written
in the same shape as build.py's emit_zone().
Writes wB-unitN.html/-data.js (flashcards + MCQ practice), ee4000-bB-unitN.html/-data.js/-app.js (online quiz, tracked),
wB-dashboard-data.js, the zone "wB" in books.js and the dashboard-data tags in index.html / teacher.html / review-arcade.html."""
import json, re, os, html, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "20261204a"
BLANK = "__________"
RUN = re.compile(r"\{\{BLANK\}\}(?:\s+\{\{BLANK\}\})*")
CLS3 = ("", "hot", "va")
T = 4                      # template book
EE, BOOK = sys.argv[1], int(sys.argv[2])
CHECK = "--check" in sys.argv
G = {int(k): v for k, v in json.load(open(EE, encoding="utf8"))[str(BOOK)].items()}
zid, name = f"w{BOOK}", f"4000 Essential Words Book {BOOK}"
out, diffs = {}, []


def rd(n):
    return open(os.path.join(ROOT, n), encoding="utf8").read()


def wr(n, s):
    if CHECK:
        if not os.path.exists(os.path.join(ROOT, n)) or rd(n) != s:
            diffs.append(n)
        out[n] = s
        return
    open(os.path.join(ROOT, n), "w", encoding="utf8", newline="\n").write(s)


def js(o, indent=None):
    return json.dumps(o, ensure_ascii=False, indent=indent, separators=None if indent else (",", ":"))


def rep(s, old, new, n=1):
    assert s.count(old) == n, (old, s.count(old))
    return s.replace(old, new)


FC, QP, QA = rd(f"w{T}-unit1.html"), rd(f"ee4000-b{T}-unit1.html"), rd(f"ee4000-b{T}-unit1-app.js")
T_THEME = re.search(r"<title>Unit 1 Quiz — (.*?)</title>", QP).group(1)
order, names, dash = sorted(G), {}, []
for g in order:
    U = G[g]
    theme = U["theme"]
    names[str(g)] = theme
    cards, dcards = [], []
    for e in U["VOCAB"]:
        answer = e.get("answer") or e["word"]
        cards.append({"word": e["word"], "answer": answer, "pos": e["pos"], "definition": e["en_def"], "chinese": e["cn_def"],
                      "sentence": RUN.sub(BLANK, e["sentence"]), "translation": e["cn"],
                      "lookup": {"english": e["en_def"], "chinese": e["cn_def"]}})
        dcards.append({"w": e["word"], "p": e["pos"], "d": e["en_def"], "c": e["cn_def"], "s": RUN.sub(lambda _: answer, e["sentence"]), "t": e["cn"]})
    quiz = [{"question": re.sub(r"_{3,}", BLANK, q["q"]), "options": [{"letter": "ABCD"[j], "text": o} for j, o in enumerate(q["options"])],
             "answer": "ABCD"[q["answer"]], "vi": q.get("vocabIndex")} for q in U["MCQS"]]
    title = f"{name} · Unit {g}: {theme}"
    local = {}
    for w, info in U["LOOKUP"].items():
        if " " not in w:
            local.setdefault(w.lower(), [info.get("en_def", ""), info.get("cn_def", "")])
    wr(f"{zid}-unit{g}-data.js", f"// {name} Unit {g} ({theme}) — flashcards + MCQ practice\n"
       f"window.FLASHCARD_UNITS = {js({str(g): {'title': title, 'theme': theme, 'cards': cards, 'quiz': quiz}}, 1)};\n"
       f"window.LOCAL_LOOKUP = Object.assign({{}}, window.LOCAL_LOOKUP || {{}}, {js(local)});\n")
    # flashcard page
    p = FC
    p = re.sub(r"<title>.*?</title>", lambda _: f"<title>{html.escape(title)} · Flashcards</title>", p)
    p = re.sub(r'<h1 id="unitTitle">.*?</h1>', lambda _: f'<h1 id="unitTitle">{html.escape(title)}</h1>', p)
    p = rep(p, f'data-set="w{T}"', f'data-set="{zid}"')
    p = rep(p, f'href="index.html#w{T}">Unit Board · 4000 Essential Words Book {T}<', f'href="index.html#{zid}">Unit Board · {html.escape(name)}<')
    p = rep(p, f"w{T}-unit1-data.js", f"{zid}-unit{g}-data.js")
    if BOOK != T:      # a new book: fresh cache keys, so no browser pairs these pages with an older books.js
        p = re.sub(r'(app|books)\.js\?v=\w+', lambda m: f"{m.group(1)}.js?v={V}", p)
        p = re.sub(rf'({zid}-unit{g}-data)\.js\?v=\w+', lambda m: f"{m.group(1)}.js?v={V}", p)
    wr(f"{zid}-unit{g}.html", p)
    # online quiz
    base = f"ee4000-b{BOOK}-unit{g}"
    assert len(U["VOCAB"]) == 20 and len(U["MCQS"]) == 20, base     # the template page prints these counts
    p = QP
    p = rep(p, f"<title>Unit 1 Quiz — {T_THEME}</title>", f"<title>Unit {g} Quiz — {html.escape(theme)}</title>")
    p = rep(p, f"<h1>4000 Essential English Words Book {T} 單字練習 — Unit 1</h1>", f"<h1>4000 Essential English Words Book {BOOK} 單字練習 — Unit {g}</h1>")
    p = rep(p, f'href="index.html#w{T}"', f'href="index.html#{zid}"')
    p = rep(p, f'href="w{T}-unit1.html"', f'href="{zid}-unit{g}.html"')
    p = rep(p, f"ee4000-b{T}-unit1-", base + "-", 2)
    if BOOK != T:
        p = re.sub(r'books\.js\?v=\w+', f"books.js?v={V}", p)
        p = rep(p, f'<script src="{base}-data.js"></script>', f'<script src="{base}-data.js?v={V}"></script>')
    wr(base + ".html", p)
    wr(base + "-app.js", QA.replace(f"ee4000-b{T}-unit1", base))
    vocab_out = [{**{k: v for k, v in e.items() if k not in ("answer", "quizWord", "forms")}, "word": e.get("quizWord", e["word"])} for e in U["VOCAB"]]
    wr(base + "-data.js", f"// Unit {g} Quiz Data: {theme}\n// Converted for this site by the scripts in tools/.\n"
       f"const QUIZ_CONFIG = {js(U['QUIZ_CONFIG'], 2)};\n\nconst VOCAB = {js(vocab_out, 2)};\n\nconst MCQS = {js(U['MCQS'], 2)};\n\n"
       f"const LOOKUP = {js(U['LOOKUP'], 2)};\n\nconst EXTRA_GLOSSES = {{}};\n")
    dash.append({"unit": g, "theme": theme, "cards": dcards})
wr(f"{zid}-dashboard-data.js", f"// Auto-generated for the Unit Board — {name}\nwindow.W{BOOK}_DASHBOARD_UNITS = {js(dash)};\n")

if CHECK:
    print(f"Book {BOOK}: {len(out)} files rebuilt;", "all identical to the repo" if not diffs else f"{len(diffs)} differ: {diffs[:12]}")
    sys.exit(1 if diffs else 0)

# books.js: add/refresh this book's zone, right after the other 4000 Essential zones
b = rd("books.js")
m = re.search(r"window\.VOCAB_ZONES = (\{.*?\n\});\nwindow\.VOCAB_BOOKS = (\[.*?\n\]);\n", b, re.S)
zones, books = json.loads(m.group(1)), json.loads(m.group(2))
ee = next(x for x in books if x["id"] == "ee4000")
ee["zones"] = sorted(set(ee["zones"]) | {zid}, key=lambda z: int(z[1:]))
zone = {"book": "ee4000", "prefix": zid, "tag": f"4000 B{BOOK}", "name": name, "short": f"Book {BOOK}", "num": str(BOOK),
        "levelLabel": f"4000 Essential B{BOOK}", "cls": CLS3[ee["zones"].index(zid) % 3], "family": False, "headLabel": "",
        "tile": f"4000 Essential English Words · Book {BOOK}", "unitName": "Unit", "data": f"{zid}-dashboard-data.js",
        "global": f"W{BOOK}_DASHBOARD_UNITS", "page": f"{zid}-unit{{u}}.html", "quiz": f"ee4000-b{BOOK}-unit{{u}}.html",
        "units": order, "names": names, "blurb": "20 words per unit 每單元 20 字"}
zones.pop(zid, None)
prev = ee["zones"][ee["zones"].index(zid) - 1]
new = {}
for z, c in zones.items():
    new[z] = c
    if z == prev:
        new[zid] = zone
assert zid in new
b = b[:m.start(1)] + js(new, 1) + b[m.end(1):m.start(2)] + js(books, 1) + b[m.end(2):]
wr("books.js", b)

# dashboard-data tag on the board, the teacher page and the review arcade
for page in ("index.html", "teacher.html", "review-arcade.html"):
    t = rd(page)
    t = re.sub(rf'[ \t]*<script src="{zid}-dashboard-data\.js\?v=\w+"></script>\n', "", t)
    anchor = re.search(rf'([ \t]*)<script src="{prev}-dashboard-data\.js\?v=\w+"></script>\n', t)
    assert anchor, page
    t = t[:anchor.end()] + f'{anchor.group(1)}<script src="{zid}-dashboard-data.js?v={V}"></script>\n' + t[anchor.end():]
    t = re.sub(r'books\.js\?v=\w+', f"books.js?v={V}", t)
    wr(page, t)
print(f"Book {BOOK}: {len(order)} units, {sum(len(G[g]['VOCAB']) for g in order)} words -> {zid}-unit*.html, ee4000-b{BOOK}-unit*.html")
