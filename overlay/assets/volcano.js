/* 화산 지도 (스미스소니언 GVP 홀로세 화산 목록, 배포 때 /geo/volcanoes.json 으로 넣음)
   평면 지도(Leaflet) + 종류 거르기 + 「가장 높은 화산」 단추 + 「3D 보기」(누를 때만 /assets/quake3d/quake3d.js 를 불러옴) */
(function () {
  'use strict';
  var C = window.VOCFG, T = C && C.t, $ = function (id) { return document.getElementById(id); };
  var mapEl = $('vo-map');
  if (!C || !mapEl) return;
  var LOC = C.loc || document.documentElement.lang || 'en';
  var esc = function (s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var nf = function (x) { return Number(x).toLocaleString(LOC, { maximumFractionDigits: 0 }); };
  var st = { g: -1 }, items = [], byVn = {}, map = null, layer = null, g3 = null, box = null, loading = null;

  function elTxt(el) {
    if (el == null) return T.elUnknown;
    var s = T.m.replace('{m}', nf(el));
    if (C.ft) s += ' (' + T.ft.replace('{f}', nf(el * 3.28084)) + ')';
    return s;
  }
  function lyTxt(y) {
    if (y == null) return T.unknown;
    return (y < 0 ? T.bce : y >= 1000 ? T.ce : T.ceSmall).replace('{y}', String(Math.abs(y)));
  }
  function prep(j) {
    var grp = j.t.map(function (k) { var d = C.ty[k]; return d ? d : [T.other, 5]; });
    return j.v.map(function (r) {
      var cn = j.c[r[2]], ty = grp[r[3]];
      var it = { vn: r[0], n: r[1], c: C.cn[cn] || cn, ty: ty[0], g: ty[1], lat: r[4], lon: r[5], el: r[6], ly: r[7],
        url: 'https://volcano.si.edu/volcano.cfm?vn=' + r[0] };
      it.col = C.groups[it.g].col; it.elTxt = elTxt(it.el); it.lyTxt = lyTxt(it.ly);
      byVn[it.vn] = it;
      return it;
    });
  }
  function pop(it) {
    return '<div class="vo-pop"><b>' + esc(it.n) + '</b><br>' + esc(it.c) + '<br>' + esc(it.ty) + ' · ' + esc(it.elTxt) +
      '<br>' + esc(T.lastFmt.replace('{y}', it.lyTxt)) + '<br><a href="' + it.url + '" target="_blank" rel="noopener">' + esc(T.link) + '</a></div>';
  }
  var marks = {};
  function draw() {
    if (!layer) return;
    layer.clearLayers(); marks = {};
    var n = 0;
    items.forEach(function (it) {
      if (st.g >= 0 && it.g !== st.g) return;
      n++;
      var r = it.el == null || it.el <= 0 ? 3 : 3 + Math.min(it.el, 7000) / 7000 * 5;
      marks[it.vn] = L.circleMarker([it.lat, it.lon], { radius: r, color: '#312e81', weight: .7, fillColor: it.col, fillOpacity: .9 })
        .bindPopup(function () { return pop(it); }).addTo(layer);
    });
    var c = $('vo-shown'); if (c) c.textContent = T.shown.replace('{n}', nf(n));
  }
  function press(g) {
    st.g = g;
    document.querySelectorAll('[data-vg]').forEach(function (b) { b.setAttribute('aria-pressed', +b.dataset.vg === g ? 'true' : 'false'); });
    draw(); if (g3) g3.setFilter(g);
  }
  function focus(vn) {
    var it = byVn[vn]; if (!it) return;
    if (st.g >= 0 && it.g !== st.g) press(-1);
    if (g3) { g3.focus(it); return; }
    if (!map) return;
    map.setView([it.lat, it.lon], Math.max(map.getZoom(), 7));
    var m = marks[vn]; if (m) m.openPopup(); else L.popup().setLatLng([it.lat, it.lon]).setContent(pop(it)).openOn(map);
  }

  // ---- 3D (지진 지도와 같은 단추 모양·같은 지구본 묶음)
  var css = document.createElement('style');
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
    '.q3d-m{font-size:18px;font-weight:500;color:#3c3489;overflow-wrap:anywhere}.q3d-p{overflow-wrap:anywhere}.q3d-s{color:#5b6290;margin-top:2px}.q3d-card a{color:#4a46c8;font-size:12px}' +
    'html:root body .q3d-x{min-height:0;min-width:0;box-shadow:none;position:absolute;top:4px;right:6px;border:0;background:none;font-size:18px;line-height:1;color:#5b6290;cursor:pointer;padding:4px}' +
    '.q3d-note{display:none}';
  document.head.appendChild(css);
  var btn = document.createElement('button');
  btn.type = 'button'; btn.id = 'q3d-btn'; btn.textContent = T.btn;
  mapEl.appendChild(btn);
  var note = document.createElement('p');
  note.className = 'qk-note q3d-note'; note.setAttribute('role', 'status');
  mapEl.parentNode.insertBefore(note, mapEl.nextSibling);
  function hasGL() {
    try { var c = document.createElement('canvas'); return !!(window.WebGLRenderingContext && (c.getContext('webgl2') || c.getContext('webgl'))); } catch (e) { return false; }
  }
  function say(msg) { note.textContent = msg; note.style.display = 'block'; }
  function load3d() {
    if (window.HLQ3D && window.HLQ3D.mountVolcano) return Promise.resolve();
    if (!loading) loading = new Promise(function (ok, no) {
      var s = document.createElement('script');
      s.src = C.q3d; s.async = true;
      s.onload = function () { window.HLQ3D && window.HLQ3D.mountVolcano ? ok() : no(); }; s.onerror = function () { loading = null; no(); };
      document.head.appendChild(s);
    });
    return loading;
  }
  function flat() {
    if (g3) { try { g3.unmount(); } catch (e) {} g3 = null; }
    if (box) box.style.display = 'none';
    mapEl.style.display = '';
    if (map) { try { map.invalidateSize(); } catch (e) {} }
    btn.focus();
  }
  function fail(msg) { flat(); say(msg); }
  btn.addEventListener('click', function (ev) {
    ev.stopPropagation();
    note.style.display = 'none';
    if (!hasGL()) { say(T.noGL); return; }
    if (!items.length) { say(T.fail); return; }
    var h = mapEl.offsetHeight || 440;
    if (!box) { box = document.createElement('div'); box.className = 'q3d-box'; mapEl.parentNode.insertBefore(box, mapEl); }
    box.style.height = h + 'px'; box.style.display = '';
    box.innerHTML = '<div class="q3d-wait">' + esc(T.loading) + '</div>';
    mapEl.style.display = 'none';
    var small = Math.min(window.innerWidth || 9999, (window.screen && screen.width) || 9999) <= 760;
    load3d().then(function () {
      box.innerHTML = '';
      g3 = window.HLQ3D.mountVolcano(box, {
        t: T, center: C.center, items: items, filter: st.g, groups: C.groups,
        texture: C.tex + (small ? 'earth-1024.jpg' : 'earth-2048.jpg'),
        onFlat: flat, onFail: function () { fail(T.fail); },
      });
      var f = box.querySelector('.q3d-ctl button'); if (f) f.focus();
    }, function () { fail(T.fail); });
  });

  // ---- 시작
  document.querySelectorAll('[data-vg]').forEach(function (b) { b.addEventListener('click', function () { press(+b.dataset.vg); }); });
  document.querySelectorAll('[data-vn]').forEach(function (b) { b.addEventListener('click', function () { focus(+b.dataset.vn); }); });
  if (window.L) {
    map = L.map('vo-map', { scrollWheelZoom: false, worldCopyJump: true }).setView(C.center, C.zoom);
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> · Smithsonian GVP' }).addTo(map);
    layer = L.layerGroup().addTo(map);
    if (L.DomEvent) { L.DomEvent.disableClickPropagation(btn); L.DomEvent.disableScrollPropagation(btn); }
  }
  fetch(C.data).then(function (r) { return r.json(); }).then(function (j) { items = prep(j); draw(); })
    .catch(function () { say(T.dataFail); });
})();
