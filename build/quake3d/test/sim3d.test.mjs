// 움직이는 3D 8종 시험
//   node test/sim3d.test.mjs <사이트 폴더>              : 쪽 계산기의 calc() 를 그대로 꺼내 돌려 3D 식과 견줌 + 물리 엔진 기록과 공식 해의 차이를 잼
//   PW=<playwright 가 있는 폴더> CHROME=<실행 파일> node test/sim3d.test.mjs <사이트 폴더> <단추를 붙인 쪽 폴더> : 위에 더해 실제 창에서 23쪽 확인
import { readFileSync, existsSync, statSync, createReadStream } from 'node:fs';
import { join, dirname, normalize, extname } from 'node:path';
import { fileURLToPath } from 'node:url';
import http from 'node:http';
import { createRequire } from 'node:module';
import * as M from '../src/sim3d-math.js';
import * as S from '../src/sim3d-sim.js';
const here = dirname(fileURLToPath(import.meta.url)), ROOT = process.argv[2] || '/home/claude/_site', PATCHED = process.argv[3];
let ok = 0, bad = 0; const T = (n, c, x = '') => { if (c) ok++; else { bad++; console.log('실패', n, x); } };
const near = (a, b) => (a === b) || Math.abs(a - b) <= 2e-9 * Math.max(1e-12, Math.abs(a), Math.abs(b));
const PG = { pack: 'convert/pallet-container-loading', projectile: 'science/projectile-motion', incline: 'science/inclined-plane', friction: 'science/friction', collision: 'science/elastic-collision', pendulum: 'science/pendulum', spring: 'science/hookes-law-spring', buoyancy: 'science/buoyancy', stair: 'home/stair', roof: 'home/roof-pitch-area', moon: 'science/moon-phase', geo: 'science/geostationary-orbit' };
// 쪽의 calc 를 꺼내 숫자·글자만 돌려받게 함
function pageCalc(lang, k) {
  const f = join(ROOT, lang, PG[k] + '-calculator.html'); if (!existsSync(f)) return null;
  const s = readFileSync(f, 'utf8'), i = s.indexOf('function calc(){'), e = s.indexOf(k === 'pack' ? 'const run=' : 'function hlSteps', i); if (i < 0 || e < 0) throw new Error('calc not found ' + f);
  return new Function('IN', `const $=id=>({value:String(IN[id])}),val=id=>{const v=parseFloat(String(IN[id]));return isFinite(v)?v:NaN},big=(l,v)=>[v],kv=r=>r.map(x=>x[1]),id=x=>x,F={g:id,p:id,s:id};${s.slice(i, e).replace(/return big\(([\s\S]*)\)\+kv\(/g, 'return big($1).concat(kv(').replace(/\]\]\)\s*\}\s*$/, ']]))}')}\nreturn calc()`);
}
let seed = 12345; const rnd = (a, b) => a + (b - a) * ((seed = (seed * 16807) % 2147483647) / 2147483647), ri = (a, b) => Math.round(rnd(a, b));
const CASES = {
  pack: [() => { const c = Math.random() < 0.5 ? '5898x2352' : '12032x2352'; return { a: ri(150, 2500), b: ri(150, 2500), c }; }, (v) => { const [L, W] = v.c.split('x').map(Number), r = M.pack({ a: v.a, b: v.b, L, W }, 5000); T('pack 자리 수', r.at.length === r.best, JSON.stringify(v)); T('pack 겹침 없음', okLayout(r), JSON.stringify(v)); return [r.best, r.len, r.cross, r.best, r.dbl]; }],
  projectile: [() => ({ v: rnd(0, 80), th: rnd(0, 90), h0: rnd(0, 50), gg: rnd(1, 25) }), (v) => { const r = M.projectile(v); return [r.range, r.tf, r.hmax, r.impact]; }],
  incline: [() => ({ m: rnd(0.1, 90), th: rnd(0, 89), mu: rnd(0, 1.4) }), (v) => { const r = M.incline(v); return [r.acc, r.along, r.normal, r.up]; }],
  friction: [() => ({ m: rnd(0.1, 90), th: rnd(0, 89), mu: rnd(0, 1.4) }), (v) => { const r = M.incline(v); return [r.friction, r.normal, r.repose]; }],
  collision: [() => ({ m1: rnd(0.1, 50), u1: rnd(-20, 20), m2: rnd(0.1, 50), u2: rnd(-20, 20), e: rnd(0, 1) }), (v) => { const r = M.collision(v); return [r.v1, r.v2, r.lost]; }],
  pendulum: [() => ({ l: rnd(0.05, 40), th: rnd(1, 90), gg: rnd(1, 25) }), (v) => { const r = M.pendulum(v); return [r.T0, r.T, r.f]; }],
  spring: [() => ({ k: rnd(1, 5000), x: rnd(-1, 1), m: rnd(0.01, 50) }), (v) => { const r = M.spring(v); return [r.F, r.E, r.T, r.f]; }],
  buoyancy: [() => ({ V: rnd(0.1, 500), rho: rnd(600, 2000), m: rnd(0, 800) }), (v, p) => { const r = M.buoyancy(v); return [r.Fb, r.net, r.floats ? (/^(sinks|가라)/.test(p[2]) ? '?' : p[2]) : (/^(yes|뜬|뜸|예)/.test(p[2]) ? '?' : p[2]), r.frac * 100]; }],
  stair: [() => ({ H: ri(200, 6000), tgo: ri(150, 400), mx: ri(100, 250) }), (v) => { const r = M.stair(v); return [r.nr, r.riser, r.run, r.pitch, r.comfort]; }],
  roof: [() => ({ fp: rnd(1, 40), fw: rnd(1, 30), pt: rnd(0, 75), ov: rnd(0, 2) }), (v) => { const r = M.roof(v); return [r.area, r.rise12, r.rafter, r.ridge]; }],
  moon: [() => ({ y: ri(1900, 2100), mo: ri(1, 12), dd: ri(1, 28) }), (v, p, lang) => { const r = M.moon(v); return [r.age, r.lit, TX[lang].phases[r.phase]]; }],
  geo: [() => ({ M: rnd(1e23, 2e27), T: rnd(2, 700), R: rnd(1000, 70000) }), (v) => { const r = M.geo(v); return [r.r, r.alt, r.speed]; }],
};
const { KO, EN } = await import('../src/sim3d-text.js'), TX = { ko: KO, en: EN };
function okLayout(r) { for (const a of r.at) if (a[0] < 0 || a[1] < 0 || a[0] + a[2] > r.L + 1e-6 || a[1] + a[3] > r.W + 1e-6) return false; for (let i = 0; i < r.at.length; i++) for (let j = 0; j < i; j++) { const a = r.at[i], b = r.at[j]; if (a[0] < b[0] + b[2] - 1e-6 && b[0] < a[0] + a[2] - 1e-6 && a[1] < b[1] + b[3] - 1e-6 && b[1] < a[1] + a[3] - 1e-6) return false; } return true; }
for (const lang of ['en', 'ko']) for (const k of Object.keys(PG)) {
  const calc = pageCalc(lang, k); if (!calc) { console.log('쪽 없음', lang, k); continue; }
  for (let i = 0; i < 300; i++) { const v = CASES[k][0](), p = calc(v), q = CASES[k][1](v, p, lang); T(lang + ' ' + k + ' 식', p.length === q.length && p.every((x, j) => (typeof x === 'number' ? near(x, q[j]) : x === q[j])), JSON.stringify([v, p, q])); }
}
console.log('쪽 계산기와 식 견주기까지: 통과 ' + ok + ', 실패 ' + bad);

// 물리 엔진 기록 ↔ 공식 해
const R = (await import('@dimforge/rapier3d-compat')).default; await R.init();
const phys = (name, n, f) => { let mx = 0, fb = 0, none = 0; for (let i = 0; i < n; i++) { const r = f(i); if (!r) { none++; continue; } mx = Math.max(mx, r.err); if (!r.ok) fb++; } console.log(name + ': ' + n + '번, 가장 큰 차이 ' + (mx * 100).toFixed(3) + '%, 5% 넘어 공식으로 돌린 것 ' + fb + ', 처음부터 공식 ' + none); T(name + ' 5% 안', fb <= n * 0.05, fb + '/' + n); };
phys('던지기', 60, () => S.simProjectile(R, CASES.projectile[0]()));
phys('빗면', 60, () => S.simIncline(R, { m: 10, th: rnd(0, 60), mu: rnd(0, 1.2) }));
phys('충돌', 400, () => { const v = CASES.collision[0](), r = S.simCollision(R, v), c = M.collision(v); if (r) { const e = Math.abs((r.vR - r.vL) - v.e * Math.abs(v.u1 - v.u2)) / Math.abs(v.u1 - v.u2); T('반발계수 e', e < 0.05, JSON.stringify([v, e])); void c; } return r; });
phys('싣기', 30, () => { const a = ri(600, 1500), b = ri(600, 1500), p = M.pack({ a, b, L: 5898, W: 2352 }), it = []; for (let k = 0; k < 2; k++) for (const q of p.at) it.push([(q[0] + q[2] / 2) / 1000, (q[1] + q[3] / 2) / 1000, k * 1.1, q[2] / 1000, q[3] / 1000, 1.1, 0]); it.sort((x, y) => x[0] - y[0] || x[2] - y[2] || x[1] - y[1]); const cut = Math.max(0, it.length - 24), dy = it.slice(cut); dy.forEach((q, i) => { q[6] = i * 0.13; }); return S.simPack(R, dy, it.slice(0, cut), [5.898, 2.352]); });
// 진자: 모양은 운동 방정식, 주기는 쪽 값. 작은 진폭이면 cos 과 같아야 함
{ const s = M.swing(5); let e = 0; for (let i = 0; i <= 256; i++) e = Math.max(e, Math.abs(s[i] - (5 * Math.PI / 180) * Math.cos((i / 128) * Math.PI))); T('진자 작은 진폭', e < 1e-3, e); const b = M.swing(90); T('진자 90° 양 끝', Math.abs(b[0] - b[256]) < 1e-3 && Math.abs(b[128] + b[0]) < 1e-3); }
for (const q of [0.02, 0.3, 0.8, 1, 1.0001, 1.5, 4]) { const b = M.bob({ ratio: q }); T('부력 끝 자리 ' + q, q <= 1 ? Math.abs(b.end - q) < 1e-4 : b.end > 1 && b.data.every(Number.isFinite), b.end); }

if (PATCHED && process.env.PW) {
  const { chromium } = createRequire(join(process.env.PW, 'x.js'))('playwright'), roots = [PATCHED, join(here, '../../../overlay'), ROOT], MT = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2' };
  const srv = http.createServer((q, r) => { const u = normalize(decodeURIComponent(q.url.split('?')[0])); for (const d of roots) { const f = d + u; if (existsSync(f) && statSync(f).isFile()) { r.writeHead(200, { 'content-type': MT[extname(f)] || 'application/octet-stream' }); return createReadStream(f).pipe(r); } } r.writeHead(404); r.end(); });
  await new Promise((r) => srv.listen(0, r)); const base = 'http://localhost:' + srv.address().port + '/';
  const run = async (args, fn) => { const b = await chromium.launch({ executablePath: process.env.CHROME, args }); try { await fn(b); } finally { await b.close(); } }, GL = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'];
  const open = async (b, lang, k, w, o = {}) => { const c = await b.newContext({ viewport: { width: w, height: 800 }, isMobile: w < 600, hasTouch: w < 600, serviceWorkers: 'block', reducedMotion: o.reducedMotion }), p = await c.newPage(), errs = [], reqs = []; p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => { if (m.type() === 'error' && !/Failed to load|ERR_/.test(m.text())) errs.push(m.text()); }); p.on('request', (r) => reqs.push(r.url())); await p.route('**/*', (r) => (!r.request().url().startsWith(base) || (o.block && r.request().url().includes(o.block)) ? r.abort() : r.continue())); await p.goto(base + lang + '/' + PG[k] + '-calculator.html', { waitUntil: 'domcontentloaded' }); await p.waitForSelector('#s3-btn'); return { c, p, errs, reqs }; };
  const ready = (p) => p.waitForFunction(() => window.HLSIM3D && window.HLSIM3D.app, null, { timeout: 60000 });
  await run(GL, async (b) => {
    for (const w of [390, 1280]) for (const lang of ['en', 'ko']) for (const k of Object.keys(PG)) {
      if (!existsSync(join(PATCHED, lang, PG[k] + '-calculator.html'))) continue; const n = [w, lang, k].join(' '), { c, p, errs, reqs } = await open(b, lang, k, w);
      T(n + ' 처음엔 큰 파일 안 받음', !reqs.some((u) => /sim3d(-phys)?\.js/.test(u))); await p.click('#s3-btn'); await ready(p); await p.waitForTimeout(500);
      T(n + ' 물리 묶음은 필요한 쪽만', reqs.some((u) => u.includes('sim3d-phys.js')) === ['pack', 'projectile', 'incline', 'friction', 'collision'].includes(k));
      const q = await p.evaluate(() => {
        const box = document.querySelector('.s3-box'), br = box.getBoundingClientRect(), nums = (s) => (s.replace(/,/g, '').match(/-?\d+(\.\d+)?/g) || []).map(Number), kids = [...box.querySelectorAll('button,.s3-sl *,.s3-rd span,.s3-hint,.s3-hud,.s3-nt')].filter((e) => e.offsetParent && e.textContent + e.tagName);
        const cut = kids.filter((e) => { const r = e.getBoundingClientRect(); return r.width && (r.left < br.left - 0.5 || r.right > br.right + 0.5 || e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline'); }).map((e) => e.className + e.textContent);
        const cr = box.querySelector('.s3-ctl').getBoundingClientRect(), hd = box.querySelector('.s3-hud').getBoundingClientRect(); return { cut, over: document.documentElement.scrollWidth > innerWidth + 1, hudHit: hd.width && hd.right > cr.left, out: nums([...document.querySelectorAll('#out b,#out .kv>div')].map((e) => e.textContent).join(' | ')), rd: [...box.querySelectorAll('.s3-rd b')].map((e) => e.textContent), inp: [...document.querySelectorAll('#form input,#form select')].map((e) => e.value) };
      });
      T(n + ' 글자·단추 잘림 없음', !q.cut.length && !q.over && !q.hudHit, JSON.stringify([q.cut, q.over, q.hudHit]));
      // 화면 숫자가 쪽 결과 숫자(반올림)와 같은지: 쪽에 없는 것(3D 전용 줄)은 빼고 견줌
      const m = q.rd.map((s) => (s.replace(/,/g, '').match(/^-?\d+(\.\d+)?/) || [])[0]).filter(Boolean), miss = m.filter((x) => { const d = (x.split('.')[1] || '').length; return !q.out.some((y) => Math.abs(y - Number(x)) <= 0.5001 * 10 ** -Math.max(d, 0) + (d ? 0 : 0.0)); });
      const extra = { incline: 1, friction: 1, geo: 1 }[k] || 0; // 내려가는 시간·마찰 쪽의 가속도·반지름 비율은 3D 에만 있는 줄
      T(n + ' 숫자 = 쪽 계산기', miss.length <= extra, JSON.stringify([miss, q.out]));
      const s1 = await p.evaluate(() => { const r = document.querySelector('.s3-sl input'), a = document.querySelector('.s3-rd').textContent; r.value = +r.min + (r.max - r.min) * 0.37; r.dispatchEvent(new Event('input', { bubbles: true })); return [a, document.querySelector('.s3-rd').textContent, [...document.querySelectorAll('#form input,#form select')].map((e) => e.value), document.querySelector('[data-w]').textContent]; });
      T(n + ' 막대: 3D 숫자만 바뀜', s1[0] !== s1[1] && JSON.stringify(s1[2]) === JSON.stringify(q.inp) && s1[3], JSON.stringify(s1)); await p.waitForTimeout(300);
      await p.evaluate(() => { window.scrollTo(0, document.body.scrollHeight); }); await p.waitForTimeout(250); const r1 = await p.evaluate(() => { const r = document.querySelector('.s3-cv').getBoundingClientRect(); return [r.bottom < 0 || r.top > innerHeight, window.HLSIM3D.app.S.time().running]; }); T(n + ' 화면 밖이면 멈춤', r1[0] && !r1[1], r1);
      await p.locator('.s3-ctl [data-x]').click(); T(n + ' 닫으면 정리', await p.evaluate(() => !document.querySelector('.s3-box') && !window.HLSIM3D.app)); await p.click('#s3-btn'); await p.waitForTimeout(200); T(n + ' 다시 열림', await p.evaluate(() => !!document.querySelector('.s3-cv canvas')));
      T(n + ' 오류 없음', !errs.length, errs.join('|')); await c.close();
    }
    { const { c, p } = await open(b, 'ko', 'projectile', 390, { reducedMotion: 'reduce' }); await p.click('#s3-btn'); await ready(p); await p.waitForTimeout(300); T('동작 줄이기: 멈춘 채 시작', await p.evaluate(() => !window.HLSIM3D.app.S.time().playing)); await p.click('.s3-ctl [data-a]'); T('동작 줄이기: 누르면 움직임', await p.evaluate(() => window.HLSIM3D.app.S.time().playing)); await c.close(); }
    { const { c, p, errs } = await open(b, 'ko', 'collision', 390, { block: 'sim3d-phys' }); await p.click('#s3-btn'); await ready(p); await p.waitForTimeout(300); const st = await p.evaluate(() => { const a = window.HLSIM3D.app.state(); return [a.phys, a.now > 0, !!window.HLSIMPHYS]; }); T('물리 묶음을 못 받아도 공식으로 움직임', st[0] === null && st[1] && !st[2] && !errs.length, JSON.stringify([st, errs])); await c.close(); }
    { const { c, p } = await open(b, 'ko', 'roof', 390); await p.click('#s3-btn'); await ready(p); await p.locator('.s3-cv').scrollIntoViewIfNeeded(); await p.waitForTimeout(300); const D = () => p.evaluate(() => { const S = window.HLSIM3D.app.S; return S.c.position.distanceTo(S.oc.target); }), a = await D(), q = await p.locator('.s3-cv').boundingBox(), x = q.x + q.width / 2, y = q.y + q.height / 2, cd = await c.newCDPSession(p), tp = (g) => [{ x: x - g, y, id: 0 }, { x: x + g, y, id: 1 }];
      await cd.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: tp(30) }); for (let g = 40; g <= 90; g += 10) { await cd.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: tp(g) }); await p.waitForTimeout(40); } await cd.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); await p.waitForTimeout(300); const z = await D(); T('두 손가락 확대', z < a * 0.8, [a, z]); await c.close(); }
    { const { c, p, errs } = await open(b, 'en', 'pack', 390); await p.click('#s3-btn'); await ready(p); for (const x of ['', '1', '11', '800', 'abc', '3000', '1200']) { await p.fill('#a', x); await p.waitForTimeout(350); const g = await p.evaluate(() => [(document.querySelector('.s3-rd b') || {}).textContent, document.querySelector('#out b').textContent]); T('싣기 값 넣기 "' + x + '"', x === '' || x === 'abc' ? !g[0] : g[0].replace(/,/g, '') === g[1].replace(/,/g, ''), g); } T('싣기 이상한 값 오류 없음', !errs.length, errs.join()); await c.close(); }
  });
  await run(['--disable-gpu', '--disable-3d-apis'], async (b) => { const { c, p, reqs } = await open(b, 'ko', 'roof', 390); await p.click('#s3-btn'); await p.waitForTimeout(300); T('WebGL 없으면 안내만', await p.evaluate(() => /WebGL/.test(document.querySelector('.s3-note').textContent) && !document.querySelector('.s3-box')) && !reqs.some((u) => /sim3d\.js/.test(u))); await c.close(); });
  srv.close();
}
console.log('모두: 통과 ' + ok + ', 실패 ' + bad); process.exit(bad ? 1 : 0);
