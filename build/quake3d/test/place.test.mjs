// 장소 이름 옮기기 시험: node test/place.test.mjs [quake_week.json 경로]
// 1) 정해 둔 예시가 기대한 글자와 같은지  2) 받아 둔 USGS 자료의 모든 장소에서
//    중·일·튀르키예어로 옮기지 못한 지역 이름이 남지 않는지  3) 화면 글자가 모든 언어에 다 있는지
import { readFileSync, existsSync } from 'node:fs';
import { placeName, misses } from '../src/place.js';
import { UI, pageLang } from '../src/i18n.js';
import { ringPick, ringMax, RING_N } from '../src/rings.js';

let fail = 0;
const eq = (a, b, msg) => { if (a !== b) { fail++; console.log('FAIL', msg, '\n  got ', a, '\n  want', b); } };

const CASES = [
  ['83 km ENE of Puerto Ocopa, Peru', -10.7, -73.7, {
    zh: '秘鲁 Puerto Ocopa 东北偏东方向 83 公里', ja: 'ペルー、Puerto Ocopaの東北東 83 km', tr: 'Puerto Ocopa’nın 83 km doğu-kuzeydoğusunda (Peru)', en: '83 km ENE of Puerto Ocopa, Peru' }],
  ['32 km ESE of Erciş, Turkey', 38.9, 43.7, {
    zh: '土耳其 Erciş 东南偏东方向 32 公里', ja: 'トルコ、Ercişの東南東 32 km', tr: 'Erciş’in 32 km doğu-güneydoğusunda (Türkiye)' }],
  ['54 km W of Atka, Alaska', 52.2, -175, { zh: '美国阿拉斯加州 Atka 以西 54 公里', ja: 'アメリカ・アラスカ州、Atkaの西 54 km', tr: 'Atka’nın 54 km batısında (Alaska, ABD)' }],
  ['south of the Fiji Islands', -26, 178.6, { zh: '斐济群岛以南', ja: 'フィジー諸島の南方', tr: 'Fiji Adaları güneyi' }],
  ['Pacific-Antarctic Ridge', -56, -141, { zh: '太平洋-南极海岭', ja: '太平洋南極海嶺', tr: 'Pasifik-Antarktika Sırtı' }],
  ['Southwest Indian Ridge', -31, 58, { zh: '西南印度洋海岭', ja: '南西インド洋海嶺', tr: 'Güneybatı Hint Sırtı' }],
  ['Kermadec Islands, New Zealand', -30, -178, { zh: '新西兰克马德克群岛', ja: 'ニュージーランド・ケルマデック諸島', tr: 'Kermadec Adaları, Yeni Zelanda' }],
  ['South Sandwich Islands region', -57, -25, { zh: '南桑威奇群岛附近', ja: 'サウスサンドウィッチ諸島付近', tr: 'Güney Sandwich Adaları bölgesi' }],
  ['Izu Islands, Japan region', 29, 141, { zh: '日本伊豆群岛附近', ja: '日本・伊豆諸島付近', tr: 'Izu Adaları bölgesi, Japonya' }],
  ['central Mid-Atlantic Ridge', 1, -26, { zh: '大西洋中脊中段', ja: '大西洋中央海嶺中部', tr: 'Orta Atlantik Sırtı (orta kesimi)' }],
  ['north of Svalbard', 86, 29, { zh: '斯瓦尔巴群岛以北', ja: 'スヴァールバル諸島の北方', tr: 'Svalbard kuzeyi' }],
  ['off the east coast of Honshu, Japan', 38, 143, { zh: '日本本州东部近海', ja: '日本・本州東方沖', tr: 'Honşu doğu kıyısı açıkları, Japonya' }],
  ['25 km SW of Ensenada, B.C., MX', 31.7, -116.8, { zh: '墨西哥下加利福尼亚州 Ensenada 西南方向 25 公里', ja: 'メキシコ・バハ・カリフォルニア州、Ensenadaの南西 25 km' }],
  ['10 km S of Tbilisi, Georgia', 41.6, 44.8, { zh: '格鲁吉亚 Tbilisi 以南 10 公里' }],
  ['5 km NE of Macon, Georgia', 32.9, -83.6, { zh: '美国佐治亚州 Macon 东北方向 5 公里' }],
  ['Peru-Ecuador border region', -3.5, -80, { zh: '秘鲁-厄瓜多尔边境地区', ja: 'ペルー・エクアドル国境付近', tr: 'Peru-Ekvador sınır bölgesi' }],
  // 검토(REVIEW_FINAL17)에서 고친 것: 튀르키예어 ö·ü 모음 조화, 영어식 끝 y, 이름 속 쉼표, 일본어 「沿岸」
  ['6 km N of Gölcük, Turkey', 40.8, 29.8, { tr: 'Gölcük’ün 6 km kuzeyinde (Türkiye)' }],
  ['12 km S of Ürgüp, Turkey', 38.5, 34.9, { tr: 'Ürgüp’ün 12 km güneyinde (Türkiye)' }],
  ['20 km E of Hualien City, Taiwan', 24, 121.8, { tr: 'Hualien City’nin 20 km doğusunda (Tayvan)' }],
  ['off the coast of Oregon', 44, -126, { zh: '美国俄勒冈州近海', ja: 'アメリカ・オレゴン州沖', tr: 'Oregon (ABD) kıyısı açıkları' }],
  ['near the coast of central Chile', -33, -72, { zh: '智利中部海岸附近', ja: 'チリ中部沿岸', tr: 'Orta Şili kıyısı yakınları' }],
  ['near the east coast of Honshu, Japan', 38, 142, { ja: '日本・本州東岸付近' }],
];
for (const [p, la, lo, want] of CASES) for (const [l, w] of Object.entries(want)) eq(placeName(p, l, la, lo), w, l + ' ' + p);

// 자주 나오는 USGS 지역 이름 — 옮기지 못한 이름이 남으면 안 됨
const COVER = ["Fiji region","Tonga region","Vanuatu region","south of the Kermadec Islands","Loyalty Islands","southeast of the Loyalty Islands","Santa Cruz Islands region","Solomon Islands","New Britain region, Papua New Guinea","Bougainville region, Papua New Guinea","eastern New Guinea region, Papua New Guinea","Banda Sea","Molucca Sea","Ceram Sea","Talaud Islands, Indonesia","Kepulauan Talaud, Indonesia","southern Sumatra, Indonesia","northern Sumatra, Indonesia","Mindanao, Philippines","Philippine Islands region","Luzon, Philippines","Taiwan region","Ryukyu Islands, Japan","Bonin Islands, Japan region","near the east coast of Honshu, Japan","Hokkaido, Japan region","Kuril Islands","east of the Kuril Islands","Komandorskiye Ostrova region","near the east coast of the Kamchatka Peninsula, Russia","off the east coast of Kamchatka","Andreanof Islands, Aleutian Islands, Alaska","Fox Islands, Aleutian Islands, Alaska","Rat Islands, Aleutian Islands, Alaska","Gulf of Alaska","Alaska Peninsula","central Alaska","southern Alaska","off the coast of Oregon","off the coast of Northern California","Gulf of California","Revillagigedo Islands region","off the coast of Jalisco, Mexico","near the coast of Guerrero, Mexico","Oaxaca, Mexico","Chiapas, Mexico","off the coast of Central America","near the coast of Nicaragua","Panama-Colombia border region","south of Panama","Galapagos Triple Junction region","Galápagos Islands, Ecuador region","northern East Pacific Rise","central East Pacific Rise","southern East Pacific Rise","southeast of Easter Island","Easter Island region","West Chile Rise","off the coast of Atacama, Chile","near the coast of central Chile","offshore Bio-Bio, Chile","Chile-Argentina border region","Jujuy, Argentina","Santiago del Estero, Argentina","Scotia Sea","Drake Passage","South Georgia Island region","South Shetland Islands","Prince Edward Islands region","Crozet Islands region","Kerguelen Islands region","Mid-Indian Ridge","Central Indian Ridge","Southeast Indian Ridge","Owen Fracture Zone region","Carlsberg Ridge","Andaman Islands, India region","Nicobar Islands, India region","Arabian Sea","Gulf of Aden","Red Sea","Hindu Kush region, Afghanistan","Tajikistan-Xinjiang border region","Kyrgyzstan-Xinjiang border region","southern Xinjiang, China","western Xizang","eastern Xizang","Nepal-India border region","Myanmar-India border region","Myanmar-China border region","India-Bangladesh border region","Crete, Greece","Dodecanese Islands, Greece","Aegean Sea","Ionian Sea","eastern Mediterranean Sea","Cyprus region","Azores Islands region","Azores-Cape St. Vincent Ridge","northern Mid-Atlantic Ridge","southern Mid-Atlantic Ridge","Reykjanes Ridge","Iceland region","Jan Mayen Island region","Greenland Sea","north of Svalbard","Svalbard region","Knipovich Ridge","Leeward Islands","Puerto Rico region","Mona Passage","Virgin Islands region","Cayman Islands region","Caribbean Sea","Macquarie Island region","Balleny Islands region","Pacific-Antarctic Ridge","south of Africa","Bouvet Island region","Tristan da Cunha region","Ascension Island region","south of the Mariana Islands","Guam region","Northern Mariana Islands","Mariana Islands region","Samoa Islands region","Wallis and Futuna","New Caledonia","Vancouver Island, Canada region","Haida Gwaii, Canada","off the coast of British Columbia","Kodiak Island region, Alaska","Kenai Peninsula, Alaska","Unimak Island region, Alaska","Bering Sea","Sea of Okhotsk","Sea of Japan","East China Sea","Philippine Sea","Celebes Sea","Flores Sea","Savu Sea","Bismarck Sea","Solomon Sea","Coral Sea","Tasman Sea","Banda Sea","Java, Indonesia","south of Java, Indonesia","Bali region, Indonesia","Lombok region, Indonesia","Sumbawa region, Indonesia","Flores region, Indonesia","Timor region","Halmahera, Indonesia","Minahasa, Sulawesi, Indonesia","Seram, Indonesia","Papua, Indonesia","near the north coast of Papua, Indonesia","Admiralty Islands region, Papua New Guinea","New Ireland region, Papua New Guinea","Indian Ocean Triple Junction","western Indian-Antarctic Ridge","south Indian Ocean","South Indian Ocean","North Atlantic Ocean","Central America","10 km NE of Pahala, Hawaii","3 km SSW of Volcano, HI","4 km W of Cobb, CA","12 km E of Ridgecrest, CA","20 km N of Tonopah, NV","5 km S of Stanley, Idaho","8 km SE of Pawnee, Oklahoma","15 km WNW of Toyah, Texas","2 km N of Lincoln, Montana","10 km SW of Ponce, Puerto Rico","100 km NNE of Hihifo, Tonga","50 km S of Isangel, Vanuatu","Mauritius - Reunion region","off the coast of Ecuador","northern Peru","central Peru","southern Peru","near the coast of southern Peru","Bolivia","western Brazil","Tonga Islands","Kermadec Islands region","Taiwan","Lake Baikal region, Russia"];
for (const p of COVER) for (const l of ['zh', 'ja', 'tr']) {
  const m = misses(p, l, 0, /Hawaii|, HI|, CA|, NV|Idaho|Oklahoma|Texas|Montana|Puerto Rico/.test(p) ? -100 : 10);
  if (m.length) { fail++; console.log('FAIL 사전에 없음', l, p, m); }
}

// 받아 둔 자료 전체
const files = process.argv.slice(2).filter(existsSync);
let n = 0;
const left = {};
for (const f of files) {
  const j = JSON.parse(readFileSync(f, 'utf8'));
  for (const ft of j.features || []) {
    const p = ft.properties.place || '', [lo, la] = ft.geometry.coordinates;
    n++;
    for (const l of ['zh', 'ja', 'tr']) {
      const m = misses(p, l, la, lo);
      if (m.length) (left[l] = left[l] || new Set()).add(m.join('; ') + '  ← ' + p);
      const out = placeName(p, l, la, lo);
      if (!out) { fail++; console.log('FAIL empty', l, p); }
    }
  }
}
for (const [l, s] of Object.entries(left)) { fail += s.size; console.log('FAIL 사전에 없음', l, [...s]); }

// 화면 글자: 모든 언어가 같은 열쇠를 가지는지, 영어 낱말이 다른 언어에 남지 않았는지
const keys = Object.keys(UI.en);
for (const l of Object.keys(UI)) for (const k of keys) if (UI[l][k] == null) { fail++; console.log('FAIL 글자 없음', l, k); }
for (const l of ['zh', 'ja']) for (const k of keys) {
  const s = JSON.stringify(UI[l][k]).replace(/USGS|WebGL|3D|M\{a\}|M\{m\}|M5|M6|M4|km/g, '');
  if (/[A-Za-z]{2,}/.test(s)) { fail++; console.log('FAIL 영어 남음', l, k, UI[l][k]); }
}
const trEn = /\b(the|view|map|loading|pause|rotate|depth|event|page|close)\b/i;
for (const k of keys) if (trEn.test(JSON.stringify(UI.tr[k]).replace(/USGS|WebGL/g, ''))) { fail++; console.log('FAIL 영어 남음 tr', k); }
// 날짜 형식(쪽 언어)
eq(pageLang({ lang: 'tr', cc: 'tr' }, 'en-TR').loc, 'tr-TR', 'tr 쪽의 날짜 형식');
eq(pageLang({ lang: 'en', cc: 'in' }, 'en-IN').loc, 'en-IN', 'in 쪽');
eq(pageLang({ lang: 'zh', cc: 'zh' }, 'zh-Hans').loc, 'zh-CN', 'zh 쪽');
eq(pageLang({ lang: 'ja', cc: 'jp' }, 'ja-JP').loc, 'ja-JP', 'jp 쪽');

// 물결 고리: 최근 24시간 지진 먼저(강한 순), 모자라면 강한 지진으로 채워 최대 RING_N 개
{
  const now = Date.UTC(2026, 11, 25), H = 3600000;
  const L = [[0, 0, 10, 4.6, now - 2 * H], [0, 0, 10, 7.1, now - 72 * H], [0, 0, 10, 5.2, now - 5 * H], [0, 0, 10, 4.5, now - 30 * H]];
  const r = ringPick(L, now).map((q) => q[3]);
  eq(r.join(','), '5.2,4.6,7.1,4.5', '물결 고리 고르기');
  const many = Array.from({ length: 40 }, (_, i) => [0, 0, 10, 4.5 + i / 10, now - H]);
  eq(ringPick(many, now).length, RING_N, '물결 고리 최대 개수');
  if (!(ringMax(7) > ringMax(5) && ringMax(5) > ringMax(4.5))) { fail++; console.log('FAIL 물결 크기'); }
}
console.log(`places checked: ${n} (${files.length} files), cases: ${CASES.length}, coverage names: ${COVER.length}, fails: ${fail}`);
process.exit(fail ? 1 : 0);
