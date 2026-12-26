// 화산 지도 — 3D 지구본 (지진 지구본과 같은 묶음·같은 지구 사진). 단추를 누를 때만 불러온다.
// 화산 자리마다 원뿔: 색 = 종류 묶음, 높이 = 해발 높이. 누르면 카드(이름은 원래 이름, 나머지는 쪽 언어).
import { Suspense, useEffect, useMemo, useRef, useState } from 'react';
import { Canvas, useFrame, useThree } from '@react-three/fiber';
import { OrbitControls } from '@react-three/drei';
import { BackSide, Object3D, Color, Vector3, Quaternion } from 'three';
import { RAD, v, Earth, Graticule, Spinner, Fit, Guard } from './globe.jsx';

const UP = new Vector3(0, 1, 0);
// 원뿔 높이: 해발 0 → 0.012, 7,000 m → 약 0.11 (지구 반지름 1). 바다 밑·높이 모름은 작게
export const coneH = (el) => (el == null || el <= 0 ? 0.008 : 0.012 + Math.min(el, 7000) / 7000 * 0.1);
const coneR = 0.0075;

function Cones({ items, onPick }) {
  const cones = useRef(), hits = useRef();
  const n = items.length, cap = Math.max(1, n);
  useEffect(() => {
    const o = new Object3D(), c = new Color(), q = new Quaternion();
    items.forEach((it, i) => {
      const h = coneH(it.el), nrm = v(it.lat, it.lon, 1).normalize();
      q.setFromUnitVectors(UP, nrm);
      o.position.copy(nrm).multiplyScalar(1.001 + h / 2); o.quaternion.copy(q); o.scale.set(coneR, h, coneR); o.updateMatrix();
      cones.current.setMatrixAt(i, o.matrix); cones.current.setColorAt(i, c.set(it.col));
      o.position.copy(nrm).multiplyScalar(1.001 + h); o.quaternion.identity(); o.scale.setScalar(0.02); o.updateMatrix();
      hits.current.setMatrixAt(i, o.matrix);
    });
    [cones, hits].forEach((r) => { r.current.count = n; r.current.instanceMatrix.needsUpdate = true; r.current.computeBoundingSphere(); });
    if (cones.current.instanceColor) cones.current.instanceColor.needsUpdate = true;
  }, [items, n]);
  return (
    <group>
      <instancedMesh key={'c' + cap} ref={cones} args={[undefined, undefined, cap]} raycast={() => null}>
        <coneGeometry args={[1, 1, 10]} />
        <meshLambertMaterial color={0xffffff} />
      </instancedMesh>
      {/* 누르기 쉬운 투명한 공 (손가락용) */}
      <instancedMesh key={'p' + cap} ref={hits} args={[undefined, undefined, cap]}
        onClick={(e) => { e.stopPropagation(); if (e.delta < 6 && e.instanceId != null) onPick(items[e.instanceId]); }}
        onPointerOver={() => { document.body.style.cursor = 'pointer'; }} onPointerOut={() => { document.body.style.cursor = ''; }}>
        <sphereGeometry args={[1, 8, 8]} />
        <meshBasicMaterial transparent opacity={0} depthWrite={false} />
      </instancedMesh>
    </group>
  );
}

// 고른 화산 쪽으로 카메라를 부드럽게 옮긴다 (지구본 회전은 그대로 두고 카메라만 구면 위로)
function Fly({ g, target, reduce }) {
  const { camera, controls } = useThree();
  const st = useRef(null);
  useEffect(() => {
    if (!target || !g.current) return;
    g.current.updateMatrixWorld();
    const to = v(target.lat, target.lon, 1).applyMatrix4(g.current.matrixWorld).normalize();
    st.current = { from: camera.position.clone().normalize(), to, d: camera.position.length(), t: reduce ? 1 : 0 };
  }, [target, g, camera, reduce]);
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

export function VolcanoApp({ o, api }) {
  const { t } = o;
  const [filter, setFilter] = useState(o.filter == null ? -1 : o.filter);
  const [sel, setSel] = useState(null);
  const [target, setTarget] = useState(null);
  const reduce = useMemo(() => window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches, []);
  const [spinOn, setSpinOn] = useState(!reduce);
  const spin = useRef(!reduce); spin.current = spinOn;
  const g = useRef(), box = useRef();
  const [narrow, setNarrow] = useState(false);
  const items = useMemo(() => (filter < 0 ? o.items : o.items.filter((it) => it.g === filter)), [o.items, filter]);
  useEffect(() => {
    api.setFilter = (f) => setFilter(f);
    api.focus = (it) => { setSpinOn(false); setSel(it); setTarget({ ...it }); };
  }, [api]);
  useEffect(() => {
    const el = box.current; if (!el || !window.ResizeObserver) return;
    const ro = new ResizeObserver(() => setNarrow(el.clientWidth < 560)); ro.observe(el); return () => ro.disconnect();
  }, []);
  const [cLat, cLon] = o.center || [20, 0];
  const rot = useMemo(() => [Math.max(-50, Math.min(50, cLat - 10)) * RAD, Math.PI / 2 - (cLon + 180) * RAD, 0], [cLat, cLon]);
  const pick = (it) => { setSel(it); setSpinOn(false); };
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
            <Cones items={items} onPick={pick} />
          </group>
          <Spinner g={g} spin={spin} />
          <Fit />
          <Fly g={g} target={target} reduce={reduce} />
          <OrbitControls makeDefault enablePan={false} minDistance={1.6} maxDistance={6} enableDamping onStart={() => setSpinOn(false)} />
        </Canvas>
      </Guard>
      <div className="q3d-ctl">
        <button type="button" onClick={() => setSpinOn(!spinOn)}>{spinOn ? t.pause : t.rotate}</button>
        <button type="button" onClick={o.onFlat}>{t.flat}</button>
      </div>
      {!(narrow && sel) && (
        <div className="q3d-lg">
          {o.groups.map((gr, i) => (filter < 0 || filter === i) ? <div key={i}><span style={{ background: gr.col }} />{gr.name}</div> : null)}
          <div className="q3d-lgn">{t.lgNote}</div>
        </div>
      )}
      {sel && (
        <div className={'q3d-card' + (narrow ? ' q3d-wide' : '')} role="dialog" aria-live="polite">
          <button type="button" className="q3d-x" aria-label={t.close} onClick={() => setSel(null)}>×</button>
          <div className="q3d-m">{sel.n}</div>
          <div className="q3d-p">{sel.c}</div>
          <div className="q3d-s">{sel.ty} · {sel.elTxt}</div>
          <div className="q3d-s">{t.lastFmt.replace('{y}', sel.lyTxt)}</div>
          <a href={sel.url} target="_blank" rel="noopener">{t.link}</a>
        </div>
      )}
    </div>
  );
}
