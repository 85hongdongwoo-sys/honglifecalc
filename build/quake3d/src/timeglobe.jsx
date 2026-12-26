// 세계 시간·시차 — 낮밤 경계선 3D 지구본 (지진·화산 지구본과 같은 묶음·같은 지구 사진). 단추를 누를 때만 불러온다.
// 해 바로 아래 점(지금 세계 표준시로 계산) 반대쪽을 어둡게, 경계선 = 해 뜨고 지는 곳.
// 두 도시(쪽 계산기에서 고른 값)에 표시 + 그 도시 시각 이름표, 「시각 옮겨 보기」(최대 +24시간).
import { Suspense, useEffect, useMemo, useRef, useState } from 'react';
import { Canvas, useFrame, useLoader, useThree } from '@react-three/fiber';
import { OrbitControls } from '@react-three/drei';
import { BackSide, TextureLoader, SRGBColorSpace, Vector3, BufferGeometry, Float32BufferAttribute } from 'three';
import { RAD, v, Graticule, Spinner, Fit, Guard } from './globe.jsx';

// 해 바로 아래 점 (위도 = 적위, 경도 = 적경 − 그리니치 항성시). 정확도 약 0.1도 — 낮밤 그림에 충분
export function subsolar(ms) {
  const n = ms / 86400000 + 2440587.5 - 2451545.0;
  const L = ((280.46 + 0.9856474 * n) % 360 + 360) % 360;
  const g = (357.528 + 0.9856003 * n) * RAD;
  const lam = (L + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * RAD;
  const eps = (23.439 - 0.0000004 * n) * RAD;
  const dec = Math.asin(Math.sin(eps) * Math.sin(lam));
  const ra = Math.atan2(Math.cos(eps) * Math.sin(lam), Math.cos(lam)) / RAD;
  const gmst = ((280.46061837 + 360.98564736629 * n) % 360 + 360) % 360;
  return { lat: dec / RAD, lon: ((ra - gmst + 540) % 360 + 360) % 360 - 180 };
}
// 해의 높이(도): 0 위 = 낮, −6 까지 = 해 뜨고 지는 무렵(시민 박명), 그 아래 = 밤
export function sunElev(lat, lon, ss) {
  const c = Math.sin(lat * RAD) * Math.sin(ss.lat * RAD) + Math.cos(lat * RAD) * Math.cos(ss.lat * RAD) * Math.cos((lon - ss.lon) * RAD);
  return Math.asin(Math.max(-1, Math.min(1, c))) / RAD;
}

const VS = 'varying vec2 vUv;varying vec3 vN;void main(){vUv=uv;vN=normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}';
const FS = 'uniform sampler2D map;uniform vec3 sun;varying vec2 vUv;varying vec3 vN;void main(){vec4 c=texture2D(map,vUv);float d=dot(normalize(vN),normalize(sun));' +
  'float day=smoothstep(-0.05,0.05,d);vec3 night=c.rgb*vec3(0.035,0.04,0.085)+vec3(0.002,0.002,0.01);vec3 col=mix(night,c.rgb*(0.85+0.25*max(d,0.0)),day);' +
  'gl_FragColor=vec4(col,1.0);\n#include <colorspace_fragment>\n}';

function NightEarth({ url, sun }) {
  const tex = useLoader(TextureLoader, url);
  useEffect(() => { tex.colorSpace = SRGBColorSpace; tex.anisotropy = 4; tex.needsUpdate = true; }, [tex]);
  const uni = useMemo(() => ({ map: { value: tex }, sun: { value: sun.clone() } }), [tex]);
  useEffect(() => { uni.sun.value.copy(sun); }, [sun, uni]);
  return (
    <mesh>
      <sphereGeometry args={[1, 96, 96]} />
      <shaderMaterial uniforms={uni} vertexShader={VS} fragmentShader={FS} />
    </mesh>
  );
}

// 경계선: 해 방향에 수직인 큰 원
function Terminator({ sun }) {
  const geo = useMemo(() => {
    const n = sun.clone().normalize(), a = new Vector3(0, 1, 0).cross(n);
    if (a.lengthSq() < 1e-6) a.set(1, 0, 0);
    a.normalize(); const b = n.clone().cross(a).normalize(), pos = [], N = 128;
    const at = (k) => { const th = (k / N) * Math.PI * 2; return a.clone().multiplyScalar(Math.cos(th)).add(b.clone().multiplyScalar(Math.sin(th))).multiplyScalar(1.003); };
    for (let k = 0; k < N; k++) { const p = at(k), q = at(k + 1); pos.push(p.x, p.y, p.z, q.x, q.y, q.z); }
    const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(pos, 3)); return g;
  }, [sun]);
  return <lineSegments geometry={geo} raycast={() => null}><lineBasicMaterial color={0xcfc8ff} transparent opacity={0.75} /></lineSegments>;
}

const COL = [0x8a7cf0, 0x7fe0d6], CSS = ['#8a7cf0', '#7fe0d6'];

// 이름표를 화면 위 자리로 옮긴다 (지구 뒤로 가면 숨김, 두 이름표가 겹치면 두 번째를 아래로, 상자 밖으로 안 나가게)
function Labels({ g, cities, refs }) {
  const { camera, size } = useThree();
  const tmp = useMemo(() => [new Vector3(), new Vector3()], []);
  useFrame(() => {
    if (!g.current) return;
    const pts = [];
    cities.forEach((c, i) => {
      const el = refs.current[i]; if (!el) return;
      const p = tmp[i].copy(v(c.lat, c.lon, 1.012)).applyMatrix4(g.current.matrixWorld);
      const vis = p.dot(camera.position) > 1.0;
      if (!vis) { el.style.visibility = 'hidden'; pts[i] = null; return; }
      const q = p.clone().project(camera);
      pts[i] = { x: (q.x + 1) / 2 * size.width, y: (1 - q.y) / 2 * size.height };
    });
    cities.forEach((c, i) => {
      const el = refs.current[i], s = pts[i]; if (!el || !s) return;
      const o = i === 1 ? pts[0] : null;
      const below = !!(o && Math.abs(o.x - s.x) < 120 && Math.abs(o.y - s.y) < 34);
      const w = el.offsetWidth || 80, h = el.offsetHeight || 22;
      const x = Math.max(4, Math.min(size.width - w - 4, s.x - w / 2));
      const y = Math.max(4, Math.min(size.height - h - 4, below ? s.y + 10 : s.y - h - 10));
      el.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)';
      el.style.visibility = 'visible';
    });
  });
  return null;
}

// 두 도시 사이(가까우면 가운데, 멀면 첫 도시) 쪽으로 카메라를 부드럽게 옮긴다
function aimOf(cs) {
  const a = v(cs[0].lat, cs[0].lon, 1).normalize();
  if (cs.length < 2) return a;
  const b = v(cs[1].lat, cs[1].lon, 1).normalize();
  return a.dot(b) > -0.5 ? a.clone().add(b).normalize() : a;
}
function Fly({ g, aim, reduce }) {
  const { camera, controls } = useThree();
  const st = useRef(null);
  useEffect(() => {
    if (!aim || !g.current) return;
    g.current.updateMatrixWorld();
    const to = aim.v.clone().applyMatrix4(g.current.matrixWorld).normalize();
    const lat = Math.asin(Math.max(-0.92, Math.min(0.92, to.y)));
    to.y = Math.sin(lat); const k = Math.cos(lat) / Math.max(1e-6, Math.hypot(to.x, to.z)); to.x *= k; to.z *= k;
    st.current = { from: camera.position.clone().normalize(), to, d: camera.position.length(), t: reduce || aim.now ? 1 : 0 };
  }, [aim, g, camera, reduce]);
  useFrame((_, dt) => {
    const s = st.current; if (!s) return;
    s.t = Math.min(1, s.t + Math.min(dt, 0.05) / 0.9);
    const k = s.t * s.t * (3 - 2 * s.t);
    const p = s.from.clone().lerp(s.to, k); if (p.lengthSq() < 1e-6) p.copy(s.to);
    camera.position.copy(p.normalize().multiplyScalar(s.d)); camera.lookAt(0, 0, 0);
    if (controls) controls.update();
    if (s.t >= 1) st.current = null;
  });
  return null;
}

export function TimeApp({ o, api }) {
  const { t } = o;
  const reduce = useMemo(() => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, []);
  const [spinOn, setSpinOn] = useState(!reduce);
  const spin = useRef(!reduce); spin.current = spinOn;
  const [off, setOff] = useState(0);            // 옮긴 시간 (시간 단위, 0–24)
  const [now, setNow] = useState(() => Date.now());
  const [bz, setBz] = useState(o.defB || '');   // 시간대 변환 쪽: 비교할 도시
  const [rev, setRev] = useState(0);
  const [vis, setVis] = useState(true);
  const [narrow, setNarrow] = useState(false);
  const g = useRef(), box = useRef(), lbl = useRef([]);
  const ms = now + off * 3600000;
  const cities = o.read(bz);                    // [{name, short, lat, lon, tz | off(분)}…]
  const key = cities.map((c) => c.lat + ',' + c.lon).join('|');
  const ss = useMemo(() => subsolar(Math.floor(ms / 30000) * 30000), [Math.floor(ms / 30000)]);
  const sun = useMemo(() => v(ss.lat, ss.lon, 1).normalize(), [ss]);
  const [aim, setAim] = useState(null);
  const first = useRef(true);
  useEffect(() => {
    if (!cities.length) return;
    setAim({ v: aimOf(cities), now: first.current });
    if (!first.current) setSpinOn(false);
    first.current = false;
  }, [key]);
  useEffect(() => {
    api.refresh = () => setRev((r) => r + 1);
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => { clearInterval(id); api.refresh = () => {}; };
  }, [api]);
  useEffect(() => {
    const el = box.current; if (!el) return;
    const ro = window.ResizeObserver ? new ResizeObserver(() => setNarrow(el.clientWidth < 560)) : null; if (ro) ro.observe(el);
    const io = window.IntersectionObserver ? new IntersectionObserver((e) => setVis(e[0].isIntersecting), { rootMargin: '120px' }) : null; if (io) io.observe(el);
    return () => { if (ro) ro.disconnect(); if (io) io.disconnect(); };
  }, []);
  const fmt = (c, opt) => {
    try {
      return c.tz ? new Date(ms).toLocaleString(o.loc, { timeZone: c.tz, ...opt })
        : new Date(ms + c.off * 60000).toLocaleString(o.loc, { timeZone: 'UTC', ...opt });
    } catch (e) { return ''; }
  };
  const hm = { hour: '2-digit', minute: '2-digit', hourCycle: 'h23' };
  const phase = (c) => { const e = sunElev(c.lat, c.lon, ss); return e > 0 ? t.day : e > -6 ? t.dusk : t.night; };
  const offMin = (c) => (c.tz ? o.tzOff(c.tz, ms) : c.off);
  let diff = '';
  if (cities.length === 2) {
    const dm = offMin(cities[0]) - offMin(cities[1]);
    diff = dm === 0 ? t.same : (dm > 0 ? t.ahead : t.behind).replace('{a}', cities[0].short).replace('{b}', cities[1].short).replace('{d}', o.dur(Math.abs(dm)));
  }
  const offTxt = off ? '+' + o.dur(Math.round(off * 60)) : t.now;
  return (
    <div ref={box} className="tg-in">
      <div className="tg-cv" role="region" aria-label={t.aria}>
        <Guard onFail={o.onFail}>
          <Canvas flat dpr={[1, 2]} frameloop={vis ? 'always' : 'never'} gl={{ antialias: true, alpha: true }}
            camera={{ fov: 40, near: 0.1, far: 100, position: [0, 0.6, 3.4] }} style={{ cursor: 'grab', touchAction: 'none' }}>
            <ambientLight intensity={1.5} />
            <group ref={g}>
              <Suspense fallback={null}><NightEarth url={o.texture} sun={sun} /></Suspense>
              <mesh raycast={() => null}><sphereGeometry args={[1.035, 64, 64]} /><meshBasicMaterial color={0x8a7cf0} transparent opacity={0.1} side={BackSide} /></mesh>
              <Graticule />
              <Terminator sun={sun} />
              <mesh position={sun.clone().multiplyScalar(1.01)} raycast={() => null}><sphereGeometry args={[0.022, 16, 16]} /><meshBasicMaterial color={0xf3e7a6} /></mesh>
              {cities.map((c, i) => (
                <mesh key={i} position={v(c.lat, c.lon, 1.006)} raycast={() => null}><sphereGeometry args={[0.018, 16, 16]} /><meshBasicMaterial color={COL[i]} /></mesh>
              ))}
            </group>
            <Spinner g={g} spin={spin} />
            <Fit />
            <Fly g={g} aim={aim} reduce={reduce} />
            <Labels g={g} cities={cities} refs={lbl} />
            <OrbitControls makeDefault enablePan={false} minDistance={1.6} maxDistance={6} enableDamping onStart={() => setSpinOn(false)} />
          </Canvas>
        </Guard>
        {cities.map((c, i) => (
          <div key={i} className="tg-lbl" ref={(el) => { lbl.current[i] = el; }} style={{ borderColor: CSS[i] }}>
            <bdi>{c.short}</bdi> <b>{fmt(c, hm)}</b>
          </div>
        ))}
        <div className="tg-ctl">
          <button type="button" onClick={() => setSpinOn(!spinOn)}>{spinOn ? t.pause : t.rotate}</button>
          <button type="button" onClick={o.onClose}>{t.close}</button>
        </div>
        {!narrow && (
          <div className="tg-lg" aria-hidden="true">
            <div><span style={{ background: '#f3e7a6', borderRadius: '50%' }} />{t.lg[0]}</div>
            <div><span style={{ background: '#2a2f6b' }} />{t.lg[1]}</div>
            <div className="tg-lgn">{t.lg[2]}</div>
          </div>
        )}
      </div>
      <div className="tg-bar">
        <label className="tg-sl"><span>{t.move}</span>
          <input type="range" min="0" max="24" step="0.25" value={off} onChange={(e) => setOff(+e.target.value)} aria-valuetext={offTxt} />
          <output>{offTxt}</output>
        </label>
        {o.zones && (
          <label className="tg-sel"><span>{t.cmp}</span>
            <select value={bz} onChange={(e) => setBz(e.target.value)}>
              {o.zones.map((z) => <option key={z[0]} value={z[0]}>{z[1]}</option>)}
            </select>
          </label>
        )}
        <div className="tg-rd" aria-live="polite">
          {cities.map((c, i) => (
            <div key={i}><span className="tg-dot" style={{ background: CSS[i] }} /><bdi>{c.name}</bdi> <b>{fmt(c, { weekday: 'short', ...hm })}</b> <em>{phase(c)}</em></div>
          ))}
          {diff && <div className="tg-df">{diff}</div>}
        </div>
        {narrow && <div className="tg-lgs">{t.lg[1]} · {t.lg[2]}</div>}
        {o.note && <div className="tg-nt">{o.note}</div>}
      </div>
    </div>
  );
}
