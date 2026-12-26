// 「3D로 보기」 단추 — 부피·행성·상자·주사위 계산기 결과(#out) 아래에 붙이고, 그 자리가 보일 때(또는 누를 때)만 edu3d.js(three.js 3D 화면)를 불러온다.
// <script src="/assets/quake3d/edu3d-btn.js?v=…" data-e3="tank|solar|box|dice" defer> — 글자는 쪽 언어(html lang: ko / 그 밖은 영어)
import { XT } from './edu3d-lang.js';
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var me = document.currentScript || document.querySelector('script[data-e3]');
  var kind = me && me.getAttribute('data-e3');
  var out = $('out');
  if (!kind || !out || $('e3-btn')) return;
  var ko = /^ko/i.test(document.documentElement.lang || '');
  var T = ko ? {
    loc: 'ko-KR', btn: { tank: '물통 3D로 보기', solar: '태양계 3D로 보기', box: '상자 전개도 3D로 보기', dice: '주사위 3D로 굴리기' },
    hide: '3D 접기', hintT: '옆으로 밀어 돌리기 · 두 손가락으로 확대', hintP: '끌어서 돌리기 · 누른 뒤 휠로 확대', loading: '3D 화면 불러오는 중…', fail: '3D 화면을 불러오지 못했어요. 잠시 뒤 다시 눌러 주세요.', noGL: '지금은 3D 화면을 열 수 없어요. 잠시 뒤 다시 누르거나 쪽을 새로고침해 주세요. 계속 안 되면 크롬 같은 다른 브라우저에서 열어 보세요. 계산은 그대로 쓸 수 있어요.',
    close: '접기', drag: '끌어서 돌리기 · 두 손가락으로 확대', dragPc: '끌어서 돌리기 · 휠로 확대',
    tankSize: '물통 크기', tanks: [[2, '생수병 2L'], [20, '생수통 20L'], [50, '들통 50L'], [200, '드럼통 200L'], [1000, '물탱크 1톤(1,000L)']], liters: '리터', doe: '되', mal: '말', cups: '컵(200mL)', full: '물통에 찬 정도', over: '넘쳐요',
    tankNote: '1되 ≈ 1.804L, 1말 = 10되 ≈ 18.04L (옛 단위 환산값), 컵은 200mL 기준',
    view: '보기', nice: '보기 좋게(크기 키움)', real: '실제 거리 비율(크기는 확대)', notIn: '달·명왕성은 이 3D에 없어서 보던 행성을 그대로 보여 줘요.', speed: '공전 속도', planet: '고른 행성', size: '크기(지구=1)', dist: '태양까지', year: '한 바퀴', days: '일',
    weightOn: '그 행성에서 몸무게', ageOn: '그 행성 나이', planets: ['수성', '금성', '지구', '화성', '목성', '토성', '천왕성', '해왕성'],
    solarNote: '행성을 누르면 정보가 바뀌어요. 크기·거리·중력은 NASA 행성 자료 기준',
    fold: '접기 정도', vol: '부피', vw: '부피 무게', area: '겉넓이', boxNote: '막대를 움직이면 전개도가 접혀요. 값은 위 계산기에 넣은 크기 그대로',
    roll1: '한 번 굴리기', roll100: '100번 굴리기', now: '이번 결과', count: '굴린 횟수', best: '가장 잘 나오는 합', sum: '합', allSame: '모두 같음 (각 16.7%)', only6: '3D는 6면 주사위로 보여 줘요. 위 계산기는 고른 면 수로 계산해요.',
    diceNote: '막대: 실제로 나온 비율 · 점선: 이론 확률 (6면 주사위, 최대 5개)',
  } : {
    loc: 'en-US', btn: { tank: 'See it in 3D: water tank', solar: 'See the solar system in 3D', box: 'Fold the box in 3D', dice: 'Roll the dice in 3D' },
    hide: 'Hide 3D', hintT: 'Swipe sideways to turn · pinch to zoom', hintP: 'Drag to turn · click, then scroll to zoom', loading: 'Loading 3D view…', fail: 'The 3D view could not load. Please try again in a moment.', noGL: 'The 3D view cannot open right now. Try again in a moment or reload the page. If it still fails, open the page in another browser. The calculator keeps working.',
    close: 'Hide', drag: 'Drag to turn · pinch to zoom', dragPc: 'Drag to turn · scroll to zoom',
    tankSize: 'Tank', tanks: [[2, 'Bottle 2 L'], [20, 'Water jug 20 L'], [50, 'Bucket 50 L'], [200, 'Drum 200 L'], [1000, 'Tank 1,000 L']], liters: 'Liters', gal: 'US gallons', cups: 'Cups (200 mL)', full: 'Tank filled', over: 'overflowing',
    tankNote: '1 US gallon = 3.785 L; cups here are 200 mL',
    view: 'View', nice: 'Easy to see (sizes enlarged)', real: 'True distances (sizes enlarged)', notIn: 'The Moon and Pluto are not in this 3D view, so the last planet stays shown.', speed: 'Orbit speed', planet: 'Planet', size: 'Size (Earth = 1)', dist: 'From the Sun', year: 'One orbit', days: 'days',
    weightOn: 'Your weight there', ageOn: 'Your age there', planets: ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune'],
    solarNote: 'Tap a planet to see its numbers. Sizes, distances and gravity from NASA planetary fact sheets',
    fold: 'Fold', vol: 'Volume', vw: 'Volumetric weight', area: 'Surface area', boxNote: 'Move the slider to fold the net. Sizes are the ones entered in the calculator above',
    roll1: 'Roll once', roll100: 'Roll 100 times', now: 'This roll', count: 'Rolls', best: 'Most likely sum', sum: 'Sum', allSame: 'all equal (16.7% each)', only6: 'The 3D view uses six-sided dice; the calculator above uses the sides you chose.',
    diceNote: 'Bars: share you rolled · dashes: exact probability (six-sided dice, up to 5)',
  };
  var HL = (document.documentElement.lang || '').toLowerCase(), xt = XT[/^zh-(hant|tw|hk)/.test(HL) ? 'zh-hant' : HL.slice(0, 2)];
  if (xt && xt.btn[kind]) for (var xk in xt) T[xk] = xt[xk];
  var n = function (id) { var e = $(id); if (!e) return NaN; var v = parseFloat(String(e.value).replace(/,/g, '')); return isFinite(v) ? v : NaN; };
  var TOL = { l: 1, ml: 0.001, m3: 1000, ft3: 28.3168, in3: 0.0163871, cm3: 0.001, usgal: 3.78541, ukgal: 4.54609 };
  var PLM = { 0: -1, 1: 0, 2: 1, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: -1 }, PLA = { 0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: -1 }; // 몸무게 쪽: 0 달 … 8 명왕성 / 나이 쪽: 0 수성 … 8 명왕성
  function read() {
    if (kind === 'tank') {
      if ($('a') && $('v')) { var k = TOL[$('a').value]; return { liters: k ? n('v') * k : NaN }; }
      return { liters: (n('l') * n('w') * n('h') * (isFinite(n('f')) ? n('f') / 100 : 1)) / 1000 };
    }
    if (kind === 'solar') {
      var pl = $('pl') ? ($('bd') ? PLA : PLM)[$('pl').value] : null, r = { planet: pl == null ? 2 : pl };
      if ($('bd')) { var b = new Date($('bd').value), e = $('on') && $('on').value ? new Date($('on').value) : new Date(); r.age = (e - b) / 864e5 / 365.25; if (!isFinite(r.age) || r.age < 0) r.age = 0; }
      else r.weight = n('w');
      return r;
    }
    if (kind === 'box') return { l: n('l'), w: n('w'), h: n('h'), cube: 1, div: n('d') || 6000, wu: 'kg', au: 'cm²' };
    if (kind === 'dice') return { n: n('nd') || n('nn') || 2, sides: n('sd') };
    return {};
  }
  var css = document.createElement('style');
  css.textContent =
    '.e3-row{display:flex;justify-content:flex-end;margin:10px 0 0}.e3-row,.e3-note,.e3-box{grid-column:1/-1}' +
    'html:root body #e3-btn{position:static;min-height:30px;height:auto;width:auto;min-width:0;margin:0;letter-spacing:0;text-transform:none;font:inherit;font-size:12.5px;font-weight:400;line-height:1.2;padding:6px 12px;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;box-shadow:0 1px 3px rgba(28,33,64,.10)}' +
    'html:root body #e3-btn:hover{background:#f3f2ff}html:root body #e3-btn[aria-expanded=true]{background:#efeefe}' +
    '.e3-box{margin:10px 0 0;border:1px solid #e3e5f4;border-radius:14px;overflow:hidden;background:#fff}' +
    '.e3-cv{direction:ltr;position:relative;height:420px;background:#eef0fc;overflow:hidden}.e3-cv canvas{display:block;width:100%;height:100%;touch-action:none}@media (max-width:600px){.e3-cv{height:330px}}' +
    '.e3-wait{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#5b6290;font-size:13px}' +
    '.e3-hint{position:absolute;left:10px;bottom:8px;font-size:12px;color:#6b70a0;pointer-events:none}.e3-dark .e3-hint{color:#aab0e0}.e3-dark .e3-wait{color:#cfd2f5}' +
    '.e3-ctl{position:absolute;right:10px;top:10px;z-index:2}html:root body .e3-ctl button{min-height:30px;height:auto;width:auto;min-width:0;margin:0;font:inherit;font-size:12px;font-weight:400;padding:5px 10px;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;box-shadow:none;text-transform:none;letter-spacing:0}' +
    '.e3-bar{padding:10px 14px 12px;font-size:13px;color:#5b6290;line-height:1.55;display:flex;flex-wrap:wrap;gap:8px 16px;align-items:center}' +
    '.e3-bar>div{flex:1 1 100%}.e3-sl,.e3-sel{display:flex;align-items:center;gap:8px;margin:0;font-weight:400;flex-wrap:wrap}' +
    'html:root body .e3-sel select{font:inherit;font-size:13px;font-weight:400;padding:4px 8px;border-radius:8px;border:1px solid #d6d3f5;background:#fbfbff;color:#1c2140;width:auto;min-height:0;height:auto;margin:0;max-width:60vw}' +
    'html:root body .e3-sl input{width:160px;max-width:46vw;margin:0;padding:0;min-height:0;height:auto;accent-color:#6a6fd6;box-shadow:none;border:0}' +
    'html:root body .e3-go{min-height:30px;height:auto;width:auto;min-width:0;margin:0;font:inherit;font-size:12.5px;font-weight:400;padding:6px 12px;border-radius:8px;border:1px solid #c9c5f3;background:#f6f6ff;color:#3c3489;cursor:pointer;box-shadow:none;text-transform:none;letter-spacing:0}' +
    '.e3-rd{display:flex;flex-wrap:wrap;gap:4px 18px;color:#1c2140}.e3-rd b{font-weight:500;color:#3c3489}' +
    '.e3-bars,.e3-bx{direction:ltr}.e3-bars{display:flex;align-items:flex-end;gap:3px;height:90px;border-bottom:1px solid #e3e5f4}.e3-bars i{flex:1;background:#6a6fd6;opacity:.85;border-radius:3px 3px 0 0;position:relative}' +
    '.e3-bars i::after{content:"";position:absolute;left:0;right:0;bottom:var(--t);border-top:2px dashed #d6456b}.e3-bx{display:flex;justify-content:space-between;font-size:12px;color:#7a80aa}' +
    '.e3-nt{flex:1 1 100%;font-size:12px;color:#7a80aa;margin:0}.e3-hold{min-height:104px;box-sizing:border-box}.e3-cv[data-k=dice]+.e3-hold{min-height:236px}@media (max-width:600px){.e3-hold{min-height:140px}.e3-cv[data-k=solar]+.e3-hold{min-height:184px}.e3-cv[data-k=dice]+.e3-hold{min-height:240px}}.e3-note{display:none;font-size:13px;color:#5b6290;margin:8px 0 0}';
  document.head.appendChild(css);
  var row = document.createElement('div'); row.className = 'e3-row';
  var btn = document.createElement('button'); btn.type = 'button'; btn.id = 'e3-btn'; btn.textContent = T.btn[kind]; btn.setAttribute('aria-expanded', 'false');
  row.appendChild(btn);
  var note = document.createElement('p'); note.className = 'e3-note'; note.setAttribute('role', 'status');
  var after = $('tg-btn') ? $('tg-btn').parentNode : out;
  after.parentNode.insertBefore(row, after.nextSibling); row.parentNode.insertBefore(note, row.nextSibling);
  var LABEL = T.btn[kind], box = null, app = null, loading = null;
  var glOK = null; function hasGL() { if (glOK) return true; try { var c = document.createElement('canvas'); var g = window.WebGLRenderingContext && (c.getContext('webgl2') || c.getContext('webgl')); glOK = !!g; var x = g && g.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); return glOK; } catch (e) { return (glOK = false); } }
  function say(m) { note.textContent = m; note.style.display = 'block'; }
  function load() {
    if (window.HLEDU3D) return Promise.resolve();
    if (!loading) loading = new Promise(function (ok, no) {
      var s = document.createElement('script'); s.src = '/assets/quake3d/edu3d.js?v=' + __E3_VER__; s.async = true;
      s.onload = function () { window.HLEDU3D ? ok() : no(); }; s.onerror = function () { loading = null; no(); };
      document.head.appendChild(s);
    });
    return loading;
  }
  // 저절로 열기: 자리는 미리 비워 두고(아래 글이 밀리지 않게) 쪽이 다 뜬 뒤 그 자리가 가까워지면 불러온다.
  // 접으면 기억한다(hl3d=0). 데이터 절약·느린 통신이면 저절로 열지 않는다. 저절로 열다 실패하면 안내 없이 접는다.
  var KEY = 'hl3d', io = null, busy = null;
  function pref(v) { try { if (v == null) return localStorage.getItem(KEY); localStorage.setItem(KEY, v); } catch (e) {} return null; }
  function label() { btn.textContent = box ? T.hide : LABEL; btn.setAttribute('aria-expanded', box ? 'true' : 'false'); }
  function close() { busy = null; if (io) { io.disconnect(); io = null; } if (app) { try { app.unmount(); } catch (e) {} app = null; } if (box) { box.parentNode.removeChild(box); box = null; } label(); }
  function fold() { pref('0'); close(); btn.focus({ preventScroll: true }); }
  function fail(auto, m) { close(); if (!auto) say(m); }
  function reserve() {
    box = document.createElement('div'); box.className = 'e3-box';
    box.innerHTML = '<div class="e3-cv" data-k="' + kind + '"><div class="e3-wait">' + T.loading + '</div></div><div class="e3-bar e3-hold"></div>';
    note.parentNode.insertBefore(box, note.nextSibling); label();
    // 화면을 내리다 3D 에 걸리지 않게: 휠은 3D 를 한 번 누른 뒤에만 확대, 손가락은 위아래로 밀면 쪽이 내려간다
    var on = false, my = box;
    my.addEventListener('pointerdown', function (e) { on = !!(e.target.closest && e.target.closest('canvas')); }, true);
    my.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') on = false; });
    my.addEventListener('wheel', function (e) { if (!on) e.stopPropagation(); }, { capture: true, passive: true });
  }
  function ready() {
    var c = box.querySelector('canvas'), h = box.querySelector('.e3-hint');
    if (c) c.style.touchAction = 'pan-y';
    if (h) h.textContent = matchMedia('(pointer: coarse)').matches ? T.hintT : T.hintP;
  }
  var form = $('form') || out.parentNode;
  var poke = function () { if (app) app.refresh(); };
  form.addEventListener('input', poke); form.addEventListener('change', poke);
  function start(auto) {
    if (!hasGL()) { fail(auto, T.noGL); return; }
    if (!box || busy === box) return;
    var my = busy = box;
    load().then(function () {
      if (box !== my) return;
      try { app = window.HLEDU3D.mount(kind, box, { t: T, read: read, onClose: fold }); ready(); }
      catch (e) { fail(auto, T.fail); }
    }, function () { if (box === my) fail(auto, T.fail); });
  }
  btn.addEventListener('click', function () {
    note.style.display = 'none';
    if (box) { fold(); return; }
    pref('1'); reserve(); start(false);
  });
  var net = navigator.connection || {};
  if (pref() !== '0' && !net.saveData && !/2g/.test(net.effectiveType || '') && window.IntersectionObserver) {
    reserve();
    var watch = function () {
      if (!box || app) return;
      io = new IntersectionObserver(function (e) { if (!e[e.length - 1].isIntersecting) return; io.disconnect(); io = null; start(true); }, { rootMargin: '200px 0px' });
      io.observe(box);
    };
    var later = function () { window.requestIdleCallback ? requestIdleCallback(watch, { timeout: 1500 }) : setTimeout(watch, 300); };
    if (document.readyState === 'complete') later(); else window.addEventListener('load', later);
  }
})();
