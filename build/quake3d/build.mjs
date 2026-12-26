// 3D 지구본 묶음 만들기: node build.mjs  (npm ci 다음)
// 결과: overlay/assets/quake3d/quake3d.js (지구본), quake3d-btn.js (지진 단추·불러오기), timeglobe-btn.<언어>.js (세계 시간 낮밤 단추·불러오기, 쪽 언어마다 한 파일)
import { build } from 'esbuild';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, '..', '..', 'overlay', 'assets', 'quake3d');
mkdirSync(out, { recursive: true });
const common = { bundle: true, minify: true, format: 'iife', target: ['es2019'], legalComments: 'eof', logLevel: 'warning',
  define: { 'process.env.NODE_ENV': '"production"' } };

// R3F 의 import * as THREE from 'three' 를 필요한 것만 담은 파일로 돌린다
const slimThree = { name: 'slim-three', setup(b) {
  b.onResolve({ filter: /^three$/ }, (a) => (/@react-three[\\/]fiber/.test(a.importer) ? { path: join(here, 'src', 'three-r3f.js') } : undefined));
} };
const NOTICE = 'THIRD-PARTY-NOTICES.txt';
const R = await build({ ...common, plugins: [slimThree], entryPoints: [join(here, 'src', 'main.jsx')], outfile: join(out, 'quake3d.js'), jsx: 'automatic', treeShaking: true, metafile: true,
  banner: { js: '/*! honglifecalc 3D earthquake, volcano and day/night globe. Bundles React, react-dom, scheduler, @react-three/fiber, @react-three/drei, three and others (MIT). Licences: /assets/quake3d/' + NOTICE + ' */' } });
// 묶음에 실제로 들어간 꾸러미의 사용 허락 글(LICENSE)을 모아 알림 파일로 쓴다
{
  const used = new Set();
  for (const o of Object.values(R.metafile.outputs)) for (const [k, v] of Object.entries(o.inputs)) {
    const m = /^(.*node_modules\/((?:@[^/]+\/)?[^/]+))\//.exec(k); if (m && v.bytesInOutput > 0) used.add(m[1]);
  }
  const FALLBACK = { '@react-three/fiber': 'MIT License\n\nCopyright (c) 2019-present Poimandres (Paul Henschel and contributors)\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.\n' };
  let txt = 'Third-party software in /assets/quake3d/quake3d.js\n\nEarth images (earth-2048.jpg, earth-1024.jpg): NASA Visible Earth, Blue Marble (public domain, courtesy NASA).\n';
  for (const d of [...used].sort()) {
    const p = d.replace(/^.*node_modules\//, ''), dir = join(here, d), pk = JSON.parse(readFileSync(join(dir, 'package.json'), 'utf8'));
    const lf = ['LICENSE', 'LICENSE.md', 'LICENSE.txt', 'license'].map((f) => join(dir, f)).find((f) => existsSync(f));
    const body = lf ? readFileSync(lf, 'utf8').trim() + '\n' : FALLBACK[p];
    if (!body || pk.license !== 'MIT') throw new Error('licence check failed: ' + p + ' ' + pk.license);
    txt += '\n' + '='.repeat(72) + '\n' + p + ' ' + pk.version + ' (' + pk.license + ')\n' + '='.repeat(72) + '\n' + body;
  }
  writeFileSync(join(out, NOTICE), txt);
  console.log(NOTICE, used.size, 'packages');
}
const ver = createHash('sha256').update(readFileSync(join(out, 'quake3d.js'))).digest('hex').slice(0, 10);
await build({ ...common, entryPoints: [join(here, 'src', 'loader.js')], outfile: join(out, 'quake3d-btn.js'), define: { ...common.define, __Q3D_VER__: JSON.stringify(ver) } });
// 세계 시간 낮밤 단추: 쪽 언어 글자만 담아 언어마다 한 파일 (처음 쪽을 열 때 받는 양을 작게)
const TG_LANGS = ['en', 'ko', 'ru', 'tw', 'ja', 'hi', 'zh', 'ar'];
const { TG } = await import('./src/timeglobe-i18n.js');
for (const lk of TG_LANGS) {
  const tgLang = { name: 'tg-lang', setup(b) {
    b.onResolve({ filter: /^tg-lang$/ }, () => ({ path: 'tg-lang', namespace: 'tg' }));
    b.onLoad({ filter: /.*/, namespace: 'tg' }, () => ({ resolveDir: join(here, 'src'), loader: 'js',
      contents: 'export const L = ' + JSON.stringify(TG[lk]) + ';' }));
  } };
  await build({ ...common, plugins: [tgLang], entryPoints: [join(here, 'src', 'timeglobe-btn.js')], outfile: join(out, 'timeglobe-btn.' + lk + '.js'),
    define: { ...common.define, __Q3D_VER__: JSON.stringify(ver), __TG_LANG__: JSON.stringify(lk) } });
}
for (const f of ['quake3d.js', 'quake3d-btn.js', ...TG_LANGS.map((lk) => 'timeglobe-btn.' + lk + '.js')]) console.log(f, readFileSync(join(out, f)).length, 'bytes');
console.log('version', ver);
// 교육용 3D 4종(물통·태양계·상자·주사위): three.js 만 묶은 edu3d.js + 단추 edu3d-btn.js (ko·en 글자 함께, 작음)
await build({ ...common, entryPoints: [join(here, 'src', 'edu3d.js')], outfile: join(out, 'edu3d.js'), treeShaking: true,
  banner: { js: '/*! honglifecalc 3D learning views (water tank, solar system, box net, dice). Bundles three.js (MIT, Copyright 2010-2024 three.js authors). */' } });
const ever = createHash('sha256').update(readFileSync(join(out, 'edu3d.js'))).digest('hex').slice(0, 10);
await build({ ...common, entryPoints: [join(here, 'src', 'edu3d-btn.js')], outfile: join(out, 'edu3d-btn.js'), define: { ...common.define, __E3_VER__: JSON.stringify(ever) } });
for (const f of ['edu3d.js', 'edu3d-btn.js']) console.log(f, readFileSync(join(out, f)).length, 'bytes');
// 움직이는 3D 8종: 화면 sim3d.js(three) + 물리 sim3d-phys.js(rapier, 필요한 화면만) + 단추 sim3d-btn.js.
// rapier 는 Apache-2.0 이라 위 MIT 검사와 따로, 사용 허락 글도 따로(THIRD-PARTY-NOTICES-sim3d.txt) 둔다
{
  const N3 = 'THIRD-PARTY-NOTICES-sim3d.txt', LIC = { three: 'MIT', '@dimforge/rapier3d-compat': 'Apache-2.0' }, used = new Set();
  const mk = async (f, what) => {
    const r = await build({ ...common, entryPoints: [join(here, 'src', f)], outfile: join(out, f), treeShaking: true, metafile: true, banner: { js: '/*! honglifecalc 3D motion views. Bundles ' + what + '. Licences: /assets/quake3d/' + N3 + ' */' } });
    for (const o of Object.values(r.metafile.outputs)) for (const [k, v] of Object.entries(o.inputs)) { const m = /^(.*node_modules\/((?:@[^/]+\/)?[^/]+))\//.exec(k); if (m && v.bytesInOutput > 0) used.add(m[2]); }
    return createHash('sha256').update(readFileSync(join(out, f))).digest('hex').slice(0, 10);
  };
  const v1 = await mk('sim3d.js', 'three.js (MIT)'), v2 = await mk('sim3d-phys.js', 'Rapier physics engine @dimforge/rapier3d-compat (Apache-2.0)');
  let txt = 'Third-party software in /assets/quake3d/sim3d.js and /assets/quake3d/sim3d-phys.js (unmodified, bundled and minified)\n\nEarth image (earth-1024.jpg): NASA Visible Earth, Blue Marble (public domain, courtesy NASA).\n';
  for (const p of [...used].sort()) {
    const dir = join(here, 'node_modules', p), pk = JSON.parse(readFileSync(join(dir, 'package.json'), 'utf8'));
    if (!LIC[p] || pk.license !== LIC[p]) throw new Error('licence check failed: ' + p + ' ' + pk.license);
    txt += '\n' + '='.repeat(72) + '\n' + p + ' ' + pk.version + ' (' + pk.license + ')\n' + '='.repeat(72) + '\n' + readFileSync(join(dir, 'LICENSE'), 'utf8').trim() + '\n';
  }
  writeFileSync(join(out, N3), txt);
  await build({ ...common, entryPoints: [join(here, 'src', 'sim3d-btn.js')], outfile: join(out, 'sim3d-btn.js'), define: { ...common.define, __S3_VER__: JSON.stringify(v1), __S3P_VER__: JSON.stringify(v2) } });
  for (const f of ['sim3d.js', 'sim3d-phys.js', 'sim3d-btn.js']) console.log(f, readFileSync(join(out, f)).length, 'bytes');
}
// 투자·대출 움직이는 그림: ECharts(Apache-2.0) 가운데 막대·선만 묶은 money.js + 단추 money-btn.js (2026-12-27)
{
  await build({ ...common, entryPoints: [join(here, 'src', 'money.js')], outfile: join(out, 'money.js'), treeShaking: true, banner: { js: '/*! honglifecalc money charts. Bundles Apache ECharts and zrender (Apache-2.0 / BSD-3-Clause). Licences: /assets/quake3d/THIRD-PARTY-NOTICES-money.txt */' } });
  const lic = (p) => readFileSync(join(here, 'node_modules', p, 'LICENSE'), 'utf8').trim(), pv = (p) => JSON.parse(readFileSync(join(here, 'node_modules', p, 'package.json'), 'utf8')).version, nt = join(here, 'node_modules', 'echarts', 'NOTICE');
  writeFileSync(join(out, 'THIRD-PARTY-NOTICES-money.txt'), 'Third-party software in /assets/quake3d/money.js (unmodified, bundled and minified)\n\n' + ['echarts', 'zrender'].map((p) => '='.repeat(72) + '\n' + p + ' ' + pv(p) + '\n' + '='.repeat(72) + '\n' + lic(p) + '\n').join('\n') + (existsSync(nt) ? '\nNOTICE\n' + readFileSync(nt, 'utf8') : ''));
  const mv = createHash('sha256').update(readFileSync(join(out, 'money.js'))).digest('hex').slice(0, 10);
  await build({ ...common, entryPoints: [join(here, 'src', 'money-btn.js')], outfile: join(out, 'money-btn.js'), define: { ...common.define, __MV_VER__: JSON.stringify(mv) } });
  for (const f of ['money.js', 'money-btn.js']) console.log(f, readFileSync(join(out, f)).length, 'bytes');
}
