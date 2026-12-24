// 실시간 지진 지도 — 3D 지구본 (React Three Fiber). 단추를 누를 때만 불러온다.
import { StrictMode, Suspense, Component, useEffect, useMemo, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Canvas, useFrame, useLoader, useThree } from '@react-three/fiber';
import { OrbitControls } from '@react-three/drei';
import { TextureLoader, SRGBColorSpace, BackSide, DoubleSide, Object3D, Color, BufferGeometry, Float32BufferAttribute, Vector3 } from 'three';
import { placeName } from './place.js';
import { ringPick, ringMax, RING_T } from './rings.js';

const RAD = Math.PI / 180;
function v(lat, lon, r) {
  const p = (90 - lat) * RAD, t = (lon + 180) * RAD;
  return new Vector3(-r * Math.sin(p) * Math.cos(t), r * Math.cos(p), r * Math.sin(p) * Math.sin(t));
}
// 색: 4.5–5 청록, 5–6 남보라, 6 이상 빨강 (시안과 같음)
const col = (m) => (m >= 6 ? 0xe24b4a : m >= 5 ? 0x8a7cf0 : 0x7fe0d6);
// 크기·높이: 시안 공식 그대로, 4.5 아래(M2.5 보기)는 작게
const dotR = (m) => (m >= 4.5 ? (0.008 + (m - 4.5) * 0.012) * 1.4 : 0.0112 * Math.max(0.45, (m - 2) / 2.5));
const stalk = (m) => (m >= 4.5 ? (m - 4.2) * 0.06 : 0.018 * Math.max(0.35, (m - 2) / 2.5));

function Earth({ url, onBg }) {
  const tex = useLoader(TextureLoader, url);
  useEffect(() => { tex.colorSpace = SRGBColorSpace; tex.anisotropy = 4; tex.needsUpdate = true; }, [tex]);
  return (
    <mesh onClick={(e) => { e.stopPropagation(); if (e.delta < 6) onBg(); }}>
      <sphereGeometry args={[1, 96, 96]} />
      <meshPhongMaterial map={tex} shininess={6} specular={0x222244} />
    </mesh>
  );
}

function Graticule() {
  const geo = useMemo(() => {
    const pos = [];
    const seg = (a, b) => { pos.push(a.x, a.y, a.z, b.x, b.y, b.z); };
    for (let la = -60; la <= 60; la += 30) for (let lo = -180; lo < 180; lo += 4) seg(v(la, lo, 1.002), v(la, lo + 4, 1.002));
    for (let lo = -180; lo < 180; lo += 30) for (let la = -90; la < 90; la += 4) seg(v(la, lo, 1.002), v(la + 4, lo, 1.002));
    const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(pos, 3)); return g;
  }, []);
  return <lineSegments geometry={geo}><lineBasicMaterial color={0xffffff} transparent opacity={0.08} /></lineSegments>;
}

function Quakes({ list, onPick }) {
  const dots = useRef(), halos = useRef(), hits = useRef();
  const n = list.length;
  const lines = useMemo(() => {
    const pos = [], cs = [], c = new Color();
    list.forEach((q) => {
      const a = v(q[0], q[1], 1.002), b = v(q[0], q[1], 1.004 + stalk(q[3]));
      pos.push(a.x, a.y, a.z, b.x, b.y, b.z); c.setHex(col(q[3])); cs.push(c.r, c.g, c.b, c.r, c.g, c.b);
    });
    const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(pos, 3)); g.setAttribute('color', new Float32BufferAttribute(cs, 3)); return g;
  }, [list]);
  useEffect(() => {
    const o = new Object3D(), c = new Color();
    list.forEach((q, i) => {
      const r0 = dotR(q[3]);
      o.position.copy(v(q[0], q[1], 1.004 + stalk(q[3]))); o.rotation.set(0, 0, 0); o.scale.setScalar(r0); o.updateMatrix();
      dots.current.setMatrixAt(i, o.matrix); dots.current.setColorAt(i, c.setHex(col(q[3])));
      o.scale.setScalar(Math.max(r0 * 2.4, 0.028)); o.updateMatrix(); hits.current.setMatrixAt(i, o.matrix);
      o.position.copy(v(q[0], q[1], 1.003)); o.lookAt(0, 0, 0); o.scale.setScalar(r0 * 1.45); o.updateMatrix();
      halos.current.setMatrixAt(i, o.matrix);
    });
    [dots, halos, hits].forEach((r) => { r.current.count = n; r.current.instanceMatrix.needsUpdate = true; r.current.computeBoundingSphere(); });
    if (dots.current.instanceColor) dots.current.instanceColor.needsUpdate = true;
  }, [list, n]);
  const cap = Math.max(1, n);
  return (
    <group>
      <lineSegments geometry={lines}><lineBasicMaterial vertexColors transparent opacity={0.95} /></lineSegments>
      <instancedMesh key={'h' + cap} ref={halos} args={[undefined, undefined, cap]} raycast={() => null}>
        <circleGeometry args={[1, 24]} />
        <meshBasicMaterial color={0xffffff} transparent opacity={0.85} side={DoubleSide} />
      </instancedMesh>
      <instancedMesh key={'d' + cap} ref={dots} args={[undefined, undefined, cap]} raycast={() => null}>
        <sphereGeometry args={[1, 16, 16]} />
        <meshBasicMaterial color={0xffffff} />
      </instancedMesh>
      {/* 누르기 쉬운 투명한 큰 공 (손가락용) */}
      <instancedMesh key={'p' + cap} ref={hits} args={[undefined, undefined, cap]}
        onClick={(e) => { e.stopPropagation(); if (e.delta < 6 && e.instanceId != null) onPick(list[e.instanceId]); }}
        onPointerOver={() => { document.body.style.cursor = 'pointer'; }} onPointerOut={() => { document.body.style.cursor = ''; }}>
        <sphereGeometry args={[1, 8, 8]} />
        <meshBasicMaterial transparent opacity={0} depthWrite={false} />
      </instancedMesh>
    </group>
  );
}

// 물결 고리 (three-globe ripples·globe.gl random-rings 예시처럼): 진앙에서 퍼지며 옅어지는 고리.
// 최근 24시간 지진 + 모자라면 강한 지진으로 채워 최대 RING_N 개만 — 차분하고 가볍게.
function Ripples({ list, still }) {
  const rings = useMemo(() => {
    const o = new Object3D(), out = [];
    ringPick(list, Date.now()).forEach((q, i) => {
      o.position.copy(v(q[0], q[1], 1.0035)); o.lookAt(0, 0, 0); o.updateMatrix();
      for (let k = 0; k < 2; k++) out.push({ key: q[7] + k, m: q[3], c: col(q[3]), pos: o.position.clone(), quat: o.quaternion.clone(), ph: (i * 0.37 + k * 0.5) % 1 });
    });
    return out;
  }, [list]);
  const refs = useRef([]);
  useFrame(({ clock }) => {
    if (still) return;
    const t = clock.getElapsedTime() / RING_T;
    rings.forEach((r, i) => {
      const me = refs.current[i]; if (!me) return;
      const f = (t + r.ph) % 1;
      me.scale.setScalar(Math.max(1e-4, ringMax(r.m) * f));
      me.material.opacity = 0.9 * (1 - f) * (1 - f);
    });
  });
  return (
    <group>
      {rings.map((r, i) => (still && r.key.slice(-1) === '1') ? null : (
        <mesh key={r.key} ref={(el) => { refs.current[i] = el; }} position={r.pos} quaternion={r.quat} raycast={() => null}
          scale={still ? ringMax(r.m) * 0.7 : 1e-4} renderOrder={1}>
          <ringGeometry args={[0.74, 1, 48]} />
          <meshBasicMaterial color={r.c} transparent opacity={still ? 0.55 : 0} depthWrite={false} side={DoubleSide} />
        </mesh>
      ))}
    </group>
  );
}

function Spinner({ g, spin }) {
  useFrame((_, dt) => { if (spin.current && g.current) g.current.rotation.y += Math.min(dt, 0.1) * 0.09; });
  return null;
}

// 휴대폰처럼 세로로 긴 상자에서는 지구가 옆으로 잘리지 않게 카메라를 조금 뒤로
function Fit() {
  const { camera, size } = useThree();
  useEffect(() => {
    const a = size.width / Math.max(1, size.height);
    const half = Math.atan(Math.tan(20 * RAD) * Math.min(1, a));
    const d = Math.max(3.45, 1 / Math.sin(half * 0.9));
    camera.position.setLength(Math.min(d, 5.8));
  }, [camera, size.width, size.height]);
  return null;
}

class Guard extends Component {
  constructor(p) { super(p); this.state = { bad: false }; }
  static getDerivedStateFromError() { return { bad: true }; }
  componentDidCatch() { this.props.onFail && this.props.onFail(); }
  render() { return this.state.bad ? null : this.props.children; }
}

function App({ o }) {
  const { t, lang, loc } = o;
  const [list, setList] = useState(() => o.getData());
  const [sel, setSel] = useState(null);
  const reduce = useMemo(() => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, []);
  const [spinOn, setSpinOn] = useState(!reduce);
  const spin = useRef(!reduce); spin.current = spinOn;
  const g = useRef();
  const box = useRef();
  const [narrow, setNarrow] = useState(false);
  useEffect(() => {
    const h = () => setList(o.getData().slice());
    document.addEventListener('qk:data', h);
    return () => document.removeEventListener('qk:data', h);
  }, [o]);
  useEffect(() => {
    const el = box.current; if (!el || !window.ResizeObserver) return;
    const ro = new ResizeObserver(() => setNarrow(el.clientWidth < 560)); ro.observe(el); return () => ro.disconnect();
  }, []);
  const nf = (x, d) => Number(x).toLocaleString(loc, { minimumFractionDigits: d, maximumFractionDigits: d });
  const lo = list.length ? Math.min.apply(null, list.map((q) => q[3])) : 4.5;
  const lg = [lo < 4.5 ? t.lgLow : t.lg[0].replace('{a}', nf(4.5, 1)), t.lg[1], t.lg[2]];
  const [cLat, cLon] = o.center || [20, 0];
  const rot = useMemo(() => [Math.max(-50, Math.min(50, cLat - 10)) * RAD, Math.PI / 2 - (cLon + 180) * RAD, 0], [cLat, cLon]);
  const when = (ms) => { try { return new Date(ms).toLocaleString(loc, { year: 'numeric', month: 'short', day: 'numeric', hour: '2-digit', minute: '2-digit' }); } catch (e) { return new Date(ms).toLocaleString(); } };
  const pick = (q) => { setSel(q); setSpinOn(false); };
  return (
    <div ref={box} className="q3d-in" aria-label={t.aria} role="region">
      <Guard onFail={o.onFail}>
        <Canvas flat dpr={[1, 2]} gl={{ antialias: true, alpha: true }} camera={{ fov: 40, near: 0.1, far: 100, position: [0, 0.6, 3.4] }}
          onPointerMissed={() => setSel(null)} style={{ cursor: 'grab', touchAction: 'none' }}>
          <ambientLight intensity={1.5} />
          <directionalLight position={[3, 2, 4]} intensity={0.9} />
          <group ref={g} rotation={rot}>
            <Suspense fallback={null}><Earth url={o.texture} onBg={() => setSel(null)} /></Suspense>
            <mesh raycast={() => null}><sphereGeometry args={[1.035, 64, 64]} /><meshBasicMaterial color={0x8a7cf0} transparent opacity={0.1} side={BackSide} /></mesh>
            <Graticule />
            <Ripples list={list} still={reduce} />
            <Quakes list={list} onPick={pick} />
          </group>
          <Spinner g={g} spin={spin} />
          <Fit />
          <OrbitControls enablePan={false} minDistance={1.6} maxDistance={6} enableDamping onStart={() => setSpinOn(false)} />
        </Canvas>
      </Guard>
      <div className="q3d-ctl">
        <button type="button" onClick={() => setSpinOn(!spinOn)}>{spinOn ? t.pause : t.rotate}</button>
        <button type="button" onClick={o.onFlat}>{t.flat}</button>
      </div>
      {!(narrow && sel) && (
        <div className="q3d-lg">
          <div><span style={{ background: '#7fe0d6' }} />{lg[0]}</div>
          <div><span style={{ background: '#8a7cf0' }} />{lg[1]}</div>
          <div><span style={{ background: '#e24b4a' }} />{lg[2]}</div>
          <div className="q3d-lgn">{t.lgNote}</div>
        </div>
      )}
      {sel && (
        <div className={'q3d-card' + (narrow ? ' q3d-wide' : '')} role="dialog" aria-live="polite">
          <button type="button" className="q3d-x" aria-label={t.close} onClick={() => setSel(null)}>×</button>
          <div className="q3d-m">{t.mag.replace('{m}', nf(sel[3], 1))}</div>
          <div className="q3d-p">{placeName(sel[5], lang, sel[0], sel[1])}</div>
          <div className="q3d-s">{t.depth.replace('{d}', nf(sel[2], 0))} · {when(sel[4])}</div>
          {sel[6] ? <div className="q3d-tsu">{o.tsu}</div> : null}
          <a href={sel[7]} target="_blank" rel="noopener">{t.link}</a>
        </div>
      )}
    </div>
  );
}

// 바깥(불러오는 단추 쪽)에서 부르는 곳
window.HLQ3D = {
  mount(el, o) {
    const root = createRoot(el);
    root.render(<StrictMode><App o={o} /></StrictMode>);
    return () => { root.unmount(); document.body.style.cursor = ''; };
  },
};
