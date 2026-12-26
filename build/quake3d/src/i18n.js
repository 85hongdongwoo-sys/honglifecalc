// 3D 지구본 화면 글자 — 쪽 언어별 (en: 미국·캐나다·뉴질랜드·인도·필리핀·영어 공용, zh: 간체, ja, tr)
export const UI = {
  en: {
    btn: '3D view', pause: 'Pause', rotate: 'Rotate', flat: '2D map', loading: 'Loading 3D globe…',
    noGL: '3D view isn’t available in this browser (WebGL is turned off). The 2D map keeps working.',
    fail: 'The 3D globe couldn’t be loaded. The 2D map keeps working.',
    lg: ['M{a}–5', 'M5–6', 'M6+'], lgLow: 'Below M5', lgNote: 'Stalk height = magnitude (depth in the card)',
    mag: 'M{m}', depth: 'Depth {d} km', link: 'USGS event page ↗', close: 'Close', aria: '3D globe of recent earthquakes',
  },
  zh: {
    btn: '3D 地球', pause: '暂停', rotate: '旋转', flat: '平面地图', loading: '正在加载 3D 地球…',
    noGL: '此浏览器无法显示 3D 地球（未开启 WebGL），平面地图仍可正常使用。',
    fail: '3D 地球加载失败，平面地图仍可正常使用。',
    lg: ['{a}–5 级', '5–6 级', '6 级以上'], lgLow: '5 级以下', lgNote: '柱高 = 震级（深度见信息卡）',
    mag: '{m} 级', depth: '深度 {d} 公里', link: 'USGS 详情页 ↗', close: '关闭', aria: '最新地震 3D 地球',
  },
  ja: {
    btn: '3D表示', pause: '停止', rotate: '回転', flat: '平面地図', loading: '3D地球を読み込み中…',
    noGL: 'このブラウザでは3D表示を使えません（WebGLが無効です）。平面地図はそのまま使えます。',
    fail: '3D地球を読み込めませんでした。平面地図はそのまま使えます。',
    lg: ['M{a}–5', 'M5–6', 'M6以上'], lgLow: 'M5未満', lgNote: '柱の高さ＝規模（深さはカードに表示）',
    mag: 'M{m}', depth: '深さ {d} km', link: 'USGSの詳細ページ ↗', close: '閉じる', aria: '最近の地震の3D地球儀',
  },
  tr: {
    btn: '3D görünüm', pause: 'Durdur', rotate: 'Döndür', flat: 'Düz harita', loading: '3D küre yükleniyor…',
    noGL: 'Bu tarayıcıda 3D görünüm kullanılamıyor (WebGL kapalı). Düz harita çalışmaya devam ediyor.',
    fail: '3D küre yüklenemedi. Düz harita çalışmaya devam ediyor.',
    lg: ['M{a}–5', 'M5–6', 'M6 ve üzeri'], lgLow: 'M5’ten küçük', lgNote: 'Çubuk yüksekliği = büyüklük (derinlik kartta)',
    mag: 'M{m}', depth: 'Derinlik {d} km', link: 'USGS olay sayfası ↗', close: 'Kapat', aria: 'Son depremlerin 3D küresi',
  },
};

// 쪽 언어·지역 → 날짜·숫자 형식 (html lang 이 쪽 언어와 다르면 나라 기본값)
const LOC = { us: 'en-US', ca: 'en-CA', nz: 'en-NZ', in: 'en-IN', ph: 'en-PH', en: 'en', jp: 'ja-JP', tr: 'tr-TR', zh: 'zh-CN' };
export function pageLang(cfg, htmlLang) {
  const lang = UI[cfg && cfg.lang] ? cfg.lang : 'en';
  const h = String(htmlLang || '');
  let loc = h.split('-')[0] === lang ? h : (LOC[cfg && cfg.cc] || lang);
  if (lang === 'zh') loc = 'zh-CN';
  return { lang, loc, t: UI[lang] };
}
