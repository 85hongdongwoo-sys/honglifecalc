// 움직이는 3D 8종의 계산식 — 쪽 계산기의 식 그대로(화면에 보이는 숫자는 모두 여기서). 화면·물리 엔진과 따로 두어 시험하기 쉽게.
export const G = 9.80665, SYN = 29.530588853;
const RAD = Math.PI / 180;
const fin = (...a) => a.every((x) => Number.isFinite(x));

// 1. 팔레트 → 컨테이너. 쪽 계산기와 같은 순서로 배치를 견주고, 가장 많이 들어가는 배치의 자리도 돌려준다(최대 cap 개까지만)
export const BOXES = { '5898x2352': [5898, 2352], '12032x2352': [12032, 2352] };
export function pack({ a, b, L, W }, cap = 1500) {
  if (!fin(a, b, L, W) || !(a >= 50 && b >= 50)) return null;
  const f = (x, y) => Math.floor(L / x) * Math.floor(W / y), len = f(a, b), cross = f(b, a);
  let best = Math.max(len, cross), pick = len >= cross ? ['x', a, b, Math.floor(L / a)] : ['x', b, a, Math.floor(L / b)];
  // 아주 작은 값에서는 쪽 계산기처럼 모든 칸을 훑으면 느려서 건너뛴다(그림에 다 그릴 수도 없음)
  for (const [p, q] of [[a, b], [b, a]]) {
    for (let i = 1; i * p <= L; i++) { const c = Math.floor(W / q) * i + Math.floor((L - i * p) / q) * Math.floor(W / p); if (c > best) { best = c; pick = ['x', p, q, i]; } }
    for (let j = 1; j * p <= W; j++) { const c = Math.floor(L / q) * j + Math.floor((W - j * p) / q) * Math.floor(L / p); if (c > best) { best = c; pick = ['y', p, q, j]; } }
  }
  const [ax, p, q, n] = pick, at = []; // 자리: [x, y, 길이 방향 크기, 너비 방향 크기, 돌렸는지]
  const put = (x0, y0, w, h, nx, ny) => { const t = w === a && h === b ? 0 : 1; for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) { if (at.length >= cap) return; at.push([x0 + i * w, y0 + j * h, w, h, t]); } };
  if (ax === 'x') { put(0, 0, p, q, n, Math.floor(W / q)); put(n * p, 0, q, p, Math.floor((L - n * p) / q), Math.floor(W / p)); }
  else { put(0, 0, q, p, Math.floor(L / q), n); put(0, n * p, p, q, Math.floor(L / p), Math.floor((W - n * p) / q)); }
  return { best, len, cross, dbl: best * 2, at, L, W };
}

// 2. 던지기
export function projectile({ v, th, h0, gg }) {
  if (!fin(v, th, h0, gg) || gg <= 0) return null;
  const vx = v * Math.cos(th * RAD), vy = v * Math.sin(th * RAD), d = vy * vy + 2 * gg * h0;
  if (d < 0 || h0 < 0) return null;
  const tf = (vy + Math.sqrt(d)) / gg;
  return { vx, vy, tf, range: vx * tf, hmax: h0 + (vy * vy) / (2 * gg), impact: Math.hypot(vx, vy - gg * tf), at: (t) => [vx * t, h0 + vy * t - (gg * t * t) / 2] };
}

// 3. 빗면·마찰 (RAMP = 화면 속 빗면 길이 m)
export const RAMP = 5;
export function incline({ m, mu, th }) {
  if (!fin(m, mu, th) || th < 0 || th >= 90 || mu < 0 || m <= 0) return null;
  const s = Math.sin(th * RAD), c = Math.cos(th * RAD), acc = Math.max(0, G * (s - mu * c));
  return { acc, along: m * G * s, normal: m * G * c, friction: mu * m * G * c, up: m * G * (s + mu * c), repose: Math.atan(mu) / RAD, tan: Math.tan(th * RAD), slides: acc > 1e-9, t: acc > 1e-9 ? Math.sqrt((2 * RAMP) / acc) : Infinity, vEnd: Math.sqrt(2 * acc * RAMP) };
}

// 4. 충돌
export function collision({ m1, u1, m2, u2, e }) {
  if (!fin(m1, u1, m2, u2, e) || m1 <= 0 || m2 <= 0) return null;
  const M = m1 + m2;
  return { v1: (m1 * u1 + m2 * u2 - m2 * e * (u1 - u2)) / M, v2: (m1 * u1 + m2 * u2 + m1 * e * (u1 - u2)) / M, lost: ((0.5 * m1 * m2) / M) * (1 - e * e) * (u1 - u2) ** 2, meet: u1 !== u2 };
}

// 5. 진자·용수철
export function pendulum({ l, th, gg }) {
  if (!fin(l, th, gg) || l <= 0 || gg <= 0) return null;
  const T0 = 2 * Math.PI * Math.sqrt(l / gg), a = th * RAD;
  return { T0, T: T0 * (1 + (a * a) / 16 + (11 * a ** 4) / 3072), f: 1 / T0 };
}
// 진자가 흔들리는 모양 한 바퀴(실제 운동 방정식을 풀어 얻음). 가로축은 한 주기 = 1 로 두어, 주기는 언제나 쪽 계산기 값에 맞는다
export function swing(th, N = 256) {
  const a0 = Math.max(-175, Math.min(175, th)) * RAD, out = new Float32Array(N + 1);
  if (Math.abs(a0) < 1e-9) return out;
  const h = 1e-3, f = (x) => -Math.sin(x), q = [a0]; let x = a0, w = 0; // 4분의 1 주기: 놓은 곳 → 가운데
  while (x * a0 > 0 && q.length < 40000) {
    const k1 = f(x), k2 = f(x + (h / 2) * w), k3 = f(x + (h / 2) * w + (h * h * k1) / 4), k4 = f(x + h * w + (h * h * k2) / 2);
    x += h * w + ((h * h) / 6) * (k1 + k2 + k3); w += (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4); q.push(x);
  }
  const n = q.length - 1, end = n - 1 + q[n - 1] / (q[n - 1] - q[n]);
  const at = (u) => { const s = u * end, i = Math.min(n - 1, Math.floor(s)); return q[i] + (q[i + 1] - q[i]) * (s - i); };
  for (let i = 0; i <= N; i++) { const u = (i / N) * 4; out[i] = u <= 1 ? at(u) : u <= 2 ? -at(2 - u) : u <= 3 ? -at(u - 2) : at(4 - u); }
  return out;
}
export function spring({ k, x, m }) {
  if (!fin(k, x, m) || k <= 0 || m <= 0) return null;
  return { F: k * x, E: 0.5 * k * x * x, T: 2 * Math.PI * Math.sqrt(m / k), f: (1 / (2 * Math.PI)) * Math.sqrt(k / m) };
}

// 6. 부력
export function buoyancy({ V, rho, m }) {
  if (!fin(V, rho, m) || V <= 0 || rho <= 0 || m < 0) return null;
  const full = (rho * V) / 1000;
  return { Fb: full * G, net: full * G - m * G, floats: full >= m, frac: Math.min(1, m / full), ratio: m / full };
}
// 물에 떨어뜨린 네모의 움직임(한 변 = 1, 잠긴 깊이 d). 물의 저항으로 잦아들어 마지막 잠긴 깊이는 공식 값과 같다
export function bob({ ratio, floor = 2.2, from = -0.5, T = 9, dt = 1 / 120 }) {
  const n = Math.round(T / dt), out = new Float32Array(n + 1); let d = from, w = 0;
  for (let i = 0; i <= n; i++) {
    out[i] = d;
    const s = Math.max(0, Math.min(1, d)), am = 0.5 * s, wet = s > 0 ? 1 : 0;
    const acc = (6 * (ratio - s)) / (ratio + am + 0.05) - (wet * (2.2 * w + 1.6 * w * Math.abs(w)) * (0.3 + s)) / (ratio + am + 0.05);
    w += acc * dt; d += w * dt;
    if (d > floor) { d = floor; w = -w * 0.15; }
  }
  if (ratio <= 1) for (let i = 0, k0 = Math.round(n * 0.7); i <= n - k0; i++) { const u = i / (n - k0); out[k0 + i] += (ratio - out[k0 + i]) * u * u * (3 - 2 * u); } // 끝은 꼭 공식 값
  return { dt, data: out, end: out[n] };
}

// 7. 계단·지붕
export function stair({ H, tgo, mx }) {
  if (!fin(H, tgo, mx) || H <= 0 || tgo <= 0 || mx <= 0) return null;
  const nr = Math.ceil(H / mx);
  return { nr, riser: H / nr, run: (nr - 1) * tgo, pitch: Math.atan(H / nr / tgo) / RAD, comfort: (2 * H) / nr + tgo };
}
export function roof({ fp, fw, pt, ov }) {
  if (!fin(fp, fw, pt, ov) || fp <= 0 || fw <= 0 || pt < 0 || pt >= 89 || ov < 0) return null;
  const c = Math.cos(pt * RAD);
  return { area: ((fp + 2 * ov) * (fw + 2 * ov)) / c, rise12: Math.tan(pt * RAD) * 12, rafter: (fw / 2 + ov) / c, ridge: (fw / 2) * Math.tan(pt * RAD) };
}

// 원기둥 (쪽 계산기와 같은 식)
export function cylinder({ r, h }) {
  if (!fin(r, h) || r <= 0 || h <= 0) return null;
  return { V: Math.PI * r * r * h, side: 2 * Math.PI * r * h, total: 2 * Math.PI * r * (r + h), w: 2 * Math.PI * r };
}
export function cone({ r, r2, h }) {
  if (!fin(r, r2, h) || r < 0 || r2 < 0 || r + r2 <= 0 || h <= 0) return null;
  const L = Math.hypot(h, r - r2), side = Math.PI * (r + r2) * L;
  return { V: (Math.PI * h * (r * r + r * r2 + r2 * r2)) / 3, L, side, total: side + Math.PI * (r * r + r2 * r2) };
}
export function sphere({ r }) { return fin(r) && r > 0 ? { V: (4 / 3) * Math.PI * r ** 3, total: 4 * Math.PI * r * r, disc: Math.PI * r * r } : null; }
export function pyramid({ a, b, h }) {
  if (!fin(a, b, h) || a <= 0 || b <= 0 || h <= 0) return null;
  const sa = Math.hypot(h, b / 2), sb = Math.hypot(h, a / 2);
  return { V: (a * b * h) / 3, total: a * b + a * sa + b * sb, base: a * b, sa, sb };
}
export function torus({ R, r }) { return fin(R, r) && R > 0 && r > 0 ? { V: 2 * Math.PI ** 2 * R * r * r, total: 4 * Math.PI ** 2 * R * r, len: 2 * Math.PI * R, cut: Math.PI * r * r } : null; }
// 나선 계단: 단 높이는 241.3 mm(IRC) 이하가 되게 나눔, 보행선은 기둥에서 304.8 mm
export function spiral({ fh, sd, cd, ang, tt }) {
  if (!fin(fh, sd, cd, ang, tt) || fh <= 0 || sd <= 0 || ang <= 0 || ang > 45 || cd < 0 || tt < 0 || cd >= sd) return null;
  const nr = Math.ceil(fh / 241.3 - 1e-9), rs = fh / nr;
  return { nr, rs, turn: (nr - 1) * ang, tread: ((cd / 2 + 304.8) * ang * Math.PI) / 180, width: (sd - cd) / 2, head: (360 / ang) * rs - tt };
}

// 8. 달 모양·정지궤도
export function moon({ y, mo, dd, add = 0 }) {
  if (!fin(y, mo, dd)) return null;
  let Y0 = y, M0 = mo; if (M0 <= 2) { Y0--; M0 += 12; }
  const A0 = Math.floor(Y0 / 100), B0 = 2 - A0 + Math.floor(A0 / 4), JD = Math.floor(365.25 * (Y0 + 4716)) + Math.floor(30.6001 * (M0 + 1)) + dd + B0 - 1524.5 + add;
  const age = (((JD - 2451550.26) % SYN) + SYN) % SYN;
  return { age, lit: ((1 - Math.cos((2 * Math.PI * age) / SYN)) / 2) * 100, phase: phaseOf(age) };
}
export const phaseOf = (age) => { const c = [1.85, 5.54, 9.23, 12.92, 16.61, 20.3, 23.99, 27.68], i = c.findIndex((x) => age < x); return i < 0 ? 0 : i; };
export function geo({ M, T, R }) {
  if (!fin(M, T, R) || M <= 0 || T <= 0 || R <= 0) return null;
  const r0 = Math.cbrt((6.6743e-11 * M * (T * 3600) ** 2) / (4 * Math.PI ** 2));
  return { r: r0 / 1000, alt: r0 / 1000 - R, speed: (2 * Math.PI * r0) / (T * 3600) / 1000 };
}

// 보기 좋은 빠르기: 실제 dur 초가 화면에서 lo~hi 초가 되게 하는 배수(1 = 실제 빠르기, 2 = 2배 빠르게, 0.5 = 2배 느리게)
export function rate(dur, lo, hi) {
  if (!(dur > 0) || !isFinite(dur)) return 1;
  if (dur >= lo && dur <= hi) return 1;
  const up = dur > hi, need = up ? dur / hi : lo / dur;
  let p = 10 ** Math.floor(Math.log10(need)), k = [1, 2, 5, 10].map((x) => x * p).find((x) => x >= need * 0.999);
  return up ? k : 1 / k;
}
