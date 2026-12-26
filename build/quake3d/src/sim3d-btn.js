// 「3D로 보기」 단추 — 싣기·던지기·빗면·충돌·진자·용수철·부력·계단·지붕·달·정지궤도 계산기 결과(#out) 아래에 붙이고, 그 자리가 보일 때(또는 누를 때)만 3D 묶음을 불러온다.
// <script src="/assets/quake3d/sim3d-btn.js?v=…" data-s3="종류" defer> — 글자는 쪽 언어(html lang: ko / 그 밖은 영어)
// sim3d.js = 화면(three.js), sim3d-phys.js = 물리 엔진(rapier). 물리는 싣기·던지기·빗면·충돌에서만 부르고, 못 받으면 공식대로 움직인다.
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var me = document.currentScript || document.querySelector('script[data-s3]');
  var kind = me && me.getAttribute('data-s3'), out = $('out');
  if (!kind || !out || $('s3-btn')) return;
  var ko = /^ko/i.test(document.documentElement.lang || '');
  var B = ko ? { pack: '싣는 모습 3D로 보기', projectile: '날아가는 모습 3D로 보기', incline: '미끄러짐 3D로 보기', collision: '충돌 3D로 보기', pendulum: '진자 3D로 보기', spring: '용수철 3D로 보기', buoyancy: '뜨는지 3D로 보기', stair: '계단 3D로 보기', roof: '지붕 3D로 보기', moon: '달 위치 3D로 보기', geo: '정지궤도 3D로 보기', cylinder: '원기둥 3D로 펼쳐 보기', spiral: '나선 계단 3D로 보기', cone: '원뿔 3D로 펼쳐 보기', sphere: '구 3D로 보기', pyramid: '피라미드 3D로 펼쳐 보기', torus: '도넛 3D로 펴 보기' }
    : { pack: 'See the loading in 3D', projectile: 'See the flight in 3D', incline: 'See it slide in 3D', collision: 'See the collision in 3D', pendulum: 'See the pendulum in 3D', spring: 'See the spring in 3D', buoyancy: 'See it float in 3D', stair: 'See the stairs in 3D', roof: 'See the roof in 3D', moon: 'See the Moon in 3D', geo: 'See the orbit in 3D', cylinder: 'Unroll the cylinder in 3D', spiral: 'See the spiral stairs in 3D', cone: 'Unroll the cone in 3D', sphere: 'See the sphere in 3D', pyramid: 'Unfold the pyramid in 3D', torus: 'Straighten the torus in 3D' };
  var T = ko ? { hide: '3D 접기', hintT: '옆으로 밀어 돌리기 · 두 손가락으로 확대', hintP: '끌어서 돌리기 · 누른 뒤 휠로 확대', loading: '3D 화면 불러오는 중…', fail: '3D 화면을 불러오지 못했어요. 잠시 뒤 다시 눌러 주세요.', noGL: '지금은 3D 화면을 열 수 없어요. 잠시 뒤 다시 누르거나 쪽을 새로고침해 주세요. 계속 안 되면 크롬 같은 다른 브라우저에서 열어 보세요. 계산은 그대로 쓸 수 있어요.', close: '접기' }
    : { hide: 'Hide 3D', hintT: 'Swipe sideways to turn · pinch to zoom', hintP: 'Drag to turn · click, then scroll to zoom', loading: 'Loading 3D view…', fail: 'The 3D view could not load. Please try again in a moment.', noGL: 'The 3D view cannot open right now. Try again in a moment or reload the page. If it still fails, open the page in another browser. The calculator keeps working.', close: 'Hide' };
  // 원기둥·원뿔·구에서 쓰는 다른 언어 글자
  var HL = (document.documentElement.lang || '').toLowerCase(), XL = {
    ja: [{ cylinder: '3Dで展開図を見る', cone: '円錐を3Dで展開する', sphere: '球を3Dで見る' }, '3Dを閉じる', '横にスワイプで回す・2本指で拡大', 'ドラッグで回す・クリック後にホイールで拡大', '3Dを読み込み中…', '3Dを読み込めませんでした。少し待ってからもう一度押してください。', '今は3Dを開けません。少し待ってからもう一度押すか、ページを再読み込みしてください。計算はそのまま使えます。', '閉じる'],
    'zh-hant': [{ cylinder: '用 3D 看展開圖', cone: '用 3D 展開圓錐', sphere: '用 3D 看球體' }, '收起 3D', '左右滑動旋轉・兩指縮放', '拖曳旋轉・點一下後用滾輪縮放', '3D 載入中…', '3D 載入失敗，請稍後再按一次。', '目前無法開啟 3D，請稍後再按一次或重新整理。計算功能不受影響。', '收起'],
    zh: [{ cylinder: '用 3D 看展开图', cone: '用 3D 展开圆锥', sphere: '用 3D 看球体' }, '收起 3D', '左右滑动旋转 · 双指缩放', '拖动旋转 · 点一下后用滚轮缩放', '3D 加载中…', '3D 加载失败，请稍后再点一次。', '暂时打不开 3D，请稍后再点一次或刷新页面。计算功能不受影响。', '收起'],
    ru: [{ cylinder: 'Развернуть цилиндр в 3D', cone: 'Развернуть конус в 3D', sphere: 'Показать шар в 3D' }, 'Скрыть 3D', 'Вбок — повернуть · двумя пальцами — масштаб', 'Тяните, чтобы повернуть · щёлкните и крутите колесо для масштаба', 'Загрузка 3D…', 'Не удалось загрузить 3D. Попробуйте ещё раз чуть позже.', 'Сейчас 3D открыть не получается. Попробуйте ещё раз или обновите страницу. Калькулятор работает как обычно.', 'Скрыть'],
    hi: [{ cylinder: '3D में खोलकर देखें', cone: 'शंकु को 3D में खोलें', sphere: 'गोला 3D में देखें' }, '3D बंद करें', 'घुमाने के लिए बगल में स्वाइप करें · दो उँगलियों से ज़ूम', 'घुमाने के लिए खींचें · क्लिक करके व्हील से ज़ूम', '3D लोड हो रहा है…', '3D लोड नहीं हुआ। थोड़ी देर बाद फिर दबाएँ।', 'अभी 3D नहीं खुल सकता। थोड़ी देर बाद फिर दबाएँ या पेज रीलोड करें। कैलकुलेटर वैसे ही काम करेगा।', 'बंद करें'],
    nl: [{ cylinder: 'Rol de cilinder uit in 3D', cone: 'Rol de kegel uit in 3D', sphere: 'Bekijk de bol in 3D' }, '3D verbergen', 'Veeg opzij om te draaien · knijp om te zoomen', 'Sleep om te draaien · klik en scrol om te zoomen', '3D wordt geladen…', '3D kon niet worden geladen. Probeer het zo nog eens.', '3D kan nu niet worden geopend. Probeer het opnieuw of ververs de pagina. De berekening blijft werken.', 'Verberg'],
    ar: [{ cylinder: 'افرد الأسطوانة بعرض ثلاثي الأبعاد', cone: 'افرد المخروط بعرض ثلاثي الأبعاد', sphere: 'شاهد الكرة بعرض ثلاثي الأبعاد' }, 'إخفاء العرض', 'اسحب جانبيًا للتدوير · بإصبعين للتكبير', 'اسحب للتدوير · انقر ثم استخدم العجلة للتكبير', 'جارٍ تحميل العرض…', 'تعذّر تحميل العرض. حاول مرة أخرى بعد قليل.', 'لا يمكن فتح العرض ثلاثي الأبعاد الآن. حاول مرة أخرى أو أعد تحميل الصفحة. الحاسبة تعمل كالمعتاد.', 'إخفاء'],
  }[/^zh-(hant|tw|hk)/.test(HL) ? 'zh-hant' : HL.slice(0, 2)];
  if (XL && XL[0][kind]) { B[kind] = XL[0][kind]; T = { hide: XL[1], hintT: XL[2], hintP: XL[3], loading: XL[4], fail: XL[5], noGL: XL[6], close: XL[7] }; }
  var COL = {"ko": ["색", "사물", "배경", "직접 고르기", "처음 색으로"], "en": ["Color", "Object", "Background", "Pick a color", "Reset"], "ja": ["色", "図形", "背景", "色を選ぶ", "元の色"], "zh-hant": ["顏色", "圖形", "背景", "自選顏色", "恢復原色"], "zh": ["颜色", "图形", "背景", "自选颜色", "恢复原色"], "ru": ["Цвет", "Фигура", "Фон", "Выбрать цвет", "Сбросить"], "hi": ["रंग", "आकृति", "पृष्ठभूमि", "रंग चुनें", "पहले जैसा"], "nl": ["Kleur", "Vorm", "Achtergrond", "Kies een kleur", "Terugzetten"], "ar": ["اللون", "الشكل", "الخلفية", "اختر لونًا", "إعادة الضبط"]}, col = ko ? COL.ko : XL && XL[0][kind] ? COL[/^zh-(hant|tw|hk)/.test(HL) ? 'zh-hant' : HL.slice(0, 2)] : COL.en;
  var STILL = { ko: '이 브라우저에서는 3D 가 열리지 않아 예시 그림을 보여 드려요. 위 계산은 그대로 쓸 수 있어요.', en: '3D is not available in this browser, so this is an example picture. The calculator above still works.', jp: 'このブラウザでは3Dを開けないため、例の画像を表示しています。上の計算はそのまま使えます。', tw: '這個瀏覽器無法開啟 3D，因此顯示範例圖。上方計算仍可使用。', zh: '此浏览器无法打开 3D，因此显示示例图。上方计算仍可使用。', ru: 'В этом браузере 3D недоступно, поэтому показан пример. Расчёт выше работает.', hi: 'इस ब्राउज़र में 3D नहीं खुलता, इसलिए उदाहरण चित्र दिखाया गया है। ऊपर की गणना काम करती है।', nl: '3D werkt niet in deze browser, daarom zie je een voorbeeld. De berekening hierboven werkt gewoon.', ar: 'العرض ثلاثي الأبعاد غير متاح في هذا المتصفح، لذلك تظهر صورة توضيحية. الحساب أعلاه يعمل.' };
  if (!B[kind]) return;
  var small = 'min-height:30px;height:auto;width:auto;min-width:0;margin:0;font:inherit;font-weight:400;line-height:1.2;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;text-transform:none;letter-spacing:0;';
  var css = document.createElement('style');
  css.textContent =
    '.s3-row{display:flex;justify-content:flex-end;margin:10px 0 0}.s3-row,.s3-note,.s3-box{grid-column:1/-1}' +
    'html:root body #s3-btn{position:static;' + small + 'font-size:12.5px;padding:6px 12px;box-shadow:0 1px 3px rgba(28,33,64,.10)}' +
    'html:root body #s3-btn:hover{background:#f3f2ff}html:root body #s3-btn[aria-expanded=true]{background:#efeefe}' +
    '.s3-box{margin:10px 0 0;border:1px solid #e3e5f4;border-radius:14px;overflow:hidden;background:#fff}' +
    '.s3-cv{direction:ltr;position:relative;height:420px;background:#000;overflow:hidden}.s3-cv canvas{display:block;width:100%;height:100%;touch-action:none}@media (max-width:600px){.s3-cv{height:340px}}' +
    '.s3-cv[data-k=buoyancy]{background:linear-gradient(#0c3a4e,#04161f)}' +
    '' +
    '.s3-wait{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;font-size:13px}' +
    '.s3-hint,.s3-hud{position:absolute;left:10px;font-size:12px;line-height:1.4;color:#6b70a0;pointer-events:none}.s3-hint{bottom:8px}.s3-hud{top:12px;max-width:calc(100% - 140px);color:#3c3489;font-variant-numeric:tabular-nums}.s3-dark .s3-hint{color:#d8d6de}.s3-dark .s3-hud{color:#fff}' +
    '.s3-ctl{position:absolute;right:10px;top:8px;z-index:2;display:flex;gap:6px}html:root body .s3-ctl button{' + small + 'font-size:12px;padding:5px 10px;box-shadow:none}' +
    '.s3-light .s3-hint,.s3-light .s3-hud{color:#17161c}.s3-light .s3-tag{background:rgba(255,255,255,.8);color:#17161c}.s3-light .s3-tag.s3-r{color:#a3305f}.s3-light .s3-tag.s3-b{color:#2553a8}' +
    '.s3-bar>.s3-pal{flex:1 1 100%;display:flex;flex-wrap:wrap;align-items:center;gap:10px 26px;padding:0 0 12px;border-bottom:1px solid #e8e6f2}.s3-bar>.s3-pal[hidden]{display:none}.s3-pal div{display:flex;align-items:center;gap:8px}.s3-pal b{min-width:28px;font-size:12px;font-weight:500;color:#2c2a35}' +
    'html:root body .s3-pal [data-c]{width:24px;height:24px;min-height:0;min-width:0;padding:0;margin:0;border-radius:50%;border:1px solid #b9b6c6;box-shadow:none;cursor:pointer}html:root body .s3-pal [data-c][aria-pressed=true]{outline:2px solid #6a62c9;outline-offset:2px}' +
    '.s3-pal label{position:relative;width:24px;height:24px;border-radius:50%;margin:0;overflow:hidden;border:1px solid #b9b6c6;background:conic-gradient(#f66,#fd6,#6d8,#6cf,#96f,#f6b,#f66);cursor:pointer;flex:none}html:root body .s3-pal label input{position:absolute;inset:0;width:100%;height:100%;opacity:0;margin:0;padding:0;border:0;min-height:0;cursor:pointer}html:root body .s3-pal .s3-rst{' + small + 'font-size:12px;padding:5px 10px;box-shadow:none;justify-self:start}' +
    '.s3-tags{position:absolute;inset:0;overflow:hidden;pointer-events:none}.s3-tag{position:absolute;left:0;top:0;white-space:nowrap;font-size:12px;line-height:1;font-weight:400;color:#343a86;background:rgba(255,255,255,.82);border-radius:6px;padding:3px 6px;font-variant-numeric:tabular-nums}' +
    '.s3-tag.s3-r{color:#a04a74}.s3-tag.s3-b{color:#3f64b4}.s3-tag.s3-q{background:none;color:#6b70a0}.s3-dark .s3-tag{background:rgba(0,0,0,.62);color:#fff}.s3-dark .s3-tag.s3-r{color:#ffb8d2}.s3-dark .s3-tag.s3-b{color:#b3ceff}.s3-dark .s3-tag.s3-q{background:none}' +
    '.s3-ins{position:absolute;left:10px;top:10px;width:106px}.s3-ins i{display:block;height:106px;box-sizing:border-box;border:1px solid #6f76c9;border-radius:10px}.s3-ins span{display:block;margin-top:4px;font-size:12px;line-height:1.3;color:#fff;white-space:nowrap}' +
    '.s3-bar{padding:10px 14px 12px;font-size:13px;color:#5b6290;line-height:1.55;display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}.s3-bar>div{flex:1 1 100%}' +
    '.s3-sl,.s3-sel{display:flex;align-items:center;gap:8px;margin:0;font-weight:400;font-size:13px;min-width:0}.s3-sl span,.s3-sl output{white-space:nowrap;flex:none}.s3-sl output{color:#3c3489;min-width:52px;font-variant-numeric:tabular-nums}' +
    'html:root body .s3-sl input{width:180px;flex:0 1 180px;min-width:80px;margin:0;padding:0;min-height:0;height:24px;accent-color:#7c81d8;box-shadow:none;border:0;background:none}' +
    'html:root body .s3-sel select{font:inherit;font-size:13px;font-weight:400;padding:4px 8px;border-radius:8px;border:1px solid #d6d3f5;background:#fbfbff;color:#1c2140;width:auto;min-height:0;height:auto;margin:0}' +
    '.s3-sl{padding-right:36px}.s3-rd{padding-right:40px;display:flex;flex-wrap:wrap;gap:4px 18px;color:#1c2140}.s3-rd b{font-weight:500;color:#3c3489}.s3-lg{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:4px;font-size:12px}.s3-lg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px}' +
    '.s3-nt{flex:1 1 100%;font-size:12px;color:#7a80aa;margin:0}.s3-hold{min-height:104px;box-sizing:border-box}@media (max-width:600px){.s3-hold{min-height:140px}.s3-cv[data-k=pack]+.s3-hold,.s3-cv[data-k=incline]+.s3-hold{min-height:182px}}.s3-note{display:none;font-size:13px;color:#5b6290;margin:8px 0 0}';
  document.head.appendChild(css);
  var row = document.createElement('div'); row.className = 's3-row';
  var btn = document.createElement('button'); btn.type = 'button'; btn.id = 's3-btn'; btn.textContent = B[kind]; btn.setAttribute('aria-expanded', 'false'); row.appendChild(btn);
  var note = document.createElement('p'); note.className = 's3-note'; note.setAttribute('role', 'status');
  out.parentNode.insertBefore(row, out.nextSibling); row.parentNode.insertBefore(note, row.nextSibling);
  var LABEL = B[kind], box = null, app = null, files = {}, glOK = null;
  function hasGL() { if (glOK) return true; try { var c = document.createElement('canvas'), g = window.WebGLRenderingContext && (c.getContext('webgl2') || c.getContext('webgl')); glOK = !!g; var x = g && g.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); return glOK; } catch (e) { return (glOK = false); } }
  function say(m) { note.textContent = m; note.style.display = 'block'; }
  function load(name, ver, glob) {
    if (window[glob]) return Promise.resolve(window[glob]);
    if (!files[name]) files[name] = new Promise(function (ok, no) {
      var s = document.createElement('script'); s.src = '/assets/quake3d/' + name + '?v=' + ver; s.async = true;
      s.onload = function () { window[glob] ? ok(window[glob]) : no(); }; s.onerror = function () { delete files[name]; no(); };
      document.head.appendChild(s);
    });
    return files[name];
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
    box = document.createElement('div'); box.className = 's3-box';
    box.innerHTML = '<div class="s3-cv" data-k="' + kind + '"><div class="s3-wait">' + T.loading + '</div></div><div class="s3-bar s3-hold"></div>';
    note.parentNode.insertBefore(box, note.nextSibling); label();
    // 화면을 내리다 3D 에 걸리지 않게: 휠은 3D 를 한 번 누른 뒤에만 확대, 손가락은 위아래로 밀면 쪽이 내려간다
    var on = false, my = box;
    my.addEventListener('pointerdown', function (e) { on = !!(e.target.closest && e.target.closest('canvas')); }, true);
    my.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') on = false; });
    my.addEventListener('wheel', function (e) { if (!on) e.stopPropagation(); }, { capture: true, passive: true });
  }
  function ready() {
    var c = box.querySelector('canvas'), h = box.querySelector('.s3-hint');
    if (c) c.style.touchAction = 'pan-y';
    if (h) h.textContent = matchMedia('(pointer: coarse)').matches ? T.hintT : T.hintP;
  }
  var form = $('form') || out.parentNode, poke = function () { if (app) app.refresh(); };
  form.addEventListener('input', poke); form.addEventListener('change', poke);
  // 3D 가 안 되는 브라우저: 처음 값으로 그려 둔 정지 그림을 대신 보여 준다 (overlay/assets/quake3d/still)
  function picture() {
    if (!box || busy === box) return; busy = box;
    var c = ko ? 'ko' : /^zh-(hant|tw|hk)/.test(HL) ? 'tw' : HL.slice(0, 2) === 'ja' ? 'jp' : HL.slice(0, 2), my = box, im = new Image();
    if (!(XL && XL[0][kind]) && !ko) c = 'en';
    im.onload = function () { if (box !== my) return; var v = my.querySelector('.s3-cv'), b = my.querySelector('.s3-bar'); v.innerHTML = ''; v.style.height = 'auto'; im.style.cssText = 'display:block;width:100%;max-width:666px;height:auto;margin:0 auto'; im.alt = LABEL; v.appendChild(im); b.classList.remove('s3-hold'); b.textContent = STILL[ko ? 'ko' : c] || STILL.en; };
    im.onerror = function () { if (box === my) { close(); say(T.noGL); } };
    im.src = '/assets/quake3d/still/' + kind + '-' + c + '.webp';
  }
  function start(auto) {
    if (!hasGL()) { picture(); return; }
    if (!box || busy === box) return;
    var my = busy = box;
    var phys = /^(pack|projectile|incline|collision)$/.test(kind) ? load('sim3d-phys.js', __S3P_VER__, 'HLSIMPHYS').catch(function () { return null; }) : null;
    Promise.all([load('sim3d.js', __S3_VER__, 'HLSIM3D'), phys]).then(function (r) {
      if (box !== my) return;
      try { app = r[0].mount(kind, box, { ko: ko, lang: HL, col: col, close: T.close, phys: r[1], onClose: fold }); ready(); }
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
