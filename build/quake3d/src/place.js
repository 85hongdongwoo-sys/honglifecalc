// USGS 장소 이름("83 km ENE of Puerto Ocopa, Peru")을 쪽 언어로 옮긴다.
// 거리·방향(16방위)·나라·지역 이름은 옮기고, 마을 이름은 자료 그대로 둔다.
import { DICT, LOWER, GEORGIA } from './dict.js';

const D16 = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW'];
const DIR = {
  zh: ['北', '东北偏北', '东北', '东北偏东', '东', '东南偏东', '东南', '东南偏南', '南', '西南偏南', '西南', '西南偏西', '西', '西北偏西', '西北', '西北偏北'],
  ja: ['北', '北北東', '北東', '東北東', '東', '東南東', '南東', '南南東', '南', '南南西', '南西', '西南西', '西', '西北西', '北西', '北北西'],
  // 튀르키예어: "…’nın 32 km doğu-güneydoğusunda"
  tr: ['kuzeyinde', 'kuzey-kuzeydoğusunda', 'kuzeydoğusunda', 'doğu-kuzeydoğusunda', 'doğusunda', 'doğu-güneydoğusunda', 'güneydoğusunda', 'güney-güneydoğusunda',
    'güneyinde', 'güney-güneybatısında', 'güneybatısında', 'batı-güneybatısında', 'batısında', 'batı-kuzeybatısında', 'kuzeybatısında', 'kuzey-kuzeybatısında'],
};
// 나침 낱말(north, northeast …) → 언어별
const W8 = ['north', 'northeast', 'east', 'southeast', 'south', 'southwest', 'west', 'northwest'];
const OF = { // "south of X"
  zh: ['以北', '东北方', '以东', '东南方', '以南', '西南方', '以西', '西北方'],
  ja: ['の北方', 'の北東方', 'の東方', 'の南東方', 'の南方', 'の南西方', 'の西方', 'の北西方'],
  tr: ['kuzeyi', 'kuzeydoğusu', 'doğusu', 'güneydoğusu', 'güneyi', 'güneybatısı', 'batısı', 'kuzeybatısı'],
};
const SIDE = { // "east coast", "northern X"
  zh: ['北', '东北', '东', '东南', '南', '西南', '西', '西北'],
  ja: ['北', '北東', '東', '南東', '南', '南西', '西', '北西'],
  tr: ['kuzey', 'kuzeydoğu', 'doğu', 'güneydoğu', 'güney', 'güneybatı', 'batı', 'kuzeybatı'],
};
const ADJ = ['northern', 'northeastern', 'eastern', 'southeastern', 'southern', 'southwestern', 'western', 'northwestern'];

let MISS = null; // 사전에 없던 이름을 모으는 곳 (시험용)
function lookup(name, lang, lon) {
  if (name === 'Georgia') return (lon != null && lon < 0 ? GEORGIA.us : GEORGIA.country)[lang];
  const n = name.replace(/^the /i, '');
  const v = DICT[name] || DICT[n] || LOWER[n.toLowerCase()];
  if (v) return v[lang];
  // 인도네시아어 "Kepulauan Talaud" = 탈라우드 제도
  const k = /^Kepulauan (.+)$/.exec(n);
  if (k) { const w = DICT[k[1] + ' Islands']; return w ? w[lang] : { zh: k[1] + '群岛', ja: k[1] + '諸島', tr: k[1] + ' Adaları' }[lang]; }
  return null;
}
function zhJoin(a) {
  let s = '';
  for (const x of a) { if (s && (/[A-Za-z0-9.)]$/.test(s) || /^[A-Za-z0-9]/.test(x))) s += ' '; s += x; }
  return s;
}

// "X, Y, Z" 꼴의 지역 이름(큰 것이 뒤) → 언어별로 잇기
function joinParts(parts, lang, lon) {
  const tr = parts.map((p) => {
    p = p.trim();
    let r = lookup(p, lang, lon);
    if (r != null) return r;
    // 부분 이름 끝의 " region" ("New Britain region, Papua New Guinea")
    const reg = / region$/i.test(p), q = reg ? p.replace(/ region$/i, '') : p;
    r = lookup(q, lang, lon);
    if (r == null) r = adjForm(q, lang, lon); // central/northern 등 꾸밈말
    if (r == null) { if (MISS) MISS.push(p); return p; }
    return reg ? r + { zh: '附近', ja: '付近', tr: ' bölgesi' }[lang] : r;
  });
  if (lang === 'zh') return zhJoin(tr.slice().reverse());
  if (lang === 'ja') return tr.slice().reverse().join('・');
  return tr.join(', ');
}

// "southern Xinjiang", "central Mid-Atlantic Ridge"
function adjForm(p, lang, lon) {
  const m = /^(northern|northeastern|eastern|southeastern|southern|southwestern|western|northwestern|central|south-central|north-central|east-central|west-central)\s+(.+)$/i.exec(p);
  if (!m) return null;
  const core = lookup(m[2], lang, lon);
  if (core == null) return null;
  const k = m[1].toLowerCase();
  let side;
  if (k === 'central') side = { zh: '中部', ja: '中部', tr: 'orta' }[lang];
  else if (/-central$/.test(k)) {
    const s = SIDE[lang][W8.indexOf(k.split('-')[0])];
    side = lang === 'tr' ? 'orta ' + s : s + '中部';
  } else {
    const s = SIDE[lang][ADJ.indexOf(k)];
    side = lang === 'tr' ? s : s + '部';
  }
  // 해령(Ridge/Rise)은 중국어로 「段」을 쓴다
  if (lang === 'zh') return core + (/海岭|海隆|中脊/.test(core) ? side.replace('部', '段') : side);
  if (lang === 'ja') return core + side;
  if (/Sırtı|Yükselimi/.test(core)) return core + ' (' + side + ' kesimi)';
  return side.charAt(0).toLocaleUpperCase('tr') + side.slice(1) + ' ' + core;
}

function area(p, lang, lon) {
  if (lang === 'tr') {
    // 튀르키예어: 꾸밈은 맨 앞 이름에만, 나라 이름은 뒤에 쉼표로 ("Hokkaido doğusu, Japonya")
    let s = p.trim(), reg = false;
    if (/ region$/i.test(s) && !DICT[s]) { reg = true; s = s.replace(/ region$/i, ''); }
    const parts = s.split(', ');
    if (parts.length > 1 && !/^(?:off|near) the|^offshore|^(?:north|northeast|east|southeast|south|southwest|west|northwest) of/i.test(parts[parts.length - 1])) {
      const tail = parts.pop();
      return areaOne(parts.join(', '), 'tr', lon, reg) + ', ' + joinParts([tail], 'tr', lon);
    }
    return areaOne(s, 'tr', lon, reg);
  }
  let s = p.trim(), region = false;
  if (/ region$/i.test(s) && !DICT[s]) { region = true; s = s.replace(/ region$/i, ''); }
  return areaOne(s, lang, lon, region);
}

// 튀르키예어: 뒤에 어미가 붙는 이름 안의 쉼표는 괄호로 ("Oregon, ABD kıyısı" → "Oregon (ABD) kıyısı")
const trParen = (x, lang) => (lang === 'tr' && x.indexOf(', ') > 0 ? x.replace(/^(.*?), (.+)$/, '$1 ($2)') : x);

function areaOne(s, lang, lon, region) {
  if (/ region$/i.test(s) && !DICT[s]) { region = true; s = s.replace(/ region$/i, ''); }
  let out = null, m;
  // "Peru-Ecuador border region"
  if ((m = /^(.+?)-(.+?) border$/i.exec(s))) {
    const a = joinParts([m[1]], lang, lon), b = joinParts([m[2]], lang, lon);
    out = lang === 'zh' ? a + '-' + b + '边境地区' : lang === 'ja' ? a + '・' + b + '国境付近' : a + '-' + b + ' sınır bölgesi';
    region = false;
  } else if ((m = /^(off|near) the (?:(north|northeast|east|southeast|south|southwest|west|northwest) )?coast of (.+)$/i.exec(s)) || (m = /^(offshore) ()(.+)$/i.exec(s))) {
    const x = trParen(joinParts(m[3].split(', '), lang, lon), lang), off = m[1].toLowerCase() !== 'near';
    const i = m[2] ? W8.indexOf(m[2].toLowerCase()) : -1, sd = i >= 0 ? SIDE[lang][i] : '';
    if (lang === 'zh') out = off ? x + sd + (sd ? '部' : '') + '近海' : x + sd + '海岸附近';
    else if (lang === 'ja') out = off ? x + (sd ? sd + '方' : '') + '沖' : x + (sd ? sd + '岸付近' : '沿岸');
    else out = off ? x + (sd ? ' ' + sd : '') + ' kıyısı açıkları' : x + (sd ? ' ' + sd : '') + ' kıyısı yakınları';
  } else if ((m = /^(north|northeast|east|southeast|south|southwest|west|northwest) of (?:the )?(.+)$/i.exec(s))) {
    const x = trParen(joinParts(m[2].split(', '), lang, lon), lang), i = W8.indexOf(m[1].toLowerCase());
    out = lang === 'tr' ? x + ' ' + OF.tr[i] : x + OF[lang][i];
  } else {
    out = joinParts(s.split(', '), lang, lon);
  }
  if (region) out = lang === 'zh' ? out + '附近' : lang === 'ja' ? out + '付近' : out + ' bölgesi';
  return out;
}

// 튀르키예어 소유격 어미(모음 조화) — 외국 마을 이름도 철자대로 붙인다
function trGen(name) {
  // 다른 글자의 점·악센트는 떼되 튀르키예어 모음 ö·ü 는 남긴다 (Gölcük → ’ün)
  let plain = name.toLocaleLowerCase('tr').normalize('NFD').replace(/([ou])\u0308/g, (_, c) => (c === 'o' ? 'ö' : 'ü')).replace(/[\u0300-\u036f]/g, '');
  if (/[^aeıioöuüy]y$/.test(plain)) plain = plain.slice(0, -1) + 'i'; // 영어식 끝 y(City, Olry)는 「i」 소리 → ’nin
  const v = plain.match(/[aeıioöuü]/g) || plain.match(/[aeiouy]/g);
  if (!/[a-zçğışöü]$/i.test(plain) || !v) return null;
  const last = v[v.length - 1], endV = /[aeıioöuü]$/.test(plain);
  const h = /[aı]/.test(last) ? 'ın' : /[ei]/.test(last) ? 'in' : /[ou]/.test(last) ? 'un' : 'ün';
  return '’' + (endV ? 'n' : '') + h;
}

export function placeName(place, lang, lat, lon) {
  if (!place || lang === 'en') return place || '';
  const m = /^(\d+(?:\.\d+)?)\s?km ([NSEW]{1,3}) of (.+)$/.exec(place.trim());
  if (!m) return area(place, lang, lon);
  const d = m[1], di = D16.indexOf(m[2]);
  const bits = m[3].split(', ');
  const town = bits.shift();
  const reg = bits.length ? joinParts(bits, lang, lon) : '';
  if (di < 0) return place;
  if (lang === 'zh') return (reg ? reg + ' ' : '') + town + ' ' + (DIR.zh[di].length === 1 ? '以' + DIR.zh[di] : DIR.zh[di] + '方向') + ' ' + d + ' 公里';
  if (lang === 'ja') return (reg ? reg + '、' : '') + town + 'の' + DIR.ja[di] + ' ' + d + ' km';
  if (lang === 'tr') {
    const g = trGen(town);
    return (g ? town + g : town) + ' ' + d + ' km ' + DIR.tr[di] + (reg ? ' (' + reg + ')' : '');
  }
  return place;
}

// 옮기지 못한 지역 이름 목록 (시험용)
export function misses(place, lang, lat, lon) {
  MISS = [];
  try { placeName(place, lang, lat, lon); return MISS; } finally { MISS = null; }
}
