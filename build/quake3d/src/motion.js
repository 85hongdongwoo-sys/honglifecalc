// 어려운 공식 움직이는 그래프 — manim-web(MIT) 으로 화면에서 바로 그린다. motion-btn.js 가 자리가 보일 때 불러온다 (2026-12-27)
// 색(사물·배경)은 3D 와 같은 저장 자리, 막대를 끌면 위 계산 칸의 값도 같이 바뀐다. 식은 쪽 계산기와 같다
import { Scene, VMobject, Text, UpdateFromAlphaFunc } from 'manim-web';
import { lum, esc, col, palette } from './pal.js';
const DEF = { lens: '#9a8cf0', wave: '#7cc7f2', exp: '#4fc9b4', tri: '#f08bb4', beam: '#a8d86a' }, ID = { lens: 'dob', wave: 'lam', exp: 'r', tri: 'c', beam: 'P' }, still = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const lin = (x) => x, R = Array.from;

/* 종류마다: range(막대 끝값) · calc(값, 못 그리면 null) · make(그리기 함수) · rows(숫자) · loop */
const K = {
  lens: {
    range: (v) => [Math.abs(v.f) * 0.2, Math.max(Math.abs(v.f) * 5, v.dob)],
    calc: (v) => { if (![v.f, v.dob, v.ho].every(isFinite) || !v.f || v.dob <= 0 || !v.ho) return null; const flat = Math.abs(v.dob - v.f) < 1e-9 * v.f, di = flat ? Infinity : 1 / (1 / v.f - 1 / v.dob); return { ...v, flat, di, hi: flat ? 0 : (-di / v.dob) * v.ho }; },
    make(S, d, t) {
      const far = Math.max(d.dob, Math.abs(d.f) * 1.3, Math.min(Math.abs(d.di), Math.abs(d.f) * 5)), X = (S.W / 2 - 0.7) / far, seen = !d.flat && Math.abs(d.di) * X < S.W / 2, Y = Math.min(2.7 / Math.abs(d.ho), 3.2 / Math.max(Math.abs(d.ho), seen ? Math.abs(d.hi) : 0)), near = (x) => Math.abs(Math.abs(x) - Math.abs(d.f) * X) < 1.1;
      S.line([[-S.W / 2, 0], [S.W / 2, 0]], S.ink, 2, 0.5); S.line(R({ length: 41 }, (_, i) => [0.26 * Math.sin((i * Math.PI) / 20) * (d.f > 0 ? 1 : 0.45), 3.4 * Math.cos((i * Math.PI) / 20)]), S.ink, 3);
      for (const s of [-1, 1]) { const x = s * Math.abs(d.f) * X; S.line([[x, -0.14], [x, 0.14]], S.ink, 3); S.text('F', [x, -0.5]); }
      const ob = S.arrow(S.a, 6), im = S.arrow(S.b, 6), r1 = S.path(S.ink, 2.4), r2 = S.path(S.ink, 2.4), b1 = S.path(S.ink, 2, 0.4), b2 = S.path(S.ink, 2, 0.4), lo = S.text(t[1], [0, 0], S.a), li = S.text(t[2], [0, 0], S.b), E = S.W / 2;
      return (u) => {
        const q = [-d.dob * X, d.ho * Y], m1 = -q[1] / (d.f * X), m2 = q[1] / q[0]; // 렌즈 뒤 두 빛의 기울기
        ob([q[0], 0], q); lo.moveTo([Math.max(-S.W / 2 + 0.75, q[0]), (q[1] > 0 ? -1 : 1) * (near(q[0]) ? 0.98 : 0.45), 0]);
        const L = Math.abs(q[0]) + E, s = L * u, x1 = q[0] + s; r1(x1 <= 0 ? [q, [x1, q[1]]] : [q, [0, q[1]], [x1, q[1] + m1 * x1]]); r2([q, [x1, m2 * x1]]);
        const done = u >= 0.999 && !d.flat, ix = d.di * X, iy = d.hi * Y, on = done && Math.abs(ix) < E; im(on ? [ix, 0] : [0, 0], on ? [ix, iy] : [0, 0]); li.moveTo(on ? [Math.min(S.W / 2 - 0.75, Math.max(-S.W / 2 + 0.75, ix)), iy > 0 ? (near(ix) || Math.abs(ix - q[0]) < 1.6 ? -1.5 : -0.45) : 0.45, 0] : [0, 99, 0]);
        const v = done && d.di < 0; b1(v ? [[0, q[1]], [ix, iy]] : [[0, 0], [0, 0]]); b2(v ? [q, [ix, iy]] : [[0, 0], [0, 0]]);
      };
    }, dur: 2.6,
    head: (d, t, n) => (d.flat ? t[7] : d.di > 0 ? t[5] : t[6]), rows: (d, t, n) => (d.flat ? [] : [[t[3], n(d.di) + ' cm'], [t[4], n(d.hi) + ' cm'], ...(Math.abs(d.di) > Math.max(d.dob, Math.abs(d.f) * 5) ? [['', t[8]]] : [])]),
  },
  wave: {
    range: (v) => [v.lam0 * 0.25, v.lam0 * 3], calc: (v) => ([v.am, v.lam, v.fr, v.ph].every(isFinite) && v.am > 0 && v.lam > 0 && v.fr > 0 ? { ...v, lam0: v.lam } : null),
    make(S, d, t, k0) {
      const span = 3 * (k0 || d.lam), X = (S.W - 1) / span, x0 = -S.W / 2 + 0.5, A = 2.1, s = d.dr ? 1 : -1, y = (x, ph) => A * Math.sin((2 * Math.PI * x) / d.lam + s * ph + d.ph), N = Math.min(360, Math.max(120, Math.round((span / d.lam) * 40)));
      S.line([[x0, 0], [x0 + S.W - 1, 0]], S.ink, 2, 0.5); if (d.lam <= span) { const a = x0, b = x0 + d.lam * X; S.line([[a, -2.9], [b, -2.9]], S.ink, 2); S.line([[a, -3.05], [a, -2.75]], S.ink, 2); S.line([[b, -3.05], [b, -2.75]], S.ink, 2); S.text(t[4], [Math.max(a + 1.1, (a + b) / 2), -3.4]); }
      const w = S.path(S.a, 5), dot = S.path(S.b, 5), px = span / 2;
      return (u) => { const p = u * 4 * Math.PI; w(R({ length: N + 1 }, (_, i) => [x0 + (i / N) * (S.W - 1), y((i / N) * span, p)])); dot(S.ring([x0 + px * X, y(px, p)], 0.16)); };
    }, dur: 5, loop: 1,
    head: (d, t) => t[3], rows: (d, t, n) => [[t[1], n(d.fr * d.lam) + ' m/s'], [t[2], n(1 / d.fr) + ' s']],
  },
  exp: {
    range: (v) => [Math.min(-30, v.r), Math.max(50, v.r)], calc: (v) => { if (![v.x0, v.r, v.t].every(isFinite) || !v.x0 || v.t <= 0 || !v.r || (!v.md && v.r <= -100)) return null; const k = v.md ? v.r / 100 : Math.log(1 + v.r / 100), end = v.x0 * Math.exp(k * v.t); return isFinite(end) ? { ...v, k, end, T: Math.LN2 / Math.abs(k) } : null; },
    make(S, d, t) {
      const x0 = -S.W / 2 + 0.6, L = S.W - 1.5, y0 = -2.8, far = Math.max(d.t, Math.min(3 * d.T, 12 * d.t)), top = Math.max(1, Math.exp(d.k * far)), Y = 5.4 / top, f = (s) => [x0 + (s / far) * L, y0 + Math.exp(d.k * s) * Y];
      S.line([[x0, 3.2], [x0, y0], [x0 + L + 0.4, y0]], S.ink, 2, 0.7); S.text('0', [x0, y0 - 0.45]); S.text(S.n(+far.toPrecision(3)), [x0 + L, y0 - 0.45]);
      const m = Math.floor(far / d.T + 1e-9); if (m <= 8) for (let i = 1; i <= m; i++) { const p = f(i * d.T); S.line([[p[0], y0], p], S.ink, 2, 0.35); S.line(S.ring(p, 0.11), S.b, 4); S.text(d.k > 0 ? '×' + 2 ** i : '1/' + 2 ** i, [Math.min(S.W / 2 - 0.55, Math.max(x0 + 0.55, p[0] - (d.k > 0 ? 0.5 : -0.55))), p[1] + 0.4], S.b); }
      const me = f(d.t); S.line([[me[0], y0], me], S.ink, 2, 0.6); if (far > d.t * 1.12 && d.t > far * 0.06) S.text(S.n(d.t), [me[0], y0 - 0.45]); const c = S.path(S.a, 6), dot = S.path(S.ink, 5);
      return (u) => { const s = Math.max(0.004, u) * far; c(R({ length: 91 }, (_, i) => f((s * i) / 90))); dot(S.ring(f(Math.min(s, d.t)), 0.13)); };
    }, dur: 3,
    head: (d, t, n) => t[d.t === 1 ? 6 : 1].replace('{n}', n(d.t)) + ': ' + n(d.end), rows: (d, t, n) => [[t[d.k > 0 ? 2 : 3], n(d.T) + ' ' + t[n(d.T) === '1' ? 7 : 4]]],
  },
  tri: {
    range: (v) => [Math.abs(v.a - v.b) + (v.a + v.b) * 0.02, (v.a + v.b) * 0.99], calc: (v) => { const { a, b, c } = v; if (!(a > 0 && b > 0 && c > 0) || a + b <= c || a + c <= b || b + c <= a) return null; const s = (a + b + c) / 2, g = (x, y, z) => (Math.acos((y * y + z * z - x * x) / (2 * y * z)) * 180) / Math.PI, A = g(a, b, c), B = g(b, a, c); return { ...v, area: Math.sqrt(s * (s - a) * (s - b) * (s - c)), A, B, C: 180 - A - B }; },
    make(S, d) {
      const cx = (d.b * d.b + d.c * d.c - d.a * d.a) / (2 * d.c), cy = (2 * d.area) / d.c, x0 = Math.min(0, cx), x1 = Math.max(d.c, cx), k = Math.min((S.W - 3) / (x1 - x0), 5 / cy), f = ([x, y]) => [(x - (x0 + x1) / 2) * k, (y - cy / 2) * k], P = [f([0, 0]), f([d.c, 0]), f([cx, cy])], m = [(P[0][0] + P[1][0] + P[2][0]) / 3, (P[0][1] + P[1][1] + P[2][1]) / 3];
      const out = (p, r) => { const x = p[0] - m[0], y = p[1] - m[1], h = Math.hypot(x, y) || 1; return [p[0] + (x / h) * r, p[1] + (y / h) * r]; }, mid = (p, q) => [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], nor = (p, q) => { const c = mid(p, q), h = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; let x = (q[1] - p[1]) / h, y = -(q[0] - p[0]) / h; if ((c[0] - m[0]) * x + (c[1] - m[1]) * y < 0) { x = -x; y = -y; } return [c[0] + x * 0.42, c[1] + y * 0.42]; };
      const E = [[P[1], P[2]], [P[2], P[0]], [P[0], P[1]]].map((e, i) => S.path([S.a, S.b, S.ink][i], 6)), go = [[P[1], P[2]], [P[2], P[0]], [P[0], P[1]]];
      S.text('A', out(P[0], 0.42)); S.text('B', out(P[1], 0.42)); S.text('C', out(P[2], 0.42)); S.text('a', nor(P[1], P[2]), S.a); S.text('b', nor(P[2], P[0]), S.b); S.text('c', nor(P[0], P[1]));
      const D = Math.PI / 180, arc = P.map(() => S.path(S.ink, 2.5, 0.8)), ang = P.map((p, i) => { const q = P[(i + 1) % 3], r = P[(i + 2) % 3]; let a = Math.atan2(q[1] - p[1], q[0] - p[0]), b = Math.atan2(r[1] - p[1], r[0] - p[0]), w = b - a; while (w > Math.PI) w -= 2 * Math.PI; while (w < -Math.PI) w += 2 * Math.PI; const h = Math.min(0.6, Math.hypot(q[0] - p[0], q[1] - p[1]) * 0.3, Math.hypot(r[0] - p[0], r[1] - p[1]) * 0.3); return R({ length: 17 }, (_, j) => [p[0] + h * Math.cos(a + (w * j) / 16), p[1] + h * Math.sin(a + (w * j) / 16)]); });
      return (u) => { go.forEach(([p, q], i) => { const s = Math.max(0.001, Math.min(1, u * 3.6 - i)); E[i]([p, [p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * s]]); }); const s = Math.max(0, u * 6 - 5); ang.forEach((g, i) => { const n = Math.max(2, Math.round(17 * s)); arc[i](s > 0 ? g.slice(0, n) : [g[0], g[0]]); }); };
    }, dur: 2.4,
    head: (d, t, n) => t[1] + ' ' + n(d.area), rows: (d, t, n) => [[t[2], [d.A, d.B, d.C].map((x) => n(x) + '°').join(', ')]],
  },
  beam: {
    range: (v) => [v.P < 0 ? -v.P0 * 2 : 0, v.P0 * 2], calc: (v) => { if (![v.ty, v.P, v.Lb, v.E, v.I].every(isFinite) || v.Lb <= 0 || v.E <= 0 || v.I <= 0) return null; const EI = v.E * v.I * 10, p = v.P * 1000, L = v.Lb; return { ...v, P0: Math.abs(v.P) || 1, dm: [(p * L ** 3) / (48 * EI), (5 * p * L ** 4) / (384 * EI), (p * L ** 3) / (3 * EI), (p * L ** 4) / (8 * EI)][v.ty] }; },
    // 모양 함수(끝값 1): 가운데 하중·고른 하중·캔틸레버 끝 하중·캔틸레버 고른 하중
    make(S, d, t, k0) {
      const L = S.W - 2.2, x0 = -L / 2, y0 = 1, can = d.ty > 1, sh = [(x) => { const q = x > 0.5 ? 1 - x : x; return 3 * q - 4 * q ** 3; }, (x) => (16 / 5) * (x - 2 * x ** 3 + x ** 4), (x) => (3 * x * x - x ** 3) / 2, (x) => (6 * x * x - 4 * x ** 3 + x ** 4) / 3][d.ty], big = d.P ? (1.5 * d.P) / Math.abs(k0 || d.P0) : 0;
      if (can) { S.line([[x0, y0 - 1.3], [x0, y0 + 1.3]], S.ink, 6); for (let i = 0; i < 6; i++) S.line([[x0, y0 - 1.1 + i * 0.44], [x0 - 0.35, y0 - 1.4 + i * 0.44]], S.ink, 2, 0.6); } else for (const x of [x0, -x0]) S.line([[x, y0 - 0.2], [x - 0.35, y0 - 0.8], [x + 0.35, y0 - 0.8], [x, y0 - 0.2]], S.ink, 3);
      S.line([[x0, y0], [-x0, y0]], S.ink, 2, 0.35); const u1 = S.path(S.a, 7), u2 = S.path(S.a, 7), ends = S.path(S.a, 5), at = d.ty === 0 ? [0.5] : d.ty === 2 ? [1] : [0.1, 0.3, 0.5, 0.7, 0.9], ar = at.map(() => S.arrow(S.b, 4)), end = can ? 1 : 0.5, gap = S.path(S.ink, 2, 0.8), lb = S.text(S.n(d.dm * 1000) + ' mm', [0, -2.6]);
      return (u) => { const g = (x) => y0 - big * u * sh(x), line = (o) => R({ length: 61 }, (_, i) => [x0 + (L * i) / 60, g(i / 60) + o]); u1(line(0.16)); u2(line(-0.16)); ends([[-x0, g(1) + 0.16], [-x0, g(1) - 0.16]]); at.forEach((x, i) => ar[i]([x0 + L * x, g(x) + (d.P < 0 ? -1.4 : d.P ? 1.4 : 0.2)], [x0 + L * x, g(x) + (d.P < 0 ? -0.2 : 0.2)])); const x = x0 + L * end; gap([[x, y0], [x, g(end)]]); lb.moveTo([Math.min(x, S.W / 2 - 1.4), g(end) + (d.P < 0 ? 0.75 : -0.75), 0]); };
    }, dur: 1.8,
    head: (d, t, n) => t[1] + ' ' + n(d.dm * 1000) + ' mm', rows: (d, t) => (d.P ? [['', t[Math.abs(d.dm) * 4 > d.Lb ? 3 : 2]]] : []),
  },
};

export function mount(kind, box, o) {
  const t = o.t, w = o.w, q = (s) => box.querySelector(s), k = K[kind], fm = (x) => new Intl.NumberFormat(o.loc, Math.abs(x) >= 1e7 || (x && Math.abs(x) < 1e-3) ? { notation: 'scientific', maximumFractionDigits: 2 } : { maximumSignificantDigits: Math.abs(x) >= 1000 ? 7 : 4 }).format(x);
  box.innerHTML = '<div class="mv-top"><p class="mv-big"></p><span class="mv-ctl"><button type="button" data-k aria-expanded="false">' + esc(t.color) + '</button><button type="button" data-p>' + esc(t.again) + '</button></span></div><div class="mv-ch" role="img"></div><div class="mv-bar"><div class="mv-pal" hidden></div><label class="mv-sl"><span>' + esc(w[0]) + '</span><input type="range" min="0" max="200" step="1"><span class="mv-val"></span></label><div class="mv-rd"></div></div>';
  const el = q('.mv-ch'), rg = q('input[type=range]'), ot = q('.mv-val'), hd = q('.mv-big'); let sc = null, draw = null, d = null, tok = 0, lo = 0, hi = 1, base = null, mine = false, seen = true, dead = false, tm = 0, last = '', rt = 0;
  const put = () => { if (!d) return; rg.value = Math.round(((d[ID[kind]] - lo) / (hi - lo)) * 200); ot.textContent = fm(d[ID[kind]]); };
  // 장면 새로 그리기: 색·크기·값이 바뀔 때
  function scene(anim) {
    const my = ++tok, bg = col.b || '#000000', lt = lum(bg) > 140, ink = lt ? '#17161c' : '#ffffff', a = col.o || DEF[kind], b0 = ({ lens: '#f08bb4', wave: '#f3b6cf', exp: '#a99ff8', tri: '#7cc7f2', beam: '#7cc7f2' })[kind], b = lt ? { '#f08bb4': '#b83a72', '#f3b6cf': '#b83a72', '#a99ff8': '#5f55c9', '#7cc7f2': '#2f6fb0' }[b0] : b0;
    box.style.background = bg; box.style.color = ink; hd.style.setProperty('color', ink, 'important');
    const W = el.clientWidth, H = el.clientHeight, FH = 8, FW = (FH * W) / H; if (!W) return;
    if (sc && sc.hlbg !== bg) { sc.dispose(); el.innerHTML = ''; sc = null; } if (!sc) { sc = new Scene(el, { width: W, height: H, frameHeight: FH, frameWidth: FW, backgroundColor: bg, autoResize: false }); sc.hlbg = bg; }
    hd.textContent = d ? k.head(d, w, fm) : t.bad; el.setAttribute('aria-label', hd.textContent); q('.mv-rd').innerHTML = d ? k.rows(d, w, fm).map(([x, y]) => '<span>' + esc(x) + ' <b>' + esc(y) + '</b></span>').join('') : ''; rg.disabled = !d;
    const old = [...sc.mobjects]; sc.clear(); old.forEach((m) => { try { m.dispose(); } catch (e) {} }); draw = null; if (!d) return;
    const path = (c, sw, op = 1) => { const m = new VMobject(); m.setColor(c); m.setStrokeWidth(sw); m.setStrokeOpacity(op); m.setFillOpacity(0); let on = false; return (p) => { m.setPointsAsCorners(p.map(([x, y]) => [x, y, 0])); if (!on) { on = true; sc.add(m); } }; };
    const S = { W: FW, ink, a, b, n: fm, path, line: (p, c, sw, op) => path(c, sw, op)(p), ring: (c, r) => R({ length: 19 }, (_, i) => [c[0] + r * Math.cos((i * Math.PI) / 9), c[1] + r * Math.sin((i * Math.PI) / 9)]),
      text: (x, at, c) => { const m = new Text({ text: x, fontSize: W < 480 ? 34 : 30, color: c && Math.abs(lum(bg) - lum(c)) > 90 ? c : ink, fontFamily: 'system-ui, sans-serif' }); m.moveTo([at[0], at[1], 0]); sc.add(m); return m; },
      arrow: (c, sw) => { const s = path(c, sw), h = path(c, sw); return (p, z) => { const x = z[0] - p[0], y = z[1] - p[1], l = Math.hypot(x, y); s([p, z]); const g = Math.min(0.28, l * 0.4), ux = l ? x / l : 0, uy = l ? y / l : 0; h([[z[0] - ux * g + uy * g * 0.7, z[1] - uy * g - ux * g * 0.7], z, [z[0] - ux * g - uy * g * 0.7, z[1] - uy * g + ux * g * 0.7]]); }; } };
    draw = k.make(S, d, w, kind === 'wave' ? base : kind === 'beam' ? base : 0); const tick = new VMobject(); sc.add(tick); const full = k.loop ? 0 : 1;
    if (still() || (!anim && !k.loop)) { draw(full); sc.play(new UpdateFromAlphaFunc(tick, () => draw && tok === my && draw(full), { duration: 0.02 })).catch(() => {}); return; }
    draw(0.001); (async () => { do { await sc.play(new UpdateFromAlphaFunc(tick, (_, u) => { if (tok === my && draw) draw(u); }, { duration: k.dur, rateFunc: k.loop ? lin : undefined })); } while (k.loop && tok === my && seen && !dead); })().catch(() => {});
  }
  function load(reset) { const v = o.read(); last = JSON.stringify(v); if (kind === 'wave') v.lam0 = v.lam; if (kind === 'beam') v.P0 = Math.abs(v.P) || 1; d = k.calc(v); if (d && (reset || !base)) { base = d[ID[kind]] || 1; const r = k.range(d); lo = r[0]; hi = Math.max(r[1], lo + 1e-9); } put(); }
  const nice = (x) => +x.toPrecision(Math.abs(x) >= 100 ? 4 : 3);
  rg.addEventListener('input', () => { mine = true; let x = nice(lo + ((hi - lo) * rg.value) / 200); if (kind === 'exp' && !x) x = 0.5; if (kind === 'tri') x = Math.min(hi, Math.max(lo, x)); o.write(ID[kind], x); mine = false; load(false); clearTimeout(tm); tm = setTimeout(() => scene(false), 30); });
  q('[data-p]').addEventListener('click', () => scene(true)); palette(q('.mv-pal'), q('[data-k]'), t, DEF[kind], () => scene(false));
  let ow = el.clientWidth; const ro = new ResizeObserver(() => { if (el.clientWidth === ow) return; ow = el.clientWidth; if (sc) { tok++; sc.dispose(); el.innerHTML = ''; sc = null; } scene(false); }); ro.observe(el);
  const io = new IntersectionObserver((e) => { const was = seen; seen = e[e.length - 1].isIntersecting; if (seen && !was && k.loop) scene(true); }); io.observe(el);
  load(true); scene(true);
  return { refresh() { if (mine) return; clearTimeout(rt); rt = setTimeout(() => { if (JSON.stringify(o.read()) === last) return; load(true); scene(false); }, 150); }, unmount() { dead = true; tok++; clearTimeout(tm); clearTimeout(rt); ro.disconnect(); io.disconnect(); try { sc && sc.dispose(); } catch (e) {} box.innerHTML = ''; }, state: () => d };
}
window.HLMOTION = { mount };
