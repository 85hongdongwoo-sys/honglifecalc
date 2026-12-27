// 매님 움직이는 그래프 자리 (money-btn.js 와 같은 틀). <script src="/assets/quake3d/motion-btn.js" data-mw="lens|wave|exp|tri|beam" defer>
import { text } from './money-text.js';
import { words } from './motion-text.js';
(function () {
  var $ = function (id) { return document.getElementById(id); }, me = document.currentScript || document.querySelector('script[data-mw]'), kind = me && me.getAttribute('data-mw'), cc = me && me.getAttribute('data-cc'), out = $((me && me.getAttribute('data-out')) || 'out');
  if (!kind || !out || $('mv-btn')) return;
  var lang = document.documentElement.lang || 'en', L2 = lang.slice(0, 2).toLowerCase(), t = text(lang), w = words(lang, kind), sg = /^\/sg\//.test(location.pathname);
  var loc = window.HLLOC || (sg ? 'en-SG' : { en: 'en-US', es: 'es-MX', id: 'id-ID' }[L2] || lang), cur = window.HLCUR || (sg ? ['$', ''] : { en: ['$', ''], es: ['$', ''], id: ['Rp ', ''] }[L2] || ['', '']);
  if (cc) { loc = { us: 'en-US', ca: 'en-CA', jp: 'ja-JP', uk: 'en-GB', de: 'de-DE', gw: 'ko-KR' }[cc]; cur = { us: ['$', ''], ca: ['$', ''], jp: ['', '円'], uk: ['£', ''], de: ['', ' €'], gw: ['', '원'] }[cc]; }
  var dc = (1.5).toLocaleString(loc).indexOf(',') > 0;
  function num(id) { var s = String($(id).value).replace(/[٠-٩]/g, function (c) { return c.charCodeAt(0) - 1632; }).replace(/٫/g, '.').replace(/[\s\u00a0\u202f]/g, ''); return parseFloat(dc ? s.replace(',', '.') : s.replace(/,/g, '')); }  // 쪽 계산기의 val() 과 같게 읽는다
  if (!w) return;
  var IDS = { lens: ['f', 'dob', 'ho'], wave: ['am', 'lam', 'fr', 'ph', 'dr'], exp: ['x0', 'r', 't', 'md'], tri: ['a', 'b', 'c'], beam: ['ty', 'P', 'Lb', 'E', 'I'] }[kind];
  function read() { var o = {}; IDS.forEach(function (k) { var s = $(k) ? String($(k).value).trim() : ''; o[k] = s === '' ? NaN : num(k); }); return o; }
  function write(k, x) { var e = $(k); if (!e) return; e.value = dc ? String(x).replace('.', ',') : String(x); e.dispatchEvent(new Event('input', { bubbles: true })); }
  var small = 'min-height:30px;height:auto;width:auto;min-width:0;margin:0;font:inherit;font-size:12.5px;font-weight:400;line-height:1.2;padding:6px 12px;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;text-transform:none;letter-spacing:0;';
  var css = document.createElement('style');
  css.textContent = '.mv-row{display:flex;justify-content:flex-end;margin:14px 0 0}.mv-row,.mv-note,.mv-box{grid-column:1/-1}html:root body #mv-btn{' + small + 'box-shadow:0 1px 3px rgba(28,33,64,.10)}html:root body #mv-btn[aria-expanded=true]{background:#efeefe}' +
    '.mv-box{margin:10px 0 0;border:1px solid #e3e5f4;border-radius:14px;overflow:hidden;background:#000;color:#fff;min-width:0}.mv-hold{min-height:510px;display:flex;align-items:center;justify-content:center;font-size:13px}@media (max-width:600px){.mv-hold{min-height:530px}}.mv-top{display:flex;justify-content:space-between;gap:10px;padding:12px 14px 0;align-items:flex-start}html:root body .mv-big{margin:0;font-size:22px;font-weight:500;line-height:1.35;color:inherit;font-variant-numeric:tabular-nums;overflow-wrap:anywhere;min-width:0}.mv-big small{display:block;font-size:13px;font-weight:400;opacity:.88}' +
    '.mv-ctl{display:flex;gap:6px;flex:none}html:root body .mv-ctl button,html:root body .mv-pal .mv-rst{' + small + 'font-size:12px;padding:5px 10px;box-shadow:none}.mv-ch{height:330px;overflow:hidden}.mv-ch canvas{display:block}@media (max-width:600px){.mv-ch{height:290px}}.mv-bar{background:#fff;color:#1c2140;padding:12px 14px;font-size:13px;line-height:1.55;display:grid;grid-template-columns:minmax(0,1fr);gap:10px}' +
    '.mv-pal{display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center;padding-bottom:12px;border-bottom:1px solid #e8e6f2}.mv-pal[hidden]{display:none}.mv-pal div{display:flex;align-items:center;gap:8px}.mv-pal b{min-width:28px;font-size:12px;font-weight:500}html:root body .mv-pal [data-c]{width:24px;height:24px;min-width:0;min-height:0;padding:0;margin:0;border-radius:50%;border:1px solid #b9b6c6;box-shadow:none;cursor:pointer}html:root body .mv-pal [data-c][aria-pressed=true]{outline:2px solid #6a62c9;outline-offset:2px}' +
    '.mv-pal label{position:relative;width:24px;height:24px;border-radius:50%;margin:0;overflow:hidden;border:1px solid #b9b6c6;background:conic-gradient(#f66,#fd6,#6d8,#6cf,#96f,#f6b,#f66);cursor:pointer;flex:none}html:root body .mv-pal label input{position:absolute;inset:0;width:100%;height:100%;opacity:0;margin:0;padding:0;border:0;min-height:0;cursor:pointer}' +
    '.mv-sl{display:flex;align-items:center;gap:10px;margin:0;font-weight:400}.mv-sl span{white-space:nowrap;flex:none}html:root body .mv-sl input{flex:0 1 320px;width:100%;max-width:320px;min-width:0;height:24px;min-height:0;margin:0;padding:0;border:0;box-shadow:none;background:none;accent-color:#7c81d8}.mv-rd{display:flex;flex-wrap:wrap;gap:4px 18px}.mv-rd b{font-weight:500;color:#3c3489}.mv-note{display:none;font-size:13px;color:#5b6290;margin:8px 0 0}';
  document.head.appendChild(css);
  var row = document.createElement('div'), btn = document.createElement('button'), note = document.createElement('p'), box = null, app = null, io = null, busy = null, wait = null, KEY = 'hl3d';
  row.className = 'mv-row'; btn.type = 'button'; btn.id = 'mv-btn'; row.appendChild(btn); note.className = 'mv-note'; note.setAttribute('role', 'status');
  var form = $('form'), par = out.parentNode, two = window.innerWidth > 700 && ((form && form.parentNode === par) || (/grid/.test(getComputedStyle(par).display) && getComputedStyle(par).gridTemplateColumns.trim().split(/\s+/).length > 1)); (two ? par.parentNode : par).insertBefore(row, (two ? par : out).nextSibling); // 결과와 표 아래에 (위쪽에 그림이 두 개 겹치지 않게, 2026-12-27)
  row.parentNode.insertBefore(note, row.nextSibling);
  function pref(v) { try { if (v == null) return localStorage.getItem(KEY); localStorage.setItem(KEY, v); } catch (e) {} return null; }
  function label() { btn.textContent = box ? t.hide : t.open; btn.setAttribute('aria-expanded', box ? 'true' : 'false'); }
  function close() { busy = null; if (io) { io.disconnect(); io = null; } if (app) { try { app.unmount(); } catch (e) {} app = null; } if (box) { box.remove(); box = null; } label(); }
  function reserve() { box = document.createElement('div'); box.className = 'mv-box'; box.innerHTML = '<div class="mv-hold">' + t.load + '</div>'; note.parentNode.insertBefore(box, note.nextSibling); label(); }
  function load() { if (window.HLMOTION) return Promise.resolve(); if (!wait) wait = new Promise(function (ok, no) { var s = document.createElement('script'); s.src = '/assets/quake3d/motion.js?v=' + __MW_VER__; s.async = true; s.onload = function () { window.HLMOTION ? ok() : no(); }; s.onerror = function () { wait = null; no(); }; document.head.appendChild(s); }); return wait; }
  function start(auto) { if (!box || busy === box) return; var my = busy = box, bad = function () { if (box !== my) return; close(); if (!auto) { note.textContent = t.fail; note.style.display = 'block'; } }; load().then(function () { if (box !== my) return; try { app = window.HLMOTION.mount(kind, box, { t: t, w: w, loc: loc, read: read, write: write }); } catch (e) { bad(); } }, bad); }
  var poke = function () { if (app) app.refresh(); }; (form || document).addEventListener('input', poke); (form || document).addEventListener('change', poke);
  btn.addEventListener('click', function () { note.style.display = 'none'; if (box) { pref('0'); close(); btn.focus({ preventScroll: true }); return; } pref('1'); reserve(); start(false); });
  label(); var net = navigator.connection || {};
  if (pref() !== '0' && !net.saveData && !/2g/.test(net.effectiveType || '') && window.IntersectionObserver) {
    reserve(); var watch = function () { if (!box || app || busy) return; io = new IntersectionObserver(function (e) { if (!e[e.length - 1].isIntersecting) return; io.disconnect(); io = null; start(true); }, { rootMargin: '0px 0px -80px 0px' }); io.observe(box); }, later = function () { window.requestIdleCallback ? requestIdleCallback(watch, { timeout: 1500 }) : setTimeout(watch, 300); };
    if (document.readyState === 'complete') later(); else window.addEventListener('load', later);
  }
})();
