// R3F 가 'three' 전체(약 700KB)를 끌어오지 않게, R3F 안쪽에서 쓰는 것과
// 이 지구본이 JSX 로 쓰는 것만 내보낸다 (build.mjs 가 R3F 의 'three' 를 이 파일로 돌린다).
export {
  // R3F 안쪽에서 쓰는 것
  Vector3, Vector2, Scene, Raycaster, Layers, WebGLRenderer, PerspectiveCamera, OrthographicCamera, Object3D, Color, Clock, ColorManagement,
  SRGBColorSpace, LinearSRGBColorSpace, NoToneMapping, ACESFilmicToneMapping, PCFSoftShadowMap, PCFShadowMap, VSMShadowMap, BasicShadowMap,
  UnsignedByteType, RGBAFormat,
  // 지구본 JSX 에 쓰는 것 (<mesh>, <sphereGeometry> …)
  Group, Mesh, InstancedMesh, LineSegments, SphereGeometry, CircleGeometry, RingGeometry, MeshPhongMaterial, MeshBasicMaterial, LineBasicMaterial,
  AmbientLight, DirectionalLight, BufferGeometry,
  // 화산 지구본 (volcano.jsx): <coneGeometry>, <meshLambertMaterial>
  ConeGeometry, MeshLambertMaterial,
  // 세계 시간 지구본 (timeglobe.jsx): <shaderMaterial> 낮밤 그림
  ShaderMaterial,
} from 'three';
