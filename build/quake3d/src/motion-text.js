// 매님 움직이는 그래프 글자. 첫 줄 = 막대(값 조절) 이름
const X = {
  en: { lens: ['Object distance (cm)', 'object', 'image', 'Image distance', 'Image height', 'Real image, upside down', 'Virtual image, upright', 'The object is at the focal point, so the rays leave parallel.', 'The image is too far away to fit in the picture.'],
    wave: ['Wavelength λ (m)', 'Wave speed', 'Period', 'The dot only moves up and down. The wave itself moves sideways.', 'one wavelength'],
    exp: ['Rate per period (%)', 'After {n} periods', 'Doubles every', 'Halves every', 'periods', 'start', 'After 1 period', 'period'],
    tri: ['Side c', 'Area', 'Angles A, B, C'],
    beam: ['Load', 'Max deflection', 'The bend is drawn larger than real so you can see it.', 'Not drawn to scale.', 'times larger'] },
  ko: { lens: ['물체 거리 (cm)', '물체', '상', '상까지 거리', '상 높이', '거꾸로 선 실상', '바로 선 허상', '물체가 초점에 있어서 빛이 나란히 나갑니다.', '상이 너무 멀어서 그림 밖에 있습니다.'],
    wave: ['파장 λ (m)', '파동 속력', '주기', '점은 위아래로만 움직이고, 파동은 옆으로 나아갑니다.', '한 파장'],
    exp: ['한 기간 증가율 (%)', '{n}기간 뒤', '두 배 되는 데', '절반 되는 데', '기간', '처음', '{n}기간 뒤', '기간'],
    tri: ['변 c', '넓이', '각 A, B, C'],
    beam: ['하중', '최대 처짐', '휘는 모습이 보이도록 실제보다 크게 그렸습니다.', '실제 비율대로 그린 그림이 아닙니다.', '배 크게'] },
  ja: { tri: ['辺 c', '面積', '角 A・B・C'] }, 'zh-hant': { tri: ['邊 c', '面積', '角 A、B、C'] }, ru: { tri: ['Сторона c', 'Площадь', 'Углы A, B, C'] },
};
export const words = (lang, kind) => { const l = String(lang).toLowerCase(), k = /^zh-(hant|tw|hk)/.test(l) ? 'zh-hant' : l.slice(0, 2); return X[k] && X[k][kind]; };
