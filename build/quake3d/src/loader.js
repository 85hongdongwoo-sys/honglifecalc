// 「3D 보기」 단추 — 평면 지도 오른쪽 위에 얹고, 누를 때만 3D 지구본(quake3d.js)을 불러온다.
import { pageLang } from './i18n.js';

(function () {
  var C = window.QKCFG, map = document.getElementById('qk-map');
  if (!C || !map || document.getElementById('q3d-btn')) return;
  var P = pageLang(C, document.documentElement.lang), t = P.t;
  var BASE = '/assets/quake3d/';
  var css = document.createElement('style');
  css.id = 'q3d-css';
  css.textContent =
    'html:root body #q3d-btn{position:absolute;min-height:30px;height:auto;width:auto;min-width:0;margin:0;letter-spacing:0;text-transform:none;top:10px;right:10px;z-index:1000;font:inherit;font-size:12px;font-weight:400;line-height:1.2;padding:5px 11px;border-radius:8px;border:1px solid #c9c5f3;background:#fff;color:#3c3489;cursor:pointer;box-shadow:0 1px 3px rgba(28,33,64,.12)}' +
    'html:root body #q3d-btn:hover{background:#f3f2ff}' +
    '.q3d-box{position:relative;background:#0e1330;border-radius:14px;overflow:hidden;margin:10px 0}' +
    '.q3d-in,.q3d-in canvas{width:100%;height:100%;display:block}.q3d-in{position:relative}' +
    '.q3d-wait{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#cfd2f5;font-size:13px;font-weight:400}' +
    '.q3d-ctl{position:absolute;right:10px;top:10px;display:flex;gap:6px;z-index:2}' +
    'html:root body .q3d-ctl button{min-height:30px;height:auto;width:auto;min-width:0;margin:0;letter-spacing:0;text-transform:none;box-shadow:none;font:inherit;font-size:12px;font-weight:400;line-height:1.2;padding:5px 10px;border-radius:8px;border:1px solid #3b417a;background:#151b44;color:#d8daff;cursor:pointer}' +
    'html:root body .q3d-ctl button:hover{background:#1d2456}' +
    '.q3d-lg{position:absolute;left:10px;bottom:10px;color:#cfd2f5;font-size:12px;font-weight:400;background:rgba(14,19,48,.7);padding:7px 10px;border-radius:8px;line-height:1.7;max-width:calc(100% - 20px);pointer-events:none}' +
    '.q3d-lg span{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:5px;vertical-align:-1px}.q3d-lgn{color:#9aa0d8}' +
    '.q3d-card{position:absolute;right:10px;bottom:10px;width:260px;max-width:calc(100% - 20px);background:#fff;border-radius:12px;padding:11px 30px 12px 14px;font-size:13px;font-weight:400;line-height:1.5;color:#1c2140;box-shadow:0 6px 24px rgba(0,0,0,.25);z-index:3;box-sizing:border-box}' +
    '.q3d-card.q3d-wide{left:10px;right:10px;width:auto;max-width:none}' +
    '.q3d-m{font-size:20px;font-weight:500;color:#3c3489}.q3d-p{overflow-wrap:anywhere}.q3d-s{color:#5b6290;margin-top:2px}.q3d-card a{color:#4a46c8;font-size:12px}' +
    '.q3d-tsu{display:table;background:#fdecec;color:#b42318;font-size:11.5px;border-radius:6px;padding:1px 6px;margin:3px 0}' +
    'html:root body .q3d-x{min-height:0;min-width:0;box-shadow:none;position:absolute;top:4px;right:6px;border:0;background:none;font-size:18px;line-height:1;color:#5b6290;cursor:pointer;padding:4px}' +
    '.q3d-note{display:none}';
  document.head.appendChild(css);

  var btn = document.createElement('button');
  btn.type = 'button'; btn.id = 'q3d-btn'; btn.textContent = t.btn;
  map.appendChild(btn);
  if (window.L && L.DomEvent) { L.DomEvent.disableClickPropagation(btn); L.DomEvent.disableScrollPropagation(btn); }

  var note = document.createElement('p');
  note.className = 'qk-note q3d-note'; note.setAttribute('role', 'status');
  map.parentNode.insertBefore(note, map.nextSibling);

  var box = null, unmount = null, loading = null;
  var leg = function () { return map.parentNode.querySelector('.qk-leg'); };
  function hasGL() {
    try { var c = document.createElement('canvas'); return !!(window.WebGLRenderingContext && (c.getContext('webgl2') || c.getContext('webgl'))); } catch (e) { return false; }
  }
  function say(msg) { note.textContent = msg; note.style.display = 'block'; }
  function load() {
    if (window.HLQ3D) return Promise.resolve();
    if (!loading) loading = new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = BASE + 'quake3d.js?v=' + __Q3D_VER__; s.async = true;
      s.onload = function () { window.HLQ3D ? ok() : no(); }; s.onerror = function () { loading = null; no(); };
      document.head.appendChild(s);
    });
    return loading;
  }
  function flat() {
    if (unmount) { try { unmount(); } catch (e) {} unmount = null; }
    if (box) box.style.display = 'none';
    map.style.display = ''; var l = leg(); if (l) l.style.display = '';
    try { window.dispatchEvent(new Event('resize')); } catch (e) {}
    btn.focus();
  }
  function fail(msg) { flat(); say(msg); }
  btn.addEventListener('click', function () {
    note.style.display = 'none';
    if (!hasGL()) { say(t.noGL); return; }
    var h = map.offsetHeight || 440;
    if (!box) { box = document.createElement('div'); box.className = 'q3d-box'; map.parentNode.insertBefore(box, map); }
    box.style.height = h + 'px'; box.style.display = '';
    box.innerHTML = '<div class="q3d-wait">' + t.loading + '</div>';
    map.style.display = 'none'; var l = leg(); if (l) l.style.display = 'none';
    var small = Math.min(window.innerWidth || 9999, (window.screen && screen.width) || 9999) <= 760;
    load().then(function () {
      box.innerHTML = '';
      unmount = window.HLQ3D.mount(box, {
        lang: P.lang, loc: P.loc, t: t, center: C.center, tsu: (C.t && C.t.tsu) || '',
        texture: BASE + (small ? 'earth-1024.jpg' : 'earth-2048.jpg'),
        getData: function () { return (window.QKDATA && window.QKDATA.length ? window.QKDATA : C.snap) || []; },
        onFlat: flat, onFail: function () { fail(t.fail); },
      });
    }, function () { fail(t.fail); });
  });
})();
