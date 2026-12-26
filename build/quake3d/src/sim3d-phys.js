// 물리 엔진 묶음 — 움직임이 필요한 화면(싣기·던지기·빗면·충돌)에서만 불러온다
import R from '@dimforge/rapier3d-compat';
import { simPack, simProjectile, simIncline, simCollision } from './sim3d-sim.js';
window.HLSIMPHYS = R.init().then(() => ({ pack: (a, b, c) => simPack(R, a, b, c), projectile: (v) => simProjectile(R, v), incline: (v) => simIncline(R, v), collision: (v) => simCollision(R, v) }));
