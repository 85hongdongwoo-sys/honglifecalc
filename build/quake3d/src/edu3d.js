// 교육용 3D 화면 4종 — 물통 부피(tank), 태양계(solar), 상자 전개도(box), 주사위(dice)
// edu3d-btn.js 가 단추를 누를 때만 이 묶음(edu3d.js)을 불러와 window.HLEDU3D.mount(kind, box, o) 를 부른다.
// o = { t: 글자 묶음, read(): 쪽의 입력값, onClose() }  → 돌려주는 것 { unmount(), refresh() }
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';

const VIOLET = 0x6a6fd6, SOFT = 0xe6e8fb;
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function stage(box, cam, t, onClose, bg) {
  box.innerHTML = '<div class="e3-cv"><div class="e3-ctl"><button type="button" data-x>' + esc(t.close) + '</button></div><span class="e3-hint">' + esc(matchMedia('(pointer: coarse)').matches ? t.drag : (t.dragPc || t.drag)) + '</span></div><div class="e3-bar"></div>';
  const cv = box.querySelector('.e3-cv'), bar = box.querySelector('.e3-bar');
  if (bg) { cv.style.background = bg[0]; if (bg[1]) cv.classList.add('e3-dark'); }
  box.querySelector('[data-x]').addEventListener('click', onClose);
  const r = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  r.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  cv.prepend(r.domElement);
  const s = new THREE.Scene(), c = new THREE.PerspectiveCamera(45, 1, 0.01, 5000);
  c.position.set(cam[0], cam[1], cam[2]);
  const o = new OrbitControls(c, r.domElement); o.enableDamping = true;
  s.add(new THREE.HemisphereLight(0xffffff, 0x8088c0, 1.2));
  const d = new THREE.DirectionalLight(0xffffff, 1.4); d.position.set(4, 8, 6); s.add(d);
  const fit = () => { const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return; r.setSize(w, h, false); c.aspect = w / h; c.updateProjectionMatrix(); };
  const ro = new ResizeObserver(fit); ro.observe(cv); fit();
  let raf = 0, loop = null, seen = true;
  const io = new IntersectionObserver((e) => { seen = e[0].isIntersecting; }); io.observe(cv);
  const frame = (tm) => { raf = requestAnimationFrame(frame); if (!seen) return; if (loop) loop(tm); o.update(); r.render(s, c); };
  raf = requestAnimationFrame(frame);
  return {
    r, s, c, o, cv, bar, setLoop: (f) => { loop = f; },
    dispose() { cancelAnimationFrame(raf); ro.disconnect(); io.disconnect(); o.dispose(); s.traverse((m) => { if (m.geometry) m.geometry.dispose(); const ms = m.material ? [].concat(m.material) : []; ms.forEach((x) => { if (x.map) x.map.dispose(); x.dispose(); }); }); r.dispose(); try { r.forceContextLoss(); } catch (e) {} box.innerHTML = ''; },
  };
}
const rows = (t, list) => '<div class="e3-rd">' + list.map(([a, b]) => '<span>' + esc(a) + ' <b>' + esc(b) + '</b></span>').join('') + '</div>';
const num = (loc) => (n, d = 1) => Number(n).toLocaleString(loc, { maximumFractionDigits: d });

// 1. 물통 — 리터를 넣으면 물이 차오름
function tank(box, o) {
  const t = o.t, f = num(t.loc), S = stage(box, [0, 2.2, 4.2], t, o.onClose);
  S.o.target.set(0, 0.9, 0);
  const R = 0.8, H = 1.8;
  const glass = new THREE.Mesh(new THREE.CylinderGeometry(R, R, H, 64, 1, true), new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.22, roughness: 0.05, side: THREE.DoubleSide }));
  glass.position.y = H / 2; S.s.add(glass);
  const rim = new THREE.Mesh(new THREE.TorusGeometry(R, 0.02, 8, 64), new THREE.MeshStandardMaterial({ color: VIOLET })); rim.rotation.x = Math.PI / 2; rim.position.y = H; S.s.add(rim);
  S.s.add(new THREE.Mesh(new THREE.CylinderGeometry(R, R, 0.04, 64), new THREE.MeshStandardMaterial({ color: VIOLET })));
  const water = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.97, R * 0.97, 1, 64), new THREE.MeshPhysicalMaterial({ color: 0x5b8cf0, transparent: true, opacity: 0.75, roughness: 0.1 }));
  S.s.add(water);
  for (let i = 1; i <= 4; i++) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.012, 0.012), new THREE.MeshBasicMaterial({ color: VIOLET })); m.position.set(R + 0.08, H * i / 5, 0); S.s.add(m); }
  const L0 = Math.max(0, o.read().liters || 0), pickC = (t.tanks.find(([v]) => v >= L0) || t.tanks[t.tanks.length - 1])[0];
  S.bar.innerHTML = '<label class="e3-sel">' + esc(t.tankSize) + ' <select data-c>' + t.tanks.map(([v, n]) => '<option value="' + v + '"' + (v === pickC ? ' selected' : '') + '>' + esc(n) + '</option>').join('') + '</select></label><div data-r></div><p class="e3-nt">' + esc(t.tankNote) + '</p>';
  const sel = S.bar.querySelector('[data-c]'), out = S.bar.querySelector('[data-r]');
  let level = 0, target = 0;
  function refresh() {
    const L = Math.max(0, o.read().liters || 0), cap = +sel.value;
    target = Math.min(1, L / cap);
    const list = [[t.liters, f(L, 2) + ' L'], [t.cups, f(L * 5, 0)], [t.full, f(Math.min(100, (L / cap) * 100), 0) + ' %' + (L > cap ? ' · ' + t.over : '')]];
    if (t.doe) list.splice(1, 0, [t.doe, f(L / 1.8039, 2)], [t.mal, f(L / 18.039, 2)]);
    else list.splice(1, 0, [t.gal, f(L / 3.78541, 2)]);
    out.innerHTML = rows(t, list);
  }
  sel.addEventListener('change', refresh); refresh();
  S.setLoop((tm) => { level += (target - level) * 0.06; const h = Math.max(0.001, level * H); water.scale.y = h; water.position.y = h / 2 + 0.02; water.position.x = Math.sin(tm / 300) * 0.003; });
  return { unmount: S.dispose, refresh };
}

// 2. 태양계 — 실제 비율 / 보기 좋게, 행성을 누르면 정보
const PL = [ // [크기(지구=1), 거리 AU, 중력(지구=1) = 계산기 쪽과 같은 표면 중력 m/s² ÷ 9.80665, 색, 공전 일수(계산기 쪽과 같은 값)]
  [0.383, 0.39, 0.377295, 0xb7b2ad, 87.969],
  [0.949, 0.72, 0.904488, 0xe6c27a, 224.701],
  [1, 1, 1.0, 0x4f86f7, 365.242],
  [0.532, 1.52, 0.380354, 0xd2643f, 686.98],
  [11.21, 5.2, 2.357584, 0xd8b48a, 4332.589],
  [9.45, 9.58, 0.913666, 0xe8d29a, 10755.699],
  [4.01, 19.2, 0.886133, 0x8fd6e0, 30685.4],
  [3.88, 30.05, 1.121688, 0x4a6ef0, 60189.018]];
function solar(box, o) {
  const t = o.t, f = num(t.loc), S = stage(box, [0, 38, 58], t, o.onClose, ['radial-gradient(ellipse at 50% 40%,#141a3a 0%,#05070f 70%)', 1]);
  { const g = new THREE.BufferGeometry(), N = 1800, a = new Float32Array(N * 3); for (let i = 0; i < N; i++) { const u = Math.random() * 2 - 1, th = Math.random() * 6.283, r = 900 + Math.random() * 600, q = Math.sqrt(1 - u * u); a[i * 3] = r * q * Math.cos(th); a[i * 3 + 1] = r * u; a[i * 3 + 2] = r * q * Math.sin(th); } g.setAttribute('position', new THREE.BufferAttribute(a, 3)); S.s.add(new THREE.Points(g, new THREE.PointsMaterial({ color: 0xdfe3ff, size: 1.6, sizeAttenuation: false }))); }
  const sun = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), new THREE.MeshBasicMaterial({ color: 0xffc94a })); S.s.add(sun);
  S.s.add(new THREE.PointLight(0xffffff, 3, 0, 0));
  const ms = PL.map((p, i) => {
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 20), new THREE.MeshStandardMaterial({ color: p[3], roughness: 0.7 }));
    m.userData = { i, ang: (i * 2.1) % 6.28 }; S.s.add(m);
    const ring = new THREE.Mesh(new THREE.RingGeometry(1, 1.004, 128), new THREE.MeshBasicMaterial({ color: 0x8f95e8, transparent: true, opacity: 0.45, side: THREE.DoubleSide }));
    ring.rotation.x = -Math.PI / 2; S.s.add(ring); m.userData.ring = ring; return m;
  });
  S.bar.innerHTML = '<label class="e3-sel">' + esc(t.view) + ' <select data-m><option value="nice">' + esc(t.nice) + '</option><option value="real">' + esc(t.real) + '</option></select></label>' +
    '<label class="e3-sl">' + esc(t.speed) + ' <input type="range" min="0" max="3" step="0.1" value="1" data-s></label><div data-r></div><p class="e3-nt">' + esc(t.solarNote) + '</p>';
  const md = S.bar.querySelector('[data-m]'), sp = S.bar.querySelector('[data-s]'), out = S.bar.querySelector('[data-r]');
  let pick = ms[2];
  function layout() {
    const real = md.value === 'real';
    sun.scale.setScalar(real ? 109 * 0.0047 * 4 : 3);
    ms.forEach((m, i) => { const p = PL[i]; m.userData.R = real ? p[1] * 24 : [5, 7.5, 10, 12.5, 18, 24, 30, 35][i]; m.scale.setScalar(real ? Math.max(0.02, p[0] * 0.0047 * 4.8) : Math.max(0.35, Math.log(1 + p[0]) * 0.9)); m.userData.ring.scale.setScalar(m.userData.R); });
    S.c.position.set(0, real ? 420 : 38, real ? 640 : 58); S.o.target.set(0, 0, 0);
  }
  let lastPl = null;
  function refresh() {
    const v = o.read();
    if (v.planet != null && v.planet >= 0 && v.planet !== lastPl) { lastPl = v.planet; pick = ms[v.planet]; }
    const i = pick.userData.i, p = PL[i];
    const list = [[t.planet, t.planets[i]], [t.size, f(p[0], 2) + ' ×'], [t.dist, f(p[1], 2) + ' AU'], [t.year, f(p[4], 0) + ' ' + t.days]];
    if (v.age != null) list.push([t.ageOn, f(v.age * 365.25 / p[4], 2)]);
    else list.push([t.weightOn, f((v.weight || 0) * p[2], 1) + (v.unit ? ' ' + v.unit : '')]);
    out.innerHTML = rows(t, list) + (v.planet === -1 ? '<p class="e3-nt">' + esc(t.notIn) + '</p>' : '');
  }
  md.addEventListener('change', layout);
  const ray = new THREE.Raycaster(), pv = new THREE.Vector2();
  S.r.domElement.addEventListener('click', (e) => { const b = S.r.domElement.getBoundingClientRect(); pv.set(((e.clientX - b.left) / b.width) * 2 - 1, -((e.clientY - b.top) / b.height) * 2 + 1); ray.setFromCamera(pv, S.c); const h = ray.intersectObjects(ms)[0]; if (h) { pick = h.object; refresh(); } });
  layout(); refresh();
  S.setLoop(() => { const k = +sp.value; ms.forEach((m, i) => { const u = m.userData; u.ang += (k * 0.02 * 365) / PL[i][4]; m.position.set(Math.cos(u.ang) * u.R, 0, Math.sin(u.ang) * u.R); m.material.emissive.setHex(m === pick ? 0x3a3f9a : 0); }); });
  return { unmount: S.dispose, refresh, pickName: () => pick };
}

// 3. 상자 전개도 — 가로·세로·높이 그대로, 막대로 접기
function boxNet(box, o) {
  const t = o.t, f = num(t.loc), S = stage(box, [4.2, 5, 5.6], t, o.onClose, ['#f1efea']);
  const mat = new THREE.MeshStandardMaterial({ color: 0xc8a273, side: THREE.DoubleSide, roughness: 0.92 });
  const edge = new THREE.LineBasicMaterial({ color: 0x8a6a42 });
  const root = new THREE.Group(); S.s.add(root);
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(20, 20), new THREE.MeshStandardMaterial({ color: 0xf4f2ee, roughness: 1 })); ground.rotation.x = -Math.PI / 2; ground.position.y = -0.002; S.s.add(ground);
  const panel = (w, h) => { const g = new THREE.Group(); const p = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); p.rotation.x = -Math.PI / 2; p.position.z = -h / 2; g.add(p); const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(w, h)), edge); e.rotation.x = -Math.PI / 2; e.position.z = -h / 2; e.position.y = 0.001; g.add(e); return g; };
  S.bar.innerHTML = '<label class="e3-sl">' + esc(t.fold) + ' <input type="range" min="0" max="1" step="0.01" value="0.6" data-f></label><div data-r></div><p class="e3-nt">' + esc(t.boxNote) + '</p>';
  const fd = S.bar.querySelector('[data-f]'), out = S.bar.querySelector('[data-r]');
  let hinges = [], key = '';
  const fold = () => { const v = +fd.value; hinges.forEach((g) => { g.rotation.x = (v * Math.PI) / 2; }); };
  function refresh() {
    const v = o.read(), W = Math.max(0.1, v.l || 40), D = Math.max(0.1, v.w || 30), Hh = Math.max(0.1, v.h || 20);
    const k2 = [W, D, Hh].join();
    if (k2 !== key) {
      key = k2;
      root.children.slice().forEach((ch) => { root.remove(ch); ch.traverse((m) => { if (m.geometry) m.geometry.dispose(); }); });
      hinges = [];
      const k = 2.4 / Math.max(W, D, Hh), w = W * k, d = D * k, h = Hh * k;
      const bottom = new THREE.Group(); const bp = new THREE.Mesh(new THREE.PlaneGeometry(w, d), mat); bp.rotation.x = -Math.PI / 2; bottom.add(bp);
      const be = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(w, d)), edge); be.rotation.x = -Math.PI / 2; be.position.y = 0.001; bottom.add(be); root.add(bottom);
      [[0, -d / 2, 0, w], [Math.PI, d / 2, 0, w], [Math.PI / 2, 0, -w / 2, d], [-Math.PI / 2, 0, w / 2, d]].forEach(([ry, z, x, len], i) => {
        const hg = new THREE.Group(); hg.position.set(x, 0, z); hg.rotation.y = ry; const pn = panel(len, h); hg.add(pn); root.add(hg); hinges.push(pn);
        if (i === 0) { const lid = panel(len, d); lid.position.z = -h; pn.add(lid); hinges.push(lid); }
      });
      fold();
    }
    const vol = W * D * Hh * (v.cube || 1), list = [[t.vol, v.volText || f(vol / 1000, 1) + ' L']];
    if (v.div) list.push([t.vw, f(vol / v.div, 2) + ' ' + (v.wu || 'kg')]);
    list.push([t.area, f(2 * (W * D + W * Hh + D * Hh), 0) + ' ' + (v.au || 'cm²')]);
    out.innerHTML = rows(t, list);
  }
  fd.addEventListener('input', fold); refresh();
  return { unmount: S.dispose, refresh };
}

// 4. 주사위 — 굴리기, 100번 굴리기, 합의 분포(막대)와 이론 확률(점선)
function dice(box, o) {
  const t = o.t, f = num(t.loc), S = stage(box, [0, 7.5, 3.8], t, o.onClose, ['#1c2150', 1]);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(30, 30), new THREE.MeshStandardMaterial({ color: 0x252b63, roughness: 0.95 })); floor.rotation.x = -Math.PI / 2; S.s.add(floor);
  const face = (n) => {
    const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 128, 128); g.fillStyle = n === 1 ? '#d6456b' : '#3b3f9a';
    const P = { 1: [[64, 64]], 2: [[34, 34], [94, 94]], 3: [[30, 30], [64, 64], [98, 98]], 4: [[34, 34], [94, 34], [34, 94], [94, 94]], 5: [[32, 32], [96, 32], [64, 64], [32, 96], [96, 96]], 6: [[34, 28], [94, 28], [34, 64], [94, 64], [34, 100], [94, 100]] }[n];
    P.forEach(([x, y]) => { g.beginPath(); g.arc(x, y, n === 1 ? 18 : 12, 0, 7); g.fill(); });
    const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; return new THREE.MeshStandardMaterial({ map: tx, roughness: 0.4 });
  };
  const mats = [face(3), face(4), face(1), face(6), face(2), face(5)]; // +x,-x,+y(위)=1,-y,+z,-z
  const UP = { 1: [0, 0], 6: [Math.PI, 0], 3: [0, Math.PI / 2], 4: [0, -Math.PI / 2], 2: [-Math.PI / 2, 0], 5: [Math.PI / 2, 0] };
  const geo = new THREE.BoxGeometry(1, 1, 1);
  S.bar.innerHTML = '<button type="button" class="e3-go" data-1>' + esc(t.roll1) + '</button><button type="button" class="e3-go" data-100>' + esc(t.roll100) + '</button><div data-r></div><div class="e3-bars" data-b></div><div class="e3-bx" data-x></div><p class="e3-nt">' + esc(t.diceNote) + '</p>';
  const out = S.bar.querySelector('[data-r]'), bars = S.bar.querySelector('[data-b]'), bx = S.bar.querySelector('[data-x]');
  let ds = [], counts = {}, rolls = 0, n = 0, last = null;
  const theory = (k) => { let d = { 0: 1 }; for (let a = 0; a < k; a++) { const e = {}; for (const s in d) for (let q = 1; q <= 6; q++) e[+s + q] = (e[+s + q] || 0) + d[s]; d = e; } const T = 6 ** k, r = {}; for (const s in d) r[s] = d[s] / T; return r; };
  function draw() {
    const th = theory(n), keys = Object.keys(th).map(Number), mx = Math.max(...keys.map((k) => Math.max(th[k], (counts[k] || 0) / (rolls || 1))));
    bars.innerHTML = keys.map((k) => '<i style="height:' + (((counts[k] || 0) / (rolls || 1)) / mx) * 100 + '%;--t:' + (th[k] / mx) * 100 + '%"></i>').join('');
    bx.innerHTML = '<span>' + keys[0] + '</span><span>' + esc(t.sum) + '</span><span>' + keys[keys.length - 1] + '</span>';
    const best = keys.reduce((a, b) => (th[b] > th[a] ? b : a));
    const sd = o.read().sides;
    out.innerHTML = rows(t, [[t.now, last ? last.join(' + ') + ' = ' + last.reduce((a, b) => a + b, 0) : '-'], [t.count, f(rolls, 0)], [t.best, n === 1 ? t.allSame : best + ' (' + f(th[best] * 100, 1) + '%)']]) + (sd && sd !== 6 ? '<p class="e3-nt">' + esc(t.only6) + '</p>' : '');
  }
  function setN(k) {
    ds.forEach((d) => S.s.remove(d)); n = k; counts = {}; rolls = 0; last = null;
    ds = [...Array(n)].map((_, i) => { const m = new THREE.Mesh(geo, mats); m.position.set((i - (n - 1) / 2) * 1.6, 0.5, 0); S.s.add(m); m.userData = { t: 1, v: 1 }; return m; });
    S.c.position.set(0, 6 + n * 0.8, 3 + n * 0.4); draw();
  }
  function roll(times, anim) {
    for (let k = 0; k < times; k++) { last = ds.map(() => 1 + Math.floor(Math.random() * 6)); const s = last.reduce((a, b) => a + b, 0); counts[s] = (counts[s] || 0) + 1; rolls++; }
    ds.forEach((d, i) => { if (anim) d.userData = { t: 0, v: last[i], sx: (Math.random() - 0.5) * 6, sz: -4 - Math.random() * 2, rx: Math.random() * 20, rz: Math.random() * 20, x0: (i - (n - 1) / 2) * 1.6 }; else { d.userData = { t: 1, v: last[i] }; d.position.set((i - (n - 1) / 2) * 1.6, 0.5, 0); d.rotation.set(UP[last[i]][0], 0, UP[last[i]][1]); } });
    draw();
  }
  S.bar.querySelector('[data-1]').addEventListener('click', () => roll(1, !matchMedia('(prefers-reduced-motion: reduce)').matches));
  S.bar.querySelector('[data-100]').addEventListener('click', () => roll(100, false));
  function refresh() { const k = Math.min(5, Math.max(1, Math.round(o.read().n || 2))); if (k !== n) setN(k); else draw(); }
  refresh();
  S.setLoop(() => { ds.forEach((d) => { const u = d.userData; if (u.t < 1) { u.t = Math.min(1, u.t + 0.02); const e = 1 - (1 - u.t) ** 3, hop = Math.abs(Math.sin(u.t * Math.PI * 3)) * (1 - u.t) * 1.6; d.position.set(u.x0 + u.sx * (1 - e) * 0.3, 0.5 + hop, u.sz * (1 - e)); d.rotation.set(UP[u.v][0] + u.rx * (1 - e), (1 - e) * 3, UP[u.v][1] + u.rz * (1 - e)); } }); });
  return { unmount: () => { geo.dispose(); S.dispose(); }, refresh };
}

window.HLEDU3D = { mount(kind, box, o) { return ({ tank, solar, box: boxNet, dice })[kind](box, o); } };
