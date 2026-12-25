// 3D 화면 안 글자 (한국어·영어)
const r1 = (x) => +x.toPrecision(3);
export const KO = {
  loc: 'ko-KR', again: '다시', play: '움직이기', drag: '끌어서 돌리기 · 두 손가락으로 확대', dragPc: '끌어서 돌리기 · 휠로 확대', s: '초', d: '일', h: '시간',
  only3d: '막대로 바꾼 값은 이 3D에서만 쓰여요. 위 계산기 값은 그대로예요.', bad: '위 계산기 칸의 값을 확인해 주세요. 이 값으로는 3D를 그릴 수 없어요.',
  speed: (k) => (k === 1 ? '실제 빠르기' : k > 1 ? r1(k).toLocaleString('ko-KR') + '배 빠르게' : r1(1 / k).toLocaleString('ko-KR') + '배 느리게'),
  sl: { pack: '팔레트 길이', projectile: '던지는 각도', incline: '기울기', collision: '반발계수 e', pendulum: '줄 길이', spring: '용수철 상수 k', buoyancy: '물체 질량', stair: '한 단 최대 높이', roof: '지붕 기울기', moon: '며칠 뒤', geo: '자전 주기' },
  note: {
    pack: '개수는 위 계산기와 같은 배치로 셌어요. 짐 높이는 그림용이에요.', projectile: '공기 저항은 뺐어요. 점은 같은 시간 간격이에요.', incline: '빗면 길이는 5m로 그렸어요. 멈춤·미끄럼 마찰계수는 같은 값으로 봤어요.',
    collision: 'e = 1이면 튕겨 나가고, 0이면 붙어서 함께 가요. 공 크기는 질량에 맞췄어요.', pendulum: '흔들리는 주기는 진폭 보정한 값이에요. 공기 저항은 뺐어요.', spring: '마찰이 없을 때의 움직임이에요. 늘어난 길이는 잘 보이게 키웠어요.', buoyancy: '같은 부피의 네모 상자로 그렸어요. 출렁임은 보기용이고, 잠긴 비율은 계산 값이에요.',
    stair: '사람은 키 1.7m, 계단 폭은 0.9m로 그렸어요.', roof: '벽 높이는 그림용이에요. 치수에는 처마까지 들어 있어요.', moon: '크기와 거리는 실제 비율이 아니에요. 달 모양은 북반구에서 본 모습이에요.', geo: '행성 크기와 궤도 거리는 실제 비율, 위성은 크게 그렸어요.' },
  layers: '쌓는 단', inOne: '1단으로', inTwo: '2단으로', lenOnly: '세로로만', crossOnly: '가로로만', drawn: '그림에 보이는 개수', asIs: '넣은 방향', turned: '90° 돌린 것',
  range: '날아간 거리', flight: '떠 있는 시간', hmax: '가장 높은 곳', impact: '닿을 때 속도', noFly: '바로 땅에 닿아요',
  slides: '미끄러져요', stays: '멈춰 있어요', acc: '가속도', maxF: '최대 마찰력', normal: '수직항력', repose: '미끄러지기 시작하는 각', along: '내려가려는 힘', up: '밀어 올리는 힘', slideT: '5m 내려가는 시간', pull: '내려가려는 힘', fric: '마찰력',
  v1: '1번 충돌 뒤', v2: '2번 충돌 뒤', lost: '잃은 운동에너지', before: '부딪치기 전', after: '부딪친 뒤', never: '빠르기가 같아 부딪치지 않아요',
  T0: '작은 진폭 주기', Tc: '진폭 보정 주기', freq: '진동수', swings: (n) => n + '번 왕복', force: '힘', energy: '저장된 에너지', period: '주기', rest: '제자리',
  result: '결과', floats: '떠요', sinks: '가라앉아요', under: '잠긴 비율', Fb: '다 잠겼을 때 부력', net: '부력 − 무게', weight: '무게', buoy: '부력', underTag: (x) => x + '% 잠김',
  risers: '단 수', riser: '한 단 높이', run: '전체 길이', pitch: '경사', comfy: '편한 범위', step: (a, b) => a + ' / ' + b + '단',
  area: '지붕 넓이', rafter: '서까래 길이', ridge: '용마루 높이', pitch12: '물매',
  phase: '달 모양', phases: ['삭 (신월)', '초승달', '상현달', '상현망간의 달', '보름달', '하현망간의 달', '하현달', '그믐달'], age: '월령', lit: '밝은 면', sun: '해', earth: '지구', moon: '달', fromEarth: '지구에서 본 달', days: (n) => (n ? n + '일 뒤' : '그날'),
  orbit: '궤도 반지름', alt: '고도', vel: '위성 속도', ratio: '행성 반지름의', x: '배', inside: '행성 안쪽이라 돌 수 없어요', turn: (x) => x + '시간에 한 바퀴, 늘 같은 곳 위',
};
export const EN = {
  loc: 'en-US', again: 'Replay', play: 'Play', drag: 'Drag to turn · pinch to zoom', dragPc: 'Drag to turn · scroll to zoom', s: ' s', d: ' days', h: ' h',
  only3d: 'The slider changes this 3D view only. The calculator above stays as it is.', bad: 'Please check the values in the calculator above. They cannot be drawn in 3D.',
  speed: (k) => (k === 1 ? 'real speed' : k > 1 ? r1(k).toLocaleString('en-US') + '× faster' : r1(1 / k).toLocaleString('en-US') + '× slower'),
  sl: { pack: 'Pallet length', projectile: 'Launch angle', incline: 'Slope', collision: 'Bounce e', pendulum: 'Length', spring: 'Spring constant k', buoyancy: 'Object mass', stair: 'Max riser', roof: 'Roof pitch', moon: 'Days later', geo: 'Rotation' },
  note: {
    pack: 'Counted with the same layouts as the calculator above. Load height is only for the picture.', projectile: 'No air drag. Dots are equal time steps.', incline: 'The ramp is drawn 5 m long. Static and sliding friction use the same μ.',
    collision: 'e = 1 bounces fully, 0 sticks together. Ball size follows mass.', pendulum: 'It swings at the amplitude-corrected period, with no air drag.', spring: 'Motion without friction. The stretch is enlarged so you can see it.', buoyancy: 'Drawn as a cube of the same volume. The bobbing is for show; the share under water is the calculated one.',
    stair: 'The person is 1.7 m tall and the stairs are 0.9 m wide.', roof: 'Wall height is only for the picture. Outer sizes include the overhang.', moon: 'Sizes and distances are not to scale. Moon shape as seen from the northern hemisphere.', geo: 'Planet and orbit are to scale; the satellite is enlarged.' },
  layers: 'Layers', inOne: 'One layer', inTwo: 'Two layers', lenOnly: 'Lengthwise only', crossOnly: 'Crosswise only', drawn: 'Shown in the picture', asIs: 'as entered', turned: 'turned 90°',
  range: 'Range', flight: 'Flight time', hmax: 'Max height', impact: 'Impact speed', noFly: 'It lands right away',
  slides: 'It slides', stays: 'It stays put', acc: 'Acceleration', maxF: 'Max friction', normal: 'Normal force', repose: 'Starts to slide at', along: 'Force along slope', up: 'Force to push up', slideT: 'Time to slide 5 m', pull: 'Downhill pull', fric: 'Friction',
  v1: 'Ball 1 after', v2: 'Ball 2 after', lost: 'Energy lost', before: 'Before', after: 'After', never: 'Same speed, so they never meet',
  T0: 'Period, small swing', Tc: 'Period, corrected', freq: 'Frequency', swings: (n) => n + (n === 1 ? ' swing' : ' swings'), force: 'Force', energy: 'Stored energy', period: 'Period', rest: 'rest',
  result: 'Result', floats: 'It floats', sinks: 'It sinks', under: 'Under water', Fb: 'Buoyant force, fully submerged', net: 'Buoyancy − weight', weight: 'Weight', buoy: 'Buoyancy', underTag: (x) => x + '% under',
  risers: 'Risers', riser: 'Riser height', run: 'Total run', pitch: 'Pitch', comfy: 'comfortable', step: (a, b) => 'Step ' + a + ' / ' + b,
  area: 'Roof area', rafter: 'Rafter', ridge: 'Ridge height', pitch12: 'Pitch',
  phase: 'Phase', phases: ['New moon', 'Waxing crescent', 'First quarter', 'Waxing gibbous', 'Full moon', 'Waning gibbous', 'Last quarter', 'Waning crescent'], age: 'Moon age', lit: 'Lit', sun: 'Sun', earth: 'Earth', moon: 'Moon', fromEarth: 'Seen from Earth', days: (n) => (n ? '+' + n + (n === 1 ? ' day' : ' days') : 'that day'),
  orbit: 'Orbit radius', alt: 'Altitude', vel: 'Satellite speed', ratio: 'Orbit in planet radii', x: '', inside: 'Inside the planet, not possible', turn: (x) => 'One turn in ' + x + ' h, above one spot',
};
