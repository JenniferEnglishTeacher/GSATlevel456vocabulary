/* Word pop-up for example sentences: hover or tap any word to see its 英文／中文 meaning next to it and hear it.
   Loaded by every flashcard, collocation, confusables, word-formation, quiz and review page.
   Meanings: {zone}-unit{N}-words.js, built by tools/lookup/build.py:
     SENTENCE_WORDS["g-1"] = { e: [[word, pos, 中文, English, unit?, cardIndex?], …],
                               d: { form: index in e },              the usual meaning in this unit
                               x: { "before|form|after": index } }   where the neighbouring words call for another one
   app.js makes its own word buttons and calls WordPop.bind; elsewhere the text of SELECTORS is wrapped here.
   An element (or a parent) with data-words="zone-unit" uses that unit's words, loaded when first needed. */
(function () {
  "use strict";
  const SELECTORS = [
    ".quiz-question",                                                   // MCQ practice under the flashcards
    ".cx-sent", ".cx-phr", ".cx-stem", ".cx-fb-sent", ".cx-colloc",       // 搭配詞
    ".cf-sent > p:first-child", ".cf-q-text", ".cf-fb > p:not(.cf-tr):not(.cf-fb-tip):not(.wf-tip)", ".wf-ps", // 易混淆字, 詞類變化
    "#p2-question-text", ".full-sentence-block",                         // online quiz
    ".sentence.long", ".ex", ".wi-ex"                                    // review-arcade.html
  ].join(",");
  const SKIP = "button, a, input, select, textarea, script, style, .word-pop, .pop-word, .lookup-word, .cx-sent span, .cx-fb-sent span, .cx-colloc span, .full-sentence-block .cn, .ex i, .cf-tr, .wf-stem, .wf-n, .wf-done, .blank";
  const WORD = /[A-Za-zÀ-ÿ][A-Za-zÀ-ÿ'’]*/g;
  const store = window.SENTENCE_WORDS = window.SENTENCE_WORDS || {};
  const HOME = Object.keys(store)[0] || "";
  const VERSION = ((document.currentScript || {}).src || "").split("?")[1] || "";
  const norm = s => String(s).toLowerCase().replace(/’/g, "'").replace(/^'+|'+$/g, "");

  // ---------- meanings ----------
  const loading = {};
  function load(key) {
    if (store[key] || !/^\w+-\d+$/.test(key)) return Promise.resolve(store[key]);
    return loading[key] = loading[key] || new Promise(done => {
      const tag = document.createElement("script");
      tag.src = `${key.replace("-", "-unit")}-words.js${VERSION ? "?" + VERSION : ""}`;
      tag.onload = tag.onerror = () => { if (!store[key]) delete loading[key]; done(store[key]); };
      document.head.append(tag);
    });
  }
  const keyOf = el => (el.closest("[data-words]") || { dataset: { words: HOME } }).dataset.words;

  // The words just before and after an element in its sentence ("" at either end).
  function neighbours(el) {
    const box = el.closest(SELECTORS + ", #sentence, #p1-sentence") || el.parentElement;
    const words = [...box.querySelectorAll(".pop-word, .lookup-word")];
    const i = words.indexOf(el);
    const pick = (node, last) => { const m = node && norm(node.dataset.w || node.textContent).match(WORD); return m ? norm(m[last ? m.length - 1 : 0]) : ""; };
    return [pick(words[i - 1], true), pick(words[i + 1], false)];
  }
  function find(data, form, before, after) {
    if (!data) return null;
    for (const f of [form, form.replace(/'s$/, "")]) {
      const i = data.x[`${before}|${f}|${after}`] ?? data.x[`${before}|${f}|`] ?? data.x[`|${f}|${after}`] ?? data.d[f];
      if (i != null) return data.e[i];
    }
    return null;
  }
  // -> { word, say, pos, english, chinese, unit?, cardIndex?, load? } for a word element
  function lookup(el, text) {
    const full = String(text || el.textContent).replace(/^['’-]+|['’-]+$/g, "");
    const say = full.replace(/['’]s$/i, "");
    const form = norm(text || el.textContent);
    const [before, after] = neighbours(el);
    const key = keyOf(el);
    const describe = entry => {
      if (!entry) return null;
      const [word, pos, chinese, english, unit, cardIndex] = entry;
      if (/'/.test(word)) return { word: word, base: word, say: full, pos, english, chinese }; // don't, it's
      const same = word.toLowerCase() === say.toLowerCase();
      return { word: same ? word : /^[A-Z]/.test(word) ? say : say.toLowerCase(), base: word, pos: same ? pos : [pos, `原形 ${word}`].filter(Boolean).join(" · "), english, chinese, unit, cardIndex };
    };
    const info = Object.assign({ word: say, say }, describe(find(store[key], form, before, after)));
    if (!info.chinese) info.load = async () => describe(find(await load(key), form, before, after)) || online(say);
    return info;
  }
  // Not in the word files (a brand-new sentence): ask online.
  async function online(word) {
    const w = encodeURIComponent(norm(word));
    const [en, zh] = await Promise.all([
      fetch(`https://api.dictionaryapi.dev/api/v2/entries/en/${w}`).then(r => r.ok ? r.json() : null).then(d => d?.[0]?.meanings?.[0]?.definitions?.[0]?.definition).catch(() => ""),
      fetch(`https://api.mymemory.translated.net/get?q=${w}&langpair=en|zh-TW`).then(r => r.ok ? r.json() : null).then(d => d?.responseData?.translatedText).catch(() => "")
    ]);
    return { english: en || "No definition found.", chinese: zh || "找不到中文字義。" };
  }

  // ---------- speech ----------
  function speak(text) {
    if (!("speechSynthesis" in window)) return;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text === "sb" ? "somebody" : text === "sth" ? "something" : text);
    u.lang = "en-US"; u.rate = 0.92;
    speechSynthesis.speak(u);
  }

  // ---------- the pop-up ----------
  let pop = null, anchor = null, hideTimer = 0, speakTimer = 0;
  function build() {
    const css = document.createElement("style");
    css.textContent = `
.word-pop{position:fixed;z-index:9999;box-sizing:border-box;width:min(340px,calc(100vw - 16px));border:1px solid #cbbdf3;border-radius:10px;padding:12px 14px;background:#fff;box-shadow:0 16px 40px rgba(24,43,61,.22);color:#182b3d;text-align:left;font-family:inherit;font-weight:400;font-style:normal}
.word-pop[hidden]{display:none}
.word-pop-head{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.word-pop-say{border:0;background:#efeafb;border-radius:999px;width:30px;height:30px;padding:0;cursor:pointer;align-self:center;font-size:14px}
.word-pop-word{font-size:19px;color:#3d2a85}
.word-pop-pos{color:#b3492f;font-size:13px;font-weight:700}
.word-pop p.word-pop-en{margin:8px 0 4px;font-size:15px;line-height:1.45;color:#182b3d}
.word-pop p.word-pop-zh{margin:0;font-size:16px;line-height:1.45;font-weight:700;color:#05606b}
.word-pop-open{border:0;background:none;padding:0;margin-top:8px;color:#4b3590;font-weight:700;font-size:13px;cursor:pointer}
.word-pop-open:hover{text-decoration:underline}
span.pop-word,.lookup-word{cursor:pointer;border-radius:4px}
span.pop-word:hover,span.pop-word.active,.lookup-word.active{background:#e4dbfb;color:#3d2a85}`;
    document.head.append(css);
    pop = document.createElement("div");
    pop.className = "word-pop";
    pop.hidden = true;
    pop.setAttribute("role", "tooltip");
    pop.innerHTML = `<div class="word-pop-head"><button type="button" class="word-pop-say" aria-label="Listen">🔊</button><b class="word-pop-word"></b><span class="word-pop-pos"></span></div><p class="word-pop-en"></p><p class="word-pop-zh"></p><button type="button" class="word-pop-open"></button>`;
    document.body.append(pop);
    pop.addEventListener("pointerenter", () => clearTimeout(hideTimer));
    pop.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") hide(250); });
    pop.addEventListener("click", e => e.stopPropagation());
    pop.querySelector(".word-pop-say").addEventListener("click", () => speak(pop.dataset.say || ""));
    document.addEventListener("pointerdown", e => {
      if (!pop.hidden && !pop.contains(e.target) && !e.target.closest(".pop-word, .lookup-word")) hide(0);
    });
    // Scrolling: the pop-up stays with the word the mouse (or last tap) is on, and closes once that word is left behind.
    window.addEventListener("scroll", () => {
      if (pop.hidden) return;
      const r = anchor.getBoundingClientRect();
      if (anchor.matches(":hover") && r.bottom > 0 && r.top < window.innerHeight) place();
      else hide(0);
    }, { passive: true });
    document.addEventListener("keydown", e => { if (e.key === "Escape") hide(0); });
  }
  function show(el, info) {
    clearTimeout(hideTimer);
    document.querySelectorAll(".pop-word.active, .lookup-word.active").forEach(n => n.classList.remove("active"));
    anchor = el;
    el.classList.add("active");
    if (info.load) {
      const more = info.load;
      delete info.load;
      Object.assign(info, { english: "Looking up…", chinese: "查詢中…" });
      more().then(result => {
        Object.assign(info, result);
        if (anchor === el && !pop.hidden) show(el, info);
      });
    }
    pop.dataset.say = info.say;
    pop.querySelector(".word-pop-word").textContent = info.word;
    pop.querySelector(".word-pop-pos").textContent = info.pos || "";
    pop.querySelector(".word-pop-en").textContent = info.english || "";
    pop.querySelector(".word-pop-zh").textContent = info.chinese || "";
    const open = pop.querySelector(".word-pop-open");
    open.hidden = !info.open;
    open.textContent = info.openLabel || "";
    open.onclick = info.open ? () => { hide(0); info.open(); } : null;
    pop.hidden = false;
    place();
  }
  function place() { // above the word when there is room, so the rest of the sentence stays readable
    const r = [...anchor.getClientRects()][0] || anchor.getBoundingClientRect();
    const w = pop.offsetWidth, h = pop.offsetHeight;
    const top = r.top - h - 8 >= 8 ? r.top - h - 8 : Math.min(r.bottom + 8, Math.max(8, window.innerHeight - h - 8));
    pop.style.left = `${Math.min(Math.max(8, r.left + r.width / 2 - w / 2), window.innerWidth - w - 8)}px`;
    pop.style.top = `${top}px`;
  }
  function hide(delay = 200) {
    clearTimeout(hideTimer);
    const now = () => {
      if (pop) pop.hidden = true;
      document.querySelectorAll(".pop-word.active, .lookup-word.active").forEach(n => n.classList.remove("active"));
    };
    if (delay) hideTimer = setTimeout(now, delay); else now();
  }
  function enter(el, info) {
    show(el, info);
    clearTimeout(speakTimer);
    speakTimer = setTimeout(() => speak(info.say), 180);
  }
  function leave() { clearTimeout(speakTimer); hide(250); }
  function press(el, info) { clearTimeout(speakTimer); show(el, info); speak(info.say); }

  // For pages that make their own word buttons. info: an object, or a function returning one when the word is first used.
  function bind(el, info) {
    let made = typeof info === "function" ? null : info;
    const get = () => made || (made = info());
    el.classList.add("pop-word");
    el.addEventListener("pointerenter", e => { if (e.pointerType === "mouse") enter(el, get()); });
    el.addEventListener("pointerleave", e => { if (e.pointerType === "mouse") leave(); });
    el.addEventListener("click", e => { e.stopPropagation(); press(el, get()); });
  }

  // ---------- plain text: wrap each word ----------
  function wrap(box) {
    const walker = document.createTreeWalker(box, NodeFilter.SHOW_TEXT, {
      acceptNode: n => n.parentElement.closest(SKIP) || !/[A-Za-z]/.test(n.data) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT
    });
    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(node => {
      const text = node.data, parts = document.createDocumentFragment();
      let at = 0;
      for (const m of text.matchAll(WORD)) {
        const end = m.index + m[0].length;
        const label = m[0].length === 1 && !/^[aI]$/i.test(m[0]) || /^[A-Z]$/.test(m[0]) && /^[:：.]/.test(text.slice(end)); // "A:", "B:" speakers
        const ending = /[_＿\d]/.test(text[m.index - 1] || "") || (m.index === 0 && /^(s|es|d|ed|ing|ly)$/.test(m[0]) && node.previousSibling && node.previousSibling.nodeType === 1); // "____s", "18th"
        if (label || ending) continue;
        parts.append(text.slice(at, m.index));
        const span = document.createElement("span");
        span.className = "pop-word";
        span.textContent = m[0];
        parts.append(span);
        at = end;
      }
      if (!at) return;
      parts.append(text.slice(at));
      node.replaceWith(parts);
    });
  }
  const infoOf = new WeakMap();
  const wordAt = e => {
    const el = e.target.closest && e.target.closest("span.pop-word, .lookup-word");
    if (!el) return null;
    if (!infoOf.has(el)) infoOf.set(el, lookup(el, el.dataset.word));
    return [el, infoOf.get(el)];
  };
  function start() {
    build();
    document.querySelectorAll(SELECTORS).forEach(wrap);
    new MutationObserver(list => {
      const boxes = new Set();
      list.forEach(({ target, addedNodes }) => {
        const near = target.closest && target.closest(SELECTORS);
        if (near) boxes.add(near);
        else addedNodes.forEach(n => {
          if (n.nodeType !== 1) return;
          if (n.matches(SELECTORS)) boxes.add(n);
          n.querySelectorAll(SELECTORS).forEach(x => boxes.add(x));
        });
      });
      boxes.forEach(wrap);
    }).observe(document.body, { childList: true, subtree: true });
    document.addEventListener("pointerover", e => {
      if (e.pointerType !== "mouse") return;
      const hit = wordAt(e);
      if (hit) enter(...hit);
    });
    document.addEventListener("pointerout", e => { if (e.pointerType === "mouse" && wordAt(e)) leave(); });
    window.addEventListener("click", e => { // capture: the online quiz has its own older look-up box on the same words
      const hit = wordAt(e);
      if (!hit) return;
      e.stopPropagation();
      press(...hit);
      if (typeof state !== "undefined" && state.lookedUpWords) state.lookedUpWords.add(hit[1].say); // online quiz: reported with the result
    }, true);
  }
  window.WordPop = { bind, lookup, hide, has: key => Boolean(store[key]) };
  if (document.body) start(); else document.addEventListener("DOMContentLoaded", start);
})();
