/* Hong Life Calculators — exam solve window (prova + cartão-resposta) and essay window (2026-12-23).
   Same functions as the tools-site OMR / essay windows: timer, pause, ink tools, auto-grade at time end,
   results with "redo only the wrong ones", history, video search link, difficulty vote, autosave/continue.
   Everything stays in this browser (localStorage). No deps; pdf.js (self-hosted) only for re-hosted PDFs. */
(function () {
  'use strict';
  var d = document, w = window;
  var root = d.getElementById('rdx'); if (!root) return;
  var C = JSON.parse(d.getElementById('rdx-cfg').textContent);
  var P = new URLSearchParams(location.search);
  var F = P.get('f') || '', RI = +(P.get('r') || 0), SI = P.get('s');
  var LANG = d.documentElement.lang || 'pt-BR';
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function ls(k, v) { try { if (v === undefined) return localStorage.getItem(k); if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) { return null; } }
  function jl(k, def) { try { return JSON.parse(ls(k)) || def; } catch (e) { return def; } }
  function sn(n) { n = String(n || '').split(',')[0]; if (n.split('(').length > n.split(')').length) n = n.split(' (')[0]; return n.replace(/\s+e suas Tecnologias$/, ''); } /* 'Physics (A 1-35, B 36-50)' → 'Physics' — 생성기 short_sec 과 같게 (in 2026-12-23) */
  function hms(s) { s = Math.max(0, Math.round(s)); var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), x = s % 60; return (h ? h + ':' + (m < 10 ? '0' : '') : '') + m + ':' + (x < 10 ? '0' : '') + x; }
  if (!/^\/[a-z]{2,3}\/[a-z-]+\/[a-z0-9-]+\/data\/[a-z0-9-]+\.json$/.test(F)) { root.innerHTML = '<p style="padding:20px">—</p>'; return; }
  fetch(F).then(function (r) { return r.json(); }).then(function (D) {
    var R = D.rounds[RI]; if (!R) { root.innerHTML = '<p style="padding:20px">—</p>'; return; }
    if (root.getAttribute('data-kind') === 'redacao') essay(D, R); else omr(D, R);
  }).catch(function () { root.innerHTML = '<p style="padding:20px">—</p>'; });

  function pdfFile(R) {
    var ps = (R.files || []).filter(function (x) { return x.kind === 'prova'; }), f = ps[0];
    /* 영역마다 시험지가 따로인 시험(일본 医師 A問題~F問題): 영역 이름과 같은(없으면 그 이름으로 시작하는) 파일 (jp 2026-12-23) */
    var s = SI != null && R.sections && R.sections[+SI] ? String(R.sections[+SI].name_local || '') : '';
    if (s && ps.length > 1) f = ps.filter(function (x) { return (x.label || '') === s; })[0] || ps.filter(function (x) { return (x.label || '').indexOf(s) === 0; })[0] || f;
    /* more = 같은 영역의 별책(医師 'A問題 別冊', 看護師 '午前 問題 別冊') — 우리 서버에 있으면 시험지 뒤에 이어서 그림 (2026-12-25) */
    var more = f && f.local && f.label ? ps.filter(function (x) { return x !== f && x.local && (x.label || '').indexOf(f.label + ' ') === 0; }).map(function (x) { return x.local; }) : [];
    return f ? { url: f.local || f.url, local: !!f.local, off: f.url, src: f.local ? R.pdf_src : null, more: more } : null; /* src = 우리 서버 PDF 의 출처·이용 조건 줄 (pdf_allow.json, 2026-12-25) */
  }

  /* ================================================================ OMR */
  function omr(D, R) {
    var secs = SI != null && R.sections[+SI] ? [R.sections[+SI]] : R.sections;
    var q0 = R.sections[0].from, qs = [];
    secs.forEach(function (s) { for (var q = s.from; q <= s.to; q++) qs.push(q); });
    var totalQ = R.sections[R.sections.length - 1].to - q0 + 1;
    var full = R.min ? Math.round(R.min * 60 * qs.length / totalQ) : 0;
    var VAR = (R.variants || []).filter(function (v) { return qs.indexOf(v.from) >= 0; });
    var KEY = 'rdx:' + F + ':' + RI + ':' + (SI == null ? 'all' : SI);
    var opts = (D.options || 'ABCDE').split('');
    /* 보기 수가 회차·문항마다 다를 때: 문항별(item_opts) > 회차(options) > 시험 (칠레 수학2 A–E, 텍사스 복수 선택·F–J 문항) */
    function optsOf(q) { var io = R.item_opts || {}; return io[q] ? String(io[q]).split('') : (R.options ? String(R.options).split('') : opts); }
    /* 숫자 답 정규화: 전각 숫자·공백·쉼표 소수점·앞뒤 0 ("6,25"="6.250", "040"="40", "-.2"="-0.2") */
    function nnum(s) {
      var t = String(s == null ? '' : s).replace(/[０-９．，－]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 65248); }).replace(/[\s\u2212\u2013]/g, function (c) { return /\s/.test(c) ? '' : '-'; });
      if (t.indexOf('.') >= 0 && t.indexOf(',') >= 0) t = t.replace(/,/g, ''); else t = t.replace(',', '.');
      if (!/^[+-]?(\d+\.?\d*|\.\d+)$/.test(t)) return t;
      var neg = t[0] === '-'; t = t.replace(/^[+-]/, '');
      var p = t.split('.'), i = p[0].replace(/^0+/, '') || '0', f = (p[1] || '').replace(/0+$/, '');
      var v = i + (f ? '.' + f : ''); return (neg && v !== '0' ? '-' : '') + v;
    }
    var partName = secs.map(function (s) { return sn(s.name_local); }).join(' + ');
    if (C.r_whole && secs.length > 2 && secs.length === R.sections.length) partName = C.r_whole; /* 영역 3개 이상 전체 풀기: 이름 나열 대신 (미국 2026-12-23) */
    var title = C.r_title.replace('{exam}', D.exam).replace('{year}', D.year).replace('{part}', [D.part, partName].filter(Boolean).join(' · '));
    d.title = title + ' — ' + R.label;
    var st = { marks: {}, left: full, used: 0, done: false, only: null, vari: VAR.length ? VAR[0].name : '' };
    var saved = jl(KEY, null);
    var pf = pdfFile(R);
    var varSel = VAR.length ? '<select id="rx-var" aria-label="' + esc(C.lang_choice || '') + '">' + VAR.map(function (v) { return '<option value="' + esc(v.name) + '">' + esc((C.lang_opts || {})[v.name] || v.name) + ' (' + v.from + '–' + v.to + ')</option>'; }).join('') + '</select>' : '';
    var T = C.r_tools;
    root.innerHTML =
      '<div class="ow"><div class="otop"><span class="tt">' + esc(title) + '<small>' + esc(R.label) + '</small></span>' + varSel +
      '<span class="clock" id="rx-clock">' + (full ? hms(full) : '0:00') + '</span><span class="cnt" id="rx-cnt">0 / ' + qs.length + '</span>' +
      '<button class="ob2" id="rx-pause">' + esc(C.r_pause) + '</button><button class="ob2 pri" id="rx-fin">' + esc(C.r_finish) + '</button>' +
      (pf ? '<button class="ob2" id="rx-side">' + esc(C.r_side) + '</button>' : '') +
      '<a class="ob2" href="' + esc(D.page) + '">' + esc(C.r_close) + '</a></div><div class="tbar"><i id="rx-bar"></i></div>' +
      '<div class="osp"><div class="pdfw"><div class="ink" role="toolbar">' +
      '<button data-t="view" class="on">' + esc(T.view) + '</button><button data-t="tx">' + esc(T.tx) + '</button><button data-t="pen">' + esc(T.pen) + '</button><button data-t="pen2">' + esc(T.pen2) + '</button>' +
      '<button data-t="ul">' + esc(T.ul) + '</button><button data-t="hl">' + esc(T.hl) + '</button><button data-t="er">' + esc(T.er) + '</button><i class="sep"></i>' +
      '<button id="ik-undo" title="undo">' + esc(T.undo) + '</button><button id="ik-redo" title="redo">' + esc(T.redo) + '</button><button id="ik-clear">' + esc(T.clear) + '</button>' +
      '<i class="sep"></i><button id="pz-m">−</button><span id="pz-v">100%</span><button id="pz-p">+</button>' +
      (pf ? '<a class="ob2 nt" href="' + esc(pf.url) + '" target="_blank" rel="noopener">' + esc(C.r_newtab) + '</a>' : '') + '</div>' +
      '<div class="pgv" id="rx-pgv"></div>' + (pf && pf.src ? '<p class="pdfsrc"><a href="' + esc(pf.off || pf.src.u) + '" target="_blank" rel="noopener">' + esc(pf.src.t) + '</a>' + (pf.src.lu ? ' · <a href="' + esc(pf.src.lu) + '" target="_blank" rel="noopener">' + esc(pf.src.lic) + '</a>' : '') + '</p>' : '') + '</div>' +
      '<div class="omr2"><h2>' + esc(C.r_card) + '</h2><p class="hint">' + esc(C.r_card_hint) + '</p><div class="donebar" id="rx-done"><b>' + esc(C.r_done) + '</b><small>' + esc(C.r_done_s) + '</small><div class="acts"><button class="ob2 pri" id="rx-go">' + esc(C.r_done_go) + '</button><button class="ob2" id="rx-no">' + esc(C.r_done_no) + '</button></div></div>' +
      '<div class="ob3" id="rx-grid"></div><div class="ores" id="rx-res"></div></div></div>' +
      '<div class="obot"><div><h3>' + esc(C.vote_h) + '</h3><div class="vs" id="rx-vote">' + C.votes.map(function (v, i) { return '<button class="vv" data-v="' + i + '"><b>' + esc(v) + '</b></button>'; }).join('') + '</div><p class="sm">' + esc(C.vote_note) + '</p></div>' +
      '<div><h3>' + esc(C.r_autosave_h) + '</h3><ul>' + C.r_autosave.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul></div>' +
      '<div><h3>' + esc(C.r_hist_h) + '</h3><div id="rx-hist"></div><h3 style="margin-top:12px">' + esc(C.r_other_years) + '</h3><div class="yrs">' + (D.years || []).map(function (y) { return '<a href="' + esc(y[1]) + '"' + (y[0] === D.year ? ' class="on"' : '') + '>' + y[0] + '</a>'; }).join('') + '</div></div></div></div>' +
      '<div class="pz-cover" id="rx-cover" hidden><div><b>' + esc(C.r_pause) + '</b><button class="ob2 pri" id="rx-resume">' + esc(C.r_resume) + '</button></div></div>';

    /* answer grid */
    var grid = $('#rx-grid'), html = '';
    secs.forEach(function (s) {
      html += '<div class="ar2">' + (sn(s.name_local) ? esc(sn(s.name_local)) + ' · ' : '') + s.from + '–' + s.to + '</div>';
      for (var q = s.from; q <= s.to; q++) {
        var k = keyOf(q), oq = optsOf(q), multi = k && /^[A-Z]{2,}$/.test(k) || /of:/.test(k || '') || (!!k && !/^num:/.test(k) && k.split('|').some(function (x) { return x.length > 1 && x.split('').every(function (c) { return oq.indexOf(c) >= 0; }); })); /* "14"·"CE" = 모두 골라야 정답, "14|25" = 두 개 고르는 조합 중 하나 — 숫자 보기(일본 看護師·医師)도 (jp) */ /* "14" = 둘 다 골라야 정답 (일본 看護師·薬剤師, jp) */
        if (k === '-' && oq.join('') === 'num') { html += '<div class="q2" data-q="' + q + '" data-num="1"><span>' + q + '</span><input type="text" inputmode="text" class="qnum" maxlength="8" placeholder="—" aria-label="' + q + '"></div>'; continue; } /* 채점 안 하는 숫자 입력 문항: 시험 파일 options_per_item "num" + 정답 "-" (앨버타 NR '답 여러 개', ca 2026-12-24) */
        if (/^num:/.test(k || '')) { html += '<div class="q2" data-q="' + q + '" data-num="1"><span>' + q + '</span><input type="text" inputmode="' + (/[-.,]/.test(k) ? 'text' : 'numeric') + '" class="qnum" maxlength="' + Math.max(8, k.length) + '" aria-label="' + q + '"></div>'; continue; } /* 숫자 입력 문항 "num:040" (jp 医師, 텍사스 격자 -0.2 등) */
        html += '<div class="q2" data-q="' + q + '"' + (multi ? ' data-m="1"' : '') + '><span>' + q + '</span>' + optsOf(q).map(function (o) { return '<button type="button" data-o="' + o + '">' + o + '</button>'; }).join('') + '</div>';
      }
    });
    grid.innerHTML = html;
    if (opts.length > 6) grid.classList.add('many'); /* 보기 10개(일본 基本情報 ア~コ) — 단추를 작게 */
    function keyOf(q) {
      if (VAR.length) { var v = VAR.filter(function (x) { return x.name === st.vari; })[0]; if (v && q >= v.from && q <= v.to) return v.key[q - v.from]; }
      return R.key ? R.key[q - q0] : null;
    }
    function judge(q) {
      var k = keyOf(q), a = (st.marks[q] || '').split('').sort().join('');
      if (/^num:/.test(k || '')) { var t = nnum(st.marks[q]); return !t ? 'blank' : (t === nnum(k.slice(4)) ? 'ok' : 'no'); }
      if (k === '-') return 'x';
      if (k === '*') return 'ok';
      if (!a) return 'blank';
      if (k.indexOf('|') >= 0) return k.split('|').map(function (x) { return x.split('').sort().join(''); }).indexOf(a) >= 0 ? 'ok' : 'no';
      var m2 = /^([A-Z]+)\+(\d+)of:([A-Z]+)$/.exec(k);  /* 'B+1of:ACDE' = B 와 나머지 중 1개 (독일 Heilpraktiker) */
      if (m2) { var fx = m2[1].split(''), rest = a.split('').filter(function (c) { return fx.indexOf(c) < 0; }); return fx.every(function (c) { return a.indexOf(c) >= 0; }) && rest.length === +m2[2] && rest.every(function (c) { return m2[3].indexOf(c) >= 0; }) ? 'ok' : 'no'; }
      var m = /^(\d+)of:(.+)$/.exec(k);
      if (m) { return a.length === +m[1] && a.split('').every(function (c) { return m[2].indexOf(c) >= 0; }) ? 'ok' : 'no'; }
      return a === k.split('').sort().join('') ? 'ok' : 'no';
    }
    /* 영역 "attempt": {from,to,n} — 그 구간은 먼저 답한 n개만 채점(모자라면 앞의 안 푼 문항을 빈칸으로), 나머지는 채점 제외 'x' (NEET Section B, in 2026-12-23) */
    function skipSet() {
      var sk = {};
      secs.forEach(function (s) {
        var a = s.attempt, ans = [], un = [], q; if (!a) return;
        for (q = a.from; q <= a.to; q++) (st.marks[q] ? ans : un).push(q);
        var keep = ans.slice(0, a.n).concat(un.slice(0, Math.max(0, a.n - ans.length)));
        for (q = a.from; q <= a.to; q++) if (keep.indexOf(q) < 0) sk[q] = 1;
      });
      return sk;
    }
    function drawMarks() {
      $$('.q2', grid).forEach(function (r) {
        var q = +r.getAttribute('data-q'), v = st.marks[q] || '', dis = st.only && st.only.indexOf(q) < 0;
        r.classList.toggle('off', !!dis);
        $$('button', r).forEach(function (b) { b.classList.toggle('on', v.indexOf(b.getAttribute('data-o')) >= 0); b.disabled = !!dis || st.done; });
        $$('input.qnum', r).forEach(function (n) { if (d.activeElement !== n) n.value = v; n.disabled = !!dis || st.done; });
      });
      var sk = skipSet(), act = st.only || qs, n = act.filter(function (q) { return st.marks[q] && !sk[q]; }).length, N = act.length;
      if (!st.only) secs.forEach(function (s) { if (s.attempt) N -= s.attempt.to - s.attempt.from + 1 - s.attempt.n; });
      $('#rx-cnt').textContent = n + ' / ' + N;
      $('#rx-done').classList.toggle('on', !st.done && n === N);
      if (typeof dockSync === 'function') dockSync();
    }
    grid.addEventListener('input', function (e) {
      var n = e.target.closest('input.qnum'); if (!n || st.done || paused) return;
      var q = +n.closest('.q2').getAttribute('data-q'), v = n.value.trim();
      if (v) st.marks[q] = v; else delete st.marks[q];
      drawMarks(); save();
    });
    grid.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-o]'); if (!b || st.done || paused) return;
      var r = b.closest('.q2'), q = +r.getAttribute('data-q'), o = b.getAttribute('data-o'), v = st.marks[q] || '';
      if (r.getAttribute('data-m')) v = v.indexOf(o) >= 0 ? v.replace(o, '') : v + o; else v = v === o ? '' : o;
      if (v) st.marks[q] = v; else delete st.marks[q];
      drawMarks(); save();
    });
    if ($('#rx-var')) { $('#rx-var').value = st.vari; $('#rx-var').onchange = function () { st.vari = this.value; save(); }; }
    function save() { if (!st.done) ls(KEY, JSON.stringify(st)); }
    /* 휴대폰 답안 칸 (2026-12-25): 화면 아래에 늘 붙어 있는 현재 문항 줄 + '전체 답안' 펼치기. 실제 답은 아래 답안 카드(grid) 단추를 대신 눌러 똑같이 저장·채점 */
    var MQ = w.matchMedia ? w.matchMedia('(max-width:900px)') : null, dk = null, cur = qs[0];
    if (MQ && grid.querySelector('.q2 button[data-o],.q2 input.qnum')) {
      dk = d.createElement('div'); dk.className = 'mdock'; dk.id = 'rx-dock';
      dk.innerHTML = '<div class="mdh"><b id="dk-n"></b><span id="dk-c"></span></div><div class="mdr"><button type="button" class="mdn" data-d="-1" aria-label="prev">◀</button><div class="mdo" id="dk-o"></div><button type="button" class="mdn" data-d="1" aria-label="next">▶</button></div>' +
        '<div class="mdd" id="dk-d"></div><button type="button" class="mdf" id="dk-f">' + esc(C.r_card) + ' ▲</button>';
      root.appendChild(dk);
      var omrBox = root.querySelector('.omr2'), shade = d.createElement('div'); shade.className = 'mdshade'; root.appendChild(shade);
      var closeB = d.createElement('button'); closeB.type = 'button'; closeB.className = 'mdx'; closeB.textContent = '▼'; closeB.setAttribute('aria-label', 'close'); omrBox.insertBefore(closeB, omrBox.firstChild);
      function act0() { return st.only || qs; }
      function open(on) { omrBox.classList.toggle('msheet', on); shade.classList.toggle('on', on); d.documentElement.classList.toggle('mdlock', on); if (on) { var r = grid.querySelector('.q2[data-q="' + cur + '"]'); if (r) r.scrollIntoView({ block: 'center' }); } }
      $('#dk-f').onclick = function () { open(true); };
      closeB.onclick = shade.onclick = function () { open(false); };
      dk.addEventListener('click', function (e) {
        var b = e.target.closest('button'); if (!b || paused) return;
        var A = act0(), i = A.indexOf(cur);
        if (b.classList.contains('mdn')) { cur = A[Math.min(A.length - 1, Math.max(0, i + +b.getAttribute('data-d')))]; dockSync(); return; }
        if (b.hasAttribute('data-j')) { cur = +b.getAttribute('data-j'); dockSync(); return; }
        var o = b.getAttribute('data-o'); if (!o || st.done) return;
        var row = grid.querySelector('.q2[data-q="' + cur + '"]'), rb = row && row.querySelector('button[data-o="' + o + '"]'); if (!rb) return;
        rb.click();
        if (!row.getAttribute('data-m') && st.marks[cur] && i < A.length - 1) setTimeout(function () { cur = A[i + 1]; dockSync(); }, 180);
      });
      dk.addEventListener('input', function (e) {
        var n = e.target.closest('input'); if (!n) return;
        var ri = grid.querySelector('.q2[data-q="' + cur + '"] input.qnum'); if (!ri) return;
        ri.value = n.value; ri.dispatchEvent(new Event('input', { bubbles: true }));
      });
      /* 전체 답안에서 문항 번호를 누르면 그 문항이 '지금 문항'이 됨 */
      grid.addEventListener('click', function (e) { var r = e.target.closest('.q2'); if (r) { cur = +r.getAttribute('data-q'); dockSync(); } });
      var mqf = function () { root.classList.toggle('hasdock', MQ.matches && !st.done); if (!MQ.matches) open(false); };
      if (MQ.addEventListener) MQ.addEventListener('change', mqf); else if (MQ.addListener) MQ.addListener(mqf);
    }
    function dockSync() {
      if (!dk) return;
      var A = st.only || qs; if (A.indexOf(cur) < 0) cur = A[0];
      root.classList.toggle('hasdock', MQ.matches && !st.done);
      if (st.done) { omrBoxClose(); return; }
      var row = grid.querySelector('.q2[data-q="' + cur + '"]'), v = st.marks[cur] || '', sk = skipSet();
      var ix = A.indexOf(cur) + 1; $('#dk-n').textContent = ix === cur ? cur + ' / ' + A.length : cur + ' · ' + ix + ' / ' + A.length;
      $('#dk-c').textContent = $('#rx-cnt').textContent;
      var oh = '';
      if (row && row.querySelector('input.qnum')) oh = '<input type="text" class="mdin" inputmode="' + esc(row.querySelector('input.qnum').getAttribute('inputmode') || 'text') + '" value="' + esc(v) + '" aria-label="' + cur + '">';
      else if (row) oh = $$('button[data-o]', row).map(function (b) { var o = b.getAttribute('data-o'); return '<button type="button" class="mdb' + (v.indexOf(o) >= 0 ? ' on' : '') + '" data-o="' + esc(o) + '">' + esc(o) + '</button>'; }).join('');
      var box = $('#dk-o'); if (!(box.firstChild && box.firstChild.tagName === 'INPUT' && d.activeElement === box.firstChild)) box.innerHTML = oh;
      box.classList.toggle('many', !!row && $$('button[data-o]', row).length > 5);
      var dd = $('#dk-d');
      dd.innerHTML = A.map(function (q) { return '<button type="button" data-j="' + q + '" class="' + (st.marks[q] && !sk[q] ? 'f' : '') + (q === cur ? ' c' : '') + '">' + q + '</button>'; }).join('');
      var c = dd.querySelector('.c'); if (c) dd.scrollLeft = c.offsetLeft - dd.clientWidth / 2 + c.offsetWidth / 2;
    }
    function omrBoxClose() { var b = root.querySelector('.omr2'); if (b) b.classList.remove('msheet'); var sh = root.querySelector('.mdshade'); if (sh) sh.classList.remove('on'); d.documentElement.classList.remove('mdlock'); root.classList.remove('hasdock'); }

    /* timer */
    var paused = false, last = Date.now(), tick;
    function clock() {
      var now = Date.now(), dt = (now - last) / 1000; last = now;
      if (!paused && !st.done) { st.used += dt; if (full) { st.left -= dt; if (st.left <= 0) { st.left = 0; grade(true); } } }
      var c = $('#rx-clock'); c.textContent = hms(full ? st.left : st.used); c.classList.toggle('low', full && st.left < 300);
      $('#rx-bar').style.width = full ? Math.max(0, st.left / full * 100) + '%' : '100%';
    }
    function start() { last = Date.now(); clearInterval(tick); tick = setInterval(function () { clock(); if (Math.round(st.used) % 5 === 0) save(); }, 1000); clock(); drawMarks(); }
    $('#rx-pause').onclick = function () { paused = true; $('#rx-cover').hidden = false; save(); };
    $('#rx-resume').onclick = function () { paused = false; last = Date.now(); $('#rx-cover').hidden = true; };
    $('#rx-fin').onclick = function () { grade(false); };
    $('#rx-go').onclick = function () { grade(false); };
    $('#rx-no').onclick = function () { $('#rx-done').classList.remove('on'); };
    if ($('#rx-side')) $('#rx-side').onclick = function () { var W = screen.availWidth || 1280, H = screen.availHeight || 800; w.open(pf.url, 'rdxpdf', 'left=0,top=0,width=' + Math.round(W * 0.6) + ',height=' + H); };

    function grade(timeup) {
      if (st.done) return;
      st.done = true; clearInterval(tick); clock();
      var act = st.only || qs, ok = 0, no = 0, bl = 0, wrong = [], by = {}, sk = skipSet();
      act.forEach(function (q) {
        var j = sk[q] ? 'x' : judge(q), sec = secs.filter(function (s) { return q >= s.from && q <= s.to; })[0], nm = sn(sec.name_local);
        by[nm] = by[nm] || [0, 0];
        if (j === 'x') return;
        by[nm][1]++;
        if (j === 'ok') { ok++; by[nm][0]++; } else if (j === 'no') { no++; wrong.push(q); } else { bl++; wrong.push(q); }
      });
      $$('.q2', grid).forEach(function (r) {
        var q = +r.getAttribute('data-q'); if (act.indexOf(q) < 0) return;
        var j = sk[q] ? 'x' : judge(q), k = keyOf(q) || '';
        r.classList.add(j === 'ok' ? 'ok' : (j === 'x' ? 'x' : 'no'));
        $$('button', r).forEach(function (b) { if (k && !/^num:|of:|^[*-]$/.test(k) && k.replace(/\|/g, '').indexOf(b.getAttribute('data-o')) >= 0) b.classList.add('key'); }); /* 보기 글자가 ア·1 등이어도 정답 표시 (jp) */
        if (/^num:/.test(k)) { var ni = r.querySelector('input.qnum'); if (ni) ni.title = k.slice(4); if (j !== 'ok') r.setAttribute('data-key', k.slice(4)); }
      });
      drawMarks();
      var yt = function (q) { return 'https://www.youtube.com/results?search_query=' + encodeURIComponent(C.r_video_q.replace('{exam}', D.exam).replace('{year}', D.year).replace('{q}', q)); };
      var res = $('#rx-res');
      res.innerHTML = (timeup ? '<p class="tu">' + esc(C.r_timeup) + '</p>' : '') + '<h3>' + esc(C.r_res_h) + '</h3>' +
        '<div class="tiles"><div><small>' + esc(C.r_ok) + '</small><b>' + ok + '</b></div><div><small>' + esc(C.r_wrong) + '</small><b>' + no + '</b></div><div><small>' + esc(C.r_blank) + '</small><b>' + bl + '</b></div>' +
        (D.pts ? '<div class="sc"><small>' + esc(C.r_score || '') + '</small><b>' + String(ok * D.pts[0] - no * D.pts[1]).replace('.', C.r_dec || '.') + '</b><small class="mx">/ ' + (ok + no + bl) * D.pts[0] + '</small></div>' : '') + '</div>' + /* 점수 +맞음 −틀림 / 만점 = 채점 문항 × 맞음 점수 (NEET 720) */
        '<p class="wr"><b>' + esc(C.r_by_area) + ':</b> ' + Object.keys(by).map(function (k) { return esc(k) + ' ' + by[k][0] + '/' + by[k][1]; }).join(' · ') + '</p>' +
        (wrong.length ? '<p class="wr"><b>' + esc(C.r_wrong_list) + ':</b> ' + wrong.map(function (q) { return '<a href="' + ((R.hs || []).indexOf(q) >= 0 ? D.page + '#hs-' + RI + '-' + q : yt(q)) + '" target="_blank" rel="noopener">' + q + '</a>'; }).join(', ') + '</p>' : '') +
        '<p class="wr sm">' + esc(C.r_annulled_note) + ' · ' + hms(st.used) + '</p>' +
        (C.r_attempt_note && secs.some(function (s) { return s.attempt; }) ? '<p class="wr sm">' + esc(C.r_attempt_note.replace('{n}', secs.filter(function (s) { return s.attempt; })[0].attempt.n)) + '</p>' : '') +
        '<div class="acts">' + (wrong.length ? '<a href="#" id="rx-redo">' + esc(C.r_redo) + '</a>' : '') + '<a href="#" id="rx-again">' + esc(C.r_again) + '</a>' +
        (wrong.length ? '<a class="yt" href="' + yt(wrong[0]) + '" target="_blank" rel="noopener">' + esc(C.r_video) + '</a>' : '') +
        (C.sisu && !D.undated && D.sisu !== 0 ? '<a href="' + esc(C.sisu) + '">' + esc(C.r_sisu) + '</a>' : '') + '</div>';
      res.classList.add('on'); res.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      var H = jl('rdx-hist', []); H.unshift({ k: KEY, t: title + ' · ' + R.label, ok: ok, n: ok + no + bl, d: new Date().toISOString().slice(0, 16).replace('T', ' '), w: wrong, u: location.pathname + location.search });
      ls('rdx-hist', JSON.stringify(H.slice(0, 30))); ls(KEY, null); hist();
      var rd = $('#rx-redo'); if (rd) rd.onclick = function (e) { e.preventDefault(); redo(wrong); };
      $('#rx-again').onclick = function (e) { e.preventDefault(); ls(KEY, null); location.reload(); };
    }
    function redo(list) { if (typeof cur !== 'undefined' && list && list.length) cur = list[0];
      $$('.q2', grid).forEach(function (r) { r.classList.remove('ok', 'no', 'x'); $$('button', r).forEach(function (b) { b.classList.remove('key'); }); });
      list.forEach(function (q) { delete st.marks[q]; });
      st.only = list; st.done = false; st.used = 0; st.left = full ? Math.max(60, Math.round(full * list.length / qs.length)) : 0;
      if (full) full = st.left;
      $('#rx-res').classList.remove('on'); start(); save();
      var r0 = grid.querySelector('.q2[data-q="' + list[0] + '"]'); if (r0) r0.scrollIntoView({ block: 'center' });
    }
    function hist() {
      var H = jl('rdx-hist', []).filter(function (x) { return x.k.indexOf('rdx:' + F) === 0; }).slice(0, 5);
      $('#rx-hist').innerHTML = H.length ? '<ul>' + H.map(function (x) { return '<li>' + esc(x.d) + ' · ' + esc(x.t.split(' · ').slice(-2).join(' · ')) + ' — <b>' + x.ok + '/' + x.n + '</b></li>'; }).join('') + '</ul>' : '<p class="sm">' + esc(C.r_hist_empty) + '</p>';
    }
    hist();
    /* vote */
    var vk = 'rd-vote:' + D.page, vv = ls(vk);
    var dv = function () { $$('#rx-vote .vv').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-v') === vv); }); };
    $('#rx-vote').onclick = function (e) { var b = e.target.closest('.vv'); if (!b) return; vv = b.getAttribute('data-v'); ls(vk, vv); dv(); }; dv();

    viewer(pf, 'rdx-ink:' + F + ':' + RI);
    if (saved && !saved.done && Object.keys(saved.marks || {}).length) {
      var bar = d.createElement('div'); bar.className = 'cont';
      bar.innerHTML = '<span>' + esc(C.r_continue) + '</span><button class="ob2 pri">' + esc(C.r_continue_yes) + '</button><button class="ob2">' + esc(C.r_continue_no) + '</button>';
      $('.omr2').insertBefore(bar, grid);
      var bs = $$('button', bar);
      bs[0].onclick = function () { st = saved; if (st.only) full = st.left + st.used; bar.remove(); if ($('#rx-var')) $('#rx-var').value = st.vari; start(); };
      bs[1].onclick = function () { ls(KEY, null); bar.remove(); start(); };
      drawMarks();
    } else start();
    w.addEventListener('beforeunload', save);
  }

  /* ================================================================ PDF viewer + ink */
  function viewer(pf, INK) {
    var pgv = $('#rx-pgv'), tool = 'view', zoom = 1, pages = [], ink = jl(INK, {}), redoStack = [], history = [];
    var COL = { pen: ['#1e1b4b', 2.2, 1], pen2: ['#dc2626', 2.2, 1], ul: ['#4f46e5', 2, 1], hl: ['#fde047', 14, 0.45], er: ['#fff', 18, 1] };
    $$('.ink button[data-t]').forEach(function (b) { b.onclick = function () { tool = b.getAttribute('data-t'); $$('.ink button[data-t]').forEach(function (x) { x.classList.toggle('on', x === b); }); pgv.classList.toggle('drawing', tool !== 'view'); }; });
    function saveInk() { ls(INK, JSON.stringify(ink)); }
    function draw(pi) {
      var p = pages[pi]; if (!p) return; var cv = p.ink, cx = cv.getContext('2d'); cx.clearRect(0, 0, cv.width, cv.height);
      (ink[pi] || []).forEach(function (s) {
        if (s.t === 'tx') { cx.globalAlpha = 1; cx.globalCompositeOperation = 'source-over'; cx.fillStyle = '#1e1b4b'; cx.font = Math.round(14 * cv.width / 800) + 'px Inter,sans-serif'; cx.fillText(s.s, s.p[0][0] * cv.width, s.p[0][1] * cv.height); return; }
        var c = COL[s.t]; cx.globalAlpha = c[2]; cx.globalCompositeOperation = s.t === 'er' ? 'destination-out' : (s.t === 'hl' ? 'multiply' : 'source-over');
        cx.strokeStyle = c[0]; cx.lineWidth = c[1] * cv.width / 800; cx.lineCap = 'round'; cx.lineJoin = 'round'; cx.beginPath();
        s.p.forEach(function (pt, i) { var x = pt[0] * cv.width, y = pt[1] * cv.height; if (i) cx.lineTo(x, y); else cx.moveTo(x, y); });
        if (s.t === 'ul' && s.p.length > 1) { cx.beginPath(); cx.moveTo(s.p[0][0] * cv.width, s.p[0][1] * cv.height); cx.lineTo(s.p[s.p.length - 1][0] * cv.width, s.p[0][1] * cv.height); }
        cx.stroke();
      });
      cx.globalAlpha = 1; cx.globalCompositeOperation = 'source-over';
    }
    function bind(pi) {
      var cv = pages[pi].ink, cur = null;
      function pt(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; }
      cv.addEventListener('pointerdown', function (e) {
        if (tool === 'view') return; e.preventDefault();
        if (tool === 'tx') { var s = w.prompt(C.r_tools.tx.replace(/^T\s*/, '')); if (s) { (ink[pi] = ink[pi] || []).push({ t: 'tx', s: s, p: [pt(e)] }); history.push(pi); redoStack = []; draw(pi); saveInk(); } return; }
        cv.setPointerCapture(e.pointerId); cur = { t: tool, p: [pt(e)] }; (ink[pi] = ink[pi] || []).push(cur); history.push(pi); redoStack = [];
      });
      cv.addEventListener('pointermove', function (e) { if (!cur) return; cur.p.push(pt(e)); draw(pi); });
      var end = function () { if (cur) { cur = null; saveInk(); } };
      cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', end);
    }
    $('#ik-undo').onclick = function () { var pi = history.pop(); if (pi == null || !ink[pi] || !ink[pi].length) return; redoStack.push([pi, ink[pi].pop()]); draw(pi); saveInk(); };
    $('#ik-redo').onclick = function () { var x = redoStack.pop(); if (!x) return; (ink[x[0]] = ink[x[0]] || []).push(x[1]); history.push(x[0]); draw(x[0]); saveInk(); };
    $('#ik-clear').onclick = function () { ink = {}; history = []; redoStack = []; pages.forEach(function (p, i) { draw(i); }); saveInk(); };
    function setZoom(z) { zoom = Math.max(0.5, Math.min(2.5, z)); $('#pz-v').textContent = Math.round(zoom * 100) + '%'; pgv.style.setProperty('--z', zoom); if (pf && pf.local) pages.forEach(function (p) { p.box.style.width = Math.round(p.w * zoom) + 'px'; }); else pages.forEach(function (p) { p.box.style.height = Math.round(1100 * zoom) + 'px'; }); }
    $('#pz-m').onclick = function () { setZoom(zoom - 0.1); }; $('#pz-p').onclick = function () { setZoom(zoom + 0.1); };
    function addPage(box, wpx, hpx) {
      var cv = d.createElement('canvas'); cv.className = 'inkc'; cv.width = wpx; cv.height = hpx; box.appendChild(cv);
      pages.push({ box: box, ink: cv, w: box.clientWidth || 800 }); var pi = pages.length - 1; bind(pi); draw(pi);
    }
    if (!pf) { pgv.innerHTML = '<p class="sm" style="padding:16px">' + esc(C.r_nopdf || '—') + '</p>'; if (C.r_nopdf && pgv.closest('.osp')) pgv.closest('.osp').classList.add('nopdf'); return; }
    if (pf.local) {
      var s = d.createElement('script'); s.src = '/assets/rd/pdfjs/pdf.min.js';
      s.onload = function () {
        var lib = w.pdfjsLib; lib.GlobalWorkerOptions.workerSrc = '/assets/rd/pdfjs/pdf.worker.min.js';
        function one(u) { return lib.getDocument(u).promise.then(function (doc) {
          var chain = Promise.resolve();
          for (var n = 1; n <= doc.numPages; n++) (function (n) {
            chain = chain.then(function () { return doc.getPage(n).then(function (page) {
              var vp = page.getViewport({ scale: 1.6 }), box = d.createElement('div'); box.className = 'ppg'; pgv.appendChild(box);
              var c = d.createElement('canvas'); c.className = 'pdfc'; c.width = vp.width; c.height = vp.height; box.appendChild(c);
              return page.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise.then(function () { addPage(box, vp.width, vp.height); });
            }); });
          })(n);
          return chain;
        }); }
        [pf.url].concat(pf.more || []).reduce(function (p, u) { return p.then(function () { return one(u); }); }, Promise.resolve()).catch(function () { pgv.innerHTML = '<p class="sm" style="padding:16px"><a href="' + esc(pf.url) + '" target="_blank" rel="noopener">' + esc(C.r_newtab) + '</a></p>'; });
      };
      d.head.appendChild(s);
    } else {
      pgv.classList.add('ifr');
      var box = d.createElement('div'); box.className = 'ifbox';
      box.innerHTML = '<p class="ifnote">' + esc(C.r_iframe_note) + '</p><iframe src="' + esc(pf.url) + '#view=FitH" title="PDF" loading="lazy"></iframe>';
      pgv.appendChild(box);
      var wrap = box; setTimeout(function () { addPage(wrap, 800, 1100); }, 0);
    }
  }

  /* ================================================================ essay */
  function essay(D, R) {
    var E = (R.essay || [])[0] || { name_local: 'Redação', rubric_local: [], marks: 1000 };
    var KEY = 'rdx-essay:' + F + ':' + RI;
    var lines = +((/(\d+)\s*linhas/.exec(E.word_limit || '') || [])[1] || E.lines || 30); /* E.lines: 시험 파일 글쓰기 칸 줄 수 (필리핀 변호사 시험 20문항 → 120줄, ph 2026-12-24) */
    var minL = +((/até\s*(\d+)\s*linhas/.exec(E.word_limit || '') || [])[1] || 0);
    var title = C.e_title.replace('{exam}', D.exam).replace('{year}', D.year);
    d.title = title;
    var pf = pdfFile(R), st = jl(KEY, { txt: '', left: (C.e_part_time && E.time_min ? E.time_min : 90) * 60, mode: 0, ink: [] }) /* e_part_time: 글쓰기 시간 = 시험 파일 time_min (it 2026-12-23), 없으면 90분 그대로 */, running = false, tick, last;
    var rub = E.rubric_local || [], per = rub.length ? Math.round((E.marks || 1000) / rub.length) : 0;
    root.innerHTML =
      '<div class="ow"><div class="otop"><span class="tt">' + esc(title) + '</span><button class="ob2" id="ex-m">−5</button><span class="clock" id="ex-clock">' + hms(st.left) + '</span><button class="ob2" id="ex-p">+5</button>' +
      '<button class="ob2 pri" id="ex-go">' + esc(C.e_start) + '</button><a class="ob2" href="' + esc(D.page) + '">' + esc(C.r_close) + '</a></div>' +
      '<div class="rw"><div class="rp"><h3>' + esc(C.e_theme) + '</h3><div class="tema">' + esc(C.e_theme_note) + '</div><div class="rbtns">' +
      (pf ? '<a class="ob2" href="' + esc(pf.url) + '" target="_blank" rel="noopener">' + esc(C.e_open_pdf) + '</a>' : '') +
      (E.mark_scheme_url ? '<a class="ob2" href="' + esc(E.mark_scheme_url) + '" target="_blank" rel="noopener">' + esc(C.e_open_rubric) + '</a>' : '') + '</div>' +
      (rub.length ? '<h3>' + esc(C.e_self_h) + '</h3><ul class="rub">' + rub.map(function (x) { return '<li>' + esc(x) + '</li>'; }).join('') + '</ul>' : '') +
      (E.word_limit ? '<p class="mot">' + esc(E.word_limit) + '</p>' : '') + '</div>' +
      '<div class="rp"><h3>' + esc(C.e_sheet) + ' <small>· ' + esc(C.e_lines.replace('{n}', lines)) + '</small></h3>' +
      '<div class="seg" id="ex-mode">' + C.e_modes.map(function (m, i) { return '<button data-m="' + i + '">' + esc(m) + '</button>'; }).join('') + '</div>' +
      '<div class="sheetw"><textarea class="sheet" id="ex-txt" spellcheck="true" placeholder="' + esc(C.e_ph) + '"></textarea><canvas class="sheetc" id="ex-cv" width="900" height="' + (lines * 30 + 8) + '" hidden></canvas></div>' +
      '<p class="rcount" id="ex-cnt"></p><div class="rbtns"><button class="ob2 pri" id="ex-send">' + esc(C.e_send) + '</button><button class="ob2" id="ex-clear">' + esc(C.e_clear) + '</button><span class="sm" id="ex-saved"></span></div>' +
      '<div class="comp" id="ex-comp" hidden></div></div></div></div>';
    var ta = $('#ex-txt'), cv = $('#ex-cv');
    ta.style.minHeight = (lines * 30 + 8) + 'px'; ta.value = st.txt || '';
    function count() {
      var cols = Math.max(40, Math.floor(ta.clientWidth / 8.2)), L = 0;
      (ta.value || '').split('\n').forEach(function (l) { L += Math.max(1, Math.ceil(l.length / cols)); });
      if (!ta.value.trim()) L = 0;
      var W = (ta.value.match(/\S+/g) || []).length;
      $('#ex-cnt').textContent = C.e_count.replace('{l}', L).replace('{w}', W) + (E.word_limit ? ' · ' + E.word_limit : '');
      $('#ex-cnt').classList.toggle('bad', L > lines || (minL && L && L <= minL));
      return L;
    }
    function save() { st.txt = ta.value; ls(KEY, JSON.stringify(st)); $('#ex-saved').textContent = C.e_saved; }
    ta.addEventListener('input', function () { count(); save(); });
    count();
    function mode(m) {
      st.mode = m; $$('#ex-mode button').forEach(function (b) { b.classList.toggle('on', +b.getAttribute('data-m') === m); });
      ta.hidden = m === 1; cv.hidden = m !== 1; ta.classList.toggle('plain', m === 2); save(); if (m === 1) drawCv();
    }
    $('#ex-mode').onclick = function (e) { var b = e.target.closest('button[data-m]'); if (b) mode(+b.getAttribute('data-m')); };
    function drawCv() {
      var cx = cv.getContext('2d'); cx.clearRect(0, 0, cv.width, cv.height); cx.strokeStyle = '#e0e7ff'; cx.lineWidth = 1;
      for (var y = 30; y < cv.height; y += 30) { cx.beginPath(); cx.moveTo(0, y + 0.5); cx.lineTo(cv.width, y + 0.5); cx.stroke(); }
      cx.strokeStyle = '#1e1b4b'; cx.lineWidth = 2; cx.lineCap = 'round';
      (st.ink || []).forEach(function (s) { cx.beginPath(); s.forEach(function (p, i) { if (i) cx.lineTo(p[0] * cv.width, p[1] * cv.height); else cx.moveTo(p[0] * cv.width, p[1] * cv.height); }); cx.stroke(); });
    }
    var cur = null;
    function pt(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; }
    cv.addEventListener('pointerdown', function (e) { e.preventDefault(); cv.setPointerCapture(e.pointerId); cur = [pt(e)]; (st.ink = st.ink || []).push(cur); });
    cv.addEventListener('pointermove', function (e) { if (cur) { cur.push(pt(e)); drawCv(); } });
    cv.addEventListener('pointerup', function () { cur = null; save(); });
    mode(st.mode || 0);
    function clock() { var n = Date.now(); if (running) { st.left -= (n - last) / 1000; if (st.left <= 0) { st.left = 0; running = false; send(); } } last = n; var c = $('#ex-clock'); c.textContent = hms(st.left); c.classList.toggle('low', st.left < 300); }
    $('#ex-m').onclick = function () { st.left = Math.max(60, st.left - 300); clock(); save(); };
    $('#ex-p').onclick = function () { st.left += 300; clock(); save(); };
    $('#ex-go').onclick = function () { running = !running; last = Date.now(); this.textContent = running ? C.r_pause : C.e_start; clearInterval(tick); if (running) tick = setInterval(function () { clock(); }, 1000); };
    $('#ex-clear').onclick = function () { ta.value = ''; st.ink = []; count(); drawCv(); save(); };
    function send() {
      running = false; clearInterval(tick); save();
      var L = count(), box = $('#ex-comp'), tot = E.marks || per * rub.length;
      /* 항목마다 최고점: 만점을 항목 수로 나눠 나머지는 앞 항목부터 1씩 (합계 = 만점; 예 6점·4항목 → 2·2·1·1) (미국 2026-12-23) */
      /* 채점 항목 이름 끝에 공식 배점 '(10)' 이 모두 있고 합이 만점이면 그 배점을 항목 최고점으로 (포르투갈 IAVE A·B·C 10점 + 언어 14점, pt 2026-12-24) */
      var rpts = rub.map(function (x) { var m = /\((\d+)\)\s*$/.exec(x); return m ? +m[1] : null; });
      if (rpts.some(function (v) { return v == null; }) || rpts.reduce(function (a, v) { return a + v; }, 0) !== tot) rpts = null;
      function lvOf(i) { var b = rpts ? rpts[i] : Math.floor(tot / rub.length) + (i < tot % rub.length ? 1 : 0), o = []; for (var k = 0; k <= 5; k++) { var v = Math.round(b * k / 5); if (o.indexOf(v) < 0) o.push(v); } return o; }
      box.innerHTML = '<h3>' + esc(C.e_self_h) + '</h3><p class="sm">' + esc(C.e_self_note) + '</p>' +
        rub.map(function (r, i) { return '<label><select data-i="' + i + '">' + lvOf(i).map(function (v) { return '<option value="' + v + '">' + v + '</option>'; }).join('') + '</select><span>' + esc(r) + '</span></label>'; }).join('') +
        (rub.length ? '<div class="rtot"><small>' + esc(C.e_total) + '</small> <b id="ex-tot">0</b> / ' + (E.marks || per * rub.length) + '</div>' : '') + /* 채점 항목이 없는 글쓰기(Revalida 서술형)는 '0 / 0' 합계를 안 보임 (check_solve 2026-12-23) */
        '<p class="sm">' + esc(C.e_count.replace('{l}', L).replace('{w}', (ta.value.match(/\S+/g) || []).length)) + (E.word_limit ? ' · ' + esc(E.word_limit) : '') + '</p>' +
        '<div class="rbtns"><a class="ob2" href="https://www.youtube.com/results?search_query=' + encodeURIComponent(C.e_video_q.replace('{exam}', D.exam).replace('{year}', D.year)) + '" target="_blank" rel="noopener">' + esc(C.e_video) + '</a>' +
        (E.mark_scheme_url ? '<a class="ob2" href="' + esc(E.mark_scheme_url) + '" target="_blank" rel="noopener">' + esc(C.e_open_rubric) + '</a>' : '') + '</div>';
      box.hidden = false;
      var sc = st.score || [];
      $$('select', box).forEach(function (s, i) { if (sc[i] != null) s.value = sc[i]; });
      var tot = function () { st.score = $$('select', box).map(function (s) { return +s.value; }); var et = $('#ex-tot'); if (et) et.textContent = st.score.reduce(function (a, b) { return a + b; }, 0); save(); };
      box.onchange = tot; tot(); box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
    $('#ex-send').onclick = send;
  }
})();
