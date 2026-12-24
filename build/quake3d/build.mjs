// 3D 지구본 묶음 만들기: node build.mjs  (npm ci 다음)
// 결과: overlay/assets/quake3d/quake3d.js (지구본), quake3d-btn.js (단추·불러오기)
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
  banner: { js: '/*! honglifecalc 3D earthquake and volcano globe. Bundles React, react-dom, scheduler, @react-three/fiber, @react-three/drei, three and others (MIT). Licences: /assets/quake3d/' + NOTICE + ' */' } });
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
for (const f of ['quake3d.js', 'quake3d-btn.js']) console.log(f, readFileSync(join(out, f)).length, 'bytes');
console.log('version', ver);
