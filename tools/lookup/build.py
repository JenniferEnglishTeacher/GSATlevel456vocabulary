#!/usr/bin/env python3
"""Builds {zone}-unitN-words.js for every unit of the site: the pop-up meaning of every word in its example sentences
and practice questions, and puts the scripts (words file + word-pop.js) into the pages that show them.

usage: pip install spacy + the en_core_web_sm model, then   python3 tools/lookup/build.py <version> [zone …]
Run it after adding a book, changing a sentence, or changing a meaning in one of these files (<version> refreshes browsers;
with zone names only those zones are rebuilt):
  function_words.txt  form|pos|中文|English             the, with, could, …
  names.txt           form|中文|English                 people and places (used for capitalized words)
  meanings.txt        word|key|pos|中文|English         key = n / v / adj / adv: always used for that kind of word; x: used when the site's word lists lack it
Words not in those files take their meaning from the site's own word lists (*-dashboard-data.js). When a word has
several entries, the one whose 中文 matches the sentence's translation is used. The output format is described in word-pop.js.
"""
import collections, json, multiprocessing, os, re, subprocess, sys
import spacy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
VERSION = sys.argv[1]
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
# irregular forms the tagger sometimes leaves as they are
IRREGULAR = dict(x.split(":") for x in """rang:ring forgot:forget shot:shoot shrunk:shrink shrank:shrink drank:drink bent:bend hung:hang trod:tread wove:weave woven:weave
spilt:spill slept:sleep sat:sit got:get ate:eat eaten:eat sang:sing sank:sink sunk:sink stole:steal stolen:steal fought:fight shone:shine rewrote:rewrite swum:swim swam:swim
knelt:kneel lit:light drew:draw drawn:draw slain:slay understood:understand rebuilt:rebuild undergone:undergo overslept:oversleep misunderstood:misunderstand misspent:misspend
overheard:overhear strewn:strew retold:retell lying:lie mice:mouse lice:louse oxen:ox geese:goose leapt:leap forsook:forsake outstood:outstand overgrew:overgrow taxes:tax worn:wear tore:tear
torn:tear blew:blow blown:blow flew:fly flown:fly froze:freeze frozen:freeze hid:hide hidden:hide wept:weep swept:sweep bled:bleed fed:feed led:lead laid:lay paid:pay dug:dig stuck:stick
struck:strike swung:swing sprang:spring sprung:spring dealt:deal meant:mean dreamt:dream learnt:learn burnt:burn spelt:spell smelt:smell slid:slide bound:bind wound:wind ground:grind""".split())
BRITISH = [("our", "or"), ("is", "iz"), ("ys", "yz"), ("tre", "ter"), ("grey", "gray"), ("ll", "l"), ("ogue", "og"), ("ence", "ense"), ("wards", "ward")]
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


def known(w):
    return w in SITE or w in FORMS or any((w, k) in MEANINGS for k in ("n", "v", "adj", "adv", "x"))


def base_form(form):
    """The word-list entry an unlisted form comes from: singing -> sing, buyers -> buyer, colours -> color"""
    def candidates(f):
        yield f
        if f in IRREGULAR:
            yield IRREGULAR[f]
        if f.endswith("ies"):
            yield f[:-3] + "y"
        if f.endswith("es"):
            yield f[:-1]
            yield f[:-2]
        if f.endswith("s") and not f.endswith("ss"):
            yield f[:-1]
            if f[:-1] != f:
                yield from (x for x in candidates(f[:-1]) if x != f[:-1])
        for ending in ("ing", "ed", "est", "er"):
            stem = f[:-len(ending)]
            if f.endswith(ending) and len(stem) > 2:
                if stem.endswith("i"):
                    yield stem[:-1] + "y"
                yield stem
                yield stem + "e"
                if stem[-1] == stem[-2]:
                    yield stem[:-1]
    for f in [form] + [form.replace(a, b) for a, b in BRITISH if a in form]:
        for c in candidates(f):
            if known(c):
                return c
    return None


def entry(form, lemma, pos, raw, translation):
    """-> [word, pos, 中文, English] for one word of one sentence"""
    if len(form) == 1 and form not in "ai":
        return None
    if form in FORMS and not (form in ("like", "near", "one", "half", "due") and pos not in FUNCTION):
        return [form if form != "i" else "I", *FORMS[form]]
    if form in NAME_OR_WORD and pos == "PROPN":
        return [raw, "", NAME_OR_WORD[form], "a person's name"]
    name = re.sub(r"'s$", "", form)
    if raw[0].isupper() and name in NAMES and (pos == "PROPN" or not (known(form) or known(lemma))):
        return [re.sub(r"'s$", "", raw), *NAMES[name]]
    lemma, key = LEMMA.get(lemma, lemma), KEY.get(pos, "x")
    if not known(lemma) and not known(form):
        lemma = base_form(form) or base_form(name) or base_form(lemma) or lemma
    for w in (form, lemma):
        if (w, key) in MEANINGS and key != "x":
            return [w, *MEANINGS[w, key]]
    found = [e for w in dict.fromkeys((lemma, form)) for e in SITE.get(w, [])]
    same = [e for e in found if re.search(r"(?<![a-z])(" + POS.get(pos, "") + ")", e[1])]
    if found:
        e = max(same or found, key=lambda e: match(e[2], translation) - e[0] * 0.004)
        return [re.sub(r"\s*\(.*?\)", "", e[4]).strip(), e[1], clean(e[2]), e[3]]
    for k in ("x", "n", "v", "adj", "adv"):
        for w in (form, lemma):
            if (w, k) in MEANINGS:
                return [w, *MEANINGS[w, k]]
    if lemma in FORMS:
        return [lemma, *FORMS[lemma]]
    if name in NAMES:
        return [raw, *NAMES[name]]
    if name.endswith("s") and name[:-1] in NAMES:
        return [raw[:-1], *NAMES[name[:-1]]]
    return None


def fill(sentence, answer):
    """The sentence as the student sees it once the blank is filled (the same rule as makeSentenceNodes in app.js)."""
    def put(m):
        ending = m.group(1) or ""
        if not answer:
            return " " + ending
        if answer.endswith(ending):
            return answer
        if re.search(r"[^aeiou]y$", answer) and ending.endswith("d"):
            return answer[:-1] + "ied"
        return answer + ending
    sentence = re.sub(r"(?:_{3,}|＿+)(?:(s|es|d|ed|ing|ly)\b)?", put, sentence)
    return re.sub(r"【[^】]*】|（[^）]*）|\([^()]*[\u4e00-\u9fff][^()]*\)", " ", sentence).replace("’", "'")


def tag(sentences):
    """-> {sentence: [(word, lemma, part of speech), …]}"""
    nlp, out = spacy.load("en_core_web_sm", exclude=["ner", "parser"]), {}
    for text, doc in zip(sentences, nlp.pipe(sentences, batch_size=256)):
        tokens, k, words = list(doc), 0, []
        for m in TOKEN.finditer(text):
            while k < len(tokens) - 1 and tokens[k].idx + len(tokens[k]) <= m.start():
                k += 1
            words.append((m.group(0), tokens[k].lemma_.lower(), tokens[k].pos_))
        out[text] = words
    return out


def unit_words(unit, tags, own):
    """-> the unit's SENTENCE_WORDS value and the words without a meaning"""
    entries, index = [], {}
    count = collections.defaultdict(collections.Counter)  # form -> {entry: times}
    around = collections.defaultdict(set)                 # "before|form|after" and its two halves -> entries
    where, missing = [], {}
    for sentence, translation, answer in unit["sentences"]:
        words = tags[fill(sentence, answer)]
        forms = [w.lower().strip("'") for w, _, _ in words]
        for i, (raw, lemma, pos) in enumerate(words):
            form = forms[i]
            e = entry(form, lemma, pos, raw.strip("'"), translation) if form else None
            if not e:
                if len(form) > 1:
                    missing[form] = sentence
                continue
            if e[1] and e[0].lower() in own:
                e = e + own[e[0].lower()]
            k = index.setdefault(json.dumps(e), len(entries))
            if k == len(entries):
                entries.append(e)
            count[form][k] += 1
            before, after = forms[i - 1] if i else "", forms[i + 1] if i + 1 < len(forms) else ""
            keys = {f"{before}|{form}|{after}", f"{before}|{form}|", f"|{form}|{after}"}
            for c in keys:
                around[c].add(k)
            where.append((form, k, keys))
    usual = {form: c.most_common(1)[0][0] for form, c in count.items()}
    special = {}
    for form, k, keys in where:
        if k != usual[form]:
            special.update({c: k for c in keys if len(around[c]) == 1})
    return {"e": entries, "d": usual, "x": special}, missing


def write(unit, value):
    js = lambda v: json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    name = f"{unit['zone']}-unit{unit['unit']}-words.js"
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write("// Built by tools/lookup/build.py: pop-up meanings for the words of this unit's sentences (format: word-pop.js)\n"
                f"(window.SENTENCE_WORDS = window.SENTENCE_WORDS || {{}})[\"{unit['zone']}-{unit['unit']}\"] = {{\"e\":[\n" + ",\n".join(map(js, value["e"]))
                + f"\n],\n\"d\":{js(value['d'])},\n\"x\":{js(value['x'])}}};\n")
    for page in unit["pages"]:
        add_scripts(page, name)


def add_scripts(page, words=None):
    """The words file and word-pop.js go in front of the page's own app script; shared files get the new version."""
    path = os.path.join(ROOT, page)
    html = open(path, encoding="utf-8").read()
    html = re.sub(r"[ \t]*<script src=\"(?:[\w-]+-words|word-pop)\.js[^\n]*\n", "", html.replace("gsat-words.js", "gsat~words.js")).replace("gsat~words.js", "gsat-words.js")
    tags = "".join(f'\\1<script src="{f}?v={VERSION}"></script>\n' for f in ([words] if words else []) + ["word-pop.js"])
    html, n = re.subn(r"([ \t]*)(?=<script src=\"(?:app|colloc-app|cf|wf|[\w-]+-app)\.js)", tags + r"\1", html, count=1)
    if not n:  # review-arcade.html has its app script inside the page
        html, n = re.subn(r"([ \t]*)(?=<script src=\"books\.js)", tags + r"\1", html, count=1)
    assert n == 1, page
    html = re.sub(r"((?<![\w-])(?:app|cf|wf)\.js|styles\.css)\?v=\w+", rf"\g<1>?v={VERSION}", html)
    open(path, "w", encoding="utf-8").write(html)


def work(job):
    units, own = job
    texts = sorted({fill(s, a) for u in units for s, _, a in u["sentences"]})
    tags, missing = tag(texts), {}
    for u in units:
        value, lost = unit_words(u, tags, own.get(u["zone"], {}))
        write(u, value)
        missing.update(lost)
    return missing


def main():
    units = json.loads(subprocess.run(["node", os.path.join(HERE, "collect.js")], capture_output=True, check=True).stdout)
    own = collections.defaultdict(dict)  # zone -> word -> [unit, card index] of its own flashcard
    for u in units:
        for word, i in u["cards"]:
            own[u["zone"]].setdefault(word.lower(), [u["unit"], i])
    if sys.argv[2:]:
        units = [u for u in units if u["zone"] in sys.argv[2:]]
    missing = {}
    with multiprocessing.Pool() as pool:
        for lost in pool.imap_unordered(work, [(units[i:i + 40], own) for i in range(0, len(units), 40)]):
            missing.update(lost)
    for page in ("cf-wrong.html", "review-arcade.html"):  # these load each unit's words file when it is needed
        add_scripts(page)
    print(len(units), "units;", len(missing), "words without a meaning (looked up online when used):")
    for form, sentence in sorted(missing.items()):
        print(f"  {form}: {sentence[:90]}")


if __name__ == "__main__":
    main()
