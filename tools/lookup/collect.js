// Prints every English sentence of the site as JSON, one entry per unit: { zone, unit, pages: [html…], cards: [[word, index]…], sentences: [[sentence, 中文, answer]…] }
// Used by build.py. Reads books.js and each {zone}-unitN-data.js (plus the unit's online-quiz data file).
const fs = require("fs"), path = require("path"), vm = require("vm");
process.chdir(path.join(__dirname, "../.."));
const read = file => fs.readFileSync(file, "utf8");
const run = (code, more = "") => { const c = vm.createContext({}); c.window = c; vm.runInContext(code + more, c); return c; };
const { VOCAB_ZONES } = run(read("books.js"));
const units = [];
for (const [zone, cfg] of Object.entries(VOCAB_ZONES)) {
  for (const unit of cfg.exam ? [] : cfg.units) {
    const data = `${zone}-unit${unit}-data.js`;
    const page = cfg.page.replace("{u}", unit).split("#")[0];
    if (!fs.existsSync(data)) { console.error("no data file:", data); continue; }
    const sentences = [], cards = [], pages = [page];
    const add = (sentence, zh, answer) => { if (sentence) sentences.push([sentence, zh || "", answer || ""]); };
    const w = run(read(data));
    if (w.FLASHCARD_UNITS) {
      for (const u of Object.values(w.FLASHCARD_UNITS)) {
        u.cards.forEach((c, i) => {
          cards.push([c.word, i]);
          add(c.sentence, c.translation, c.answer || c.word);
          add(c.advSentence, c.advTranslation);
        });
        for (const q of u.quiz || []) add(q.question, (u.cards[q.vi] || {}).translation, (q.options.find(o => o.letter === q.answer) || {}).text);
      }
    } else if (w.COLLOC_UNIT) {
      for (const i of w.COLLOC_UNIT.items) {
        const answer = i.pa || i.o[i.a];
        add(i.s, i.st, answer);
        add(i.q, i.zh, answer);
        add(i.w, i.zh);
        add(i.sq, i.st, i.o[i.a]);
      }
    } else if (w.CF_UNIT) {
      for (const g of w.CF_UNIT.groups) {
        g.words.forEach(x => add(x.s, x.t));
        g.qs.forEach(q => { add(q.full, q.t); add((q.ctx || "").replace(/\[\[|\]\]/g, ""), q.t); });
      }
    } else if (w.WF_UNIT) w.WF_UNIT.fams.forEach(f => f.items.forEach(i => add(i.full, i.t)));
    const quiz = cfg.quiz.replace("{uu}", String(unit).padStart(2, "0")).replace("{u}", unit).split("#")[0];
    const quizData = quiz.replace(".html", "-data.js");
    if (quiz !== page && fs.existsSync(quizData)) {
      pages.push(quiz);
      const q = run(read(quizData), "\n;this.V = VOCAB; this.M = MCQS;");
      q.V.forEach(v => add(v.sentence.replace("{{BLANK}}", "____"), v.cn, v.answer || v.word));
      q.M.forEach(m => add(m.q, "", m.options[m.answer]));
    }
    units.push({ zone, unit, pages, cards, sentences });
  }
}
process.stdout.write(JSON.stringify(units));
