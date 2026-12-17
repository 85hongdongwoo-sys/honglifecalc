"""India: land area converter – bigha (state-wise), biswa, katha, chatak, cent/decimal, guntha, kuncham, ground,
marla, kanal, sq yard (gaj), sq ft, sq m, acre, hectare.
Only unit sizes found on official sources (checked 18 Dec 2026) are used:
- NIST HB 44 (2026) App. C: acre = 43,560 sq ft = 4,046.8564224 m², sq ft = 0.09290304 m², sq yd = 0.83612736 m², ha = 2.471054 acre.
- MeitY Metadata & Data Standards (MDDS) annexure, Table 1.3: 1 acre = 100 cents (Kerala, TN); 1 acre = 40 guntas (AP, Karnataka);
  1 kuncham = 10 cents (AP); Haryana: karam 66", 9 sarsaai = 1 marla, 20 marla = 1 kanal, 8 kanal = 1 acre;
  Haryana older records: 20 biswa = 1 bigha, 4 bigha 16 biswa = 1 acre.
- NGDRS gap analysis (NIC, for Dept of Land Resources): West Bengal bigha = 20 katha, katha = 720 sq ft, chatak = 45 sq ft, acre = 100 decimal.
- Statistical Handbook Assam 2021 (DES Assam): 1 bigha = 0.13387 ha = 0.33058 acre; 1 acre = 3.025 bigha (=> 14,400 sq ft).
- Rajasthan Land Revenue (Land Records) Rules 1957, Appendix I: one chain x one chain = one bigha; chains of 165', 132', 150', 152½', 127½', 110' by district.
- Statistical Year Book Himachal Pradesh 2022-23: 1 bigha = 20 biswa; 1 biswa = 45 sq yd (37.62 m²).
- Bihar Revenue Glossary (Bihar Bhumi, 2025): kattha approx. 1,361 sq ft in and around Patna; bigha approx. 20 kattha; dhur = 1/20 kattha.
- Greater Chennai Corporation (Land & Estate): 1 ground = 2,400 sq ft.
Template: /in/unit-price-calculator.html (noindex removed). Writes overlay/in/land-area-converter.html."""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html

PATH = '/in/land-area-converter.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'Land Area Converter: Bigha to Acre, Cent, Guntha, Marla to Sq Ft'
H1 = 'Land Area Converter: Bigha to Acre, Cent, Guntha, Marla to Sq Ft'
DESC = ('1 cent = 435.6 sq ft, 1 guntha = 1,089 sq ft, 1 marla = 272.25 sq ft. Bigha to acre by state: 1 acre = 3.025 bigha in WB and Assam, 1.6 in Rajasthan.')
DATE_EN = '18 December 2026'

# ---------- unit sizes in square feet (single source of truth for Python and JS) ----------
M2 = 0.09290304                       # 1 sq ft in m² (exact)
U = {  # key: (label, sq ft)
    'sqft': ('Square feet (sq ft)', 1.0),
    'sqm': ('Square metre (sq m)', 1 / M2),
    'sqyd': ('Square yard (gaj)', 9.0),
    'acre': ('Acre', 43560.0),
    'ha': ('Hectare', 10000 / M2),
    'are': ('Are (100 sq m)', 100 / M2),
    'cent': ('Cent / decimal / dismil', 435.6),
    'guntha': ('Guntha / gunta', 1089.0),
    'kuncham': ('Kuncham (Andhra Pradesh)', 4356.0),
    'ground': ('Ground (Chennai)', 2400.0),
    'marla': ('Marla (Haryana, Punjab)', 272.25),
    'kanal': ('Kanal (Haryana, Punjab)', 5445.0),
}
# state bigha systems: key -> (label, sq ft per bigha, [(sub-unit name, parts per bigha)], note)
B = {
    'wb': ('West Bengal', 14400.0, [('katha', 20), ('chatak', 320)], '1 bigha = 20 katha, 1 katha = 720 sq ft = 16 chatak'),
    'as': ('Assam', 14400.0, [], '1 bigha = 0.13387 ha = 0.33058 acre'),
    'rj165': ('Rajasthan – pucca bigha (165 ft chain)', 27225.0, [('biswa', 20)], '165 ft × 165 ft'),
    'rj132': ('Rajasthan – kachcha bigha (132 ft chain)', 17424.0, [('biswa', 20)], '132 ft × 132 ft'),
    'rj150': ('Rajasthan – 150 ft chain (Karauli, Dholpur areas)', 22500.0, [('biswa', 20)], '150 ft × 150 ft'),
    'rj1525': ('Rajasthan – 152½ ft chain (Udaipur state areas of Bhilwara)', 23256.25, [('biswa', 20)], '152.5 ft × 152.5 ft'),
    'rj1275': ('Rajasthan – 127½ ft chain (Bikaner khalsa land, Bikaner and Churu)', 16256.25, [('biswa', 20)], '127.5 ft × 127.5 ft'),
    'rj110': ('Rajasthan – 110 ft chain (Sikar thikana area)', 12100.0, [('biswa', 20)], '110 ft × 110 ft'),
    'hr': ('Haryana – older bigha–biswa records', 9075.0, [('biswa', 20)], '4 bigha 16 biswa = 1 acre'),
    'hp': ('Himachal Pradesh', 8100.0, [('biswa', 20)], '1 biswa = 45 sq yd'),
    'br': ('Bihar – Patna area (approx.)', 27220.0, [('kattha', 20), ('dhur', 400)], 'kattha ≈ 1,361 sq ft'),
}


def conv(v, frm, state='wb', custom=None):
    """area in sq ft from value v of unit frm (unit key, 'bigha' or a sub-unit 'sub0'/'sub1')"""
    bsz = custom if state == 'custom' else B[state][1]
    if frm == 'bigha':
        return v * bsz
    if frm.startswith('sub'):
        return v * bsz / B[state][2][int(frm[3])][1]
    return v * U[frm][1]


def fmt(x, d=2):
    s = f'{x:,.{d}f}'
    s = s.rstrip('0').rstrip('.') if '.' in s else s
    return s


def indian(n):
    """Indian digit grouping for integers (12,34,567)"""
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ','.join(parts) + ',' + tail


def bigha_biswa(bighas, parts=20):
    whole = int(bighas)
    rest = (bighas - whole) * parts
    return f'{whole} bigha {fmt(rest, 2)} biswa'


# ---------- worked examples (computed here, cross-checked against the live page) ----------
EX = {}
EX['cent1500'] = 1500 / U['cent'][1]
EX['cent1000'] = 1000 / U['cent'][1]
EX['cent1200'] = 1200 / U['cent'][1]
EX['cent2000'] = 2000 / U['cent'][1]
EX['cent3000'] = 3000 / U['cent'][1]
EX['g7'] = conv(7, 'guntha')
EX['g1m2'] = conv(1, 'guntha') * M2
EX['m10'] = conv(10, 'marla')
EX['m5'] = conv(5, 'marla')
EX['k1m2'] = conv(1, 'kanal') * M2
EX['acre_bigha'] = {k: 43560 / v[1] for k, v in B.items()}
EX['rj100'] = conv(100, 'bigha', 'rj165') / 43560
EX['rj150k'] = conv(150, 'bigha', 'rj132') / 43560
EX['wb70'] = conv(70, 'bigha', 'wb') / 43560
EX['wb13'] = conv(13, 'bigha', 'wb') / 43560
EX['ground2'] = conv(2, 'ground') / U['cent'][1]
EX['cent2_5'] = conv(2.5, 'cent')
EX['wb_katha3'] = conv(3, 'sub0', 'wb')
EX['ha_bigha_as'] = conv(1, 'ha') / B['as'][1]
EX['acre_m2'] = 43560 * M2

CSS = '''<style id="la-css">
.app>#form,.app>#out{min-width:0;max-width:100%}@media(max-width:860px){section.app{grid-template-columns:minmax(0,1fr)!important}}#out{overflow:hidden}
.f small{display:block;color:var(--muted,#5B6B82);font-size:12.5px;margin-top:4px}
.la-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px}
.la-chips{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 10px}
.la-chips button{border:1px solid var(--line,#E3E7EE);background:#fff;border-radius:999px;padding:6px 11px;font:inherit;font-size:13px;cursor:pointer;color:inherit;min-height:34px}
.la-h{font-size:15px;margin:16px 0 6px}
.la-note{font-size:12.5px;color:var(--muted,#5B6B82);margin-top:10px}
@media(max-width:600px){.la-row{grid-template-columns:minmax(0,1fr)}}
</style>'''

UNIT_OPTS = (''.join(f'<option value="{k}"{" selected" if k == "acre" else ""}>{v[0]}</option>' for k, v in U.items())
             .replace('<option value="sqft"', '<option value="bigha">Bigha (choose state below)</option><option value="sub0">Katha / biswa (of the state below)</option><option value="sub1">Chatak / dhur (WB / Bihar only)</option><option value="sqft"', 1))
STATE_OPTS = (''.join(f'<option value="{k}"{" selected" if k == "wb" else ""}>{v[0]}</option>' for k, v in B.items())
              + '<option value="custom">My bigha size (enter sq ft)</option>')
FORM = f'''<form class="card" id="form" onsubmit="return false"><h2>Convert land area</h2>
<div class="la-row"><label class="f"><span>Area</span><input id="v" inputmode="decimal" value="1"></label>
<label class="f"><span>Unit</span><select id="u">{UNIT_OPTS}</select></label></div>
<label class="f"><span>State for bigha, biswa and katha</span><select id="st">{STATE_OPTS}</select><small>Bigha is not one size across India. Only sizes published by a government source are listed.</small></label>
<label class="f" id="cw" hidden><span>Your bigha in sq ft (from khatauni, jamabandi or the patwari)</span><input id="cb" inputmode="decimal" value="27225"></label>
<div class="la-chips" aria-label="Common conversions"><button type="button" data-q="1,bigha,wb">1 bigha (WB)</button><button type="button" data-q="1,acre,rj165">1 acre to bigha</button><button type="button" data-q="1500,sqft,wb">1500 sq ft to cent</button><button type="button" data-q="1,guntha,wb">1 guntha</button><button type="button" data-q="10,marla,wb">10 marla</button><button type="button" data-q="1,kanal,wb">1 kanal</button><button type="button" data-q="1,ground,wb">1 ground</button></div>
</form><section class="card" id="out" aria-live="polite"><p>Converting …</p></section>'''

JS = '''<script>
(function(){'use strict';
const $=id=>document.getElementById(id);
const U=__U__,B=__B__;
const num=s=>{s=String(s).replace(/[०-९]/g,d=>'०१२३४५६७८९'.indexOf(d)).replace(/[,\\s]/g,'');if(!/^[-+]?(\\d+\\.?\\d*|\\.\\d+)$/.test(s))return NaN;return parseFloat(s)};
const nf=(x,d)=>{if(!isFinite(x))return '–';const a=Math.abs(x);d=d!=null?d:(a>=1000?2:a>=1?4:6);return new Intl.NumberFormat('en-IN',{maximumFractionDigits:d}).format(x)};
function bsz(){return $('st').value==='custom'?num($('cb').value):B[$('st').value][1]}
function sqft(v,u){const st=$('st').value,b=bsz();if(u==='bigha')return v*b;if(u==='sub0'||u==='sub1'){const s=st==='custom'?[['biswa',20]]:B[st][2],p=s[+u[3]];return p?v*b/p[1]:NaN}return v*U[u][1]}
function bb(n,p){const w=Math.floor(n+1e-9),r=(n-w)*p;return w+' bigha '+nf(r,1)+' biswa'}
function draw(){const v=num($('v').value),u=$('u').value,st=$('st').value;$('cw').hidden=st!=='custom';
 if(!(v>0)){$('out').innerHTML='<p>'+(String($('v').value).trim()===''||isNaN(v)?'Type an area in numbers, for example 1500 or २.५.':'Enter an area greater than 0.')+'</p>';return}
 if(st==='custom'&&!(num($('cb').value)>0)){$('out').innerHTML='<p>Enter your bigha size in sq ft (a number greater than 0).</p>';return}
 const sub=st==='custom'?[['biswa',20]]:B[st][2];
 const a=sqft(v,u),lab=st==='custom'?'your bigha':B[st][0];
 if(!isFinite(a)){$('out').innerHTML='<p>'+lab+' has no verified '+(u==='sub1'?'third':'second')+' unit. Pick bigha, or another state.</p>';return}
 const ul=u==='bigha'?'bigha ('+lab+')':u==='sub0'?(sub[0]?sub[0][0]:'sub-unit')+' ('+lab+')':u==='sub1'?(sub[1]?sub[1][0]:'')+' ('+lab+')':U[u][0];
 let h='<div class="big"><span>'+nf(v)+' '+ul+' =</span><b>'+nf(a,2)+' sq ft</b><em>'+nf(a*0.09290304,2)+' sq m · '+nf(a/43560,4)+' acre · '+nf(a*0.09290304/10000,4)+' hectare</em></div>';
 const rows=[['Square feet',nf(a,2)],['Square metre',nf(a*0.09290304,2)],['Square yard (gaj)',nf(a/9,2)],['Acre',nf(a/43560,4)],['Hectare',nf(a*0.09290304/10000,4)],['Are',nf(a*0.09290304/100,3)],['Cent / decimal',nf(a/435.6,3)],['Guntha',nf(a/1089,3)],['Kuncham',nf(a/4356,3)],['Ground',nf(a/2400,3)],['Marla',nf(a/272.25,3)],['Kanal',nf(a/5445,3)]];
 const b=bsz();if(b>0){rows.push(['Bigha – '+lab,nf(a/b,4)]);sub.forEach(s=>rows.push([s[0][0].toUpperCase()+s[0].slice(1)+' – '+lab,nf(a/b*s[1],2)]))}
 h+='<div class="kv">'+rows.map(r=>'<div>'+r[0]+'</div><div>'+r[1]+'</div>').join('')+'</div>';
 h+='<h3 class="la-h">The same area in bigha, state by state</h3><div class="kv">';
 for(const k in B){const n=a/B[k][1];h+='<div>'+B[k][0]+'</div><div>'+nf(n,4)+(B[k][2].length&&B[k][2][0][1]===20&&k!=='wb'&&k!=='br'?'<br><small>'+bb(n,20)+'</small>':'')+'</div>'}
 h+='</div><p class="la-note">1 acre = 43,560 sq ft = 4,046.86 sq m · 1 bigha in '+lab+' = '+nf(b,2)+' sq ft ('+(st==='custom'?'your entry':B[st][3])+'). Uttar Pradesh, Gujarat, Madhya Pradesh, Maharashtra and Punjab bighas are not listed because no single official statewide size was found – use "My bigha size".</p>';
 $('out').innerHTML=h}
document.querySelectorAll('.la-chips button').forEach(x=>x.addEventListener('click',()=>{const[q,u,s]=x.dataset.q.split(',');$('v').value=q;$('u').value=u;$('st').value=s;draw()}));
$('form').addEventListener('input',draw);$('form').addEventListener('change',draw);
const p=new URLSearchParams(location.search);if(p.get('v'))$('v').value=p.get('v');if(p.get('u')&&$('u').querySelector('option[value="'+p.get('u')+'"]'))$('u').value=p.get('u');if(p.get('st')&&B[p.get('st')])$('st').value=p.get('st');
draw();
})();
</script>'''
JS = JS.replace('__U__', json.dumps({k: [v[0], v[1]] for k, v in U.items()})).replace(
    '__B__', json.dumps({k: [v[0], v[1], v[2], v[3]] for k, v in B.items()}, ensure_ascii=False))

ab = EX['acre_bigha']
ANS = ('<b>1 cent = 435.6 sq ft</b>, 1 guntha = 1,089 sq ft and 1 marla = 272.25 sq ft (20 marla = 1 kanal = 5,445 sq ft). '
       'Bigha changes from state to state: <b>1 acre = 3.025 bigha</b> in West Bengal and Assam (1 bigha = 14,400 sq ft), '
       '1.6 pucca bigha or 2.5 kachcha bigha in Rajasthan, and 4.8 bigha in older Haryana records. '
       'So 1,500 sq ft is about 3.44 cents.')
ANS_P = f'<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">{ANS}</p>'

SRC = [
    ('https://www.nist.gov/document/2026-nist-handbook-44-appendix-c', 'NIST Handbook 44 (2026), Appendix C – acre, square foot, square yard, hectare'),
    ('https://docs.apisetu.gov.in/document-central/mdds/Annexure.html', 'MeitY Metadata and Data Standards, Annexure Table 1.3 – cent, gunta, kuncham, Haryana marla, kanal and bigha'),
    ('https://ngdrs.gov.in/NGDRS_Website/assets/files/downloads/NGDRS-GapAnalysisReport.pdf', 'NGDRS gap analysis (NIC) – West Bengal bigha, katha, chatak, decimal'),
    ('https://des.assam.gov.in/sites/default/files/swf_utility_folder/departments/ecostat_medhassu_in_oid_3/this_comm/statistical_handbook_assam_-_2021.pdf', 'Statistical Handbook Assam 2021 – bigha in hectares and acres'),
    ('https://landrevenue.rajasthan.gov.in/content/dam/landrevenue/revenuedepartment/Rules/Rajasthan%20Land%20Revenue%20(Land%20Records)%20Rules%201957.pdf', 'Rajasthan Land Revenue (Land Records) Rules, 1957, Appendix I – chain lengths and bighas per acre by district'),
    ('https://himachalservices.nic.in/economics/pdf/YearBook2022-23.pdf', 'Statistical Year Book Himachal Pradesh 2022-23 – bigha, biswa, kanal'),
    ('https://biharbhumi.bihar.gov.in/Biharbhumi/CitizenInfoDoc/Revenue%20Glossary%20Terms%20Final%20Approved%20131025.pdf', 'Bihar Bhumi Revenue Glossary – kattha, dhur, dismil'),
    ('https://chennaicorporation.gov.in/gcc/department/land-estate/', 'Greater Chennai Corporation, Land &amp; Estate – ground = 2,400 sq ft'),
]

STATE_TBL = table(['State / area', '1 bigha', '1 acre =', 'Smaller units', 'Source'], [
    ['West Bengal', '14,400 sq ft (1,337.8 sq m)', f'{fmt(ab["wb"], 3)} bigha', '20 katha; 1 katha = 720 sq ft = 16 chatak of 45 sq ft', 'NGDRS (NIC)'],
    ['Assam', '14,400 sq ft (0.13387 ha)', f'{fmt(ab["as"], 3)} bigha', 'katha and lessa: not confirmed by an official source', 'DES Assam'],
    ['Rajasthan – pucca (165 ft chain)', '27,225 sq ft', '1.6 bigha (1 bigha 12 biswa)', '20 biswa', 'Land Records Rules 1957'],
    ['Rajasthan – kachcha (132 ft chain)', '17,424 sq ft', '2.5 bigha', '20 biswa', 'Land Records Rules 1957'],
    ['Rajasthan – 150 ft chain', '22,500 sq ft', f'{fmt(ab["rj150"], 3)} bigha', '20 biswa', 'Land Records Rules 1957'],
    ['Rajasthan – 152½ ft chain', '23,256.25 sq ft', f'{fmt(ab["rj1525"], 3)} bigha', '20 biswa', 'Land Records Rules 1957'],
    ['Rajasthan – 127½ ft chain', '16,256.25 sq ft', f'{fmt(ab["rj1275"], 3)} bigha', '20 biswa', 'Land Records Rules 1957'],
    ['Rajasthan – 110 ft chain', '12,100 sq ft', '3.6 bigha', '20 biswa', 'Land Records Rules 1957'],
    ['Haryana – older bigha–biswa records', '9,075 sq ft', '4.8 bigha (4 bigha 16 biswa)', '20 biswa', 'MeitY MDDS'],
    ['Himachal Pradesh', '8,100 sq ft (900 sq yd)', f'{fmt(ab["hp"], 3)} bigha', '20 biswa; 1 biswa = 45 sq yd', 'HP Statistical Year Book'],
    ['Bihar – Patna and around', 'about 27,220 sq ft', f'about {fmt(ab["br"], 2)} bigha', '20 kattha; 20 dhur = 1 kattha', 'Bihar Bhumi glossary (approx.)'],
    ['Uttar Pradesh, Gujarat, Madhya Pradesh, Maharashtra, Punjab', 'varies by district', '–', 'ask the lekhpal / talati / patwari', 'no statewide official figure found'],
])

UNIT_TBL = table(['Unit', 'Square feet', 'Square metre', 'Where it is used', 'Rule'], [
    ['Cent / decimal / dismil', '435.6', fmt(435.6 * M2, 2), 'Kerala, Tamil Nadu, Andhra Pradesh, Odisha, West Bengal, Bihar, Jharkhand', '1/100 acre'],
    ['Guntha / gunta', '1,089', fmt(1089 * M2, 2), 'Karnataka, Andhra Pradesh, Telangana, Maharashtra, Gujarat', '1/40 acre'],
    ['Kuncham', '4,356', fmt(4356 * M2, 2), 'Andhra Pradesh', '10 cents'],
    ['Ground', '2,400', fmt(2400 * M2, 2), 'Chennai and Tamil Nadu towns', 'fixed: 2,400 sq ft'],
    ['Marla', '272.25', fmt(272.25 * M2, 2), 'Haryana, Punjab', '9 sarsai of 1 karam × 1 karam (5½ ft)'],
    ['Kanal', '5,445', fmt(5445 * M2, 2), 'Haryana, Punjab', '20 marla; 8 kanal = 1 acre'],
    ['Square yard (gaj)', '9', '0.84', 'Plots everywhere, Delhi NCR, UP, Telangana', '3 ft × 3 ft'],
    ['Are', '1,076.39', '100', 'Maharashtra 7/12, Gujarat 7/12 (hectare–are)', '1/100 hectare'],
    ['Acre', '43,560', '4,046.86', 'All India', '4,840 sq yd'],
    ['Hectare', '1,07,639.1', '10,000', 'Government land records, all India', '2.471 acre'],
])

EX_TBL = '<div id="ex-table">' + table(['Question', 'Working', 'Answer'], [
    ['How much cent is 1,000 sq ft?', '1,000 ÷ 435.6', f'{fmt(EX["cent1000"], 2)} cent'],
    ['How much cent is 1,200 sq ft?', '1,200 ÷ 435.6', f'{fmt(EX["cent1200"], 2)} cent'],
    ['How much cent is 1,500 sq ft?', '1,500 ÷ 435.6', f'{fmt(EX["cent1500"], 2)} cent'],
    ['How much cent is 2,000 sq ft?', '2,000 ÷ 435.6', f'{fmt(EX["cent2000"], 2)} cent'],
    ['How much cent is 3,000 sq ft?', '3,000 ÷ 435.6', f'{fmt(EX["cent3000"], 2)} cent'],
    ['7 guntha to sq ft', '7 × 1,089', f'{indian(EX["g7"])} sq ft'],
    ['5 marla to sq ft', '5 × 272.25', f'{fmt(EX["m5"], 2)} sq ft'],
    ['10 marla to sq ft', '10 × 272.25', f'{fmt(EX["m10"], 2)} sq ft'],
]) + '</div>'

ART = ANS_P + f'''
<h2 id="quick">Quick answers: the numbers people search for</h2>
<p>Most land questions in India come down to a handful of fixed sizes. 1 cent is one hundredth of an acre, which is 435.6 sq ft. 1 guntha is one fortieth of an acre, 1,089 sq ft. 1 marla is 272.25 sq ft, and 20 marla make one kanal of 5,445 sq ft. A ground in Chennai is 2,400 sq ft. These do not change from district to district, so you can convert them with plain multiplication.</p>
<p>Bigha is the odd one out. The word is the same in Hindi, Bengali, Assamese, Rajasthani and Punjabi, but the area behind it is not. A bigha in Kolkata is 14,400 sq ft; a pucca bigha in Jaipur is 27,225 sq ft; a bigha in a Himachal jamabandi is 8,100 sq ft. That is why "bigha to acre" has no single answer, and why the converter above asks for the state first.</p>

<h2 id="states">Bigha to acre in each state</h2>
<p>The table lists only bigha sizes that a government publication gives in numbers. Where a state uses more than one bigha, each one has its own row. "1 acre =" tells you how many bigha fit in one acre, which is the form most people ask the question in ("how many bigha in 1 acre in Rajasthan").</p>
{STATE_TBL}
<h3 id="rajasthan">Rajasthan: why there are six bighas</h3>
<p>Rajasthan was put together from princely states, and each one measured land with its own chain (jarib). The rule in the Rajasthan Land Revenue (Land Records) Rules, 1957 is simple: one chain × one chain = one bigha. With a 165 ft chain you get the pucca bigha of 27,225 sq ft, so 1 acre = <b>1 bigha 12 biswa (1.6 bigha)</b>. With a 132 ft chain you get the kachcha bigha of 17,424 sq ft, and 1 acre = 2½ bigha.</p>
<p>The 1957 rules list the chain district by district, naming the former state each area came from. The 165 ft chain is listed for the former Jaipur state areas of Jaipur, Alwar, Jhunjhunu, Sikar, Tonk and Sawai Madhopur, and for Alwar state. The 132 ft chain is listed for Jodhpur, Barmer, Jalore, Pali, Nagaur, Jaisalmer, Sirohi, Bharatpur, Dungarpur, Banswara, Kota and Bundi. Dholpur, and the former Karauli state in Sawai Madhopur district, used 150 ft. The former Udaipur state areas of Bhilwara used 152½ ft, Bikaner khalsa land in Bikaner and Churu used 127½ ft, and the Sikar thikana 110 ft. The table is old and some rows are hard to read in the scanned copy, so if your jamabandi says "bigha" and you are unsure which one, ask the patwari for the settlement chain of your village.</p>
<h3 id="bengal">West Bengal and Assam: 1 bigha = 14,400 sq ft</h3>
<p>In West Bengal, 1 bigha = 20 katha and 1 katha = 720 sq ft, so a bigha is 14,400 sq ft. One katha is also 16 chatak of 45 sq ft each. Flat and plot deals in Kolkata are usually quoted in katha – "a 3 katha plot" is {indian(EX["wb_katha3"])} sq ft. The Assam Directorate of Economics and Statistics gives 1 bigha = 0.13387 hectare = 0.33058 acre, which is the same 14,400 sq ft. So in both states <b>1 acre = 3.025 bigha</b> and 1 hectare is about {fmt(EX["ha_bigha_as"], 2)} bigha.</p>
<h3 id="bihar">Bihar: kattha and dhur</h3>
<p>Bihar's revenue glossary on the Bihar Bhumi portal says a kattha is about 1,361 sq ft "in Patna and around", a bigha is about 20 kattha, and a dhur is one twentieth of a kattha (about 68 sq ft). The word "approx." is in the official text itself – Bihar's kattha changes from area to area. Use the Bihar row as a rough guide and check the khatiyan for anything you plan to buy. Bihar records also use the dismil (decimal), which is exactly 1/100 acre.</p>
<h3 id="up">Uttar Pradesh, Gujarat, Madhya Pradesh, Maharashtra and Punjab</h3>
<p>These states are searched a lot ("bigha to acre in UP", "1 bigha in Gujarat", "bigha in MP"), but none of them publishes one statewide bigha in its land records today. UP's Bhulekh khatauni, Madhya Pradesh's Bhu-Abhilekh and Gujarat's AnyROR 7/12 all record area in hectares (Gujarat and Maharashtra in hectare–are–sq m). The local bigha people still talk about is a customary size that differs between districts and even villages. Rather than print a number we cannot back up, the converter lets you type your own bigha in sq ft – your lekhpal, talati or patwari can tell you the local figure, or you can work it out from a khatauni that shows both bigha and hectare.</p>
<p>A quick way to do that: divide the hectare figure by the bigha figure on the same record, then multiply by 1,07,639. If a khatauni says 0.253 hectare and the seller calls it 1 bigha, your local bigha is about 27,233 sq ft.</p>

<h2 id="units">Cent, guntha, marla, kanal, ground and more</h2>
{UNIT_TBL}
<p>A cent in Kerala and Tamil Nadu, a decimal in West Bengal and Odisha and a dismil in Bihar and Jharkhand are the same size: 1/100 of an acre. You will sometimes see "1 cent = 435 sq ft" or "40 sq m" in government tables. Those are rounded – the exact figure is 435.6 sq ft or 40.47 sq m.</p>
<p>A guntha (also spelt gunta or gunte) is 1/40 of an acre, which is 33 ft × 33 ft = <b>1,089 sq ft</b>, or 101.17 sq m. The national data standard published by MeitY lists 40 guntas to the acre for Andhra Pradesh and Karnataka. In Maharashtra and Gujarat the guntha quoted in plot deals is also taken as 1/40 acre, but we found no state notification that puts it in numbers, and the 7/12 extract itself shows area in hectare–are. One are is 100 sq m (1,076.39 sq ft), a little smaller than a guntha, so do not swap the two in a sale deed.</p>
<p>Marla and kanal come from the Punjab-style survey. The karam (measuring rod) is 5½ ft, a sarsai is one square karam (30.25 sq ft), 9 sarsai make a marla of <b>272.25 sq ft</b>, 20 marla make a kanal of 5,445 sq ft and 8 kanal make an acre. A "10 marla house" in Chandigarh, Mohali or Ludhiana therefore sits on 2,722.5 sq ft. Pakistan uses the same names, but its marla is not always this size, so do not use Indian figures for a Lahore plot. Himachal Pradesh is different too: its Statistical Year Book gives 2 kanal = 1 bigha of 20 biswa, with 1 biswa = 45 sq yd, so in Himachal 1 kanal = ½ bigha = 4,050 sq ft.</p>
<p>The ground is a Chennai unit, fixed at 2,400 sq ft (the Greater Chennai Corporation quotes its rates "per ground (2400 sq.ft.)"). Two grounds are 4,800 sq ft, which is {fmt(EX["ground2"], 2)} cents. In Andhra Pradesh a kuncham is 10 cents (4,356 sq ft).</p>

<h2 id="examples">Worked examples</h2>
<h3>1. How much cent is 1,500 sq ft?</h3>
<p>Divide by 435.6. 1,500 ÷ 435.6 = <b>{fmt(EX["cent1500"], 2)} cents</b>. Going the other way, 2.5 cents × 435.6 = {fmt(EX["cent2_5"], 0)} sq ft – exactly one guntha, which is a handy check to remember.</p>
{EX_TBL}
<h3>2. 7 guntha to square feet (Maharashtra, Karnataka)</h3>
<p>7 × 1,089 = {indian(EX["g7"])} sq ft. In square metres that is 7 × 101.17 = {fmt(EX["g7"] * M2, 1)} sq m, or about 0.175 acre. If the 7/12 shows "0.07.00" (hectare.are.sq m) instead, that is 7 are = 700 sq m = 7,534.7 sq ft – a different, smaller area.</p>
<h3>3. 1 acre to bigha in Rajasthan, Bengal and Haryana</h3>
<p>Divide 43,560 sq ft by the bigha size. Rajasthan pucca: 43,560 ÷ 27,225 = 1.6 bigha (1 bigha 12 biswa). Rajasthan kachcha: 43,560 ÷ 17,424 = 2.5 bigha. West Bengal or Assam: 43,560 ÷ 14,400 = 3.025 bigha. Haryana's older records: 43,560 ÷ 9,075 = 4.8 bigha. Same field, four different counts.</p>
<h3>4. 100 bigha, 150 bigha and 70 bigha to acre</h3>
<p>100 pucca bigha in Rajasthan = 100 × 27,225 ÷ 43,560 = {fmt(EX["rj100"], 2)} acre. 150 kachcha bigha = {fmt(EX["rj150k"], 2)} acre. 70 bigha in West Bengal = 70 × 14,400 ÷ 43,560 = {fmt(EX["wb70"], 2)} acre, and 13 bigha there is {fmt(EX["wb13"], 2)} acre.</p>
<h3>5. 1 kanal and 10 marla</h3>
<p>1 kanal = 20 × 272.25 = 5,445 sq ft ({fmt(EX["k1m2"], 1)} sq m). 10 marla = {fmt(EX["m10"], 1)} sq ft, half a kanal.</p>

<h2 id="how">How the converter works</h2>
<p>Every unit is turned into square feet first, then into everything else. Square feet is the base because builder brochures and sale deeds in India mostly quote it. The fixed factors are the international ones: 1 sq ft = 0.09290304 sq m, 1 sq yd = 9 sq ft, 1 acre = 43,560 sq ft = 4,046.8564224 sq m, and 1 hectare = 10,000 sq m = 2.471 acre.</p>
<p>For bigha, the page multiplies by the size of the bigha in the state you pick. Katha, biswa, chatak and dhur are fractions of that bigha, so they change with the state too. The "same area in bigha, state by state" list under the result shows how the count changes – handy when a relative in another state quotes land in their own bigha. Rajasthan and Haryana results are also shown in bigha–biswa (for example 1 bigha 12 biswa), the way a patwari writes them.</p>
<p>You can open the page with values already filled in: add <code>?v=5&amp;u=bigha&amp;st=rj165</code> to the address to start with 5 pucca bigha.</p>

<h2 id="tips">Before you sign: practical tips</h2>
<ul><li>Go by the record, not the broker. The khatauni, jamabandi, khatiyan, 7/12 or patta is the legal reference. If it is in hectares, convert from the hectare figure, not from a "bigha" someone quotes.</li>
<li>Ask which bigha. In Rajasthan, say "pucca or kachcha?" In a Bengal–Bihar border district, ask whether the katha is 720 sq ft or the local one.</li>
<li>Carpet, built-up and plot area are different. This page converts land (plot) area. A flat's carpet area under RERA is a separate number.</li>
<li>Round only at the end. 1,500 sq ft is 3.44 cents, but 3.44 cents is 1,498.5 sq ft. On a costly plot, keep two decimals.</li></ul>
<p>For buying property you may also need the <a href="/in/tds-on-property-calculator.html">TDS on property calculator</a> and the <a href="/in/home-loan-eligibility-calculator.html">home loan eligibility calculator</a>.</p>

<h2 id="names">Local names you will hear</h2>
<p>Bigha is <i>beegha</i> or <i>vigha</i> in Gujarati. Guntha is written guntha (गुंठा) in Marathi, gunte in Kannada and gunta in Telugu. Gaj is the Hindi word for a square yard on plots ("100 gaj ka plot" = 900 sq ft). Dismil and decimal are the same unit. Kattha and katha are the same word, but not the same size in Bihar and Bengal.</p>
''' + faq_html([], heading='FAQ').replace('<h2 style="margin-top:22px">FAQ</h2>', '<h2 id="faq" style="margin-top:22px">FAQ</h2>') + '__FAQ__' + f'''
<p class="note">Sources (checked {DATE_EN}): ''' + '; '.join(f'<a href="{u}" rel="nofollow">{t}</a>' for u, t in SRC) + '''. Bigha sizes for Uttar Pradesh, Gujarat, Madhya Pradesh, Maharashtra and Punjab are not shown because no official statewide figure was found. Conversions are for information; the land record of your state is the legal reference.</p>'''

FAQ = [
    ("How many bigha make 1 acre?",
     "It depends on the state. 1 acre = 3.025 bigha in West Bengal and Assam, 1.6 pucca bigha or 2.5 kachcha bigha in Rajasthan, 4.8 bigha in older Haryana records and about 5.38 bigha in Himachal Pradesh."),
    ("Is bigha bigger than acre?",
     "No, in every state listed here a bigha is smaller than an acre. The biggest, Rajasthan's pucca bigha of 27,225 sq ft, is 0.625 acre."),
    ("How many sq ft is 1 cent?",
     "1 cent = 435.6 sq ft (40.47 sq m). It is one hundredth of an acre, also called a decimal or dismil."),
    ("How much cent is 1500 sq ft?",
     f"1,500 ÷ 435.6 = {fmt(EX['cent1500'], 2)} cents. 1,000 sq ft is {fmt(EX['cent1000'], 2)} cents and 1,200 sq ft is {fmt(EX['cent1200'], 2)} cents."),
    ("How many sq ft is 1 guntha?",
     "1 guntha = 1,089 sq ft (101.17 sq m), which is 1/40 of an acre. 40 guntha make 1 acre."),
    ("How many sq ft is 1 marla and 1 kanal?",
     "1 marla = 272.25 sq ft and 1 kanal = 20 marla = 5,445 sq ft. 8 kanal = 1 acre. So 5 marla is 1,361.25 sq ft and 10 marla is 2,722.5 sq ft."),
    ("What is bigha to acre in UP, Gujarat or MP?",
     "None of these states publishes one statewide bigha; their land records now show hectares. Ask the lekhpal, talati or patwari for your village's bigha in sq ft and enter it in 'My bigha size'."),
    ("How many sq ft is 1 katha in West Bengal?",
     "1 katha = 720 sq ft, and 20 katha make 1 bigha of 14,400 sq ft. 1 katha is also 16 chatak of 45 sq ft."),
    ("What is 1 ground in sq ft?",
     "1 ground = 2,400 sq ft, a unit used for plots in Chennai. It is about 5.51 cents."),
    ("What is the difference between guntha and are?",
     "A guntha is 1,089 sq ft (1/40 acre); an are is 100 sq m, or 1,076.39 sq ft (1/100 hectare). Maharashtra and Gujarat 7/12 extracts use hectare–are, so read the unit carefully."),
    ("How do I convert hectare to bigha?",
     f"Multiply hectares by 1,07,639.1 to get sq ft, then divide by your bigha size. 1 hectare = {fmt(EX['ha_bigha_as'], 2)} bigha in West Bengal or Assam, and {fmt(conv(1, 'ha') / 27225, 2)} pucca bigha in Rajasthan."),
]

TOC = [('form', 'Converter'), ('quick', 'Quick answers'), ('states', 'Bigha by state'), ('rajasthan', 'Rajasthan bigha'),
       ('bengal', 'West Bengal and Assam'), ('up', 'UP, Gujarat, MP, Maharashtra'), ('units', 'Cent, guntha, marla, kanal'),
       ('examples', 'Worked examples'), ('how', 'How it works'), ('tips', 'Before you sign'), ('faq', 'FAQ')]


def main():
    s = open(os.path.join(ORIG, 'in/unit-price-calculator.html'), encoding='utf-8').read()
    old = 'https://honglifecalc.com/in/unit-price-calculator.html'
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": 'Land Area Converter', "url": URL, "description": DESC,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "inLanguage": "en-IN",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "India calculators", "item": "https://honglifecalc.com/in/"},
              {"@type": "ListItem", "position": 3, "name": 'Land Area Converter', "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">🇮🇳 State-wise bigha · official sizes</span>'
               f'<h1>{H1}</h1><p>Bigha to acre for your state, cent to sq ft, guntha to sq ft, marla and kanal to sq ft, ground, katha and hectare – all in one converter.</p></div></header>',
               s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + FORM + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>By <b>Hong Life Calculators</b></span><span>Checked <b>{DATE_EN}</b></span>'
           '<span>Sources <b>state land records, NIC, MeitY, NIST</b></span></div><details class="card hl-toc" open><summary>On this page</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app">', top + '<section class="app">', 1)
    art = ART.replace('__FAQ__', ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ))
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + art + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: JS, s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    s = s.replace('</body>', '<script src="/assets/hl-views.js?v=4" defer data-target="#ex-table" data-lang="en"></script></body>', 1)
    assert 'id="st"' in s and 'id="faq"' in s and 'noindex' not in s and 'hl-ans' in s
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))
    print(json.dumps({k: (round(v, 4) if isinstance(v, float) else {a: round(b, 4) for a, b in v.items()}) for k, v in EX.items()}, indent=0))


if __name__ == '__main__':
    main()
