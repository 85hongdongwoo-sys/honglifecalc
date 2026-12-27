// 매님 웹판(manim-web 0.42.0, MIT) 움직이는 그래프: MANIM=<manim-web 폴더> node build-motion.mjs → overlay/assets/quake3d/motion.js·motion-btn.js
import { build } from 'esbuild';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), out = join(here, '..', '..', 'overlay', 'assets', 'quake3d'), MW = process.env.MANIM;
const C = { bundle: true, minify: true, format: 'iife', target: ['es2020'], legalComments: 'none', logLevel: 'error' };
const off = { name: 'off', setup(b) { // 안 쓰는 큰 덩어리(수식 글꼴·로티·타이프스트·모델 읽기)는 뺀다
  b.onResolve({ filter: /^manim-web$/ }, () => ({ path: join(MW, 'dist', 'index.js') }));
  b.onResolve({ filter: /MathJaxBundle|lottie|wasm-pack|html2canvas|jspdf|GLTFLoader|OBJLoader|MTLLoader/ }, (a) => ({ path: a.path, namespace: 'off' })); b.onLoad({ filter: /.*/, namespace: 'off' }, () => ({ contents: 'export default {}' })); } };
await build({ ...C, plugins: [off], entryPoints: [join(here, 'src', 'motion.js')], outfile: join(out, 'motion.js'), nodePaths: [join(here, 'node_modules')], define: { 'import.meta.url': '""', 'process.env.NODE_ENV': '"production"' }, banner: { js: '/*! honglifecalc motion graphs. Bundles manim-web and three.js (MIT). Licences: /assets/quake3d/THIRD-PARTY-NOTICES-motion.txt */' } });
writeFileSync(join(out, 'THIRD-PARTY-NOTICES-motion.txt'), 'Third-party software in /assets/quake3d/motion.js (bundled and minified, unused parts removed)\n\n' + [['manim-web 0.42.0 (MIT)', join(MW, 'LICENSE')], ['three (MIT)', join(here, 'node_modules', 'three', 'LICENSE')]].map(([n, f]) => '='.repeat(72) + '\n' + n + '\n' + '='.repeat(72) + '\n' + readFileSync(f, 'utf8').trim() + '\n').join('\n'));
const v = createHash('sha256').update(readFileSync(join(out, 'motion.js'))).digest('hex').slice(0, 10);
await build({ ...C, entryPoints: [join(here, 'src', 'motion-btn.js')], outfile: join(out, 'motion-btn.js'), define: { __MW_VER__: JSON.stringify(v) } });
for (const f of ['motion.js', 'motion-btn.js']) console.log(f, readFileSync(join(out, f)).length);
