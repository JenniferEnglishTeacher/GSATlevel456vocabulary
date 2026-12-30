// Sends 學測／會考 past-exam (gsat-exam, cap-exam) and listening (gsat-listening, cap-listening) results
// to the teacher's GSAT tracker sheet through tracker.js (GsatTracker.logTest).
// Past exams: logged when a round finishes (quiz.js fires "quiz-result-ready"); the 錯題重做 round is not logged.
// Listening: logged automatically once every question on the page has been checked, and any time the student
// presses 「📤 送出成績給老師」 (partial progress). The same finished result is never sent twice.
(function () {
  "use strict";
  const path = location.pathname;
  const file = path.split("/").pop() || "";
  const folder = (path.match(/\/(gsat-exam|cap-exam|gsat-listening|cap-listening|cap-mock)\//) || [])[1];
  if (!folder) return;
  const year = (file.match(/(\d{2,3})/) || [])[1] || (/all/.test(file) ? "all" : "");
  const LEVEL = { "gsat-exam": "學測歷屆", "cap-exam": "會考歷屆", "gsat-listening": "學測聽力", "cap-listening": "會考聽力", "cap-mock": "會考聽力模擬" }[folder];
  const TYPE = /listening|mock/.test(folder) ? "Listening 聽力" : "Past exam 歷屆試題";
  const label = (document.title || "").replace(/\s+/g, " ").trim().slice(0, 80);

  const tracker = () => window.GsatTracker && window.GsatTracker.enabled ? window.GsatTracker : null;

  // Share the student's name with the quiz-dashboard recorder that some of these pages also load.
  function syncNames() {
    const T = tracker();
    if (!T) return;
    const KEY = "jenniferQuizStudentProfileV1";
    let other = "";
    try { other = String((JSON.parse(localStorage.getItem(KEY) || "{}").studentName) || "").trim(); } catch (e) { /* ignore */ }
    const mine = T.getName();
    if (!mine && other) T.setName(other);
    else if (mine && !other) { try { localStorage.setItem(KEY, JSON.stringify({ studentName: mine })); } catch (e) { /* ignore */ } }
  }

  function log(total, correct, wrongNumbers, extra) {
    const T = tracker();
    if (!T || !total) return Promise.resolve(false);
    syncNames();
    return T.logTest({
      type: TYPE, level: LEVEL, group: year, total, correct,
      wrong: wrongNumbers.map(n => ({ w: "Q" + n, key: LEVEL + year + "-Q" + n })),
      label: label + (extra ? "｜" + extra : "")
    });
  }

  // ---------- Past exams ----------
  if (/exam$/.test(folder)) {
    document.addEventListener("quiz-result-ready", event => {
      const meta = document.querySelector("#meta");
      if (meta && /錯題重做/.test(meta.textContent)) return; // retry round only re-does wrong items
      const d = event.detail || {};
      const wrongNumbers = String(d.mistakeQuestionNumbers || "").split(/\s*,\s*/).filter(Boolean);
      log(Number(d.total) || 0, Number(d.correct) || 0, wrongNumbers);
    });
    return;
  }

  // ---------- Listening ----------
  const SENT_KEY = "gsat456-listening-sent:" + path;
  function snapshot() {
    const links = [...document.querySelectorAll("#qmap a")];
    const done = links.filter(a => a.classList.contains("ok") || a.classList.contains("bad"));
    return {
      total: links.length,
      done: done.length,
      correct: done.filter(a => a.classList.contains("ok")).length,
      wrong: done.filter(a => a.classList.contains("bad")).map(a => a.dataset.n || a.textContent.trim()),
      sig: links.map(a => a.classList.contains("ok") ? "1" : a.classList.contains("bad") ? "0" : "-").join("")
    };
  }
  const lastSent = () => { try { return localStorage.getItem(SENT_KEY) || ""; } catch (e) { return ""; } };
  const markSent = sig => { try { localStorage.setItem(SENT_KEY, sig); } catch (e) { /* ignore */ } };

  let busy = false;
  async function sendNow(manual) {
    const s = snapshot();
    if (busy || !s.done) { if (manual) alert("還沒有批改過的題目。請先作答（頁面有「對答案」按鈕時，請按一下）。"); return; }
    if (s.sig === lastSent()) { if (manual) alert("這份成績已經送給老師了。"); return; }
    busy = true;
    const extra = s.done < s.total ? "部分作答 " + s.done + "/" + s.total : "";
    const ok = await log(s.done, s.correct, s.wrong, extra);
    if (ok) markSent(s.sig);
    busy = false;
  }

  function start() {
    const tally = document.querySelector("#tally");
    if (!tally || !document.querySelector("#qmap")) return;
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = "📤 送出成績給老師";
    btn.style.cssText = "margin-left:8px;padding:4px 10px;border:1px solid #087f8c;border-radius:8px;background:#fff;color:#087f8c;font-weight:700;cursor:pointer;font-size:13px";
    btn.addEventListener("click", () => sendNow(true));
    tally.insertAdjacentElement("afterend", btn);
    // auto-send once the whole page has been checked
    new MutationObserver(() => {
      const s = snapshot();
      if (s.total && s.done === s.total && s.sig !== lastSent()) setTimeout(() => sendNow(false), 800);
    }).observe(tally, { childList: true, characterData: true, subtree: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
