#!/usr/bin/env python3
"""Builds g-unitN-words.js: the pop-up meaning of every word in the example sentences of 捷進全民英檢初級單字書 (zone "g").

usage: pip install spacy + the en_core_web_sm model, then   python3 tools/gept_lookup/build.py <version>
Run it after changing a sentence in a g-unitN-data.js, or a meaning in one of these files (then <version> refreshes browsers):
  function_words.txt  form|pos|中文|English             the, with, could, …
  names.txt           form|中文|English                 people and places
  meanings.txt        word|key|pos|中文|English         key = n / v / adj / adv / x: how the word is used in the sentence
Words not in those files take their meaning from the site's own word lists (*-dashboard-data.js). When a word has
several entries, the one whose 中文 matches the sentence's translation is used.
Output: window.SENTENCE_WORDS = {e: [[word, pos, 中文, English, unit and card index if the word has its own card], …], c: [per card: {form: index in e}]}
"""
import collections, json, os, re, sys
import spacy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
VERSION = sys.argv[1]
UNITS = 100
# Word lists in order of preference (easier books first)
ZONES = (["g", "e", "j", "h", "kb", "ka", "w3", "w4", "w5", "lb", "la"] + [f"t{i}" for i in range(1, 25)] + ["l4", "l5", "l6", "wf"]
         + [f"a{i}" for i in range(1, 11)] + [f"i{i}" for i in range(1, 22)] + ["tc"])
KEY = {"NOUN": "n", "PROPN": "n", "VERB": "v", "AUX": "v", "ADJ": "adj", "ADV": "adv"}
POS = {"NOUN": "n", "PROPN": "n", "VERB": "v|aux", "AUX": "v|aux", "ADJ": "adj|a\\.", "ADV": "adv", "ADP": "prep", "PRON": "pron",
       "DET": "det|art|adj|pron", "CCONJ": "conj", "SCONJ": "conj", "INTJ": "int", "NUM": "num|n"}
FUNCTION = {"ADP", "PRON", "DET", "CCONJ", "SCONJ", "PART", "AUX", "NUM"}
# base forms the tagger gets wrong
LEMMA = {"instal": "install", "rechecke": "recheck", "gridlocke": "gridlock", "singe": "sing", "geese": "goose", "koalas": "koala",
         "crayons": "crayon", "raman": "ramen", "clung": "cling", "forgave": "forgive", "felt": "feel",
         "whistleblow": "whistleblower"}
NAME_OR_WORD = {"mark": "馬克", "grace": "葛瑞絲"}
WEAK = set("的地得了在是人一不有上下中大小使個之與和或及以為其他把被到會能於很這那它他她我你們著過")
TOKEN = re.compile(r"[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ']*")


def load_js(name):
    text = open(os.path.join(ROOT, name), encoding="utf-8").read()
    return json.JSONDecoder().raw_decode(text, re.search(r"window\.\w+ = ?", text).end())[0]


def rows(name, n):
    out = []
    for line in open(os.path.join(HERE, name), encoding="utf-8"):
        if line.strip() and not line.startswith("#"):
            r = line.rstrip("\n").split("|")
            assert len(r) == n, (name, line)
            out.append(r)
    return out


FORMS = {r[0]: r[1:] for r in rows("function_words.txt", 4)}
NAMES = {r[0]: ["", r[1], r[2]] for r in rows("names.txt", 3)}
CARDS = {}  # word -> [unit, card index] of its own flashcard in this book
for unit in load_js("g-dashboard-data.js"):
    for i, c in enumerate(unit["cards"]):
        CARDS.setdefault(c["w"].lower(), [unit["unit"], i])
MEANINGS = {(r[0], r[1]): r[2:] for r in rows("meanings.txt", 5)}
SITE = collections.defaultdict(list)
for rank, zone in enumerate(ZONES):
    for unit in load_js(f"{zone}-dashboard-data.js"):
        for c in unit["cards"]:
            if c.get("c") and c.get("d"):
                SITE[re.sub(r"\s*\(.*?\)", "", c["w"]).strip().lower()].append((rank, c["p"], c["c"], c["d"], c["w"]))


def match(zh, translation):
    """How well a 中文 gloss fits the sentence's translation."""
    best = 0
    for g in re.split(r"[；;，,、／/\s]", re.sub(r"（.*?）|\(.*?\)|【.*?】", "", zh)):
        g = g.strip("…~～.。")
        if not g:
            continue
        core = g[:-1] if len(g) > 1 and g[-1] in "的地" else g
        if core in translation:
            s = 3 if len(core) > 1 else 0.5 if core in WEAK else 2
        elif any(core[k:k + 2] in translation for k in range(len(core) - 1)):
            s = 1.5
        else:
            s = 0.6 if any(ch in translation and ch not in WEAK for ch in core) else 0
        best = max(best, s)
    return best


def clean(zh):
    zh = re.sub(r"（[^（）]*(可數|動詞|名詞|形容詞|副詞|複數)[^（）]*）", "", zh)
    zh = re.sub(r"\s*\((n|v|adj|adv|prep|conj|pron)\.?[^()]*\)", "", zh)
    return zh.replace(";", "；").replace(",", "，").strip("；; ")


def entry(form, lemma, pos, raw, translation):
    """-> [word, pos, 中文, English] for one word of one sentence"""
    if form in FORMS and not (form in ("like", "near", "one", "half", "due") and pos not in FUNCTION):
        return [form if form != "i" else "I", *FORMS[form]]
    if form in NAME_OR_WORD and pos == "PROPN":
        return [raw, "", NAME_OR_WORD[form], "a person's name"]
    if form in NAMES:
        return [raw, *NAMES[form]]
    lemma, key = LEMMA.get(lemma, lemma), KEY.get(pos, "x")
    for w in (form, lemma):
        if (w, key) in MEANINGS:
            return [w, *MEANINGS[w, key]]
    found = [e for w in dict.fromkeys((lemma, form)) for e in SITE.get(w, [])]
    same = [e for e in found if re.search(r"(?<![a-z])(" + POS.get(pos, "") + ")", e[1])]
    if found:
        e = max(same or found, key=lambda e: match(e[2], translation) - e[0] * 0.004)
        return [re.sub(r"\s*\(.*?\)", "", e[4]).strip(), e[1], clean(e[2]), e[3]]
    for k in ("n", "v", "adj", "adv", "x"):
        for w in (form, lemma):
            if (w, k) in MEANINGS:
                return [w, *MEANINGS[w, k]]
    return None


def main():
    nlp = spacy.load("en_core_web_sm")
    missing, forms = [], set()
    for u in range(1, UNITS + 1):
        entries, cards = [], []
        for card in load_js(f"g-unit{u}-data.js")[str(u)]["cards"]:
            sentence = re.sub(r"_{4,}", lambda m: card.get("answer") or card["word"], card["sentence"]).replace("’", "'")
            doc, words = nlp(sentence), {}
            for m in TOKEN.finditer(sentence):
                form = m.group(0).lower().strip("'")
                if form in words:
                    continue
                t = next(t for t in doc if t.idx < m.end() and t.idx + len(t) > m.start())
                e = entry(form, t.lemma_.lower(), t.pos_, m.group(0).strip("'"), card["translation"])
                if not e:
                    missing.append((u, card["word"], form))
                    continue
                if e[0].lower() in CARDS and e[1]:
                    e += CARDS[e[0].lower()]
                if e not in entries:
                    entries.append(e)
                words[form] = entries.index(e)
                forms.add(form)
            cards.append(words)
        js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
        with open(os.path.join(ROOT, f"g-unit{u}-words.js"), "w", encoding="utf-8") as f:
            f.write("// Built by tools/gept_lookup/build.py: pop-up meanings for the words in this lesson's example sentences\n"
                    "window.SENTENCE_WORDS = {\"e\":[\n" + ",\n".join(map(js, entries)) + "\n],\"c\":[\n" + ",\n".join(map(js, cards)) + "\n]};\n")
        page = os.path.join(ROOT, f"g-unit{u}.html")
        html = open(page, encoding="utf-8").read()
        html = re.sub(r'  <script src="g-unit\d+-words\.js[^\n]*\n', "", html)
        html, n = re.subn(r'(  <script src="g-unit\d+-data\.js[^\n]*\n)', rf'\g<1>  <script src="g-unit{u}-words.js?v={VERSION}"></script>' + "\n", html)
        assert n == 1, page
        html = re.sub(r"(app\.js|styles\.css)\?v=\w+", rf"\g<1>?v={VERSION}", html)
        open(page, "w", encoding="utf-8").write(html)
    print(len(forms), "word forms;", "no meaning:", missing or "none")


if __name__ == "__main__":
    main()
