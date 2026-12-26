// 「낮밤 지구본」 단추 — 시차 계산(time-difference-calculator)·시간대 변환(time-zone-converter) 쪽 결과 아래에 붙이고,
// 누를 때만 3D 지구본 묶음(quake3d.js, 지진·화산과 같은 파일)을 불러온다.
// 언어마다 따로 묶음: timeglobe-btn.<언어>.js (en·ko·ru·tw·ja·hi·zh·ar)
// 두 도시: 변환 쪽 = 쪽에서 고른 도시(#z) + 비교할 도시(지구본 안에서 고름), 시차 쪽 = 시작·종료 UTC 오프셋(#z1, #z2)을 쓰는 도시.

import { L } from 'tg-lang'; // build.mjs 가 쪽 언어 하나만 넣는다 (언어마다 따로 묶은 파일)

// 도시 목록 — 변환 쪽 계산기의 목록(Z)과 같은 순서·같은 IANA 이름. [시간대, 위도, 경도] (이름 중 「A / B」는 앞 도시 좌표)
var CO = [
  ['Asia/Seoul', 37.57, 126.98], ['Asia/Tokyo', 35.68, 139.69], ['Asia/Shanghai', 39.9, 116.41], ['Asia/Taipei', 25.03, 121.57],
  ['Asia/Hong_Kong', 22.32, 114.17], ['Asia/Singapore', 1.35, 103.82], ['Asia/Bangkok', 13.76, 100.5], ['Asia/Ho_Chi_Minh', 10.82, 106.63],
  ['Asia/Jakarta', -6.21, 106.85], ['Asia/Manila', 14.6, 120.98], ['Asia/Kolkata', 28.61, 77.21], ['Asia/Dubai', 25.2, 55.27],
  ['Asia/Riyadh', 24.71, 46.68], ['Europe/Istanbul', 41.01, 28.98], ['Europe/Moscow', 55.76, 37.62], ['Africa/Cairo', 30.04, 31.24],
  ['Africa/Johannesburg', -26.2, 28.05], ['Africa/Lagos', 6.52, 3.38], ['Europe/London', 51.51, -0.13], ['Europe/Paris', 48.86, 2.35],
  ['Europe/Berlin', 52.52, 13.4], ['Europe/Madrid', 40.42, -3.7], ['Europe/Rome', 41.9, 12.5], ['Europe/Amsterdam', 52.37, 4.9],
  ['Europe/Warsaw', 52.23, 21.01], ['Europe/Stockholm', 59.33, 18.07], ['America/New_York', 40.71, -74.01], ['America/Chicago', 41.88, -87.63],
  ['America/Denver', 39.74, -104.99], ['America/Los_Angeles', 34.05, -118.24], ['America/Toronto', 43.65, -79.38], ['America/Vancouver', 49.28, -123.12],
  ['America/Mexico_City', 19.43, -99.13], ['America/Sao_Paulo', -23.55, -46.63], ['America/Argentina/Buenos_Aires', -34.6, -58.38], ['America/Bogota', 4.71, -74.07],
  ['America/Santiago', -33.45, -70.67], ['Pacific/Honolulu', 21.31, -157.86], ['Australia/Sydney', -33.87, 151.21], ['Australia/Perth', -31.95, 115.86],
  ['Pacific/Auckland', -36.85, 174.76], ['UTC', 51.48, 0],
];
// 시차 쪽: 오프셋이 같은 도시가 여럿이면 이 순서로 고름 (쪽 언어의 나라 도시를 맨 앞에)
var PRIO = ['Europe/London', 'America/New_York', 'Europe/Paris', 'Asia/Seoul', 'Asia/Tokyo', 'Asia/Shanghai', 'Asia/Dubai', 'Asia/Kolkata', 'America/Los_Angeles',
  'Australia/Sydney', 'America/Chicago', 'America/Denver', 'Europe/Moscow', 'America/Sao_Paulo', 'Asia/Bangkok', 'Africa/Cairo', 'Pacific/Auckland', 'Pacific/Honolulu'];


// 아랍어 시간·분 (1 / 2 / 3–10 / 11 이상)
function arCount(n, one, two, few, many) { return n === 1 ? one : n === 2 ? two : n % 100 >= 3 && n % 100 <= 10 ? n + ' ' + few : n + ' ' + many; }

(function () {
  var $ = function (id) { return document.getElementById(id); };
  var mode = $('z1') && $('z2') ? 'diff' : $('z') && $('dt') ? 'conv' : '';
  if (!mode || $('tg-btn')) return;
  var me = document.currentScript || document.querySelector('script[data-tg]');
  var t = L, lk = __TG_LANG__;
  var BASE = '/assets/quake3d/';

  function dur(min) {
    var h = Math.floor(min / 60), m = min % 60;
    if (lk === 'ar') {
      var hs = arCount(h, 'ساعة واحدة', 'ساعتان', 'ساعات', 'ساعة'), ms = arCount(m, 'دقيقة واحدة', 'دقيقتان', 'دقائق', 'دقيقة');
      return h && m ? hs + ' و' + ms : h ? hs : ms;
    }
    if (lk === 'hi' && h === 1) return m ? t.h1m.replace('{m}', m) : t.h1; // 힌디어 1시간은 단수 「घंटा」
    return (h && m ? t.h[1] : h ? t.h[0] : t.h[2]).replace('{n}', h).replace('{m}', m);
  }
  var offC = {};
  function tzOff(tz, ms) {
    var k = tz + '|' + Math.floor(ms / 60000); if (offC[k] != null) return offC[k];
    var p = new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' }).formatToParts(new Date(ms));
    var o = {}; p.forEach(function (x) { o[x.type] = x.value; });
    var r = Math.round((Date.UTC(+o.year, o.month - 1, +o.day, +o.hour % 24, +o.minute) - Math.floor(ms / 60000) * 60000) / 60000);
    return (offC[k] = r);
  }
  var short = function (n) { return String(n).split(/\s*[\/／]\s*/)[0]; };
  // 도시 이름: 변환 쪽은 쪽의 고르기 목록, 시차 쪽은 단추 스크립트에 넣어 둔 같은 언어 이름(data-names)
  var names = {};
  if (mode === 'conv') Array.prototype.forEach.call($('z').options, function (op) { names[op.value] = op.textContent; });
  else if (me && me.getAttribute('data-names')) me.getAttribute('data-names').split('|').forEach(function (n, i) { if (CO[i]) names[CO[i][0]] = n; });
  var COM = {}; CO.forEach(function (c) { COM[c[0]] = c; });
  var city = function (tz) { var c = COM[tz]; return c ? { tz: tz, name: names[tz] || tz, short: short(names[tz] || tz), lat: c[1], lon: c[2] } : null; };

  var fmtOff = function (m) { var a = Math.abs(m); return 'UTC' + (m < 0 ? '\u2212' : '+') + Math.floor(a / 60) + (a % 60 ? ':' + String(a % 60).padStart(2, '0') : ''); };
  var num = function (s) {
    s = String(s || '').replace(/[\u0660-\u0669]/g, function (d) { return d.charCodeAt(0) - 0x660; }).replace(/[\u06f0-\u06f9]/g, function (d) { return d.charCodeAt(0) - 0x6f0; })
      .replace(/[\u2212\u2013]/g, '-').replace(/\u066b/g, '.').replace(/\s/g, '').replace(',', '.');
    var v = parseFloat(s); return isFinite(v) ? v : NaN;
  };
  var pref = [t.home].concat(PRIO);
  function forOffset(h, ms) {
    if (!isFinite(h) || h < -12 || h > 14) return null;
    var m = Math.round(h * 60), best = null, bi = 1e9;
    CO.forEach(function (c) {
      if (c[0] === 'UTC' || tzOff(c[0], ms) !== m) return;
      var i = pref.indexOf(c[0]); i = i < 0 ? 100 + CO.indexOf(c) : i;
      if (i < bi) { bi = i; best = c; }
    });
    var lab = fmtOff(m);
    if (!best) return { off: m, name: lab, short: lab, lat: 0, lon: Math.max(-180, Math.min(180, m / 4)) };
    var nm = names[best[0]] ? short(names[best[0]]) : '';
    return { off: m, name: nm ? lab + ' · ' + nm : lab, short: lab, lat: best[1], lon: best[2] };
  }
  function read(bz) {
    var ms = Date.now();
    if (mode === 'diff') return [forOffset(num($('z1').value), ms), forOffset(num($('z2').value), ms)].filter(Boolean);
    var a = city($('z').value), b = city(bz);
    return [a, b].filter(Boolean);
  }
  function defB() {
    var a = $('z').value, my = '';
    try { my = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    var c = [my, t.home, 'America/New_York', 'Europe/London'];
    for (var i = 0; i < c.length; i++) if (COM[c[i]] && c[i] !== a && c[i] !== 'UTC') return c[i];
    return 'Europe/London';
  }

  var css = document.createElement('style');
  css.id = 'tg-css';
  css.textContent =
    '.tg-row{display:flex;justify-content:flex-end;margin:10px 0 0}.tg-row,.tg-note,.tg-box{grid-column:1/-1}' +
    'html:root body #tg-btn{position:static;min-height:30px;height:auto;width:auto;min-width:0;margin:0;letter-spacing:0;text-transform:none;font:inherit;font-size:12.5px;font-weight:400;line-height:1.2;padding:6px 12px;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;box-shadow:0 1px 3px rgba(28,33,64,.10)}' +
    'html:root body #tg-btn:hover{background:#f3f2ff}html:root body #tg-btn[aria-expanded=true]{background:#efeefe}' +
    '.tg-box{margin:10px 0 0;border:1px solid #e3e5f4;border-radius:14px;overflow:hidden;background:#fff}' +
    '.tg-cv{position:relative;height:440px;background:#0e1330;overflow:hidden}.tg-cv canvas{display:block}' +
    '@media (max-width:600px){.tg-cv{height:340px}}' +
    '.tg-wait{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#cfd2f5;font-size:13px;font-weight:400}' +
    '.tg-lbl{position:absolute;left:0;top:0;visibility:hidden;font-size:12px;font-weight:400;line-height:1.35;color:#fff;background:rgba(28,33,64,.82);border:1px solid;border-radius:6px;padding:2px 7px;white-space:nowrap;pointer-events:none;z-index:1}' +
    '.tg-lbl b{font-weight:500}' +
    '.tg-ctl{position:absolute;right:10px;top:10px;display:flex;gap:6px;z-index:2}[dir=rtl] .tg-ctl{right:auto;left:10px}' +
    'html:root body .tg-ctl button{min-height:30px;height:auto;width:auto;min-width:0;margin:0;letter-spacing:0;text-transform:none;box-shadow:none;font:inherit;font-size:12px;font-weight:400;line-height:1.2;padding:5px 10px;border-radius:8px;border:1px solid #3b417a;background:#151b44;color:#d8daff;cursor:pointer}' +
    'html:root body .tg-ctl button:hover{background:#1d2456}' +
    '.tg-lg{position:absolute;left:10px;bottom:10px;color:#cfd2f5;font-size:12px;font-weight:400;background:rgba(14,19,48,.7);padding:7px 10px;border-radius:8px;line-height:1.7;pointer-events:none;max-width:calc(100% - 20px)}[dir=rtl] .tg-lg{left:auto;right:10px}' +
    '.tg-lg span,.tg-dot{display:inline-block;width:10px;height:10px;border-radius:2px;margin-inline-end:5px;vertical-align:-1px}.tg-dot{border-radius:50%}.tg-lgn{color:#9aa0d8}' +
    '.tg-bar{padding:10px 14px 12px;font-size:13px;font-weight:400;color:#5b6290;line-height:1.55;display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}' +
    '.tg-sl,.tg-sel{display:flex;align-items:center;gap:8px;margin:0;font-weight:400;flex-wrap:wrap}' +
    'html:root body .tg-sl input{-webkit-appearance:none;appearance:none;width:170px;max-width:46vw;margin:0;padding:0;height:4px;min-height:0;border:0;border-radius:4px;box-shadow:none;background:#dcd8f7;cursor:pointer}' +
    'html:root body .tg-sl input::-webkit-slider-thumb{-webkit-appearance:none;width:16px;height:16px;border-radius:50%;background:#8a7cf0;border:2px solid #fff;box-shadow:0 0 0 1px #b9b3ee}' +
    'html:root body .tg-sl input::-moz-range-thumb{width:14px;height:14px;border-radius:50%;background:#8a7cf0;border:2px solid #fff}' +
    'html:root body .tg-sl input:focus-visible{outline:2px solid #8a7cf0;outline-offset:4px}' +
    '.tg-sl output{color:#1c2140;min-width:4em}' +
    'html:root body .tg-sel select{font:inherit;font-size:13px;font-weight:400;padding:4px 8px;border-radius:8px;border:1px solid #d6d3f5;background:#fbfbff;color:#1c2140;width:auto;min-height:0;height:auto;margin:0;max-width:60vw}' +
    '.tg-rd{flex:1 1 100%;display:flex;flex-wrap:wrap;gap:4px 18px;color:#1c2140}.tg-rd b{font-weight:500}.tg-rd em{font-style:normal;color:#5b6290}' +
    '.tg-df{flex:1 1 100%;color:#3c3489}.tg-nt,.tg-lgs{flex:1 1 100%;font-size:12px;color:#7a80aa}' +
    '.tg-note{display:none;font-size:13px;color:#5b6290;margin:8px 0 0}';
  document.head.appendChild(css);

  var out = $('out') || $('form');
  var row = document.createElement('div'); row.className = 'tg-row';
  var btn = document.createElement('button');
  btn.type = 'button'; btn.id = 'tg-btn'; btn.textContent = t.btn; btn.setAttribute('aria-expanded', 'false');
  row.appendChild(btn);
  var note = document.createElement('p'); note.className = 'tg-note'; note.setAttribute('role', 'status');
  out.parentNode.insertBefore(row, out.nextSibling);
  row.parentNode.insertBefore(note, row.nextSibling);

  var box = null, app = null, loading = null;
  function hasGL() {
    try { var c = document.createElement('canvas'); return !!(window.WebGLRenderingContext && (c.getContext('webgl2') || c.getContext('webgl'))); } catch (e) { return false; }
  }
  function say(msg) { note.textContent = msg; note.style.display = 'block'; }
  function load() {
    if (window.HLQ3D && window.HLQ3D.mountTime) return Promise.resolve();
    if (!loading) loading = new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = BASE + 'quake3d.js?v=' + __Q3D_VER__; s.async = true;
      s.onload = function () { window.HLQ3D && window.HLQ3D.mountTime ? ok() : no(); }; s.onerror = function () { loading = null; no(); };
      document.head.appendChild(s);
    });
    return loading;
  }
  function close() {
    if (app) { try { app.unmount(); } catch (e) {} app = null; }
    if (box) { box.parentNode.removeChild(box); box = null; }
    btn.setAttribute('aria-expanded', 'false');
  }
  function fail(msg) { close(); say(msg); }
  var form = $('form');
  var poke = function () { if (app) app.refresh(); };
  if (form) { form.addEventListener('input', poke); form.addEventListener('change', poke); }
  btn.addEventListener('click', function () {
    note.style.display = 'none';
    if (box) { close(); btn.focus(); return; }
    if (!hasGL()) { say(t.noGL); return; }
    box = document.createElement('div'); box.className = 'tg-box';
    box.innerHTML = '<div class="tg-cv"><div class="tg-wait">' + t.loading + '</div></div>';
    note.parentNode.insertBefore(box, note.nextSibling);
    btn.setAttribute('aria-expanded', 'true');
    var small = Math.min(window.innerWidth || 9999, (window.screen && screen.width) || 9999) <= 760;
    load().then(function () {
      if (!box) return;
      box.innerHTML = '';
      var zones = mode === 'conv' ? CO.filter(function (c) { return c[0] !== 'UTC'; }).map(function (c) { return [c[0], names[c[0]] || c[0]]; }) : null;
      app = window.HLQ3D.mountTime(box, {
        t: t, loc: t.loc, texture: BASE + (small ? 'earth-1024.jpg' : 'earth-2048.jpg'),
        read: read, tzOff: tzOff, dur: dur, zones: zones, defB: mode === 'conv' ? defB() : '', note: mode === 'diff' ? t.note : '',
        onClose: function () { close(); btn.focus(); }, onFail: function () { fail(t.fail); },
      });
    }, function () { fail(t.fail); });
  });
})();
