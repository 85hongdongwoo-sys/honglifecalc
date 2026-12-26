// 「3D로 보기」 단추 — 싣기·던지기·빗면·충돌·진자·용수철·부력·계단·지붕·달·정지궤도 계산기 결과(#out) 아래에 붙이고, 누를 때만 3D 묶음을 불러온다.
// <script src="/assets/quake3d/sim3d-btn.js?v=…" data-s3="종류" defer> — 글자는 쪽 언어(html lang: ko / 그 밖은 영어)
// sim3d.js = 화면(three.js), sim3d-phys.js = 물리 엔진(rapier). 물리는 싣기·던지기·빗면·충돌에서만 부르고, 못 받으면 공식대로 움직인다.
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var me = document.currentScript || document.querySelector('script[data-s3]');
  var kind = me && me.getAttribute('data-s3'), out = $('out');
  if (!kind || !out || $('s3-btn')) return;
  var ko = /^ko/i.test(document.documentElement.lang || '');
  var B = ko ? { pack: '싣는 모습 3D로 보기', projectile: '날아가는 모습 3D로 보기', incline: '미끄러짐 3D로 보기', collision: '충돌 3D로 보기', pendulum: '진자 3D로 보기', spring: '용수철 3D로 보기', buoyancy: '뜨는지 3D로 보기', stair: '계단 3D로 보기', roof: '지붕 3D로 보기', moon: '달 위치 3D로 보기', geo: '정지궤도 3D로 보기' }
    : { pack: 'See the loading in 3D', projectile: 'See the flight in 3D', incline: 'See it slide in 3D', collision: 'See the collision in 3D', pendulum: 'See the pendulum in 3D', spring: 'See the spring in 3D', buoyancy: 'See it float in 3D', stair: 'See the stairs in 3D', roof: 'See the roof in 3D', moon: 'See the Moon in 3D', geo: 'See the orbit in 3D' };
  var T = ko ? { loading: '3D 화면 불러오는 중…', fail: '3D 화면을 불러오지 못했어요. 잠시 뒤 다시 눌러 주세요.', noGL: '지금은 3D 화면을 열 수 없어요. 잠시 뒤 다시 누르거나 쪽을 새로고침해 주세요. 계속 안 되면 크롬 같은 다른 브라우저에서 열어 보세요. 계산은 그대로 쓸 수 있어요.', close: '닫기' }
    : { loading: 'Loading 3D view…', fail: 'The 3D view could not load. Please try again in a moment.', noGL: 'The 3D view cannot open right now. Try again in a moment or reload the page. If it still fails, open the page in another browser. The calculator keeps working.', close: 'Close' };
  if (!B[kind]) return;
  var small = 'min-height:30px;height:auto;width:auto;min-width:0;margin:0;font:inherit;font-weight:400;line-height:1.2;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;text-transform:none;letter-spacing:0;';
  var css = document.createElement('style');
  css.textContent =
    '.s3-row{display:flex;justify-content:flex-end;margin:10px 0 0}.s3-row,.s3-note,.s3-box{grid-column:1/-1}' +
    'html:root body #s3-btn{position:static;' + small + 'font-size:12.5px;padding:6px 12px;box-shadow:0 1px 3px rgba(28,33,64,.10)}' +
    'html:root body #s3-btn:hover{background:#f3f2ff}html:root body #s3-btn[aria-expanded=true]{background:#efeefe}' +
    '.s3-box{margin:10px 0 0;border:1px solid #e3e5f4;border-radius:14px;overflow:hidden;background:#fff}' +
    '.s3-cv{position:relative;height:420px;background:linear-gradient(#e9ebfb,#f5f6fe);overflow:hidden}.s3-cv canvas{display:block;width:100%;height:100%;touch-action:none}@media (max-width:600px){.s3-cv{height:340px}}' +
    '.s3-cv[data-k=pack]{background:linear-gradient(#f9dfe9,#fef5f9)}.s3-cv[data-k=projectile]{background:linear-gradient(#efe0f5,#faf5fd)}.s3-cv[data-k=incline]{background:linear-gradient(#f8e1e7,#fdf4f6)}.s3-cv[data-k=collision]{background:linear-gradient(#e6e1ef,#f7f5fb)}.s3-cv[data-k=pendulum]{background:linear-gradient(#efe3f3,#faf5fb)}.s3-cv[data-k=spring]{background:linear-gradient(#fde0dc,#fef6f4)}.s3-cv[data-k=buoyancy]{background:linear-gradient(#f7e2ee,#fdf5fa)}.s3-cv[data-k=stair]{background:linear-gradient(#ebe8ec,#f9f8fa)}.s3-cv[data-k=roof]{background:linear-gradient(#fbdfd6,#fef5f1)}' +
    '.s3-cv.s3-dark{background:radial-gradient(ellipse at 50% 40%,#171c40 0%,#070913 75%)}' +
    '.s3-wait{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#5b6290;font-size:13px}' +
    '.s3-hint,.s3-hud{position:absolute;left:10px;font-size:12px;line-height:1.4;color:#6b70a0;pointer-events:none}.s3-hint{bottom:8px}.s3-hud{top:12px;max-width:calc(100% - 140px);color:#3c3489;font-variant-numeric:tabular-nums}.s3-dark .s3-hint{color:#aab0e0}.s3-dark .s3-hud{color:#dfe1ff}' +
    '.s3-ctl{position:absolute;right:10px;top:8px;z-index:2;display:flex;gap:6px}html:root body .s3-ctl button{' + small + 'font-size:12px;padding:5px 10px;box-shadow:none}' +
    '.s3-tags{position:absolute;inset:0;overflow:hidden;pointer-events:none}.s3-tag{position:absolute;left:0;top:0;white-space:nowrap;font-size:12px;line-height:1;font-weight:400;color:#343a86;background:rgba(255,255,255,.82);border-radius:6px;padding:3px 6px;font-variant-numeric:tabular-nums}' +
    '.s3-tag.s3-r{color:#a04a74}.s3-tag.s3-b{color:#3f64b4}.s3-tag.s3-q{background:none;color:#6b70a0}.s3-tag.s3-w{background:none;color:#fff}.s3-dark .s3-tag{background:rgba(14,18,44,.62);color:#e3e5ff}' +
    '.s3-ins{position:absolute;left:10px;top:10px;width:106px}.s3-ins i{display:block;height:106px;box-sizing:border-box;border:1px solid #6f76c9;border-radius:10px}.s3-ins span{display:block;margin-top:4px;font-size:12px;line-height:1.3;color:#dfe1ff;white-space:nowrap}' +
    '.s3-bar{padding:10px 14px 12px;font-size:13px;color:#5b6290;line-height:1.55;display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}.s3-bar>div{flex:1 1 100%}' +
    '.s3-sl,.s3-sel{display:flex;align-items:center;gap:8px;margin:0;font-weight:400;font-size:13px;min-width:0}.s3-sl span,.s3-sl output{white-space:nowrap;flex:none}.s3-sl output{color:#3c3489;min-width:52px;font-variant-numeric:tabular-nums}' +
    'html:root body .s3-sl input{width:180px;flex:0 1 180px;min-width:80px;margin:0;padding:0;min-height:0;height:24px;accent-color:#7c81d8;box-shadow:none;border:0;background:none}' +
    'html:root body .s3-sel select{font:inherit;font-size:13px;font-weight:400;padding:4px 8px;border-radius:8px;border:1px solid #d6d3f5;background:#fbfbff;color:#1c2140;width:auto;min-height:0;height:auto;margin:0}' +
    '.s3-sl{padding-right:36px}.s3-rd{padding-right:40px;display:flex;flex-wrap:wrap;gap:4px 18px;color:#1c2140}.s3-rd b{font-weight:500;color:#3c3489}.s3-lg{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:4px;font-size:12px}.s3-lg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px}' +
    '.s3-nt{flex:1 1 100%;font-size:12px;color:#7a80aa;margin:0}.s3-note{display:none;font-size:13px;color:#5b6290;margin:8px 0 0}';
  document.head.appendChild(css);
  var row = document.createElement('div'); row.className = 's3-row';
  var btn = document.createElement('button'); btn.type = 'button'; btn.id = 's3-btn'; btn.textContent = B[kind]; btn.setAttribute('aria-expanded', 'false'); row.appendChild(btn);
  var note = document.createElement('p'); note.className = 's3-note'; note.setAttribute('role', 'status');
  out.parentNode.insertBefore(row, out.nextSibling); row.parentNode.insertBefore(note, row.nextSibling);
  var box = null, app = null, files = {}, glOK = null;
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
  function close() { if (app) { try { app.unmount(); } catch (e) {} app = null; } if (box) { box.parentNode.removeChild(box); box = null; } btn.setAttribute('aria-expanded', 'false'); }
  var form = $('form') || out.parentNode, poke = function () { if (app) app.refresh(); };
  form.addEventListener('input', poke); form.addEventListener('change', poke);
  btn.addEventListener('click', function () {
    note.style.display = 'none';
    if (box) { close(); btn.focus(); return; }
    if (!hasGL()) { say(T.noGL); return; }
    var my = box = document.createElement('div'); box.className = 's3-box';
    box.innerHTML = '<div class="s3-cv" data-k="' + kind + '"><div class="s3-wait">' + T.loading + '</div></div>';
    note.parentNode.insertBefore(box, note.nextSibling); btn.setAttribute('aria-expanded', 'true');
    var phys = /^(pack|projectile|incline|collision)$/.test(kind) ? load('sim3d-phys.js', __S3P_VER__, 'HLSIMPHYS').catch(function () { return null; }) : null;
    Promise.all([load('sim3d.js', __S3_VER__, 'HLSIM3D'), phys]).then(function (r) {
      if (box !== my) return;
      try { app = r[0].mount(kind, box, { ko: ko, close: T.close, phys: r[1], onClose: function () { close(); btn.focus(); } }); }
      catch (e) { close(); say(T.fail); }
    }, function () { if (box === my) { close(); say(T.fail); } });
  });
})();
