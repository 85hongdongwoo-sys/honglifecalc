# 움직이는 3D 화면 8종 — 보고 (2026-12-26)

계산기 결과 아래에 「3D로 보기」 단추를 붙이고, 누를 때만 3D 를 불러옵니다. 커밋·푸시·배포는 하지 않았고, 배포 흐름(pages.yml)에도 아직 넣지 않았습니다.

## 붙인 쪽 (23쪽: 영어 12, 한국어 11)

| 종류 | 쪽 | 막대 | 물리 엔진 |
|---|---|---|---|
| 1 싣기 pack | convert/pallet-container-loading (영어만, 한국어 쪽 없음) | 팔레트 길이 | 씀(앞쪽 24개까지) |
| 2 던지기 projectile | science/projectile-motion | 각도 | 씀 |
| 3 빗면 incline | science/inclined-plane, science/friction | 기울기 | 씀 |
| 4 충돌 collision | science/elastic-collision | 반발계수 e | 씀 |
| 5 진자 pendulum, 용수철 spring | science/pendulum, science/hookes-law-spring | 줄 길이, k | 안 씀 |
| 6 부력 buoyancy | science/buoyancy | 물체 질량 | 안 씀 |
| 7 계단 stair, 지붕 roof | home/stair, home/roof-pitch-area | 한 단 최대 높이, 기울기 | 안 씀 |
| 8 달 moon, 정지궤도 geo | science/moon-phase, science/geostationary-orbit | 며칠 뒤, 자전 주기 | 안 씀 |

## 파일과 크기

| 파일 | 크기 | 압축 전송 | 언제 |
|---|---|---|---|
| sim3d-btn.js | 7.2 KB | 2.9 KB | 쪽을 열 때 |
| sim3d.js (three.js) | 620 KB | 165 KB | 단추를 누를 때 |
| sim3d-phys.js (rapier 0.14.0) | 2,062 KB | 767 KB | 누를 때, 1–4번만 |

- 원본: src/sim3d.js(화면), sim3d-math.js(식), sim3d-sim.js(물리 기록), sim3d-phys.js(물리 묶음), sim3d-text.js(글자), sim3d-btn.js(단추).
- rapier 최신판(0.21)은 압축해도 1.65MB 라 절반 크기인 0.14.0 으로 고정.
- 사용 허락 글은 THIRD-PARTY-NOTICES-sim3d.txt(three MIT, rapier Apache-2.0 전문). 기존 알림 파일·묶음은 다시 만들어도 바뀌지 않음.

## 숫자와 움직임

- 화면 숫자는 쪽 calc() 와 같은 식. 물리 엔진은 미리 돌려 기록하고, 공식과 5% 넘게 다르거나 물리 묶음을 못 받으면 공식대로 움직임.
- 진자는 운동 방정식으로 푼 모양을 쪽의 「진폭 보정 주기」에 맞춰 움직임. 큰 각에서는 쪽의 근사식 자체가 정확한 값과 달라짐(90° 약 0.4%, 150° 약 9%).
- 싣기 상자는 틈이 좁으면 서로 밀려 어긋나서 위아래로만 움직이게 함.
- 그림만을 위해 정한 값: 빗면 길이 5m, 짐 높이, 벽 높이, 사람 키 1.7m, 계단 폭 0.9m. 화면에 적어 둠. 그림에는 한 단에 1,500개까지만 그리고, 넘으면 보이는 개수를 따로 적음.

## 시험 (test/sim3d.test.mjs): 통과 8,340, 실패 0

- 쪽 calc() 를 그대로 꺼내 무작위 값 300개씩 23쪽에서 견줌: 모두 같음. 싣기는 자리 수 = 개수, 겹침 없음도 확인.
- 물리 ↔ 공식 가장 큰 차이: 던지기 0.11%, 빗면 0.05%, 충돌 1.98%(반발계수 포함, 400번), 싣기 0.37%.
- 실제 창 23쪽 × 390·1280: 숫자가 쪽과 같음, 글자·단추 잘림 없음, 막대가 입력칸을 안 건드림, 화면 밖이면 멈춤, 닫고 다시 열기, 오류 없음.
- 두 손가락 확대, 동작 줄이기, WebGL 없음, 물리 묶음 못 받음, 이상한 값 넣기.
- 소프트웨어 그리기로만 확인함. 실제 휴대폰은 확인하지 못함.

## 넣는 방법 (담당자)

pages.yml 의 patch_edu3d.py 단계 다음, patch_minify.py 앞에:

    - name: 움직이는 3D 23쪽 단추 (build/quake3d, 누를 때만 불러옴)
      continue-on-error: true
      run: python3 build/patch_sim3d.py _site

## 따로 고칠 거리 (이번에 손대지 않음)

- 싣기 쪽 계산기에 팔레트 길이나 너비로 0 을 넣으면 `for(i=1;i*p<=L;i++)` 가 끝나지 않아 창이 멈춤. 「0.5」를 치는 도중에도 생김. calc() 에 a<=0, b<=0 막기가 필요함.
- 던지기 쪽은 아래로 던질 때(각도 음수) 최고 높이가 던진 높이보다 크게 나옴. 3D 에서는 이때 그 줄을 뺌.
