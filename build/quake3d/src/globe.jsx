// 지진·화산 지구본이 함께 쓰는 조각 (지구 사진·경위선·돌리기·카메라 맞추기·오류 막이)
import { Component, useEffect, useMemo } from 'react';
import { useFrame, useLoader, useThree } from '@react-three/fiber';
import { TextureLoader, SRGBColorSpace, BufferGeometry, Float32BufferAttribute, Vector3 } from 'three';

export const RAD = Math.PI / 180;
export function v(lat, lon, r) {
  const p = (90 - lat) * RAD, t = (lon + 180) * RAD;
  return new Vector3(-r * Math.sin(p) * Math.cos(t), r * Math.cos(p), r * Math.sin(p) * Math.sin(t));
}

export function Earth({ url, onBg }) {
  const tex = useLoader(TextureLoader, url);
  useEffect(() => { tex.colorSpace = SRGBColorSpace; tex.anisotropy = 4; tex.needsUpdate = true; }, [tex]);
  return (
    <mesh onClick={(e) => { e.stopPropagation(); if (e.delta < 6) onBg(); }}>
      <sphereGeometry args={[1, 96, 96]} />
      <meshPhongMaterial map={tex} shininess={6} specular={0x222244} />
    </mesh>
  );
}

export function Graticule() {
  const geo = useMemo(() => {
    const pos = [];
    const seg = (a, b) => { pos.push(a.x, a.y, a.z, b.x, b.y, b.z); };
    for (let la = -60; la <= 60; la += 30) for (let lo = -180; lo < 180; lo += 4) seg(v(la, lo, 1.002), v(la, lo + 4, 1.002));
    for (let lo = -180; lo < 180; lo += 30) for (let la = -90; la < 90; la += 4) seg(v(la, lo, 1.002), v(la + 4, lo, 1.002));
    const g = new BufferGeometry(); g.setAttribute('position', new Float32BufferAttribute(pos, 3)); return g;
  }, []);
  return <lineSegments geometry={geo}><lineBasicMaterial color={0xffffff} transparent opacity={0.08} /></lineSegments>;
}

export function Spinner({ g, spin }) {
  useFrame((_, dt) => { if (spin.current && g.current) g.current.rotation.y += Math.min(dt, 0.1) * 0.09; });
  return null;
}

// 휴대폰처럼 세로로 긴 상자에서는 지구가 옆으로 잘리지 않게 카메라를 조금 뒤로
export function Fit() {
  const { camera, size } = useThree();
  useEffect(() => {
    const a = size.width / Math.max(1, size.height);
    const half = Math.atan(Math.tan(20 * RAD) * Math.min(1, a));
    const d = Math.max(3.45, 1 / Math.sin(half * 0.9));
    camera.position.setLength(Math.min(d, 5.8));
  }, [camera, size.width, size.height]);
  return null;
}

export class Guard extends Component {
  constructor(p) { super(p); this.state = { bad: false }; }
  static getDerivedStateFromError() { return { bad: true }; }
  componentDidCatch() { this.props.onFail && this.props.onFail(); }
  render() { return this.state.bad ? null : this.props.children; }
}
