// 물리 엔진(rapier)으로 미리 돌려 움직임을 기록한다. 공식 해와 견줘 5% 넘게 다르면 ok=false → 화면은 공식대로 움직인다.
// R = @dimforge/rapier3d-compat (init 끝난 것). 시험(test/sim3d.test.mjs)도 이 파일을 그대로 쓴다.
import { projectile, incline, collision, RAMP } from './sim3d-math.js';
export const TOL = 0.05;
const V = (x, y, z) => ({ x, y, z });

function world(R, g, dt) { const w = new R.World(g); w.timestep = dt; w.numSolverIterations = 8; return w; }

// 던지기: 길이는 전체가 10칸, 시간은 날아가는 동안이 2초가 되게 맞춰 돌린다. 기록: [x, y] (실제 m), 한 칸 = tf/240 초
export function simProjectile(R, v) {
  const p = projectile(v); if (!p || !(p.tf > 0)) return null;
  const S = Math.max(Math.abs(p.range), p.hmax, 1e-9) / 10, ts = p.tf / 2, dt = 1 / 240, r = 0.14;
  const w = world(R, V(0, (-v.gg * ts * ts) / S, 0), dt);
  try {
    w.createCollider(R.ColliderDesc.cuboid(200, 1, 5).setTranslation(0, -1, 0).setRestitution(0.35).setFriction(0.6));
    const b = w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(0, v.h0 / S + r, 0).setLinvel((p.vx * ts) / S, (p.vy * ts) / S, 0).setCcdEnabled(true).setAngularDamping(1.5).setLinearDamping(0));
    w.createCollider(R.ColliderDesc.ball(r).setRestitution(0.35).setFriction(0.6), b);
    const n0 = 480, n = n0 + 300, d = [p.at(0)[0], p.at(0)[1]]; let err = 0;
    for (let i = 1; i <= n; i++) {
      if (i === n0) { b.setLinearDamping(3); b.setAngularDamping(4); };
      w.step(); const q = b.translation(), x = q.x * S, y = (q.y - r) * S;
      if (i <= n0 - 4) { const f = p.at((i * p.tf) / n0); err = Math.max(err, Math.hypot(x - f[0], y - f[1]) / (S * 10)); }
      if (i % 2 === 0) d.push(x, Math.max(0, y));
    }
    return { data: new Float32Array(d), step: p.tf / 240, n: n / 2, err, ok: err <= TOL };
  } finally { w.free(); }
}

// 빗면: 중력을 기울여 같은 힘을 준다. 기록: 미끄러진 거리(m)
export function simIncline(R, v) {
  const p = incline(v); if (!p) return null;
  const a = (v.th * Math.PI) / 180, T = p.slides ? p.t : 1.5;
  if (T > 12) return null;
  const n0 = Math.max(240, Math.ceil(T * 240)), dt = T / n0, w = world(R, V(9.80665 * Math.sin(a), -9.80665 * Math.cos(a), 0), dt);
  try {
    w.createCollider(R.ColliderDesc.cuboid(20, 1, 3).setTranslation(0, -1, 0).setFriction(v.mu).setRestitution(0));
    w.createCollider(R.ColliderDesc.cuboid(0.1, 1, 3).setTranslation(RAMP + 0.35 + 0.1, 1, 0).setFriction(0).setRestitution(0.3));
    const b = w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(0, 0.25, 0).enabledRotations(false, false, false).setCanSleep(false));
    w.createCollider(R.ColliderDesc.cuboid(0.35, 0.25, 0.35).setFriction(v.mu).setRestitution(0), b);
    const n = p.slides ? n0 + Math.ceil(0.8 / dt) : n0, d = [0]; let err = 0;
    for (let i = 1; i <= n; i++) {
      w.step(); const x = b.translation().x; d.push(Math.min(RAMP, Math.max(0, x)));
      if (i <= n0 * 0.97) err = Math.max(err, Math.abs(x - (p.acc * (i * dt) ** 2) / 2) / RAMP);
    }
    return { data: new Float32Array(d), step: dt, n, err, ok: err <= TOL };
  } finally { w.free(); }
}

// 충돌: 빠르기 최댓값이 1초에 3칸이 되게 맞춘다. 1.2초 뒤에 부딪침. 기록: [왼쪽 공 x, 오른쪽 공 x] (화면 칸)
export const HIT = 1.2, AFTER = 1.3;
export function collSetup(v) {
  const p = collision(v); if (!p || !p.meet) return null;
  const L1 = v.u1 > v.u2, k = 3 / Math.max(Math.abs(v.u1), Math.abs(v.u2), Math.abs(p.v1), Math.abs(p.v2), 1e-9); // 빠른 쪽이 왼쪽
  const rr = (m) => Math.max(0.28, Math.min(0.75, 0.5 * Math.cbrt((2 * m) / (v.m1 + v.m2)))), r1 = rr(v.m1), r2 = rr(v.m2);
  const rl = L1 ? r1 : r2, rR = L1 ? r2 : r1, uL = (L1 ? v.u1 : v.u2) * k, uR = (L1 ? v.u2 : v.u1) * k, vL = (L1 ? p.v1 : p.v2) * k, vR = (L1 ? p.v2 : p.v1) * k;
  const xL = -rl - uL * HIT, xR = rR - uR * HIT; // 부딪치는 순간 맞닿는 곳이 x=0
  return { p, L1, k, r1, r2, rl, rR, uL, uR, vL, vR, xL, xR, at: (t) => (t < HIT ? [xL + uL * t, xR + uR * t] : [-rl + vL * (t - HIT), rR + vR * (t - HIT)]) };
}
// 엔진은 맞닿는 순간이 계산 칸과 어떻게 어긋나느냐에 따라 가끔 튕김을 덜 준다 → 출발점을 반 칸 안에서 조금씩 옮겨 다시 돌려 본다(최대 5번)
export function simCollision(R, v) { let r = null; for (const q of [0, 0.3, 0.6, 0.15, 0.45]) { r = collOnce(R, v, q); if (!r || r.err <= 0.02) break; } return r; }
function collOnce(R, v, ph) {
  const s = collSetup(v); if (!s || v.e < 0 || v.e > 1) return null;
  // 둘의 빠르기 차이가 아주 작아도 정확하게: 무게중심과 함께 움직이며 보고, 서로 다가오는 빠르기가 4가 되게 시간을 줄여(z배 빠르게) 돌린다
  const M = v.m1 + v.m2, bs = [], mL = s.L1 ? v.m1 : v.m2, mR = M - mL, uc = (mL * s.uL + mR * s.uR) / M, z = 4 / (s.uL - s.uR), dt = z / 480, w = world(R, V(0, 0, 0), 1 / 480);
  try {
    const pre = Math.max(0, Math.ceil((0.8 - (s.uL - s.uR) * HIT) * 120)); // 처음부터 너무 가까우면 튕김이 사라져서, 더 멀리서 출발시켜 기록 전까지 돌린다
    w.numSolverIterations = 1;
    for (const [x, r, u, m] of [[s.xL, s.rl, s.uL, mL], [s.xR, s.rR, s.uR, mR]]) {
      const b = w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(x - ((u - uc) * z * (pre + ph)) / 480, 0, 0).setLinvel((u - uc) * z, 0, 0).setCanSleep(false));
      w.createCollider(R.ColliderDesc.ball(r).setMass(m / M).setFriction(0).setRestitution(v.e), b); bs.push(b);
    }
    for (let i = 0; i < pre; i++) w.step();
    const n = Math.ceil((HIT + AFTER) / dt), d = [s.xL, s.xR]; let err = 0;
    for (let i = 1; i <= n; i++) {
      w.step(); const c = uc * i * dt, a = bs[0].translation().x + c, b = bs[1].translation().x + c;
      const f = s.at(i * dt); err = Math.max(err, Math.abs(a - f[0]) / 3, Math.abs(b - f[1]) / 3);
      d.push(a, b);
    }
    const vA = bs[0].linvel().x / z + uc, vB = bs[1].linvel().x / z + uc; // 반발계수까지 확인: 부딪친 뒤 빠르기
    err = Math.max(err, Math.abs(vA - s.vL) / 3, Math.abs(vB - s.vR) / 3);
    err = Math.max(err, Math.abs(vB - vA - v.e * (s.uL - s.uR)) / (s.uL - s.uR));
    return { data: new Float32Array(d), step: dt, n, err, ok: err <= TOL, vL: vA / s.k, vR: vB / s.k };
  } finally { w.free(); }
}

// 싣기: items = [가운데 x, 가운데 z, 바닥 y, 길이, 너비, 높이, 떨어지기 시작하는 때(초)] (m). fixed = 이미 놓인 것. 기록: 물건마다 [x,y,z, qx,qy,qz,qw]
export function simPack(R, items, fixed, size) {
  const dt = 1 / 120, w = world(R, V(0, -9.80665, 0), dt), bs = [], [L, W] = size, F = 1.1;
  try {
    const wall = (hx, hy, hz, x, y, z) => w.createCollider(R.ColliderDesc.cuboid(hx, hy, hz).setTranslation(x, y, z).setFriction(0.3).setRestitution(0));
    wall(L, 0.5, W * 2, L / 2, -0.5, W / 2); wall(0.1, 6, W, -0.1, 6, W / 2); wall(L, 6, 0.1, L / 2, 6, -0.1); wall(L, 6, 0.1, L / 2, 6, W + 0.1);
    for (const q of fixed) wall((q[3] / 2) * 0.985, q[5] / 2, (q[4] / 2) * 0.985, q[0], q[2] + q[5] / 2, q[1]);
    const top = (q) => q[2] + q[5] / 2 + F + (q[2] > 0 ? 0.25 : 0), drop = (q) => { // 떨어질 차례가 되면 그때 세계에 넣는다(기다리는 상자끼리 부딪치지 않게)
      const b = w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(q[0], top(q), q[1]).enabledTranslations(false, true, false).enabledRotations(false, false, false)); // 틈이 좁아 옆으로 밀리지 않게 위아래로만
      w.createCollider(R.ColliderDesc.cuboid((q[3] / 2) * 0.985, q[5] / 2, (q[4] / 2) * 0.985).setFriction(0.5).setRestitution(0.18).setDensity(300), b); return b;
    };
    const n = Math.round((Math.max(0, ...items.map((q) => q[6])) + 1.4) / dt / 2) * 2, d = [];
    for (let i = 0; i <= n; i++) {
      items.forEach((q, j) => { if (!bs[j] && i >= Math.round(q[6] / dt)) bs[j] = drop(q); });
      if (i % 2 === 0) items.forEach((q, j) => { if (!bs[j]) { d.push(q[0], top(q), q[1], 0, 0, 0, 1); return; } const t = bs[j].translation(), r = bs[j].rotation(); d.push(t.x, t.y, t.z, r.x, r.y, r.z, r.w); });
      w.step();
    }
    let err = 0; items.forEach((q, i) => { const t = bs[i].translation(); err = Math.max(err, Math.hypot(t.x - q[0], t.y - q[2] - q[5] / 2, t.z - q[1]) / Math.min(q[3], q[4], q[5])); });
    return { data: new Float32Array(d), step: dt * 2, n: n / 2, err, ok: err <= TOL };
  } finally { w.free(); }
}
