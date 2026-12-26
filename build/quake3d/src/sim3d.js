// 움직이는 3D 화면 — 싣기(pack)·던지기(projectile)·빗면(incline)·충돌(collision)·진자(pendulum)·용수철(spring)·부력(buoyancy)·계단(stair)·지붕(roof)·달(moon)·정지궤도(geo)
// sim3d-btn.js 가 단추를 누를 때만 이 묶음을 불러와 window.HLSIM3D.mount(kind, box, o) 를 부른다. o = { ko, close, phys(물리 묶음 또는 null), onClose() }
// 숫자는 모두 sim3d-math.js(쪽 계산기와 같은 식). 물리 엔진 기록은 공식과 5% 안에서 맞을 때만 쓴다(sim3d-sim.js).
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import * as M from './sim3d-math.js';
import { collSetup, HIT, AFTER } from './sim3d-sim.js';
import { KO, EN, pick } from './sim3d-text.js';

const VIO = 0x7c81d8, BLU = 0x7ba0e4, ROSE = 0xc7769c; let INK = 0xf4f4f8, PALE = 0x3b3a42, LINE = 0xa3a1ad, GR1 = 0x3a3942, GR2 = 0x26252c; // 검은 바탕 기준 (2026-12-27): 선은 흰색, 받침은 어두운 보라
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
// 물체 색도 화면마다 다르게 — 남보라(색상 0.66)에서 옮기는 정도 (2026-12-26). 싣기는 색 설명표가 있어 그대로
const HUES = { projectile: 0.28, incline: 0.27, collision: 0.86, pendulum: 0.3, spring: 0.32, buoyancy: 0.31, stair: 0.85, roof: 0.33, cylinder: 0.82, spiral: 0.08, cone: 0.9, sphere: 0, pyramid: 0.93, torus: 0.86 };
let hue = 0;
// 고른 색(사물색·배경색). 사물색은 기본 보라(VIO)가 고른 색이 되도록 다른 색까지 같은 만큼 옮긴다
export const COLORS = ['#7cc7f2', '#4fc9b4', '#9a8cf0', '#f08bb4', '#a8d86a', '#f2f2f5'], BACKS = ['#000000', '#ffffff'];
const okc = (x) => /^#[0-9a-f]{6}$/i.test(x || '');
let pickC = { o: '', b: '' }; try { const p = JSON.parse(localStorage.getItem('hl3dc') || '{}'); pickC = { o: okc(p.o) ? p.o : '', b: okc(p.b) ? p.b : '' }; } catch (e) {}
const light = (hex) => { const n = parseInt(hex.slice(1), 16); return (0.299 * (n >> 16) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) > 140; };
const HV = new THREE.Color(VIO).getHSL({}), HT = {}, HC = {};
const tone = (color) => {
  const c = new THREE.Color(color); if (!pickC.o) return c.offsetHSL(hue, 0, 0);
  c.getHSL(HC); if (HC.s < 0.12 || HC.l > 0.94) return c; new THREE.Color(pickC.o).getHSL(HT);
  return c.setHSL((HC.h - HV.h + HT.h + 1) % 1, Math.min(1, (HC.s / HV.s) * HT.s), Math.max(0.08, Math.min(0.95, HC.l + (HT.l - HV.l) * 0.85)));
};
const std = (color, o) => new THREE.MeshStandardMaterial({ color: tone(color), roughness: 0.65, ...o });
const ink = (lt) => { INK = lt ? 0x17161c : 0xf4f4f8; PALE = lt ? 0xdcdae4 : 0x3b3a42; LINE = lt ? 0x6d6b78 : 0xa3a1ad; GR1 = lt ? 0xc4c2cc : 0x3a3942; GR2 = lt ? 0xe2e1e7 : 0x26252c; };

function stage(box, o, t, dark, kind) {
  box.innerHTML = '<div class="s3-cv s3-dark" data-k="' + kind + '"><div class="s3-tags" aria-hidden="true"></div><div class="s3-hud"></div><div class="s3-ctl">' + (o.col && !dark ? '<button type="button" data-k3 aria-expanded="false">' + esc(o.col[0]) + '</button>' : '') + '<button type="button" data-a>' + esc(still() ? t.play : t.again) + '</button><button type="button" data-x>' + esc(o.close) + '</button></div><span class="s3-hint">' + esc(matchMedia('(pointer: coarse)').matches ? t.drag : t.dragPc) + '</span></div><div class="s3-bar"></div>';
  const cv = box.querySelector('.s3-cv'), bar = box.querySelector('.s3-bar'), hud = box.querySelector('.s3-hud'), tl = box.querySelector('.s3-tags');
  box.querySelector('[data-x]').addEventListener('click', o.onClose);
  const r = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  r.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); r.shadowMap.enabled = !dark; r.shadowMap.type = THREE.PCFShadowMap;
  cv.prepend(r.domElement);
  const s = new THREE.Scene(), c = new THREE.PerspectiveCamera(38, 1, 0.05, 2000), g = new THREE.Group(); s.add(g);
  const oc = new OrbitControls(c, r.domElement); oc.enableDamping = true; oc.enablePan = false;
  let touched = false, frameArg = null; oc.addEventListener('start', () => { touched = true; });
  const amb = new THREE.HemisphereLight(0xffffff, 0xa4a9dc, dark ? 0.35 : 2.0); s.add(amb);
  const sun = new THREE.DirectionalLight(0xffffff, dark ? 2.6 : 1.9); s.add(sun, sun.target);
  if (!dark) { sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.02; sun.shadow.radius = 3; }
  let tags = [];
  const S = {
    r, s, c, oc, cv, bar, g, sun, amb, tex: [], trash: [], over: null,
    add(m, cast) { g.add(m); if (!dark && cast !== 0) { m.castShadow = m.receiveShadow = true; } return m; },
    box(w, h, d, mat, x = 0, y = 0, z = 0) { const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat); m.position.set(x, y, z); return S.add(m); },
    line(pts, color = INK, op = 0.8) { const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color, transparent: true, opacity: op })); g.add(l); return l; },
    ground(w, d, y = 0, x = 0, z = 0) { const n = Math.max(w, d), m = new THREE.GridHelper(n, Math.round(n), GR1, GR2); m.position.set(x, y - 0.004, z); g.add(m); return m; },
    tag(text, at, cls) { const e = document.createElement('span'); e.className = 's3-tag' + (cls ? ' ' + cls : ''); e.textContent = text; tl.appendChild(e); const q = { e, at: at.clone(), set(x) { if (e.textContent !== x) e.textContent = x; }, on: true }; tags.push(q); return q; },
    // 치수선: 두 점 사이 선 + 양 끝 눈금 + 가운데 글자
    dim(a, b, text, tick, cls) { const n = tick.clone(); S.line([a, b]); for (const p of [a, b]) S.line([p.clone().add(n), p.clone().sub(n)]); return S.tag(text, a.clone().add(b).multiplyScalar(0.5), cls); },
    arrow(color) {
      const G = new THREE.Group(), mt = new THREE.MeshBasicMaterial({ color }), sh = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 1, 10), mt), hd = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.22, 14), mt); G.add(sh, hd); g.add(G);
      return { o: G, set(from, dir, len) { const L = Math.abs(len); G.visible = L > 0.06; if (!G.visible) return; G.position.copy(from); G.quaternion.setFromUnitVectors(V3(0, 1, 0), dir.clone().multiplyScalar(Math.sign(len)).normalize()); const b = Math.max(0.01, L - 0.22), k = Math.min(1, L / 0.3); sh.scale.set(1, b, 1); sh.position.y = b / 2; hd.scale.setScalar(k); hd.position.y = L - 0.11 * k; } };
    },
    hud(x) { if (hud.textContent !== x) hud.textContent = x; hud.style.display = x ? '' : 'none'; },
    clear() { g.traverse((m) => { if (m.geometry) m.geometry.dispose(); if (m.isInstancedMesh) m.dispose(); [].concat(m.material || []).forEach((x) => x.dispose()); }); g.clear(); S.trash.forEach((x) => x.dispose()); S.trash = []; tags = []; tl.textContent = ''; S.over = null; S.hud(''); },
    // 상자(min~max)가 화면에 꼭 차게 카메라를 놓는다. 사람이 돌린 뒤에는 건드리지 않음
    frame(min, max, dir, pad = 1.12) {
      frameArg = [min, max, dir, pad]; if (touched) return;
      const mid = min.clone().add(max).multiplyScalar(0.5), F = dir.clone().normalize(), X = V3(0, 1, 0).cross(F).normalize(), Y = F.clone().cross(X), tv = Math.tan((c.fov * Math.PI) / 360), th = tv * c.aspect; let D = 0.1;
      for (let i = 0; i < 8; i++) { const q = V3(i & 1 ? max.x : min.x, i & 2 ? max.y : min.y, i & 4 ? max.z : min.z).sub(mid); D = Math.max(D, (Math.abs(q.dot(X)) * pad) / th + q.dot(F), (Math.abs(q.dot(Y)) * pad * 1.14) / tv + q.dot(F)); }
      oc.target.copy(mid); c.position.copy(mid).addScaledVector(F, D); c.near = D / 200; c.far = D * 60; c.updateProjectionMatrix(); oc.minDistance = D * 0.25; oc.maxDistance = D * 3;
      if (!dark) { const R = min.distanceTo(max) / 2 + 0.5; sun.position.copy(mid).add(V3(-0.45, 1, 0.6).normalize().multiplyScalar(R * 2.2)); sun.target.position.copy(mid); const k = sun.shadow.camera; k.left = k.bottom = -R; k.right = k.top = R; k.near = 0.1; k.far = R * 5; k.updateProjectionMatrix(); }
    },
    untouch() { touched = false; },
    dispose() { stop(); ro.disconnect(); io.disconnect(); oc.dispose(); S.clear(); S.tex.forEach((x) => x.dispose()); sun.dispose(); r.dispose(); try { r.forceContextLoss(); } catch (e) {} box.innerHTML = ''; },
  };
  const fit = () => { const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return; r.setSize(w, h, false); c.aspect = w / h; c.updateProjectionMatrix(); if (frameArg) S.frame(...frameArg); };
  const ro = new ResizeObserver(fit); ro.observe(cv); fit();
  // 시간: now = 화면에서 흐른 초. 화면 밖이면 그리기를 아예 멈춘다
  let raf = 0, last = 0, now = 0, playing = false, act = null;
  const v = V3(0, 0, 0);
  function paint() {
    r.setViewport(0, 0, cv.clientWidth, cv.clientHeight); r.render(s, c); if (S.over) S.over();
    const w = cv.clientWidth, h = cv.clientHeight;
    for (const q of tags) { v.copy(q.at).project(c); const ok = q.on && v.z < 1; q.e.style.display = ok ? '' : 'none'; if (!ok) continue; if (!q.w || q.wt !== q.e.textContent) { q.w = q.e.offsetWidth / 2; q.wt = q.e.textContent; } const x = Math.max(q.w + 4, Math.min(w - q.w - 4, (v.x * 0.5 + 0.5) * w)), y = Math.max(12, Math.min(h - 12, (-v.y * 0.5 + 0.5) * h)); q.e.style.transform = 'translate(-50%,-50%) translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px)'; }
  }
  const step = (tm) => {
    raf = requestAnimationFrame(step); const dt = Math.max(0, Math.min(0.1, (tm - last) / 1000 || 0)); last = tm;
    if (act && playing) { now += dt; if (!act.loop && now >= act.dur) { now = act.dur; playing = false; } }
    if (act) act.draw(now); oc.update(); paint();
  };
  const go = () => { if (!raf) { last = performance.now(); raf = requestAnimationFrame(step); } }, stop = () => { cancelAnimationFrame(raf); raf = 0; };
  const io = new IntersectionObserver((e) => { e[e.length - 1].isIntersecting ? go() : stop(); }); io.observe(cv); go();
  S.act = (a, end) => { act = a; now = end ? a.dur || 0 : 0; playing = !end || !!a.loop; };
  S.setTime = (x, p) => { now = act && act.dur ? Math.min(x, act.dur) : x; playing = p; };
  S.replay = () => { if (act) { now = 0; playing = true; } };
  S.time = () => ({ now, playing, running: !!raf, dur: act && act.dur });
  S.seek = (x) => { now = x; playing = false; };
  box.querySelector('[data-a]').addEventListener('click', (e) => { S.replay(); e.currentTarget.textContent = t.again; });
  return S;
}

// 기록된 움직임을 시간으로 읽기 (w = 한 칸에 든 값 개수)
const sample = (rec, w, t, out) => { const u = Math.max(0, Math.min(rec.n, t / rec.step)), i = Math.min(rec.n - 1, Math.floor(u)), k = u - i, d = rec.data; for (let j = 0; j < w; j++) out[j] = d[i * w + j] + (d[(i + 1) * w + j] - d[i * w + j]) * k; return out; };
const ease = (u) => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); };

/* ── 화면마다: ids(쪽 입력칸), sl(막대), calc(식), build(그리기), rows(숫자) ── */
const D = {};

D.pack = {
  ids: ['a', 'b'], phys: 1,
  read(v) { const c = document.getElementById('c'), q = M.BOXES[c && c.value] || String(c && c.value).split('x').map(Number); v.L = q[0]; v.W = q[1]; v.lay = 1; },
  sl: { k: 'a', lo: 600, hi: 1500, st: 10, u: 'mm' },
  calc: (v) => M.pack(v),
  opt: (t) => '<label class="s3-sel">' + esc(t.layers) + ' <select data-o="lay"><option value="1">1</option><option value="2">2</option></select></label>',
  rows: (t, f, v, r) => [[t.inOne, f(r.best, 0)], [t.inTwo, f(r.dbl, 0)], [t.lenOnly, f(r.len, 0)], [t.crossOnly, f(r.cross, 0)]].concat(r.at.length * v.lay < r.best * v.lay ? [[t.drawn, f(r.at.length * v.lay, 0)]] : []),
  legend: (t, r) => (r.at.some((q) => q[4]) ? [[tone(VIO).getHex(), t.asIs], [tone(BLU).getHex(), t.turned]] : []),
  build(S, t, f, v, r, P) {
    const L = v.L / 1000, W = v.W / 1000, H = 2.393, h = 1.1, B = 0.144;
    S.ground(L * 4, W * 8, -0.14, L / 2, W / 2);
    S.box(L, 0.12, W, std(PALE), L / 2, -0.06, W / 2);
    const wall = std(0xffffff, { transparent: true, opacity: 0.45, side: THREE.DoubleSide, depthWrite: false }), pl = (w, x, y, z, ry) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, H), wall); m.position.set(x, y, z); m.rotation.y = ry; S.g.add(m); };
    pl(L, L / 2, H / 2, 0, 0); pl(W, 0, H / 2, W / 2, Math.PI / 2);
    const eg = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(L, H, W)), new THREE.LineBasicMaterial({ color: LINE })); eg.position.set(L / 2, H / 2, W / 2); S.g.add(eg);
    const its = []; for (let k = 0; k < v.lay; k++) for (const q of r.at) its.push([(q[0] + q[2] / 2) / 1000, (q[1] + q[3] / 2) / 1000, k * h, q[2] / 1000, q[3] / 1000, h, 0, q[4]]);
    its.sort((a, b) => a[0] - b[0] || a[2] - b[2] || a[1] - b[1]); // 안쪽부터 차곡차곡
    const n = its.length, N = Math.min(24, n), cut = n - N, gap = Math.min(0.07, 1.6 / Math.max(1, cut)), t0 = cut * gap, gp = 0.13, FALL = 1.1;
    its.forEach((q, i) => { q[6] = i < cut ? i * gap : (i - cut) * gp; });
    let rec = null; if (P && N) { rec = P.pack(its.slice(cut), its.slice(0, cut).slice(-300), [L, W]); if (!rec.ok) rec = null; }
    S.used = rec ? rec.err : null;
    if (!S.boxTex) { const k = document.createElement('canvas'); k.width = k.height = 128; const x = k.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, 128, 128); x.strokeStyle = 'rgba(60,60,140,.55)'; x.lineWidth = 4; x.strokeRect(2, 2, 124, 124); x.lineWidth = 1.5; x.strokeStyle = 'rgba(60,60,140,.28)'; x.beginPath(); x.moveTo(64, 0); x.lineTo(64, 128); x.moveTo(0, 64); x.lineTo(128, 64); x.stroke(); S.boxTex = new THREE.CanvasTexture(k); S.boxTex.colorSpace = THREE.SRGBColorSpace; S.tex.push(S.boxTex); }
    const G = new THREE.BoxGeometry(1, 1, 1), A = S.add(new THREE.InstancedMesh(G, std(0xffffff, { map: S.boxTex }), Math.max(1, n))), Bm = S.add(new THREE.InstancedMesh(G.clone(), std(0x9fa3cf), Math.max(1, n)));
    A.count = Bm.count = n; A.frustumCulled = Bm.frustumCulled = false; its.forEach((q, i) => A.setColorAt(i, tone(q[7] ? BLU : VIO)));
    const m = new THREE.Matrix4(), q4 = new THREE.Quaternion(), p = V3(0, 0, 0), s = V3(0, 0, 0), off = V3(0, 0, 0), b = [], end = t0 + (N ? (N - 1) * gp : 0) + 1.4; let done = -1;
    const draw = (tm) => {
      if (tm === done) return; done = tm;
      for (let i = 0; i < n; i++) {
        const q = its[i], loc = i < cut ? tm - q[6] : tm - t0, on = i < cut ? loc >= 0 : loc >= q[6]; q4.identity(); p.set(q[0], q[2] + h / 2, q[1]);
        if (rec && i >= cut) {
          const u = Math.max(0, Math.min(rec.n, loc / rec.step)), j = Math.floor(u), o = (j * N + (i - cut)) * 7, d = rec.data, w = ease((loc - rec.n * rec.step + 0.4) / 0.4);
          p.set(d[o] + (q[0] - d[o]) * w, d[o + 1] + (p.y - d[o + 1]) * w, d[o + 2] + (q[1] - d[o + 2]) * w); q4.set(d[o + 3], d[o + 4], d[o + 5], d[o + 6]); if (w >= 1) q4.identity();
        } else { const e = i < cut ? loc : loc - q[6]; p.y += Math.max(0, FALL - (9.80665 * e * e) / 2); }
        const k = on ? 1 : 0, w = q[3] * 0.975 * k, dp = q[4] * 0.975 * k;
        off.set(0, B / 2, 0).applyQuaternion(q4).add(p); A.setMatrixAt(i, m.compose(off, q4, s.set(w * 0.985, (h - B) * 0.985 * k, dp * 0.985)));
        off.set(0, -h / 2 + B / 2, 0).applyQuaternion(q4).add(p); Bm.setMatrixAt(i, m.compose(off, q4, s.set(w, B * 0.8 * k, dp)));
      }
      A.instanceMatrix.needsUpdate = Bm.instanceMatrix.needsUpdate = true;
    };
    const tk = V3(0, 0, 0.1); S.dim(V3(0, 0, W + 0.35), V3(L, 0, W + 0.35), f(v.L, 0) + ' mm', tk); S.dim(V3(L + 0.3, 0, 0), V3(L + 0.3, 0, W), f(v.W, 0) + ' mm', V3(0.1, 0, 0));
    S.frame(V3(0, 0, 0), V3(L + 0.3, H, W + 0.4), V3(0.75, 0.85, 1), L > 8 ? 1.06 : 1.1);
    return { dur: end, draw };
  },
};

D.projectile = {
  ids: ['v', 'th', 'h0', 'gg'], phys: 1, sl: { k: 'th', lo: 0, hi: 90, st: 1, u: '°' }, calc: (v) => M.projectile(v),
  rows: (t, f, v, r) => [[t.range, f(r.range, 2) + ' m'], [t.flight, f(r.tf, 2) + t.s]].concat(r.vy >= 0 ? [[t.hmax, f(r.hmax, 2) + ' m']] : [], [[t.impact, f(r.impact, 2) + ' m/s']]),
  build(S, t, f, v, r, P) {
    const Sc = Math.max(Math.abs(r.range), r.hmax, 1e-6) / 10, X = r.range / Sc, H = v.h0 / Sc, top = Math.max(H, r.vy >= 0 ? r.hmax / Sc : H), R = 0.16, dir = X < 0 ? -1 : 1, x0 = Math.min(0, X), x1 = Math.max(0, X);
    const gr = new THREE.GridHelper(20, 20, GR1, GR2); gr.position.set(X / 2, 0.002, 0); S.g.add(gr);
    if (H > 0.02) S.box(1, H, 1.2, std(PALE), -0.5 * dir + 0.16 * dir, H / 2, 0);
    const br = S.add(new THREE.Mesh(new THREE.CylinderGeometry(0.13, 0.17, 0.75, 24), std(INK))), a = (v.th * Math.PI) / 180; br.position.set(-Math.cos(a) * 0.3, H + R - Math.sin(a) * 0.3 + 0.02, 0); br.rotation.z = a - Math.PI / 2; if (br.position.y < 0.2) br.position.y = 0.2;
    const pt = (tm) => { const q = r.at(tm); return V3(q[0] / Sc, Math.max(0, q[1] / Sc) + R, 0); };
    const N = r.tf > 0 ? 80 : 0; if (N) { const path = new THREE.Line(new THREE.BufferGeometry().setFromPoints([...Array(N + 1)].map((_, i) => pt((r.tf * i) / N))), new THREE.LineDashedMaterial({ color: INK, dashSize: 0.16, gapSize: 0.12 })); path.computeLineDistances(); S.g.add(path); }
    const ball = S.add(new THREE.Mesh(new THREE.SphereGeometry(R, 32, 20), std(ROSE, { roughness: 0.35 })));
    const K = 16, dots = new THREE.InstancedMesh(new THREE.SphereGeometry(0.055, 12, 8), std(BLU), K), m = new THREE.Matrix4(); S.g.add(dots); dots.count = 0; dots.frustumCulled = false;
    for (let i = 0; i < K; i++) { const q = pt((r.tf * i) / K); dots.setMatrixAt(i, m.makeTranslation(q.x, q.y, q.z)); }
    let rec = P && r.tf > 0 ? P.projectile(v) : null; if (rec && !rec.ok) rec = null; S.used = rec ? rec.err : null;
    if (Math.abs(X) > 0.4) S.dim(V3(0, 0, 0.9), V3(X, 0, 0.9), f(r.range, 2) + ' m', V3(0, 0, 0.15));
    if (r.vy > 0 && top > 0.4) { const xp = (r.vx * r.vy) / v.gg / Sc; S.dim(V3(xp, 0, 0), V3(xp, top, 0), f(r.hmax, 2) + ' m', V3(0.12, 0, 0)); }
    const lastX = rec ? rec.data[rec.n * 2] / Sc : X, total = rec ? rec.n * rec.step : r.tf, k = M.rate(r.tf, 1.4, 5), o = [0, 0], sp = t.speed(k);
    S.frame(V3(Math.min(x0 - 0.7, lastX - 0.4), 0, -0.6), V3(Math.max(x1 + 0.4, lastX + 0.4), Math.max(top + 0.4, 1.5), 1), V3(0.12, 0.28, 1), 1.08);
    return { dur: Math.max(0.01, total / k), draw(n) {
      const tm = n * k; if (rec) { sample(rec, 2, tm, o); ball.position.set(o[0] / Sc, o[1] / Sc + R, 0); } else ball.position.copy(pt(Math.min(tm, r.tf)));
      ball.rotation.z = -ball.position.x / R; dots.count = Math.min(K, Math.floor((tm / (r.tf || 1)) * K) + 1); S.hud(r.tf > 0 ? f.fix(Math.min(tm, r.tf), 2) + t.s + ' · ' + sp : t.noFly);
    } };
  },
};

D.incline = {
  ids: ['m', 'mu', 'th'], phys: 1, sl: { k: 'th', lo: 0, hi: 60, st: 1, u: '°' }, calc: (v) => M.incline(v),
  rows: (t, f, v, r) => [[r.slides ? t.slides : t.stays, 'tan ' + f(v.th, 1) + '° = ' + f(r.tan, 3) + (r.slides ? ' > ' : ' ≤ ') + 'μ ' + f(v.mu, 3)], [t.acc, f(r.acc, 2) + ' m/s²']]
    .concat(D.incline.fric() ? [[t.maxF, f(r.friction, 1) + ' N'], [t.normal, f(r.normal, 1) + ' N'], [t.repose, f(r.repose, 1) + '°']] : [[t.along, f(r.along, 1) + ' N'], [t.normal, f(r.normal, 1) + ' N'], [t.up, f(r.up, 1) + ' N']], r.slides ? [[t.slideT, f(r.t, 2) + t.s]] : []),
  fric: () => /friction/.test(location.pathname),
  build(S, t, f, v, r, P) {
    const a = (v.th * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a), L = M.RAMP, e0 = -0.55, e1 = L + 0.95, by = 0.12, h0 = (e1 - e0) * s; // 빗면 위의 점: 위 끝에서 u 만큼 내려온 곳
    const at = (u, n, z = 0) => V3((u - e0) * c + n * s, by + h0 - (u - e0) * s + n * c, z), W = 1.5, R = new THREE.Group(); S.g.add(R);
    const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(0, by + h0); sh.lineTo((e1 - e0) * c, by); sh.lineTo((e1 - e0) * c, 0); sh.closePath();
    const wd = S.add(new THREE.Mesh(new THREE.ExtrudeGeometry(sh, { depth: W, bevelEnabled: false }), std(PALE))); wd.position.z = -W / 2;
    S.ground(24, 14, 0, 3, 0);
    const stop = S.box(0.2, 0.42, W, std(0x9fa3cf)); stop.position.copy(at(L + 0.35 + 0.1, 0.21)); stop.rotation.z = -a;
    const bx = S.box(0.7, 0.5, 0.7, std(VIO)); bx.rotation.z = -a;
    let rec = P ? P.incline(v) : null; if (rec && !rec.ok) rec = null; S.used = rec ? rec.err : null;
    const dn = V3(c, -s, 0), up = dn.clone().negate(), A1 = S.arrow(ROSE), A2 = S.arrow(BLU), kF = 1.5, T1 = S.tag(t.pull, V3(0, 0, 0), 's3-r'), T2 = S.tag(t.fric, V3(0, 0, 0), 's3-b'), fr = r.slides ? v.mu * c : s; // 멈춰 있으면 마찰력 = 내려가려는 힘
    T1.on = s > 0.06; T2.on = fr > 0.06;
    if (v.th > 2) { const px = (e1 - e0) * c, ar = [...Array(17)].map((_, i) => { const q = Math.PI - (a * i) / 16; return V3(px + Math.cos(q) * 1.3, by + Math.sin(q) * 1.3, W / 2 + 0.02); }); S.line(ar); S.tag(f(v.th, 1) + '°', V3(px - 1.75 * Math.cos(a / 2), by + 1.75 * Math.sin(a / 2), W / 2 + 0.02)); }
    S.dim(at(-0.0, 0.0, W / 2 + 0.05), at(L, 0.0, W / 2 + 0.05), f(L, 0) + ' m', V3(0, 0.1, 0));
    const T = r.slides ? r.t : 1, k = r.slides ? M.rate(T, 0.9, 6) : 1, total = rec ? rec.n * rec.step : T, o = [0], sp = t.speed(k);
    S.frame(V3(0, 0, -W / 2), V3((e1 - e0) * c + 0.5, Math.max(1.6, by + h0 + 0.7), W / 2), V3(0.35, 0.42, 1), 1.12);
    return { dur: total / k, draw(n) {
      const tm = n * k, u = !r.slides ? 0 : rec ? sample(rec, 1, tm, o)[0] : Math.min(L, (r.acc * tm * tm) / 2); bx.position.copy(at(u, 0.25));
      const q = at(u, 0.72); A1.set(q, dn, s * kF); A2.set(q, up, fr * kF); T1.at.copy(q).addScaledVector(dn, s * kF * 0.8).add(V3(s * 0.45 + 0.55, c * 0.45, 0)); T2.at.copy(q).addScaledVector(up, fr * kF + 0.1).add(V3(s * 0.3, c * 0.32, 0));
      S.hud(r.slides ? f.fix(Math.min(tm, r.t), 2) + t.s + ' · ' + sp : t.stays);
    } };
  },
};

D.collision = {
  ids: ['m1', 'u1', 'm2', 'u2', 'e'], phys: 1, sl: { k: 'e', lo: 0, hi: 1, st: 0.05, u: '' }, calc: (v) => M.collision(v),
  rows: (t, f, v, r) => [[t.v1, f(r.v1, 2) + ' m/s'], [t.v2, f(r.v2, 2) + ' m/s'], [t.lost, f(r.lost, 2) + ' J']],
  build(S, t, f, v, r, P) {
    const s = collSetup(v); if (!s) { S.used = null; S.ground(10, 6); const y = S.add(new THREE.Mesh(new THREE.SphereGeometry(0.5, 40, 24), std(VIO))); y.position.set(-1, 0.5, 0); const z = S.add(new THREE.Mesh(new THREE.SphereGeometry(0.5, 40, 24), std(BLU))); z.position.set(1, 0.5, 0); S.frame(V3(-3, 0, -1), V3(3, 1.6, 1), V3(0.1, 0.4, 1)); return { dur: 0.01, draw() { S.hud(t.never); } }; }
    let rec = P ? P.collision(v) : null; if (rec && !rec.ok) rec = null; S.used = rec ? rec.err : null;
    const e = s.at(HIT + AFTER), lo = Math.min(s.xL - s.rl, e[0] - s.rl, -s.rl * 2) - 0.2 + Math.min(0, s.vL * 0.42), hi = Math.max(s.xR + s.rR, e[1] + s.rR, s.rR * 2) + 0.2 + Math.max(0, s.vR * 0.42), w = hi - lo, md = (lo + hi) / 2, big = Math.max(s.rl, s.rR);
    S.ground(w * 4, 14, -0.1, md, 0); S.box(w + 0.6, 0.1, 1.7, std(PALE), md, -0.05, 0);
    const tk = []; for (let x = Math.ceil(lo); x <= hi; x++) tk.push(V3(x, 0.004, 0.62), V3(x, 0.004, 0.8)); S.g.add(new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(tk), new THREE.LineBasicMaterial({ color: LINE })));
    const mk = (rr, one) => S.add(new THREE.Mesh(new THREE.SphereGeometry(rr, 48, 32), std(one ? VIO : BLU, { roughness: 0.35 }))), a = mk(s.rl, s.L1), b = mk(s.rR, !s.L1), aw = [S.arrow(INK), S.arrow(INK)], tv = [S.tag('', V3(0, 0, 0)), S.tag('', V3(0, 0, 0))], nm = [S.tag((s.L1 ? '1' : '2') + ' · ' + f(s.L1 ? v.m1 : v.m2, 2) + ' kg', V3(0, 0, 0), 's3-q'), S.tag((s.L1 ? '2' : '1') + ' · ' + f(s.L1 ? v.m2 : v.m1, 2) + ' kg', V3(0, 0, 0), 's3-q')];
    const real = [[s.L1 ? v.u1 : v.u2, s.L1 ? r.v1 : r.v2], [s.L1 ? v.u2 : v.u1, s.L1 ? r.v2 : r.v1]], o = [0, 0], y = big * 2 + 0.3;
    S.frame(V3(lo, -0.1, -0.8), V3(hi, y + 0.9, 1.2), V3(0.08, 0.34, 1), 1.04);
    return { dur: HIT + AFTER, draw(tm) {
      const p = rec ? sample(rec, 2, tm, o) : s.at(tm), hit = tm >= HIT ? 1 : 0; a.position.set(p[0], s.rl, 0); b.position.set(p[1], s.rR, 0);
      [a, b].forEach((q, i) => { const z = real[i][hit], x = q.position.x, ln = z * s.k * 0.42, yy = y + (i ? 0.42 : 0); aw[i].set(V3(x, y - 0.12, 0), V3(1, 0, 0), Math.abs(ln) < 0.06 ? 0 : ln); aw[i].o.visible = aw[i].o.visible && Math.abs(ln) >= 0.06; tv[i].set(f(z, 2) + ' m/s'); tv[i].at.set(x, yy + 0.2, 0); nm[i].at.set(x, 0, i ? 1.95 : 1.15); q.rotation.z = -x / (i ? s.rR : s.rl); });
      S.hud(hit ? t.after : t.before);
    } };
  },
};

D.pendulum = {
  ids: ['l', 'th', 'gg'], calc: (v) => M.pendulum(v), sl: { k: 'l', u: 'm', range: (x) => { const hi = Math.max(1, x * 2), st = hi > 50 ? 1 : hi > 8 ? 0.1 : 0.05; return [st, Math.ceil(hi / st) * st, st]; } },
  rows: (t, f, v, r) => [[t.T0, f(r.T0, 3) + t.s], [t.Tc, f(r.T, 3) + t.s], [t.freq, f(r.f, 3) + ' Hz']],
  build(S, t, f, v, r, P, base) {
    const lm = D.pendulum.sl.range(base.l)[1], vl = 0.4 + 2.7 * (v.l / lm), sw = M.swing(v.th), a0 = (Math.max(-175, Math.min(175, v.th)) * Math.PI) / 180, top = 3.6, br = 0.2;
    S.ground(14, 10); S.box(3.2, 0.12, 1.7, std(PALE), 0, 0.06, -0.1); const post = std(0x9fa3cf); S.box(0.12, top + 0.1, 0.12, post, 0, (top + 0.1) / 2, -0.7); S.box(0.12, 0.12, 0.85, post, 0, top + 0.1, -0.34);
    const pv = V3(0, top, 0), A = new THREE.Group(); A.position.copy(pv); S.g.add(A); const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, vl, 8), std(INK)); rod.position.y = -vl / 2; rod.castShadow = true; const bob = new THREE.Mesh(new THREE.SphereGeometry(br, 40, 24), std(VIO, { roughness: 0.35 })); bob.position.y = -vl; bob.castShadow = true; A.add(rod, bob);
    S.line([...Array(41)].map((_, i) => { const q = a0 * (1 - i / 20); return V3(Math.sin(q) * vl, top - Math.cos(q) * vl, 0); }), INK, 0.7);
    S.line([pv, V3(0, top - vl - 0.25, 0)], LINE, 0.9); S.tag(f(v.th, 1) + '°', V3(Math.sin(a0 / 2) * (vl + 0.42), top - Math.cos(a0 / 2) * (vl + 0.42), 0)); const tl = S.tag(f(v.l, 2) + ' m', V3(0, 0, 0));
    const k = M.rate(M.pendulum(base).T, 1.1, 6), sp = t.speed(k), wx = Math.max(1.3, Math.abs(Math.sin(a0)) * vl + 0.4, Math.abs(a0) > Math.PI / 2 ? vl + 0.4 : 0);
    S.frame(V3(-wx, 0, -0.6), V3(wx, Math.abs(a0) > Math.PI / 2 ? top + vl * -Math.cos(a0) + 0.4 : top + 0.35, 0.5), V3(0.3, 0.12, 1), 1.08);
    return { loop: 1, draw(n) { const tm = n * k, u = tm / r.T, q = (u - Math.floor(u)) * 256, i = Math.floor(q), x = sw[i] + (sw[Math.min(256, i + 1)] - sw[i]) * (q - i); A.rotation.z = x; tl.at.set(Math.sin(x) * vl * 0.75 + (a0 < 0 ? 0.35 : -0.35), top - Math.cos(x) * vl * 0.75, 0); S.ang = x; S.hud(t.swings(Math.floor(u)) + ' · ' + f.fix(tm, 1) + t.s + ' · ' + sp); } };
  },
};

D.spring = {
  ids: ['k', 'x', 'm'], calc: (v) => M.spring(v), sl: { k: 'k', u: 'N/m', range: (x) => { const p = 10 ** Math.floor(Math.log10(Math.max(1e-6, x) / 10)), st = p; return [st, Math.ceil((x * 3) / st) * st, st]; } },
  rows: (t, f, v, r) => [[t.force, f(r.F, 2) + ' N'], [t.energy, f(r.E, 3) + ' J'], [t.period, f(r.T, 3) + t.s], [t.freq, f(r.f, 3) + ' Hz']],
  build(S, t, f, v, r, P, base) {
    const N0 = 2.8, amp = v.x === 0 ? 0 : 1.15 * Math.sign(v.x), bs = 0.9, y = 0.12 + bs / 2, w0 = 0.15;
    S.ground(16, 10); S.box(5.5, 0.12, 1.6, std(PALE), 2.6, 0.06, 0); S.box(0.3, 1.4, 1.6, std(0x9fa3cf), 0, 0.82, 0);
    class Helix extends THREE.Curve { getPoint(u, q = V3(0, 0, 0)) { const e = Math.min(1, Math.min(u, 1 - u) / 0.05), a = u * Math.PI * 2 * 9; return q.set(u * N0, Math.sin(a) * 0.26 * e, Math.cos(a) * 0.26 * e); } }
    const co = S.add(new THREE.Mesh(new THREE.TubeGeometry(new Helix(), 320, 0.035, 8), std(INK, { roughness: 0.4 }))); co.position.set(w0, y, 0); const bx = S.box(bs, bs, bs, std(VIO)); bx.position.y = y;
    const x0 = w0 + N0 + bs / 2, A = S.arrow(ROSE), T = S.tag('', V3(0, 0, 0), 's3-r'); S.line([V3(x0, 0.125, 0.79), V3(x0, 2.05, 0.79)], LINE, 1); S.tag(t.rest, V3(x0, 0.0, 1.05), 's3-q');
    if (amp) S.dim(V3(x0, 2.05, 0.79), V3(x0 + amp, 2.05, 0.79), 'x = ' + f(v.x, 3) + ' m', V3(0, 0.08, 0)).at.y += 0.22; S.tag(f(v.m, 2) + ' kg', V3(0, 0, 0), 's3-w');
    const k = M.rate(M.spring(base).T, 1.1, 5), sp = t.speed(k); const mk = S.lastTag();
    S.frame(V3(-0.2, 0, -0.8), V3(x0 + Math.abs(amp) + bs / 2 + 0.3, 2.45, 0.9), V3(0.28, 0.4, 1), 1.06);
    return { loop: 1, draw(n) { const tm = n * k, c = Math.cos((2 * Math.PI * tm) / r.T), d = amp * c; S.disp = v.x * c; co.scale.x = (N0 + d) / N0; bx.position.x = x0 + d; mk.at.set(x0 + d, y, bs / 2); const F = r.F * c; A.set(V3(x0 + d, 0.12 + bs + 0.16, 0), V3(-1, 0, 0), d * 0.9); T.on = Math.abs(c) > 0.25 && amp !== 0; T.set('F = ' + f(Math.abs(F), 1) + ' N'); T.at.set(x0 + d - d * 0.45, 0.12 + bs + 0.4, 0); S.hud(t.swings(Math.floor(tm / r.T)) + ' · ' + f.fix(tm, 1) + t.s + ' · ' + sp); } };
  },
};

D.buoyancy = {
  ids: ['V', 'rho', 'm'], calc: (v) => M.buoyancy(v), sl: { k: 'm', u: 'kg', range: (x, v) => { const hi = Math.max((v.rho * v.V) / 1000 * 1.6, x * 1.1) || 1, p = 10 ** Math.floor(Math.log10(hi / 40)), st = p; return [0, Math.ceil(hi / st) * st, st]; } },
  rows: (t, f, v, r) => [[t.result, r.floats ? t.floats : t.sinks], [t.under, f(r.frac * 100, 1) + ' %'], [t.Fb, f(r.Fb, 1) + ' N'], [t.net, f(r.net, 1) + ' N']],
  build(S, t, f, v, r) {
    const s = 1.15, dp = 2.2 * s, W = 4, Dz = 2.6, B = M.bob({ ratio: r.ratio }), n = B.data.length - 1;
    S.ground(18, 14, -dp - 0.1); S.box(W, 0.1, Dz, std(PALE), 0, -dp - 0.05, 0);
    const wm = new THREE.MeshPhysicalMaterial({ color: 0x7f9be8, transparent: true, opacity: 0.34, roughness: 0.1, depthWrite: false }), wt = new THREE.Mesh(new THREE.BoxGeometry(W - 0.02, dp, Dz - 0.02), wm); wt.position.y = -dp / 2; wt.renderOrder = 2; S.g.add(wt);
    const sf = new THREE.Mesh(new THREE.PlaneGeometry(W - 0.02, Dz - 0.02, 36, 24), new THREE.MeshPhysicalMaterial({ color: 0xa9bdf5, transparent: true, opacity: 0.45, roughness: 0.15, side: THREE.DoubleSide, depthWrite: false })); sf.rotation.x = -Math.PI / 2; sf.renderOrder = 3; S.g.add(sf);
    const eg = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(W, dp + 0.35, Dz)), new THREE.LineBasicMaterial({ color: LINE })); eg.position.y = -dp / 2 + 0.175; S.g.add(eg);
    const bx = S.box(s, s, s, std(VIO)), ln = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(s, s, s)), new THREE.LineBasicMaterial({ color: INK })); bx.add(ln);
    const A = S.arrow(ROSE), C = S.arrow(BLU), z = s / 2 + 0.12, T1 = S.tag(t.weight, V3(0, 0, 0), 's3-r'), T2 = S.tag(t.buoy, V3(0, 0, 0), 's3-b'), T3 = S.tag(t.underTag(f(r.frac * 100, 1)), V3(0, 0, 0)), ps = sf.geometry.attributes.position, un = 0.75;
    S.frame(V3(-W / 2, -dp - 0.1, -Dz / 2), V3(W / 2, 1.5, Dz / 2), V3(0.35, 0.3, 1), 1.06);
    return { dur: n * B.dt, draw(tm) {
      const i = Math.min(n, Math.round(tm / B.dt)), d = B.data[i], v0 = B.data[Math.max(0, i - 3)], sub = Math.max(0, Math.min(1, d)); bx.position.y = s / 2 - d * s; S.depth = d;
      const am = Math.min(0.05, 0.012 + Math.abs(d - v0) * 1.2) * (sub > 0 && tm < n * B.dt ? 1 : 0.3); for (let q = 0; q < ps.count; q++) { const x = ps.getX(q), y = ps.getY(q); ps.setZ(q, Math.sin(Math.hypot(x, y) * 6 - tm * 6) * am); } ps.needsUpdate = true;
      const x = s / 2 + 0.3, y = bx.position.y, w = Math.min(1.6, r.ratio * un), u = sub * un; const ya = Math.max(y, -dp + w + 0.12); A.set(V3(x, ya, z), V3(0, -1, 0), w); C.set(V3(-x, y, z), V3(0, 1, 0), u); T1.on = w > 0.1; T2.on = u > 0.1; T1.at.set(x + 0.48, ya - w * 0.5, z); T2.at.set(-x, y + Math.max(u, 0) + 0.18, z); T3.on = tm >= n * B.dt * 0.55; T3.at.set(0, y, z);
    } };
  },
};

D.stair = {
  ids: ['H', 'tgo', 'mx'], calc: (v) => { const r = M.stair(v); return r && r.nr <= 400 ? r : null; }, live: 1, sl: { k: 'mx', lo: 120, hi: 230, st: 1, u: 'mm' },
  rows: (t, f, v, r) => [[t.risers, f(r.nr, 0)], [t.riser, f(r.riser, 1) + ' mm'], [t.run, f(r.run, 0) + ' mm'], [t.pitch, f(r.pitch, 1) + '°'], ['2R + G', f(r.comfort, 0) + ' mm' + (r.comfort >= 550 && r.comfort <= 700 ? ' · ' + t.comfy : '')]],
  build(S, t, f, v, r) {
    const K = 5 / Math.max(v.H, r.run, 800), R = r.riser * K, Gx = v.tgo * K, n = r.nr, Hh = v.H * K, X = r.run * K, W = Math.min(1.6, 900 * K), z1 = W / 2;
    S.ground(24, 16, 0, X / 2, 0); const m = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), std(0xffffff), Math.max(1, n - 1)); m.count = n - 1; m.frustumCulled = false; S.add(m); const cA = pickC.o ? tone(0xa9adea) : new THREE.Color(0xa9adea), cB = pickC.o ? tone(0xc3c7f4) : new THREE.Color(0xc3c7f4); for (let i = 0; i < n - 1; i++) m.setColorAt(i, i % 2 ? cA : cB);
    const fl = 1000 * K, up = S.box(fl, Hh, W, std(0x9fa3cf), X + fl / 2, 0, 0), mt = new THREE.Matrix4(), q = new THREE.Quaternion(), p = V3(0, 0, 0), s = V3(0, 0, 0);
    // 사람(키 1.7 m) — 크기 견주기
    const ph = 1700 * K, man = new THREE.Group(), body = new THREE.Mesh(new THREE.CapsuleGeometry(ph * 0.12, ph * 0.55, 6, 16), std(ROSE)), head = new THREE.Mesh(new THREE.SphereGeometry(ph * 0.09, 20, 14), std(0xe3b9cb)); body.position.y = ph * 0.4; head.position.y = ph * 0.89; body.castShadow = head.castShadow = true; man.add(body, head); S.g.add(man);
    const tk = V3(0.09, 0, 0); S.dim(V3(-0.35, 0, z1), V3(-0.35, Hh, z1), f(v.H, 0) + ' mm', tk); if (X > 0.3) S.dim(V3(0, 0, z1 + 0.45), V3(X, 0, z1 + 0.45), f(r.run, 0) + ' mm', V3(0, 0, 0.1));
    S.line([V3(-0.35, Hh, z1), V3(X, Hh, z1)], LINE, 0.9); if (n > 1) { S.line([V3(0, R, z1 + 0.01), V3(X, Hh, z1 + 0.01)], ROSE, 0.7); const i = Math.floor((n - 1) * 0.62); S.tag(f(r.pitch, 1) + '°', V3(i * Gx, (i + 1) * R * 0.5, z1)); }
    const T0 = 1.3, st = Math.min(0.4, 6 / n), D0 = T0 + st * (n + 1.5);
    S.frame(V3(-0.6, 0, -z1), V3(X + fl, Hh + ph * 0.95 + 0.7, z1 + 0.5), V3(-0.28, 0.32, 1), 1.06);
    return { dur: D0, draw(tm) {
      for (let i = 0; i < n - 1; i++) { const g = ease((tm - (i / n) * 0.9) / 0.4), h = Math.max(1e-4, (i + 1) * R * g); m.setMatrixAt(i, mt.compose(p.set((i + 0.5) * Gx, h / 2, 0), q, s.set(Gx * 0.995, h, W))); } m.instanceMatrix.needsUpdate = true; up.position.y = Hh / 2;
      const u = Math.max(0, Math.min(n, (tm - T0) / st)), i = Math.floor(u), k = u - i, cx = (j) => (j <= 0 ? -Gx * 0.5 - ph * 0.05 : j >= n ? X + Math.max(Gx * 0.5, ph * 0.2) : (j - 0.5) * Gx), e = ease(k);
      man.position.set(cx(i) + (cx(Math.min(n, i + 1)) - cx(i)) * e, Math.min(n, i + ease(k * 1.7)) * R + Math.sin(Math.PI * k) * R * 0.35, 0); S.hud(tm > T0 ? t.step(Math.min(n, Math.round(u)), n) : '');
    } };
  },
};

D.roof = {
  ids: ['fp', 'fw', 'pt', 'ov'], calc: (v) => M.roof(v), live: 1, sl: { k: 'pt', lo: 0, hi: 60, st: 1, u: '°' },
  rows: (t, f, v, r) => [[t.area, f(r.area, 2) + ' m²'], [t.rafter, f(r.rafter, 2) + ' m'], [t.ridge, f(r.ridge, 2) + ' m'], [t.pitch12, f(r.rise12, 2) + ' / 12']],
  build(S, t, f, v, r) {
    const K = 6 / Math.max(v.fp + 2 * v.ov, v.fw + 2 * v.ov, 1), Lx = v.fp * K, W = v.fw * K, o = v.ov * K, wh = Math.min(2.6 * K, 2.4), th = 0.09, LL = Lx + 2 * o;
    S.ground(26, 22); const wl = std(0xf7f7ff), rf = std(VIO), dk = std(0x9fa3cf); S.box(Lx, wh, W, wl, 0, wh / 2, 0);
    const u = Math.min(wh * 0.75, 2 * K), wn = Math.min(1.1 * K, Lx / 6); S.box(Math.min(0.95 * K, Lx / 5), u, 0.03, dk, 0, u / 2, W / 2); for (const x of [-0.3, 0.3]) S.box(wn, wn, 0.03, std(BLU), x * Lx, wh * 0.58, W / 2);
    const gb = [-1, 1].map((sg) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3)); g.setIndex([0, 1, 2]); const m = new THREE.Mesh(g, std(0xf7f7ff, { side: THREE.DoubleSide })); m.receiveShadow = true; m.frustumCulled = false; S.g.add(m); return [m, (sg * Lx) / 2]; });
    const pn = [-1, 1].map((sg) => { const h = new THREE.Group(), m = new THREE.Mesh(new THREE.BoxGeometry(LL, th, 1), rf); m.castShadow = m.receiveShadow = true; h.add(m); const e = new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(LL, th, 1)), new THREE.LineBasicMaterial({ color: INK })); m.add(e); S.g.add(h); return [h, m, sg]; });
    const a = (v.pt * Math.PI) / 180, rh = r.ridge * K, ex = LL / 2 + 0.02, ey = wh - o * Math.tan(a), ez = W / 2 + o;
    S.dim(V3(ex, wh + rh + th, 0), V3(ex, ey + th, ez), f(r.rafter, 2) + ' m', V3(0, 0.08, 0)).at.add(V3(0, 0.38, 0.4)); if (rh > 0.25) S.dim(V3(ex, wh, 0), V3(ex, wh + rh, 0), f(r.ridge, 2) + ' m', V3(0, 0, 0.1)).at.z -= W * 0.02;
    S.dim(V3(-LL / 2, 0, ez + 0.4), V3(LL / 2, 0, ez + 0.4), f(v.fp + 2 * v.ov, 2) + ' m', V3(0, 0, 0.1)); S.dim(V3(LL / 2 + 0.35, 0, -ez), V3(LL / 2 + 0.35, 0, ez), f(v.fw + 2 * v.ov, 2) + ' m', V3(0.1, 0, 0));
    if (v.pt > 3) S.tag(f(v.pt, 1) + '°', V3(ex, wh + 0.02, W * 0.3));
    S.frame(V3(-LL / 2, 0, -ez), V3(LL / 2 + 0.4, wh + rh + 0.2, ez + 0.5), V3(1.25, 0.42, 0.8), 1.12); let was = -1;
    return { dur: 2, draw(tm) {
      const g = ease(tm / 1.6); if (g === was) return; was = g; const q = a * g, y = wh + (W / 2) * Math.tan(q), ln = (W / 2 + o) / Math.cos(q);
      for (const [h, m, sg] of pn) { h.position.set(0, y, 0); h.rotation.x = sg * q; m.scale.z = ln; m.position.set(0, th / 2, (sg * ln) / 2); }
      for (const [m, x] of gb) { const p = m.geometry.attributes.position; p.setXYZ(0, x, wh, -W / 2); p.setXYZ(1, x, wh, W / 2); p.setXYZ(2, x, y, 0); p.needsUpdate = true; m.geometry.computeVertexNormals(); }
    } };
  },
};

const stars = (S, r) => { const N = 700, a = new Float32Array(N * 3); for (let i = 0; i < N; i++) { const u = Math.random() * 2 - 1, q = Math.random() * 6.283, s = Math.sqrt(1 - u * u); a[i * 3] = r * s * Math.cos(q); a[i * 3 + 1] = r * u; a[i * 3 + 2] = r * s * Math.sin(q); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); S.g.add(new THREE.Points(g, new THREE.PointsMaterial({ color: 0xcfd3fa, size: 1.3, sizeAttenuation: false }))); };
const earthTex = (S) => { if (!S.earth) { S.earth = new THREE.TextureLoader().load('/assets/quake3d/earth-1024.jpg'); S.earth.colorSpace = THREE.SRGBColorSpace; S.tex.push(S.earth); } return S.earth; };
const moonTex = (S) => { if (!S.moonT) { const k = document.createElement('canvas'); k.width = 256; k.height = 128; const x = k.getContext('2d'); x.fillStyle = '#d9dae6'; x.fillRect(0, 0, 256, 128); let sd = 7; const rn = () => (sd = (sd * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 70; i++) { x.fillStyle = i < 9 ? 'rgba(120,122,150,.35)' : 'rgba(' + (i % 2 ? '150,152,178' : '240,240,250') + ',.35)'; x.beginPath(); x.ellipse(20 + rn() * 216, 16 + rn() * 96, i < 9 ? 10 + rn() * 16 : 1.5 + rn() * 4, i < 9 ? 8 + rn() * 10 : 1.5 + rn() * 4, 0, 0, 7); x.fill(); } S.moonT = new THREE.CanvasTexture(k); S.moonT.colorSpace = THREE.SRGBColorSpace; S.tex.push(S.moonT); } return S.moonT; };

D.moon = {
  ids: ['y', 'mo', 'dd'], dark: 1, live: 1, read(v) { v.add = 0; }, sl: { k: 'add', lo: 0, hi: 29, st: 1, u: '', fmt: (t, x) => t.days(x) }, calc: (v) => M.moon(v),
  rows: (t, f, v, r) => [[t.phase, t.phases[r.phase]], [t.age, f(r.age, 1) + t.d], [t.lit, f(r.lit, 1) + ' %']],
  build(S, t, f, v, r) {
    stars(S, 120); const O = 4; S.sun.position.set(-20, 0, 0); S.sun.target.position.set(0, 0, 0);
    const sun = new THREE.Mesh(new THREE.SphereGeometry(1.15, 40, 24), new THREE.MeshBasicMaterial({ color: 0xfff2f8 })); sun.position.x = -8; S.g.add(sun); for (const [k, op] of [[1.25, 0.22], [1.6, 0.12], [2.1, 0.06]]) { const m = new THREE.Mesh(new THREE.SphereGeometry(1.15 * k, 32, 20), new THREE.MeshBasicMaterial({ color: 0xd9c6ff, transparent: true, opacity: op, depthWrite: false })); m.position.x = -8; S.g.add(m); }
    const ea = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), std(0xffffff, { map: earthTex(S), roughness: 0.9 })); S.g.add(ea); const mm = std(0xffffff, { map: moonTex(S), roughness: 1 }), mo = new THREE.Mesh(new THREE.SphereGeometry(0.5, 40, 24), mm); S.g.add(mo);
    S.line([...Array(97)].map((_, i) => V3(Math.cos((i / 48) * Math.PI) * O, 0, Math.sin((i / 48) * Math.PI) * O)), 0x9aa0ee, 0.6); for (let i = -1; i <= 1; i++) S.line([V3(-6.4, 0, i * 0.7), V3(-5, 0, i * 0.7)], 0xe9d8ff, 0.7);
    S.tag(t.sun, V3(-8, -1.9, 0)); S.tag(t.earth, V3(0, -1.45, 0)); const tm0 = S.tag(t.moon, V3(0, 0, 0)), ins = document.createElement('div'); ins.className = 's3-ins'; ins.innerHTML = '<i></i><span>' + esc(t.fromEarth) + '</span>'; S.cv.querySelector('.s3-tags').appendChild(ins);
    const s2 = S.s2 || (S.s2 = new THREE.Scene()), c2 = new THREE.PerspectiveCamera(30, 1, 0.1, 20), ph = { a: 0 }; // 지구에서 본 달: 같은 햇빛, 지구 자리에서 달 쪽을 봄
    s2.clear(); const L2 = new THREE.DirectionalLight(0xffffff, 3); L2.position.set(-10, 0, 0); s2.add(L2, new THREE.AmbientLight(0x9aa0ee, 0.16)); const m2 = new THREE.Mesh(new THREE.SphereGeometry(1, 48, 32), mm); s2.add(m2); s2.background = new THREE.Color(0x000000); S.trash.push(m2.geometry);
    S.over = () => { const h = S.cv.clientHeight, w = 104; S.r.setScissorTest(true); S.r.setScissor(11, h - 11 - w, w, w); S.r.setViewport(11, h - 11 - w, w, w); S.r.render(s2, c2); S.r.setScissorTest(false); };
    S.frame(V3(-9.2, -1, -7.4), V3(4.8, 1, 4.2), V3(0.12, 0.8, 1), 1.04);
    return { dur: 7, draw(n) {
      const k = 1 - Math.min(1, n / 7), back = M.SYN * k * k, age = (((r.age - back) % M.SYN) + M.SYN) % M.SYN, q = (2 * Math.PI * age) / M.SYN, d = V3(-Math.cos(q), 0, Math.sin(q)); S.age = age; ph.a = q;
      mo.position.copy(d).multiplyScalar(O); mo.rotation.y = m2.rotation.y = q; tm0.at.set(d.x * O, -0.95, d.z * O); m2.position.copy(d).multiplyScalar(4.6); c2.position.set(0, 0, 0); c2.lookAt(m2.position); ea.rotation.y = -back * 2 * Math.PI;
      const lit = ((1 - Math.cos(q)) / 2) * 100; ins.lastChild.textContent = t.phases[M.phaseOf(age)] + ' · ' + f(lit, 0) + '%';
    } };
  },
};

D.cylinder = {
  ids: ['r', 'h'], calc: (v) => M.cylinder(v), live: 1,
  sl: { k: 'h', u: '', range: (x) => { const e = 10 ** Math.floor(Math.log10(Math.max(x, 1e-9))); return [e * 0.5, Math.max(x * 2, e * 2), e / 10]; } },
  rows: (t, f, v, r) => [[t.vol, f(r.V, 2)], [t.side, f(r.side, 2)], [t.total, f(r.total, 2)]],
  build(S, t, f0, v, r) {
    const f = (x) => (x !== 0 && Math.abs(x) < 1 ? (+x.toPrecision(3)).toLocaleString(t.loc, { maximumSignificantDigits: 3 }) : f0(x, 2));
    const K = 5 / Math.max(r.w, v.h + 4 * v.r), R = v.r * K, H = v.h * K, W = r.w * K, N = 96;
    const sm = std(VIO, { side: THREE.DoubleSide, roughness: 0.5 }), dm = std(ROSE, { side: THREE.DoubleSide, roughness: 0.5 }), gm = new THREE.PlaneGeometry(1, 1, N, 1), side = S.add(new THREE.Mesh(gm, sm)); side.frustumCulled = false;
    const cap = [1, -1].map(() => S.add(new THREE.Mesh(new THREE.CircleGeometry(R, 72), dm)));
    const rl = S.line([V3(0, 0, 0), V3(0, 0, 0)], INK, 0.95), tr = S.tag('r = ' + f(v.r, 2), V3(0, 0, 0)), th = S.tag('h = ' + f(v.h, 2), V3(0, 0, 0)), tw = S.tag('2πr = ' + f(r.w, 2), V3(0, 0, 0)), ta = S.tag('πr² = ' + f(Math.PI * v.r * v.r, 2), V3(0, 0, 0));
    const T0 = 1.6, T1 = 4.6; let was = -1;
    return { dur: 5.2, draw(tm) {
      const g = ease((tm - T0) / (T1 - T0)); if (g === was) return; was = g;
      // 옆면: 앞쪽 세로줄은 그대로 두고 뒤에서 갈라 편다(곡률 (1−g)/R)
      const k = (1 - g) / R, p = gm.attributes.position;
      for (let i = 0; i <= N; i++) { const s = (i / N - 0.5) * W, x = k > 1e-4 ? Math.sin(s * k) / k : s, z = k > 1e-4 ? (Math.cos(s * k) - 1) / k : 0; p.setXYZ(i, x, H, z + R); p.setXYZ(i + N + 1, x, 0, z + R); }
      p.needsUpdate = true; gm.computeVertexNormals();
      const a = (g * Math.PI) / 2, sn = Math.sin(a) * R, cs = Math.cos(a) * R;
      cap[0].position.set(0, H + sn, R - cs); cap[0].rotation.x = a - Math.PI / 2; cap[1].position.set(0, -sn, R - cs); cap[1].rotation.x = Math.PI / 2 - a;
      const q = rl.geometry.attributes.position, c = cap[0].position, u = 0.012; q.setXYZ(0, c.x, c.y + u * (1 - g), c.z + u); q.setXYZ(1, R, c.y + u * (1 - g), c.z + u); q.needsUpdate = true;
      tr.at.set(R * 0.5, c.y + 0.16 * (1 - g), c.z + 0.05); th.at.set(g < 0.5 ? R * 1.05 : W / 2, H / 2, R); tw.at.set(0, H * 0.5, R + 0.05); tw.on = g > 0.6; ta.at.set(0, -sn, R + 0.05); ta.on = g > 0.85;
      const X = R + (W / 2 - R) * g, Y = 2 * R * g; S.frame(V3(-X, -Y, R - 2 * R * (1 - g) - 0.01), V3(X, H + Y, R), V3(0.35 * (1 - g), 0.5 * (1 - g) + 0.04, 1), 1.12 + 0.1 * (1 - g));
      S.hud(g >= 1 ? t.unroll : '');
    } };
  },
};

D.spiral = {
  ids: ['fh', 'sd', 'cd', 'ang', 'tt'], calc: (v) => { const r = M.spiral(v); return r && r.nr <= 200 ? r : null; }, many: (v) => v.fh > 48000, live: 1, sl: { k: 'ang', lo: 15, hi: 45, st: 0.5, u: '°' },
  rows: (t, f, v, r) => [[t.risers, f(r.nr, 0)], [t.riser, f(r.rs, 0) + ' mm'], [t.turnAll, f(r.turn, 0) + '°'], [t.tread, f(r.tread, 0) + ' mm'], [t.clear, f(r.width, 0) + ' mm'], [t.headroom, f(r.head, 0) + ' mm']],
  build(S, t, f, v, r) {
    const K = 5 / Math.max(v.fh + 900, v.sd), R = (v.sd / 2) * K, C = Math.max(v.cd / 2, 12) * K, n = r.nr, Rs = r.rs * K, H = v.fh * K, A = (v.ang * Math.PI) / 180, th = Math.max(Math.min(v.tt * K, Rs * 0.8), 0.012), rail = 900 * K;
    S.ground(20, 20); S.add(new THREE.Mesh(new THREE.CylinderGeometry(C, C, H + rail, 28), std(0x9fa3cf))).position.y = (H + rail) / 2;
    // 부채꼴 디딤판: 모양 하나를 돌려 가며 쓴다. 마지막은 층참(90°)
    const fan = (a) => { const s = new THREE.Shape(); s.absarc(0, 0, R, 0, a, false); s.absarc(0, 0, C * 0.9, a, 0, true); const g = new THREE.ExtrudeGeometry(s, { depth: th, bevelEnabled: false, curveSegments: 14 }); g.rotateX(-Math.PI / 2); return g; };
    const g0 = fan(A * 0.985), m1 = std(0xa9adea), m2 = std(0xc3c7f4), tr = []; for (let i = 0; i < n - 1; i++) { const m = S.add(new THREE.Mesh(g0, i % 2 ? m1 : m2)); m.rotation.y = i * A; tr.push(m); }
    const top = S.add(new THREE.Mesh(fan(Math.PI / 2), std(0x8d91d8))); top.rotation.y = (n - 1) * A; top.position.y = H - th;
    const at = (u, rad) => { const a = u * A; return V3(Math.cos(a) * rad, 0, -Math.sin(a) * rad); }, hp = []; for (let i = 0; i <= (n - 1) * 6; i++) { const u = i / 6, q = at(u, R * 0.97); q.y = (u + 0.5) * Rs + rail; hp.push(q); }
    if (hp.length > 1) S.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(hp), Math.min(600, hp.length * 2), Math.max(0.018, 22 * K), 8), std(ROSE)));
    const pg = new THREE.CylinderGeometry(9 * K, 9 * K, rail, 6), pm = std(0xd9c3d6); for (let i = 0; i < n - 1; i++) { const q = at(i + 0.5, R * 0.97), m = S.add(new THREE.Mesh(pg, pm)); m.position.set(q.x, (i + 1) * Rs + rail / 2, q.z); }
    const ph = 1700 * K, man = new THREE.Group(), body = new THREE.Mesh(new THREE.CapsuleGeometry(ph * 0.08, ph * 0.62, 6, 16), std(ROSE)), hd = new THREE.Mesh(new THREE.SphereGeometry(ph * 0.075, 20, 14), std(0xe3b9cb)); body.position.y = ph * 0.4; hd.position.y = ph * 0.9; body.castShadow = hd.castShadow = true; man.add(body, hd); S.g.add(man);
    S.dim(V3(-R - 0.3, 0, 0), V3(-R - 0.3, H, 0), f(v.fh, 0) + ' mm', V3(0.09, 0, 0)); S.dim(V3(-R, 0, R + 0.35), V3(R, 0, R + 0.35), f(v.sd, 0) + ' mm', V3(0, 0, 0.09));
    const walk = Math.min((v.cd / 2 + 304.8) * K, R * 0.75), T0 = 1.2, st = Math.min(0.5, 9 / n), D0 = T0 + st * (n + 0.8);
    S.frame(V3(-R - 0.35, 0, -R), V3(R, H + ph * 1.04, R + 0.4), V3(0.35, 0.34, 1), 1.05);
    return { dur: D0, draw(tm) {
      for (let i = 0; i < n - 1; i++) { const g = ease((tm - (i / n) * 0.8) / 0.4); tr[i].scale.setScalar(Math.max(1e-3, g)); tr[i].position.y = ((i + 1) * Rs - th) * (0.6 + 0.4 * g); }
      const u = Math.max(0, Math.min(n, (tm - T0) / st)), i = Math.floor(u), k = u - i, p = at(i - 0.5 + ease(k), walk); man.position.set(p.x, Math.min(n, i + ease(k * 1.7)) * Rs + Math.sin(Math.PI * k) * Rs * 0.25, p.z); S.hud(tm > T0 ? t.step(Math.min(n, Math.round(u)), n) : '');
    } };
  },
};

// 도형 넷(원뿔·구·피라미드·도넛): 흰 선 + 색 면. 위 칸 숫자 그대로의 비율로 그린다
const small = (t, f0) => (x) => (x !== 0 && Math.abs(x) < 1 ? (+x.toPrecision(3)).toLocaleString(t.loc, { maximumSignificantDigits: 3 }) : f0(x, 2));
const grow = (x) => { const e = 10 ** Math.floor(Math.log10(Math.max(x, 1e-9))); return [e * 0.5, Math.max(x * 2, e * 2), e / 10]; };
const BX = new THREE.Box3(), B2 = new THREE.Box3();
const fitTo = (S, ms, dir, pad) => { BX.makeEmpty(); for (const m of ms) { if (!m.visible) continue; if (m.userData.live) m.geometry.computeBoundingBox(); m.updateWorldMatrix(true, false); B2.setFromObject(m); BX.union(B2); } S.frame(BX.min, BX.max, dir, pad); };
const outline = (S, n) => { const l = S.line([...Array(n)].map(() => V3(0, 0, 0)), INK, 0.95); l.frustumCulled = false; return { l, put(q) { const p = l.geometry.attributes.position; q.forEach((v, i) => p.setXYZ(i, v.x, v.y, v.z)); p.needsUpdate = true; } }; };

D.cone = {
  ids: ['r', 'r2', 'h'], calc: (v) => M.cone(v), live: 1, sl: { k: 'h', u: '', range: grow },
  rows: (t, f0, v, r) => { const g = small(t, f0), f = (x) => g(x); return [[t.vol, f(r.V, 2)], [t.slant, f(r.L, 2)], [t.side, f(r.side, 2)], [t.total, f(r.total, 2)]]; },
  build(S, t, f0, v, r) {
    // 넓은 쪽을 아래로. 거의 원기둥이면 아주 조금 뾰족하게 보아 같은 방법으로 편다
    const f = small(t, f0), up = v.r2 > v.r, A = Math.max(v.r, v.r2), Bq = Math.min(v.r, v.r2), Bt = Math.min(Bq, A * 0.998), K = 3 / Math.max(A, v.h * 0.6), R = A * K, q = Bt * K, H = v.h * K, L = Math.hypot(H, R - q), l1 = (R * L) / (R - q), l2 = (q * L) / (R - q), k0 = R / l1, N = 96;
    const gm = new THREE.PlaneGeometry(1, 1, N, 1), side = S.add(new THREE.Mesh(gm, std(VIO, { side: THREE.DoubleSide, roughness: 0.5 })), 0); side.frustumCulled = false; side.userData.live = 1;
    const cm = std(ROSE, { side: THREE.DoubleSide, roughness: 0.5 }), big = S.add(new THREE.Mesh(new THREE.CircleGeometry(R, 72), cm), 0), top = S.add(new THREE.Mesh(new THREE.CircleGeometry(Math.max(q, 1e-4), 48), cm), 0); top.visible = q > 1e-3;
    const e1 = outline(S, N + 1), e2 = outline(S, N + 1), sl = outline(S, 2), ax = outline(S, 2), rd = outline(S, 2);
    const tL = S.tag('L = ' + f(r.L), V3(0, 0, 0)), tR = S.tag((up ? 'r' : 'R') + ' = ' + f(A), V3(0, 0, 0)), tq = S.tag((up ? 'R' : 'r') + ' = ' + f(Bq), V3(0, 0, 0)), tH = S.tag('h = ' + f(v.h), V3(0, 0, 0)), P = V3(0, 0, 0), T0 = 1.6, T1 = 5; let was = -1;
    return { dur: 5.6, draw(tm) {
      const g = ease((tm - T0) / (T1 - T0)); if (g === was) return; was = g;
      const sn = k0 + (1 - k0) * g, cs = Math.sqrt(Math.max(0, 1 - sn * sn)), w = (2 * Math.PI * k0) / sn, p = gm.attributes.position, a = [], b = [];
      const at = (rho, u) => V3(rho * sn * Math.sin(u), (l1 - rho) * cs, rho * sn * Math.cos(u) - l1 * sn + R); // 아래 앞쪽 점은 늘 (0, 0, R)
      for (let i = 0; i <= N; i++) { const u = (i / N - 0.5) * w, x = at(l2, u), y = at(l1, u); p.setXYZ(i, x.x, x.y, x.z); p.setXYZ(i + N + 1, y.x, y.y, y.z); a.push(y); b.push(x); }
      p.needsUpdate = true; gm.computeVertexNormals(); e1.put(a); e2.put(b); e2.l.visible = q > 1e-3;
      const m = Math.PI * g; big.position.set(0, -Math.sin(m) * R, R - Math.cos(m) * R); big.rotation.x = -Math.PI / 2 - m;
      const c = at(l2, 0); top.position.set(0, c.y, c.z - q); top.rotation.x = -Math.PI / 2;
      sl.put([c, at(l1, 0)]); tL.at.copy(c).add(at(l1, 0)).multiplyScalar(0.5); ax.put([V3(0, 0, 0), V3(0, H, 0)]); ax.l.visible = tH.on = g < 0.02; tH.at.set(-R * 0.95, H * 0.62, 0);
      rd.put([big.position.clone(), big.position.clone().add(V3(R, 0, 0))]); tR.at.copy(big.position).add(V3(R * 0.55, 0, 0)); tR.on = g > 0.85 || g < 0.02; if (g < 0.02) tR.at.set(R * 0.75, -0.05, R * 0.75); tq.on = q > 0.05 && Bq > 0; tq.at.copy(top.position);
      side.scale.y = 1; S.g.rotation.x = up ? Math.PI * (1 - g) : 0; S.g.updateMatrixWorld(true);
      for (const x of [tL, tR, tq, tH]) x.at.applyMatrix4(S.g.matrixWorld);
      fitTo(S, [side, big, top], V3(0.3 * (1 - g), 0.45 + 2.4 * g, 1), 1.1 + 0.12 * (1 - g)); S.hud(g >= 1 ? t.unroll : '');
    } };
  },
};

D.sphere = {
  ids: ['r'], calc: (v) => M.sphere(v), live: 1, sl: { k: 'r', u: '', range: grow },
  rows: (t, f0, v, r) => { const g = small(t, f0), f = (x) => g(x); return [[t.vol, f(r.V, 2)], [t.total, f(r.total, 2)], ['πr²', f(r.disc, 2)]]; },
  build(S, t, f0, v, r) {
    const f = small(t, f0), R = 1.5, ball = S.add(new THREE.Mesh(new THREE.SphereGeometry(R, 64, 40), std(VIO, { roughness: 0.4, transparent: true, opacity: 1 })));
    const ring = (ry, rx) => { const l = S.line([...Array(97)].map((_, i) => V3(Math.cos((i / 48) * Math.PI) * R * 1.003, Math.sin((i / 48) * Math.PI) * R * 1.003, 0)), INK, 0.5); l.rotation.set(rx, ry, 0); return l; }, rg = [ring(0, Math.PI / 2), ring(0, 0), ring(Math.PI / 3, 0), ring((2 * Math.PI) / 3, 0)];
    const cut = outline(S, 2); cut.put([V3(0, 0, 0), V3(R, 0, 0)]);
    const cd = [...Array(4)].map((_, i) => { const m = S.add(new THREE.Mesh(new THREE.CircleGeometry(R, 72), std(ROSE, { side: THREE.DoubleSide, roughness: 0.5 })), 0); const e = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints([...Array(72)].map((_, k) => V3(Math.cos((k / 36) * Math.PI) * R, Math.sin((k / 36) * Math.PI) * R, 0.004))), new THREE.LineBasicMaterial({ color: INK })); m.add(e); return { m, g: S.tag('πr²', V3(0, 0, 0)), x: (i - 1.5) * R * 2.1 }; });
    const tr = S.tag('r = ' + f(v.r), V3(0, 0, 0)), T0 = 1.6, y0 = -R * 2.3; let was = -1;
    return { dur: 5.4, draw(tm) {
      ball.material.opacity = 1 - 0.3 * ease((tm - 0.3) / 1); rg.forEach((l) => { l.rotation.y += 0; }); tr.at.set(R * 0.5, 0.12, 0); tr.on = true;
      cd.forEach((c, i) => { const k = ease((tm - T0 - i * 0.55) / 1.1); c.m.visible = k > 0; c.m.position.set(c.x * k, y0 * k, 0); c.g.on = k > 0.95; c.g.at.set(c.x, y0, 0.05); });
      const z = ease((tm - T0) / 1.2); if (z !== was) { was = z; S.frame(V3(-R - R * 3.2 * z, -R + (y0 - 0.1) * z, -R), V3(R + R * 3.2 * z, R, R), V3(0.12, 0.16, 1), 1.12 - 0.08 * z); }
      S.hud(tm > T0 + 2.9 ? t.four : '');
    } };
  },
};

D.pyramid = {
  ids: ['a', 'b', 'h'], calc: (v) => M.pyramid(v), live: 1, sl: { k: 'h', u: '', range: grow },
  rows: (t, f0, v, r) => { const g = small(t, f0), f = (x) => g(x); return [[t.vol, f(r.V, 2)], [t.total, f(r.total, 2)], [t.base, f(r.base, 2)]]; },
  build(S, t, f0, v, r) {
    const f = small(t, f0), K = 4 / Math.max(v.a, v.b, v.h), a = v.a * K, b = v.b * K, h = v.h * K, m1 = std(VIO, { side: THREE.DoubleSide, roughness: 0.5 }), m2 = std(ROSE, { side: THREE.DoubleSide, roughness: 0.5 }), wl = () => new THREE.LineBasicMaterial({ color: INK });
    const base = S.add(new THREE.Mesh(new THREE.PlaneGeometry(a, b), m2), 0); base.rotation.x = -Math.PI / 2; base.add(new THREE.LineSegments(new THREE.EdgesGeometry(base.geometry), wl()));
    // 옆면 넷: 밑변에 경첩, 0 = 펼침
    const fc = [[a, b / 2, 0], [b, a / 2, Math.PI / 2], [a, b / 2, Math.PI], [b, a / 2, -Math.PI / 2]].map(([w, d, ry]) => { const s = Math.hypot(h, d), o = new THREE.Group(), n = new THREE.Group(), g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-w / 2, 0, 0, w / 2, 0, 0, 0, 0, s]), 3)); g.setIndex([0, 2, 1]); g.computeVertexNormals(); const m = new THREE.Mesh(g, m1); m.add(new THREE.LineLoop(g.clone().setIndex(null), wl())); n.add(m); n.position.z = d; o.rotation.y = ry; o.add(n); S.g.add(o); return { n, m, fold: Math.PI - Math.atan2(h, d) }; });
    const ax = outline(S, 2); ax.put([V3(0, 0, 0), V3(0, h, 0)]);
    const ta = S.tag(f(v.a), V3(0, 0, 0)), tb = S.tag(f(v.b), V3(0, 0, 0)), th = S.tag('h = ' + f(v.h), V3(0, 0, 0)), ts = S.tag(f(r.sa), V3(0, 0, 0)), T0 = 1.6, T1 = 4.6; let was = -1;
    return { dur: 5.2, draw(tm) {
      const g = ease((tm - T0) / (T1 - T0)); if (g === was) return; was = g; fc.forEach((c) => { c.n.rotation.x = -c.fold * (1 - g); });
      ta.at.set(0, 0.02, g > 0.5 ? b * 0.38 : b / 2 + 0.25); tb.at.set(g > 0.5 ? a * 0.38 : a / 2 + 0.25, 0.02, 0); ax.l.visible = th.on = g < 0.02; th.at.set(0, h + 0.28, 0); ts.on = g > 0.9; ts.at.set(0, 0.03, b / 2 + r.sa * K * 0.45);
      fitTo(S, [base, ...fc.map((c) => c.m)], V3(0.55 * (1 - g), 0.6 + 2.2 * g, 1), 1.12 + 0.14 * (1 - g)); S.hud(g >= 1 ? t.unroll : '');
    } };
  },
};

D.torus = {
  ids: ['R', 'r'], calc: (v) => M.torus(v), live: 1, sl: { k: 'r', u: '', range: grow },
  rows: (t, f0, v, r) => { const g = small(t, f0), f = (x) => g(x); return [[t.vol, f(r.V, 2)], [t.total, f(r.total, 2)], [t.cut, f(r.cut, 2)], [t.len, f(r.len, 2)]]; },
  build(S, t, f0, v, r) {
    const f = small(t, f0), K = 2 / (v.R + v.r), R = v.R * K, q = v.r * K, N = 120, C = 28, W = 2 * Math.PI * R, gm = new THREE.PlaneGeometry(1, 1, C, N), tube = S.add(new THREE.Mesh(gm, std(VIO, { side: THREE.DoubleSide, roughness: 0.45 }))); tube.frustumCulled = false; tube.userData.live = 1;
    const cp = [0, 1].map(() => S.add(new THREE.Mesh(new THREE.CircleGeometry(q, 48), std(ROSE, { side: THREE.DoubleSide, roughness: 0.5 })))), ln = outline(S, N + 1); ln.l.material.depthTest = false; ln.l.renderOrder = 5;
    const tR = S.tag('R = ' + f(v.R), V3(0, 0, 0)), tr = S.tag('r = ' + f(v.r), V3(0, 0, 0)), tw = S.tag('2πR = ' + f(r.len), V3(0, 0, 0)), rl = outline(S, 2), T0 = 1.6, T1 = 5; let was = -1;
    return { dur: 5.6, draw(tm) {
      const g = ease((tm - T0) / (T1 - T0)); if (g === was) return; was = g; const k = (1 - g) / R, p = gm.attributes.position, c = [];
      for (let i = 0; i <= N; i++) {
        const s = (i / N - 0.5) * W, u = s * k, cx = k > 1e-4 ? Math.sin(u) / k : s, cz = (k > 1e-4 ? (Math.cos(u) - 1) / k : 0) + R, nx = Math.sin(u), nz = Math.cos(u); c.push(V3(cx, 0, cz));
        for (let j = 0; j <= C; j++) { const o = (j / C) * 2 * Math.PI, d = Math.cos(o) * q; p.setXYZ(i * (C + 1) + j, cx + nx * d, Math.sin(o) * q, cz + nz * d); }
        if (i === 0 || i === N) { const e = cp[i ? 1 : 0]; e.position.set(cx, 0, cz); e.rotation.y = u + Math.PI / 2; }
      }
      p.needsUpdate = true; gm.computeVertexNormals(); ln.put(c); rl.put([V3(0, 0, 0), V3(0, 0, R)]); rl.l.visible = tR.on = g < 0.02; tR.at.set(0, 0.05, R * 0.4); tr.at.copy(c[N]).add(V3(0.1, q + 0.2, 0)); if (g < 0.5) tr.at.set(0, q + 0.2, R); tw.on = g > 0.9; tw.at.set(0, 0, R + q);
      fitTo(S, [tube], V3(0.15, 0.9 - 0.45 * g, 1), 1.15); S.hud(g >= 1 ? t.straight : '');
    } };
  },
};

D.geo = {
  ids: ['M', 'T', 'R'], dark: 1, sl: { k: 'T', u: '', fmt: (t, x, f) => f(x, 2) + t.h, range: (x) => { const st = x > 200 ? 1 : 0.1; return [Math.max(st, Math.round((x * 0.1) / st) * st), Math.ceil((x * 2) / st) * st, st]; } }, calc: (v) => M.geo(v),
  rows: (t, f, v, r) => [[t.orbit, f(r.r, 0) + ' km'], [t.alt, r.alt > 0 ? f(r.alt, 0) + ' km' : t.inside], [t.vel, f(r.speed, 3) + ' km/s'], [t.ratio, f(r.r / v.R, 2) + t.x]],
  build(S, t, f, v, r) {
    const q = r.r / v.R, E = q > 60 ? 60 / q : 1, O = Math.max(q, 1e-3) * E, like = Math.abs(v.R / 6378 - 1) < 0.02 && Math.abs(v.M / 5.972e24 - 1) < 0.02, k = O / 6.6; stars(S, Math.max(80, O * 12)); S.sun.position.set(-30, 14, 26); S.amb.intensity = 1;
    const spin = new THREE.Group(); S.g.add(spin); const ea = new THREE.Mesh(new THREE.SphereGeometry(E, 64, 40), std(0xffffff, like ? { map: earthTex(S), roughness: 0.9 } : { color: 0x8b90d6 })); spin.add(ea);
    if (!like) { const w = new THREE.Mesh(new THREE.SphereGeometry(E * 1.003, 16, 10), new THREE.MeshBasicMaterial({ color: 0xc9ccff, wireframe: true, transparent: true, opacity: 0.18 })); spin.add(w); }
    const ok = r.alt > 0, z = Math.max(0.3, k); let tg;
    if (ok) {
      S.line([...Array(129)].map((_, i) => V3(Math.cos((i / 64) * Math.PI) * O, 0, Math.sin((i / 64) * Math.PI) * O)), 0x9aa0ee, 0.75); const sat = new THREE.Group(); sat.position.x = O; sat.scale.setScalar(z * 0.9); const b = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.34, 0.34), std(0xf1f1ff)), pm = std(0x7f86ea, { emissive: 0x2a2f7a }); sat.add(b); for (const s of [-1, 1]) { const p = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.3, 0.75), pm); p.position.z = s * 0.6; sat.add(p); } const ds = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.14, 20, 1, true), std(0xe3b9cb, { side: THREE.DoubleSide })); ds.rotation.z = -Math.PI / 2; ds.position.x = -0.26; sat.add(ds); spin.add(sat);
      const l = new THREE.Line(new THREE.BufferGeometry().setFromPoints([V3(E, 0, 0), V3(O, 0, 0)]), new THREE.LineBasicMaterial({ color: 0xe59ab8, transparent: true, opacity: 0.85 })); spin.add(l); const dot = new THREE.Mesh(new THREE.SphereGeometry(Math.max(0.05 * E, 0.07 * k), 16, 12), new THREE.MeshBasicMaterial({ color: 0xe59ab8 })); dot.position.x = E; spin.add(dot);
      tg = S.tag(f(r.alt, 0) + ' km', V3(0, 0, 0));
    }
    const m = Math.max(O, E) * 1.06; S.frame(V3(-m, -Math.max(E, 0.4 * k), -m), V3(m, Math.max(E, 0.4 * k), m), V3(0.1, 0.62, 1), 1.02); const TS = 14;
    return { loop: 1, draw(n) { const a = (n / TS) * 2 * Math.PI + 0.5; spin.rotation.y = a; S.ang = a; if (tg) { const x = (O + E) / 2; tg.at.set(Math.cos(a) * x, 0.45 * z, -Math.sin(a) * x); } S.hud(ok ? t.turn(f(v.T, 2)) : t.inside); } };
  },
};

function mount(kind, box, o) {
  hue = HUES[kind] || 0; const water = kind === 'buoyancy', free = !D[kind].dark; ink(free && !water && pickC.b ? light(pickC.b) : false);
  const t = o.lang ? pick(o.lang) : o.ko ? KO : EN, d = D[kind], S = stage(box, o, t, d.dark, kind), f = (n, k = 1) => { const x = Number(n); if (!Number.isFinite(x)) return '—'; const r = +x.toFixed(k); return Math.abs(x) >= 1e15 || (x !== 0 && Math.abs(x) < 0.5 * 10 ** -k) ? x.toPrecision(3) : (r === 0 ? 0 : r).toLocaleString(t.loc, { maximumFractionDigits: k }); };
  f.fix = (n, k) => n.toLocaleString(t.loc, { minimumFractionDigits: k, maximumFractionDigits: k });
  S.lastTag = null;
  { const tag = S.tag; let lt = null; S.tag = (...a) => (lt = tag(...a)); S.lastTag = () => lt; }
  const sl = d.sl, val = (id) => { const e = document.getElementById(id); if (!e) return NaN; const v = parseFloat(String(e.value).replace(/[,\s%$€£¥₩₹]/g, '')); return isFinite(v) ? v : NaN; };
  const read = () => { const v = {}; d.ids.forEach((k) => { v[k] = val(k); }); if (d.read) d.read(v); return v; };
  let base = read(), v = { ...base }, res = null, timer = 0;
  S.bar.innerHTML = '<label class="s3-sl"><span>' + esc(t.sl[kind]) + '</span><input type="range" data-s><output></output></label>' + (d.opt ? d.opt(t) : '') + '<div data-r></div><p class="s3-nt" data-w></p><p class="s3-nt">' + esc(t.note[kind]) + '</p>';
  const rg = S.bar.querySelector('[data-s]'), ot = S.bar.querySelector('output'), out = S.bar.querySelector('[data-r]'), wn = S.bar.querySelector('[data-w]'), sel = S.bar.querySelector('[data-o]');
  const lab = () => { ot.textContent = sl.fmt ? sl.fmt(t, v[sl.k], f) : f(v[sl.k], 3) + (sl.u === '°' || !sl.u ? sl.u : ' ' + sl.u); };
  function range() { const x = base[sl.k], q = sl.range ? sl.range(x, base) : [sl.lo, sl.hi, sl.st]; const ok = Number.isFinite(x) && q.every(Number.isFinite); rg.disabled = !ok; if (!ok) return; rg.min = Math.min(q[0], x); rg.max = Math.max(q[1], x); rg.step = 'any'; rg.dataset.st = q[2]; rg.value = x; }
  function numbers() {
    res = d.calc(v); lab(); rg.setAttribute('aria-valuetext', ot.textContent);
    const lg = res && d.legend ? d.legend(t, res) : [];
    out.innerHTML = res ? '<div class="s3-rd">' + d.rows(t, f, v, res).map(([a, b]) => '<span>' + esc(a) + ' <b>' + esc(b) + '</b></span>').join('') + '</div>' + (lg.length ? '<div class="s3-lg">' + lg.map(([c, x]) => '<span><i style="background:#' + c.toString(16).padStart(6, '0') + '"></i>' + esc(x) + '</span>').join('') + '</div>' : '') : '<p class="s3-nt">' + esc(d.many && d.many(v) ? t.tooMany : t.bad) + '</p>';
    wn.textContent = v[sl.k] !== base[sl.k] ? t.only3d : ''; wn.style.display = wn.textContent ? '' : 'none';
  }
  function draw(end) { S.clear(); S.used = null; if (!res) { S.act({ dur: 0, draw() {} }, true); return; } const a = d.build(S, t, f, v, res, o.phys, base); S.act(a, end || still()); if (still() && a.loop) S.seek(0); if (still() && !a.loop) S.seek(a.dur); }
  function all(end) { clearTimeout(timer); numbers(); draw(end); }
  rg.addEventListener('input', () => { const st = +rg.dataset.st, x = +rg.value; let q = Math.round(x / st) * st; q = +q.toFixed(6); q = Math.max(+rg.min, Math.min(+rg.max, q)); v = { ...v, [sl.k]: q }; numbers(); if (d.live) draw(true); else { clearTimeout(timer); timer = setTimeout(() => draw(false), 110); } });
  if (sel) sel.addEventListener('change', () => { v = { ...v, lay: +sel.value }; all(); });
  // 색 고르기: 사물색·배경색 (우주 화면은 없음, 물속은 사물색만)
  function paintBg() { if (!free || water) return; const b = pickC.b, lt = !!b && light(b); ink(lt); S.cv.style.background = b || ''; S.cv.classList.toggle('s3-dark', !lt); S.cv.classList.toggle('s3-light', lt); }
  const redo = () => { paintBg(); const q = S.time(); draw(true); S.setTime(q.now, q.playing); };
  const kb = box.querySelector('[data-k3]');
  if (kb) {
    const c = o.col, pn = document.createElement('div'); pn.className = 's3-pal'; pn.hidden = true;
    const line = (k, name, list) => '<div role="group" aria-label="' + esc(name) + '"><b>' + esc(name) + '</b>' + list.map((x) => '<button type="button" data-c="' + k + x + '" style="background:' + x + '" aria-label="' + esc(name) + ' ' + x + '"></button>').join('') + '<label title="' + esc(c[3]) + '"><input type="color" data-i="' + k + '" aria-label="' + esc(name + ' ' + c[3]) + '"></label></div>';
    pn.innerHTML = line('o', c[1], COLORS) + (water ? '' : line('b', c[2], BACKS)) + '<button type="button" class="s3-rst" data-z>' + esc(c[4]) + '</button>'; S.bar.prepend(pn);
    const mark = () => { pn.querySelectorAll('[data-c]').forEach((e) => { const k = e.dataset.c[0], x = e.dataset.c.slice(1); e.setAttribute('aria-pressed', String((pickC[k] || (k === 'b' ? '#000000' : '')) === x)); }); pn.querySelectorAll('[data-i]').forEach((e) => { e.value = pickC[e.dataset.i] || (e.dataset.i === 'b' ? '#000000' : '#7c81d8'); }); };
    const set = (k, x) => { pickC = k ? { ...pickC, [k]: x } : { o: '', b: '' }; try { localStorage.setItem('hl3dc', JSON.stringify(pickC)); } catch (e) {} redo(); mark(); if (o.onColor) o.onColor(pickC); };
    S.mark = mark;
    kb.addEventListener('click', () => { pn.hidden = !pn.hidden; kb.setAttribute('aria-expanded', String(!pn.hidden)); mark(); });
    pn.addEventListener('click', (e) => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.c) set(b.dataset.c[0], b.dataset.c.slice(1)); else set(); });
    pn.addEventListener('input', (e) => { if (e.target.dataset.i) set(e.target.dataset.i, e.target.value); });
  }
  paintBg(); range(); all();
  const api = {
    unmount() { clearTimeout(timer); S.dispose(); if (S.s2) S.s2.clear(); if (window.HLSIM3D.app === api) window.HLSIM3D.app = null; },
    refresh() { const n = read(); if (sel) n.lay = +sel.value; if (JSON.stringify(n) === JSON.stringify({ ...base, lay: n.lay })) return; clearTimeout(timer); base = n; v = { ...n }; range(); numbers(); timer = setTimeout(() => { S.untouch(); draw(false); }, 200); },
    recolor(c) { pickC = { o: okc(c.o) ? c.o : '', b: okc(c.b) ? c.b : '' }; redo(); if (S.mark) S.mark(); },
    S, state: () => ({ kind, v, res, phys: S.used, ...S.time() }),
  };
  window.HLSIM3D.app = api; return api;
}
window.HLSIM3D = { mount, app: null };
