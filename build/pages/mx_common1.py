"""México (/mx/) — 공용 분야 현지 도구 첫 묶음 3개 (2026-12-24). 시안: /tmp/mx_common/PLAN.md 3장 (사용자 확인함).
1) /mx/inversion/donde-rinde-mas-mi-dinero.html  — Nu·Revolut·Klar 수익 통장 vs CETES (분야 stock)
2) /mx/embarazo/semanas-de-embarazo.html        — 임신 주수·출산 예정일·IMSS 산전 휴가 (분야 baby)
3) /mx/salud/imc.html                            — 체질량지수, 멕시코 공식 기준 NOM-008-SSA3-2017 (분야 health)

틀(shell) = 같은 나라 기존 계산기 원본(pkg 안 mx/calculadora-incapacidad-maternidad-imss.html). 배포 때 새 디자인 엔진(patch_redesign)이 다른 /mx/ 계산기와 똑같이 꾸민다.
원본 위치: 환경 변수 HL_MX_SHELL (기본 /tmp/mx_common/orig/mx/...) — 없으면 pkg 에서 그 파일 하나만 꺼낸다.
쓰는 곳: overlay/mx/<폴더>/<파일>.html, build/new_pages.json (사이트맵·내부 링크, 같은 주소가 있으면 건너뜀).

공식 숫자 (모두 2026-12-24 에 원문을 직접 열어 확인 — 주소는 각 쪽 '출처' 칸에 그대로 적음):
- Nu (blog.nu.com.mx, 갱신 3/12/2026): Cajita Turbo 13.00% 연 고정, $25,000 까지, 조건 = 매달 Nu 카드(신용·체크)로 1번 이상 결제(금액 제한 없음), 결제 2일 뒤 열림.
  Cajitas 24/7 6.25%. GAT 계산일 5/11/2026, 적용 기간 1/12/2026~30/12/2026. IPAB 40만 UDIS.
- Revolut (revolut.com/es-MX/instant-access-savings): 첫 $25,000 — 유료 요금제(Plus·Premium·Metal·Ultra) 15.00%, 기본 요금제 13% (30일마다 $50 이상 카드 결제 4번).
  $25,000.01~$1,000,000: Estándar·Plus 7.00%, Premium 7.30%, Metal 7.50%, Ultra 7.80%. $1,000,000 초과 5.30%. Plus 요금 $948 + IVA/년.
  계산일 31/10/2026, Revolut 가 끝낸다고 알릴 때까지. IPAB 400,000 UDIS (Revolut Bank, S.A., Institución de Banca Múltiple). 이자 매일 쌓임.
  기본 요금제에서 4번 결제를 안 했을 때 첫 $25,000 이율은 쪽에 없음 → 계산하지 않고 그렇다고 적음.
- Klar (api.klar.mx 'InformaciónGat.pdf', GAT 계산일 7/12/2026): Klar Flexible 6.00%, Plus/Platino 8.00%, Klar Flexible MAX 15.00% (Plus·Platino 만, 1인 1개, 잔액 최대 $25,000).
  보호 25,000 UDIS (Ley de Ahorro y Crédito Popular). Plus·Platino 요금은 이 문서에 없음 → 입력칸(기본 0).
- 못 연 곳 = 뺌: Mercado Pago(회사 쪽 열리지 않음), Ualá·Openbank·Plata·Mifel(회사 공식 쪽을 못 찾음, 기사·비교표 수치만 있음).
- Banxico, CETES Directo 판매 보고 17/12/2026: CETES 할인율 28일 6.18, 91일 6.37, 175일 6.43, 707일 6.75.
  수익률 = d ÷ (1 − d·t/360) → 28일 6.21%, 91일 6.47%, 175일 6.64%.
- CONDUSEF '¿Dónde crece más tu dinero?' (4/12/2026): UDI 8.961441, IPAB 40만 UDIS ≈ 360만 페소, CETES 는 연방 정부 보증, CETESdirecto $100~$10,000,000, 계산은 월 복리.
- 이자 원천징수(ISR): LIF 2026 제24조 0.90% (DOF 7/11/2025), LIF 2027 제24조 0.68% (DOF 13/11/2026). 원금 × 율 × 일수 ÷ 365.
- LSS 제101조 (IMSS 원문, 최종 개정 DOF 15/01/2026): 마지막 일당 100%, 출산 전 42일 + 후 42일, 예정일과 실제가 다르면 산후 42일은 그대로, 84일 단일 증명서 가능.
- LFT 제170조 II (최종 개정 DOF 14/05/2026): 출산 전 6주 + 후 6주, 출산 전 6주 중 최대 4주를 출산 뒤로 옮길 수 있음(본인 요청 + 의사 서면 허가).
- NOM-007-SSA2-2016 (DOF 7/04/2016): 5.2.1.3.2 FUM 첫날 + 280일 = 출산 예정일, 5.2.1.3.1 Wahl·Naegele(+7~10일, −3개월),
  5.2.1.15 저위험 임신 최소 5번 진료, 일정 6–8·10–13.6·16–18·22·28·32·36·38–41주, 3.25~3.27 조산 <37주(<259일)·만삭 37~<42주(259~293일)·과숙 ≥42주(≥294일).
- NOM-008-SSA3-2017 부록 A (DOF): 20~59세 과체중 25.0–29.9·비만 ≥30 / 키 작음(남 <1.60 m, 여 <1.50 m) 23–24.9·≥25 / 60세 이상 28–31.9·≥32,
  주 c·d 비만 2단계 35–39.9, 고도 비만 >40, 주 a 근육량 많은 사람 제외, 5~19세는 OMS 표준편차. 저체중·정상 값은 표에 없음 → OMS(<18.5 저체중, 18.5–24.9 정상).
python3 build/pages/mx_common1.py"""
import datetime as DT
import json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'overlay')
SHELL_REL = 'mx/calculadora-incapacidad-maternidad-imss.html'
SHELL = os.environ.get('HL_MX_SHELL', '/tmp/mx_common/orig/' + SHELL_REL)
SITE = 'https://honglifecalc.com'
REV = '24/12/2026'
REV_L = '24 de diciembre de 2026'

if not os.path.exists(SHELL):
    os.makedirs(os.path.dirname(SHELL), exist_ok=True)
    tmp = os.path.dirname(os.path.dirname(SHELL))
    subprocess.run('cat %s/pkg/site.tar.gz.part* | tar -xzf - -C %s ./%s' % (REPO, tmp, SHELL_REL), shell=True, check=True)

F2 = lambda x: f'{x:,.2f}'
M = lambda x: '$' + F2(x)
P = lambda x, d=2: f'{x:.{d}f}%'


def ddmmyyyy(d):
    return d.strftime('%d/%m/%Y')


MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']


def larga(d):
    return f'{d.day} de {MESES[d.month - 1]} de {d.year}'


def table(head, rows):
    h = ''.join(f'<th>{x}</th>' for x in head)
    b = ''.join('<tr>' + ''.join(f'<td data-l="{head[i]}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<div class="tw" style="overflow-x:auto"><table class="tbl"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


TBL_CSS = ('<style>.help .tbl th,.help .tbl td{text-align:left;font-family:inherit;vertical-align:top}.help h3{margin-top:20px}.help ul{padding-left:20px}.help li{margin:4px 0}'
           '@media(max-width:640px){.help .tbl thead{display:none}.help .tbl,.help .tbl tbody,.help .tbl tr{display:block;width:100%}'
           '.help .tbl tr{border-bottom:1px solid var(--line,#E3E7EE);padding:6px 0}'
           '.help .tbl td{display:flex;justify-content:space-between;gap:12px;border:0;padding:3px 2px;text-align:right}'
           '.help .tbl td::before{content:attr(data-l);font-weight:600;color:var(--muted,#5B6B82);text-align:left;flex:0 0 44%}}</style>')

# 결과 칸·빠른 금액 단추 (남보라·보라, 작고 연한 단추, 굵기 500~600)
TOOL_CSS = '''<style id="mxc-css">.mxc-q{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 12px}.mxc-q button{font:inherit;font-size:13px;font-weight:500;padding:5px 10px;border-radius:999px;border:1px solid #CDD2F4;background:#F3F4FE;color:#3F3D9E;cursor:pointer}
.mxc-q button:hover{background:#E8EAFD}.mxc-ck{display:flex;gap:8px;align-items:flex-start;font-size:14px;line-height:1.45;margin:8px 0;font-weight:500}.mxc-ck input{width:auto;margin-top:3px;flex:none}
.mxc-fs{border:1px solid #E1E4F6;border-radius:12px;padding:8px 12px 4px;margin:10px 0}.mxc-fs legend{font-size:14px;font-weight:600;padding:0 4px}
.mxc-bars{display:grid;gap:8px;margin:12px 0}.mxc-bar{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 10px;font-size:14px;align-items:center}.mxc-bar b{font-weight:600}
.mxc-bar span{min-width:0;overflow-wrap:anywhere}.mxc-bar i{grid-column:1/-1;display:block;height:8px;border-radius:6px;background:#E6E8FB;overflow:hidden}.mxc-bar i s{display:block;height:100%;border-radius:6px;background:linear-gradient(90deg,#4338CA,#7C3AED)}
.mxc-bar.off{opacity:.55}.mxc-bar.off i s{background:#A5B4FC}.mxc-tl{list-style:none;padding:0;margin:10px 0;display:grid;gap:6px}.mxc-tl li{display:flex;justify-content:space-between;gap:10px;padding:7px 10px;border-radius:10px;background:#F5F6FE;font-size:14px}
.mxc-tl li.on{background:#E9E7FD;font-weight:600}.mxc-tl li span:last-child{text-align:right}.mxc-sc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;margin:12px 0 4px}
.mxc-sc div{height:10px;border-radius:5px;background:#E6E8FB}.mxc-sc div.on{background:linear-gradient(90deg,#4338CA,#7C3AED)}.mxc-scl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;font-size:12px;color:#5B6B82}
.mxc-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,120px),1fr));gap:8px}.mxc-hide{display:none}</style>'''

COMMON_JS = r"""const $=id=>document.getElementById(id);
const num=id=>{const e=$(id);if(!e)return 0;const v=parseFloat(String(e.value).replace(/[$,%\s]/g,''));return isFinite(v)?v:0};
const F=(x,d=2)=>Number(x).toLocaleString('es-MX',{minimumFractionDigits:d,maximumFractionDigits:d});
const M=x=>(x<0?'−':'')+'$'+F(Math.abs(x),2);
const kv=rows=>'<div class="kv">'+rows.map(r=>'<div class="'+(r[2]||'')+'">'+r[0]+'</div><div class="'+(r[2]||'')+'">'+r[1]+'</div>').join('')+'</div>';
const big=(l,v,s)=>'<div class="big"><span>'+l+'</span><b>'+v+'</b>'+(s?'<em>'+s+'</em>':'')+'</div>';
"""


def ld_scripts(c, url):
    faq = c['faq']
    crumb = [('Hong Life', SITE + '/'), ('Calculadoras México', SITE + '/mx/'), (c['cat_name'], SITE + c['cat_url']), (c['h1_txt'], url)]
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": c['h1_txt'], "url": url, "description": c['desc'], "inLanguage": "es-MX",
           "applicationCategory": c['appcat'], "operatingSystem": "All", "isAccessibleForFree": True, "dateModified": "2026-12-24",
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "MXN"},
           "publisher": {"@type": "Organization", "name": "Hong Life Calculators", "url": SITE + "/"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumb)]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": re.sub('<[^>]+>', '', q), "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in faq]}]
    return ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)


def build(c):
    s = open(SHELL, encoding='utf-8').read()
    url = SITE + c['path']
    old = SITE + '/' + SHELL_REL
    T, D = c['title'], c['desc']
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{T}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{D}">', s, count=1)
    for p_, v in (('og:title', T), ('og:description', D)):
        s = re.sub(r'(<meta property="%s" content=")[^"]*' % p_, lambda m: m.group(1) + v, s, count=1)
    s = s.replace(old, url)
    assert SHELL_REL not in s.replace('/app/m/', '')
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>\s*', '', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    # 원본 틀 머리의 갈색 꼬리표(.badge) 스타일은 이 쪽에서 안 씀 → 결과 칸 스타일로 바꿈
    s = re.sub(r'<style>\.f small\{.*?</style>', lambda m: '<style>.f small{display:block;color:var(--muted);font-size:12.5px;margin-top:4px}.scroll{overflow-x:auto;max-width:100%}.tbl{font-size:13.5px}</style>', s, count=1, flags=re.S)
    s = s.replace('</head>', ld_scripts(c, url) + TOOL_CSS + '</head>', 1)
    s = re.sub(r'<span class="flag">[^<]*</span>', lambda m: '<span class="flag">🇲🇽 %s</span>' % c['flag'], s, count=1)
    s = re.sub(r'<header class="hero">.*?</header>', lambda m: f'<header class="hero"><div class="in"><span class="year">{c["badge"]}</span><h1>{c["h1"]}</h1><p>{c["sub"]}</p></div></header>', s, count=1, flags=re.S)
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app">' + c['form'] + '<section class="card" id="out" aria-live="polite"></section></section>', s, count=1, flags=re.S)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + c['art'] + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: "<script>\n(function(){'use strict';\n" + COMMON_JS + c['js'] + "\n})();\n</script>", s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>\n?', '', s)  # 원형 그래프 자동 그림은 이 도구 결과와 안 맞음
    s = re.sub(r'Cálculo estimado\. Fuente: [^<]*', lambda m: c['foot'], s, count=1)
    s = s.replace('<meta name="robots" content="noindex,follow">', '')
    assert 'id="faq"' in s and c['must'] in s and 'maternidad IMSS 2026' not in s, c['path']
    assert not re.search(r'[\uac00-\ud7a3]', s.split('<body', 1)[1]), 'hangul in body ' + c['path']
    out = os.path.join(OUT, c['path'].lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))
    return out


def faq_block(faq):
    return '<h2 id="faq" style="margin-top:22px">Preguntas frecuentes</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)


def src_block(items, note):
    return ('<h2 id="fuentes" style="margin-top:22px">Fuentes y fecha de revisión</h2><ul>'
            + ''.join(f'<li><a href="{u}" rel="nofollow noopener" target="_blank">{n}</a> — {w}</li>' for n, u, w in items) + '</ul>'
            + f'<p class="note">{note}</p>')


PAGES = []

# ══════════════════════════════════════════════ 1) Dónde rinde más tu dinero ══════════════════════════════════════════════
UDI = 8.961441
IPAB = 400000 * UDI
FPROT = 25000 * UDI
CETES_D = {28: 6.18, 91: 6.37, 175: 6.43}
CETES_R = {t: d / (1 - d / 100 * t / 360) for t, d in CETES_D.items()}
assert abs(CETES_R[28] - 6.2098) < 0.001 and abs(CETES_R[91] - 6.4742) < 0.001
TOPE = 25000
PLUS_COST_M = 948 * 1.16 / 12  # Revolut Plus $948 + IVA (16%) al año

# 상품: (id, 이름, 계층 [(상한, 율%)], 조건 키, 월 비용)  — rdm.js 의 PRODUCTS 와 같게
PRODUCTS = [
    ('nuT', 'Nu Cajita Turbo', [(TOPE, 13.00), (None, 6.25)], 'nu', 0),
    ('nu', 'Nu Cajitas', [(None, 6.25)], None, 0),
    ('revE', 'Revolut plan Estándar', [(TOPE, 13.00), (1000000, 7.00), (None, 5.30)], 'r4', 0),
    ('revP', 'Revolut plan Plus', [(TOPE, 15.00), (1000000, 7.00), (None, 5.30)], 'rp', 'plus'),
    ('klM', 'Klar Flexible MAX + Flexible', [(TOPE, 15.00), (None, 8.00)], 'kp', 'klar'),
    ('kl', 'Klar Flexible', [(None, 6.00)], None, 0),
    ('ce', 'CETES 28 días reinvertidos', [(None, round(CETES_R[28], 2))], None, 0),
]


def tier_int(bal, tiers):
    """연이율로 1년치 이자(계층별) — 월 이자는 이것 ÷ 12"""
    tot, lo = 0.0, 0.0
    for cap, r in tiers:
        hi = bal if cap is None else min(bal, cap)
        if hi > lo:
            tot += (hi - lo) * r / 100
        if cap is None or bal <= cap:
            break
        lo = cap
    return tot


def sim(monto, meses, aporte, tiers, start=DT.date(2026, 12, 24), isr=True, cost_m=0.0):
    """CONDUSEF 비교표와 같은 월 복리. 2달째부터 매달 초에 aporte 를 더함. ISR = 달 초 잔액 × 율 × 일수/365 (2026년 날 0.90%, 2027년부터 0.68%)."""
    bal, gross, ret, cost = monto, 0.0, 0.0, 0.0
    L = 365 / 12
    j1 = DT.date(2027, 1, 1)
    for k in range(1, meses + 1):
        if k > 1:
            bal += aporte
        st = (start - j1).days + (k - 1) * L  # 1/01/2027 기준 날짜(음수 = 2026)
        d26 = min(max(-st, 0), L)
        if isr:
            r = bal * (0.009 * d26 + 0.0068 * (L - d26)) / 365
            ret += r
        i = tier_int(bal, tiers) / 12
        gross += i
        bal += i
        cost += cost_m
    return {'bruto': gross, 'isr': ret, 'costo': cost, 'neto': gross - ret - cost, 'final': bal - ret - cost, 'aportado': monto + aporte * (meses - 1)}


# 손 계산 확인(쪽에 쓰기 전에): 18,000 원 3개월, Nu Cajitas 6.25% 월 복리
_h = 18000 * ((1 + .0625 / 12) ** 3 - 1)
assert abs(sim(18000, 3, 0, [(None, 6.25)], isr=False)['bruto'] - _h) < 1e-6
# 계층: 60,000 을 Nu Turbo 에 1년 단리 감각 → 25,000×13% + 35,000×6.25%
assert abs(tier_int(60000, [(TOPE, 13), (None, 6.25)]) - (3250 + 2187.5)) < 1e-9
assert abs(tier_int(2000000, [(TOPE, 15), (1000000, 7), (None, 5.3)]) - (3750 + 975000 * .07 + 1000000 * .053)) < 1e-6

ex1 = {k: sim(18000, 3, 0, t) for k, n, t, c, co in PRODUCTS}
ex1['revP'] = sim(18000, 3, 0, PRODUCTS[3][2], cost_m=PLUS_COST_M)
ex2_all = sim(60000, 12, 0, PRODUCTS[0][2])
ex2_mix = [sim(25000, 12, 0, PRODUCTS[0][2]), sim(25000, 12, 0, PRODUCTS[2][2]), sim(10000, 12, 0, PRODUCTS[6][2])]
ex2_mix_n = sum(x['neto'] for x in ex2_mix)
ex3 = sim(2000, 12, 2000, PRODUCTS[0][2])
ex3c = sim(2000, 12, 2000, PRODUCTS[6][2])
blend60 = tier_int(60000, PRODUCTS[0][2]) / 60000 * 100
isr_ex = 25000 * 0.0068 * 91 / 365

R1_FAQ = [
    ("¿Cuánto me da Nu por 10,000 pesos al mes?",
     f"En la Cajita Turbo, con la tasa de 13% anual publicada para diciembre de 2026, 10,000 pesos generan unos {M(10000 * .13 / 12)} en un mes antes de la retención de ISR. Si no haces la compra mensual con tu tarjeta Nu, la misma cantidad en una Cajita normal al 6.25% deja cerca de {M(10000 * .0625 / 12)}."),
    ("¿Qué pasa si paso del tope de 25,000 pesos?",
     f"Lo que rebasa el tope deja de ganar la tasa alta. Con 60,000 pesos en Nu, 25,000 van al 13% y 35,000 al 6.25%: tu tasa real queda en {P(blend60)} anual, no en 13%. Por eso la calculadora parte tu dinero en tramos."),
    ("¿Conviene más CETES o la Cajita Turbo?",
     "Hasta 25,000 pesos la Cajita Turbo paga más (13% contra 6.21% de CETES a 28 días en la venta del 17 de diciembre), siempre que hagas la compra mensual. Con montos grandes la ventaja se diluye porque el excedente baja a 6.25%, casi lo mismo que CETES, y CETES tiene el respaldo del Gobierno Federal."),
    ("¿Mi dinero en Klar está protegido como en un banco?",
     f"No con el mismo límite. Klar indica un fondo de protección de hasta 25,000 UDIS (unos {M(FPROT)} con la UDI de {UDI}); Nu y Revolut, como bancos, están cubiertos por el IPAB hasta 400 mil UDIS (unos {M(IPAB)})."),
    ("¿Cuánto son 25,000 UDIS en pesos hoy?",
     f"Con el valor de la UDI de {UDI} pesos que usó la CONDUSEF el 4 de diciembre de 2026, 25,000 UDIS son {M(FPROT)}. La UDI cambia todos los días con la inflación, así que la cifra se mueve un poco."),
    ("¿Las cajitas y cuentas de rendimiento pagan ISR?",
     f"Sí. La institución te retiene ISR sobre el capital, no sobre la ganancia: 0.90% anual en 2026 y 0.68% anual en 2027 según la Ley de Ingresos de cada año. Con 25,000 pesos durante 91 días de 2027 son unos {M(isr_ex)}."),
    ("¿Dónde meto mi aguinaldo para que rinda?",
     f"Con un aguinaldo de 18,000 pesos por 3 meses, la Cajita Turbo de Nu o Revolut Estándar con sus compras dejan unos {M(ex1['nuT']['neto'])} netos; Revolut Plus, ya restado el costo del plan, {M(ex1['revP']['neto'])}; y CETES a 28 días {M(ex1['ce']['neto'])}. Escribe tu monto real arriba para ver tu caso."),
]

R1_FORM = '''<form class="card" id="form" onsubmit="return false"><h2>Tu dinero</h2>
<label class="f"><span>¿Cuánto vas a guardar? ($)</span><input id="m" inputmode="decimal" value="18,000"></label>
<div class="mxc-q" id="qm"><button type="button" data-v="10000">10 mil</button><button type="button" data-v="25000">25 mil</button><button type="button" data-v="50000">50 mil</button><button type="button" data-v="100000">100 mil</button></div>
<div class="mxc-row"><label class="f"><span>Meses</span><input id="n" inputmode="numeric" value="3"></label>
<label class="f"><span>Agregas cada mes ($)</span><input id="a" inputmode="decimal" value="0"></label></div>
<small style="display:block;color:var(--muted);font-size:12.5px">El depósito mensual se suma al inicio de cada mes, desde el segundo.</small>
<fieldset class="mxc-fs"><legend>¿Qué condiciones cumples?</legend>
<label class="mxc-ck"><input type="checkbox" id="c_nu"> Compro al menos una vez al mes con mi tarjeta Nu (activa la Cajita Turbo)</label>
<label class="mxc-ck"><input type="checkbox" id="c_r4"> Hago 4 compras de $50 o más cada 30 días con mi tarjeta Revolut</label>
<label class="mxc-ck"><input type="checkbox" id="c_rp"> Pago cada mes o cada año un plan de Revolut (Plus o superior)</label>
<label class="mxc-ck"><input type="checkbox" id="c_kp"> Tengo Klar Plus o Klar Platino</label></fieldset>
<label class="f"><span>Lo que pagas de Klar Plus o Platino al mes ($)</span><input id="kc" inputmode="decimal" value="0"><small>Klar no publica ese precio en su documento de tasas; si lo pagas, escríbelo y lo restamos.</small></label>
<label class="mxc-ck"><input type="checkbox" id="c_isr" checked> Restar la retención de ISR que hace la institución (0.90% en 2026, 0.68% en 2027)</label>
<label class="mxc-ck"><input type="checkbox" id="c_pc" checked> Restar el costo del plan Plus de Revolut ($948 + IVA al año)</label></form>'''

R1_JS = r"""
const TOPE=25000,PLUS=948*1.16/12;
const PRODUCTS=[
 {id:'nuT',n:'Nu Cajita Turbo',t:[[TOPE,13],[null,6.25]],c:'nu',p:'IPAB',need:'necesita una compra al mes con tarjeta Nu'},
 {id:'nu',n:'Nu Cajitas',t:[[null,6.25]],p:'IPAB'},
 {id:'revE',n:'Revolut plan Estándar',t:[[TOPE,13],[1000000,7],[null,5.3]],c:'r4',p:'IPAB',need:'necesita 4 compras de $50+ cada 30 días'},
 {id:'revP',n:'Revolut plan Plus',t:[[TOPE,15],[1000000,7],[null,5.3]],c:'rp',k:'plus',p:'IPAB',need:'necesita pagar un plan de Revolut'},
 {id:'klM',n:'Klar Flexible MAX + Flexible',t:[[TOPE,15],[null,8]],c:'kp',k:'klar',p:'FP',need:'necesita Klar Plus o Platino'},
 {id:'kl',n:'Klar Flexible',t:[[null,6]],p:'FP'},
 {id:'ce',n:'CETES 28 días reinvertidos',t:[[null,6.21]],p:'GF'}];
const UDI=8.961441,PROT={IPAB:400000*UDI,FP:25000*UDI,GF:Infinity};
const PN={IPAB:'IPAB hasta 400 mil UDIS',FP:'Fondo de protección 25,000 UDIS',GF:'Gobierno Federal'};
function tierInt(b,t){let tot=0,lo=0;for(const [cap,r] of t){const hi=cap===null?b:Math.min(b,cap);if(hi>lo)tot+=(hi-lo)*r/100;if(cap===null||b<=cap)break;lo=cap}return tot}
function sim(monto,meses,aporte,t,start,isr,costM){let bal=monto,g=0,ret=0,cost=0;const L=365/12,j1=Date.UTC(2027,0,1);
 for(let k=1;k<=meses;k++){if(k>1)bal+=aporte;const st=(start-j1)/864e5+(k-1)*L,d26=Math.min(Math.max(-st,0),L);
  if(isr)ret+=bal*(0.009*d26+0.0068*(L-d26))/365;const i=tierInt(bal,t)/12;g+=i;bal+=i;cost+=costM}
 return {bruto:g,isr:ret,costo:cost,neto:g-ret-cost,final:bal-ret-cost,aportado:monto+aporte*(meses-1)}}
function model(o){const rows=[];for(const p of PRODUCTS){const ok=!p.c||o[p.c];let costM=0;if(p.k==='plus'&&o.pc)costM=PLUS;if(p.k==='klar')costM=o.kc||0;
  const r=sim(o.m,o.n,o.a,p.t,o.start,o.isr,costM);r.id=p.id;r.n=p.n;r.ok=ok;r.p=p.p;r.need=p.need;r.rate=r.aportado>0?tierInt(o.m,p.t)/o.m*100:0;rows.push(r)}
 rows.sort((x,y)=>(y.ok-x.ok)||(y.neto-x.neto));return rows}
if(typeof window==='undefined'){module.exports={model,sim,tierInt};return}
function today(){const d=new Date();return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())}
function calc(){const o={m:Math.max(0,num('m')),n:Math.min(120,Math.max(1,Math.round(num('n'))||1)),a:Math.max(0,num('a')),nu:$('c_nu').checked,r4:$('c_r4').checked,rp:$('c_rp').checked,kp:$('c_kp').checked,kc:Math.max(0,num('kc')),isr:$('c_isr').checked,pc:$('c_pc').checked,start:today()};
 const rows=model(o),ok=rows.filter(r=>r.ok),best=ok[0],mx=Math.max(1,...ok.map(r=>r.neto));
 let h=big('Lo que más te deja: '+best.n,M(best.neto),'ganancia neta en '+o.n+(o.n==1?' mes':' meses')+' · aportas '+M(best.aportado));
 h+='<div class="mxc-bars">'+rows.map(r=>'<div class="mxc-bar'+(r.ok?'':' off')+'"><span>'+r.n+(r.ok?'':' — '+r.need)+'</span><b>'+(r.ok?M(r.neto):'—')+'</b><i><s style="width:'+(r.ok?Math.max(2,r.neto/mx*100):0).toFixed(1)+'%"></s></i></div>').join('')+'</div>';
 h+=kv([['Tasa promedio con tu monto ('+best.n+')',F(best.rate)+'% anual'],['Interés antes de impuestos',M(best.bruto)],['ISR retenido estimado',o.isr?'−'+M(best.isr):'no restado'],['Costo de plan o membresía',best.costo?'−'+M(best.costo):M(0)],['Ganancia neta',M(best.neto),'t'],['Saldo al final',M(best.final)],['Protección',PN[best.p]]]);
 const ce=rows.find(r=>r.id==='ce');if(best.id!=='ce')h+='<p class="note">Contra CETES a 28 días ('+M(ce.neto)+'), la mejor opción te deja '+M(best.neto-ce.neto)+' más.</p>';
 if(best.final>PROT[best.p])h+='<p class="note">Tu saldo final rebasa la cobertura de '+PN[best.p]+' (≈ '+M(PROT[best.p])+'). Considera repartirlo en otra institución.</p>';
 if(o.m>TOPE)h+='<p class="note">Lo que pasa de $25,000 se calculó con la tasa del siguiente tramo, no con la tasa alta.</p>';
 if(!o.r4&&!o.rp)h+='<p class="note">Revolut plan Estándar sin las 4 compras: la página de Revolut no publica esa tasa, por eso no la calculamos.</p>';
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('qm').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;$('m').value=Number(b.dataset.v).toLocaleString('es-MX');run()});
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

tbl_topes = table(['Producto', 'Tasa alta', 'Hasta', 'Condición', 'Arriba del tope', 'Fecha', 'Protección'], [
    ['Nu Cajita Turbo', '13.00%', '$25,000', 'Una compra al mes con tarjeta Nu de crédito o débito, sin monto mínimo; se desbloquea dos días después', '6.25% (Cajitas)', 'GAT calculada el 5/11/2026 · vigencia del 1 al 30/12/2026', 'IPAB, 400 mil UDIS'],
    ['Nu Cajitas', '6.25%', 'Sin tope publicado', 'Ninguna', '—', 'Igual que arriba', 'IPAB, 400 mil UDIS'],
    ['Revolut plan Estándar', '13.00%', '$25,000', '4 compras con tarjeta de $50 o más cada 30 días', '7.00% hasta $1,000,000; 5.30% después', 'Calculada el 31/10/2026 · vigente hasta aviso de Revolut', 'IPAB, 400,000 UDIS'],
    ['Revolut plan de pago', '15.00%', '$25,000', 'Plan Plus ($948 + IVA al año), Premium, Metal o Ultra', 'Plus 7.00% · Premium 7.30% · Metal 7.50% · Ultra 7.80%', 'Igual que arriba', 'IPAB, 400,000 UDIS'],
    ['Klar Flexible MAX', '15.00%', '$25,000, una por persona', 'Klar Plus o Klar Platino', 'Klar Flexible: 8.00% con Plus o Platino, 6.00% sin', 'GAT calculada el 7/12/2026', 'Fondo de protección, 25,000 UDIS'],
    ['CETES 28 días', f'{P(CETES_R[28])} rendimiento (6.18% de descuento)', '$100 a $10,000,000 en CETESdirecto', 'Ninguna; pagan al vencimiento', '—', 'Venta de Banxico del 17/12/2026', 'Gobierno Federal'],
])
tbl_ex1 = table(['Dónde', 'Tasa', 'Interés bruto', 'ISR', 'Costo', 'Neto en 3 meses'], [
    [n, P(t[0][1]) + (' hasta $25,000' if t[0][0] else ''), M(ex1[k]['bruto']), '−' + M(ex1[k]['isr']), ('−' + M(ex1[k]['costo'])) if ex1[k]['costo'] else '—', '<b>' + M(ex1[k]['neto']) + '</b>']
    for k, n, t, c, co in PRODUCTS])
tbl_cetes = table(['Plazo', 'Tasa de descuento', 'Rendimiento anual equivalente'], [[f'{t} días', P(d), P(CETES_R[t])] for t, d in CETES_D.items()])

R1_ART = f'''<p><b>En corto:</b> hasta 25,000 pesos, las cuentas que hoy pagan más son Revolut con plan de pago (15%), Klar Flexible MAX si tienes Klar Plus o Platino (15%) y la Cajita Turbo de Nu o Revolut Estándar (13%), siempre que cumplas su condición. Arriba de ese monto, el excedente gana entre 6% y 8%, cerca de los {P(CETES_R[28])} de CETES a 28 días. Tasas revisadas el {REV_L}.</p>
<h2 id="comparar">Cómo compara esta herramienta</h2>
<p>Cada cuenta paga por tramos. El simulador toma tu monto, lo acomoda en el tramo que le toca y suma el interés mes por mes, con interés sobre interés, igual que la tabla de la CONDUSEF «¿Dónde crece más tu dinero?». Después resta la retención de ISR y, si lo marcaste, el costo del plan. Lo que no cumples aparece gris al final de la lista, para que veas cuánto te estás perdiendo.</p>
<p>Ejemplo con un aguinaldo de 18,000 pesos durante 3 meses que empieza hoy, con todas las condiciones cumplidas:</p>
{tbl_ex1}
<p>Klar MAX sale primero solo si ya pagas Klar Plus o Platino, porque aquí no restamos esa membresía. Revolut Plus queda debajo de la Cajita Turbo: su 15% no alcanza a cubrir los {M(ex1['revP']['costo'])} que cuesta el plan en esos tres meses. Si no pagas plan ni haces las compras, las opciones sin condición son Nu Cajitas (6.25%), CETES y Klar Flexible (6.00%).</p>
<h2 id="topes">Topes y condiciones de cada cuenta</h2>
{tbl_topes}
<p>Las tasas son anuales fijas antes de impuestos, como las publica cada institución. Las fechas son las de su propio documento: la de Nu termina el 30 de diciembre de 2026, así que en enero puede cambiar. Mercado Pago, Ualá, Openbank y otras no aparecen porque no pudimos abrir una página oficial con sus condiciones; preferimos dejarlas fuera a copiar cifras de notas periodísticas.</p>
<h3>Qué pasa con lo que rebasa los 25,000 pesos</h3>
<p>Ninguna de las tasas altas cubre todo tu saldo. Si pones 60,000 pesos en la Cajita Turbo, 25,000 ganan 13% y los otros 35,000 bajan a 6.25%: en promedio cobras {P(blend60)}. En Revolut el segundo tramo es 7% hasta el millón; en Klar, el dinero fuera de la MAX queda en Klar Flexible.</p>
<p>Por eso con montos grandes conviene repartir. Con 60,000 pesos por un año, todo en Nu Turbo deja {M(ex2_all['neto'])} netos; repartido en 25,000 en Nu Turbo, 25,000 en Revolut Estándar y 10,000 en CETES deja {M(ex2_mix_n)}, si cumples las compras de ambas tarjetas.</p>
<h2 id="proteccion">¿Está protegido mi dinero?</h2>
<p>Nu y Revolut informan que sus depósitos están garantizados por el IPAB hasta 400 mil UDIS por persona y por banco. Con la UDI de {UDI} pesos que tomó la CONDUSEF el 4 de diciembre de 2026, eso equivale a unos {M(IPAB)}.</p>
<p>Klar remite a la Ley de Ahorro y Crédito Popular y a un fondo de protección de hasta 25,000 UDIS, unos {M(FPROT)}. Si tu saldo en Klar pasa de esa cifra, lo de arriba no tiene esa cobertura. Los CETES no son un depósito: son deuda del Gobierno Federal que compras directamente.</p>
<p>Antes de abrir una cuenta revisa que la institución esté autorizada en el SIPRES o en el buró de entidades financieras de la CONDUSEF.</p>
<h2 id="cetes">¿CETES o cajita?</h2>
<p>Banxico publica la venta diaria de CETESdirecto con tasa de descuento. Para compararla con una cuenta la pasamos a rendimiento con r = d ÷ (1 − d × días ÷ 360):</p>
{tbl_cetes}
<p>CETES gana cuando tu monto es grande, cuando no quieres depender de usar una tarjeta cada mes o cuando prefieres el respaldo del gobierno. La cajita gana en montos chicos y medianos y te deja sacar el dinero el mismo día. Para calcular tu inversión en CETES con títulos y precio, usa la <a href="/mx/calculadora-cetes.html">calculadora de CETES</a> o compara plazos en <a href="/mx/cetes/cetes-28-o-364-dias.html">CETES a 28 o 364 días</a>.</p>
<h2 id="isr">La retención de ISR</h2>
<p>El banco, la SOFIPO o CETESdirecto retienen el impuesto sobre el capital promedio, en proporción a los días: capital × tasa × días ÷ 365. La Ley de Ingresos de la Federación fija la tasa cada año: 0.90% para 2026 y 0.68% para 2027. Si inviertes 25,000 pesos 91 días en 2027, te retienen unos {M(isr_ex)}. El detalle por año está en <a href="/mx/cetes/isr-cetes-retencion-2026-2027.html">ISR de CETES 2026 y 2027</a>; la constancia anual de tu institución es la que vale para tu declaración.</p>
<h2 id="casos">Tres casos frecuentes</h2>
<h3>Mi aguinaldo de 18,000 pesos por 3 meses</h3>
<p>Sin ninguna condición, Nu Cajitas te deja {M(ex1['nu']['neto'])} y CETES a 28 días {M(ex1['ce']['neto'])}. Si además haces una compra al mes con tu tarjeta Nu, la Cajita Turbo sube a {M(ex1['nuT']['neto'])}.</p>
<h3>Tengo 60,000 pesos para todo el año</h3>
<p>Repartir entre dos cuentas con tasa alta y CETES te da {M(ex2_mix_n - ex2_all['neto'])} más que dejar todo en una sola cuenta, porque cada tope de 25,000 se aprovecha completo.</p>
<h3>Ahorro 2,000 pesos cada mes</h3>
<p>Aportando 2,000 pesos al inicio de cada mes durante un año (24,000 en total), la Cajita Turbo junta {M(ex3['neto'])} de ganancia neta y CETES {M(ex3c['neto'])}. Tu saldo no pasa del tope, así que todo gana la tasa alta.</p>
<h2>Antes de mover tu dinero</h2>
<ul><li>Confirma la tasa en la app el día que depositas: las fintech la cambian cada pocas semanas.</li>
<li>Una tasa con condición solo sirve si de verdad la cumples cada mes; si fallas un mes, ese mes cobras la tasa base.</li>
<li>Un plan con cuota solo conviene si la diferencia de interés es mayor que lo que pagas; con poco dinero casi nunca lo es.</li>
<li>Para guardar el fondo de emergencia, piensa primero en cuánto necesitas: <a href="/mx/calculadora-fondo-de-emergencia.html">fondo de emergencia</a>.</li></ul>
{faq_block(R1_FAQ)}
{src_block([
    ('Nu México — Cajita Turbo: rendimiento, tope y condición', 'https://blog.nu.com.mx/productos-nu/cuenta-nu/rendimiento-con-cajita-turbo/', 'Turbo 13.00% hasta $25,000 con una compra al mes; Cajitas 6.25%; GAT calculada el 5/11/2026; vigencia 1–30/12/2026; IPAB 400 mil UDIS. Consultado el ' + REV),
    ('Revolut México — Rendimientos Diarios', 'https://revolut.com/es-MX/instant-access-savings', '15% (planes de pago) o 13% (Estándar con 4 compras) en los primeros $25,000; 7.00%–7.80% hasta $1,000,000; 5.30% después; Plus $948 + IVA al año; calculado el 31/10/2026; IPAB 400,000 UDIS. Consultado el ' + REV),
    ('Klar — Información de GAT', 'https://api.klar.mx/mobile-app-static-resources/tos/Informaci%C3%B3nGat.pdf', 'Flexible 6.00% / 8.00% con Plus o Platino; Flexible MAX 15.00% hasta $25,000; fondo de protección 25,000 UDIS; calculado el 7/12/2026. Consultado el ' + REV),
    ('Banco de México — Programa CETES Directo, valores vendidos al público', 'https://www.banxico.org.mx/apps/dao-web/4/58/programa-cetes-directo-venta.html', 'Venta del 17/12/2026: descuento 6.18% (28 días), 6.37% (91), 6.43% (175), 6.75% (707). Consultado el ' + REV),
    ('CONDUSEF — ¿Dónde crece más tu dinero? Cuentas vs CETES', 'https://www.condusef.gob.mx/documentos/rcd/checador_comisiones/ch_cuentaahorro_vs_cetes.pdf', 'Datos al 4/12/2026: UDI 8.961441, método con capitalización mensual, IPAB 400 mil UDIS, CETESdirecto de $100 a $10,000,000. Consultado el ' + REV),
    ('Ley de Ingresos de la Federación 2026, art. 24 (DOF 7/11/2025)', 'https://gaceta.diputados.gob.mx/PDF/66/2025/oct/DOF07NOV2025-LeyIngresos2026.pdf', 'Retención anual 0.90%. Consultado el ' + REV),
    ('Ley de Ingresos de la Federación 2027, art. 24 (DOF)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5803757', 'Retención anual 0.68%. Consultado el ' + REV),
], f'Última revisión de tasas: {REV}. Las tasas de las cuentas cambian seguido y cada institución puede modificarlas; confírmalas en su app antes de depositar. Es una estimación con capitalización mensual, no una oferta ni asesoría financiera.')}'''

PAGES.append(dict(
    path='/mx/inversion/donde-rinde-mas-mi-dinero.html', cat_name='Acciones y fondos', cat_url='/mx/categoria/acciones-y-fondos.html', appcat='FinanceApplication',
    title='Dónde rinde más mi dinero hoy: Nu, Revolut, Klar o CETES',
    desc='Pon tu monto y compara la Cajita Turbo de Nu (13% hasta $25,000), Revolut (13–15% en los primeros $25,000), Klar MAX (15% con Plus) y CETES a 28 días (6.21%), con topes, ISR y protección IPAB.',
    h1='Dónde rinde <b>más</b> tu dinero', h1_txt='Dónde rinde más tu dinero', flag='Tasas ' + REV,
    badge='TASAS REVISADAS EL ' + REV + ' · TOPES · ISR 2027',
    sub='Escribe cuánto vas a guardar y por cuánto tiempo, marca las condiciones que cumples y ve cuál cuenta te deja más pesos netos frente a CETES.',
    form=R1_FORM, js=R1_JS, art=R1_ART, faq=R1_FAQ, must='id="c_nu"',
    foot=f'Estimación con tasas publicadas por Nu, Revolut, Klar y Banxico. Revisado el {REV}.'))

# ══════════════════════════════════════════════ 2) Semanas de embarazo ══════════════════════════════════════════════
CONS = [(6, 8, '1ª'), (10, 13.86, '2ª'), (16, 18, '3ª'), (22, 22, '4ª'), (28, 28, '5ª'), (32, 32, '6ª'), (36, 36, '7ª'), (38, 41, '8ª')]
FUM0 = DT.date(2026, 5, 10)
FPP0 = FUM0 + DT.timedelta(280)
assert FPP0 == DT.date(2027, 2, 14)
INC0 = FPP0 - DT.timedelta(42)
POST0 = FPP0 + DT.timedelta(42)
TERM0 = (FUM0 + DT.timedelta(259), FUM0 + DT.timedelta(293))
assert INC0 == DT.date(2027, 1, 3) and POST0 == DT.date(2027, 3, 28)
nag = DT.date(2027, 2, 17)  # Wahl/Naegele: 10/05 + 7 días = 17/05, − 3 meses = 17/02, año siguiente
cons_rows = []
for a, b, n in CONS:
    w = '13.6' if b == 13.86 else (f'{a}' if a == b else f'{b}')
    lab = f'{a}' if a == b else f'{a} a {"13.6" if b == 13.86 else b}'
    d1 = FUM0 + DT.timedelta(a * 7)
    d2 = FUM0 + DT.timedelta(round(b * 7) if b != 13.86 else 13 * 7 + 6)
    cons_rows.append([n + ' consulta', lab + ' semanas', ddmmyyyy(d1) if a == b else f'{ddmmyyyy(d1)} – {ddmmyyyy(d2)}'])
mes_rows = [[f'{w} semanas', f'{w * 7} días', f'{w * 7 / (365.25 / 12):.1f}'] for w in (8, 12, 16, 20, 24, 28, 32, 36, 40)]
assert abs(28 * 7 / (365.25 / 12) - 6.44) < 0.01

R2_FAQ = [
    ("¿Cuántos meses son 28 semanas de embarazo?",
     "28 semanas son 196 días, unos 6.4 meses de calendario. En la plática diaria mucha gente dice que va «en el séptimo mes», porque ya cumplió seis y está corriendo el siguiente. Para el médico y para el IMSS lo que cuenta son las semanas."),
    ("¿A partir de qué semana me dan la incapacidad del IMSS?",
     "La incapacidad prenatal cubre los 42 días antes de la fecha probable de parto, o sea desde la semana 34 cumplida si tu fecha está en la semana 40. El IMSS toma la fecha que certifica su médico, no la de una app."),
    ("¿Cuál vale, la fecha del ultrasonido o la de mi regla?",
     "Si tu médico corrigió la fecha con un ultrasonido, usa esa: elige «Ultrasonido» arriba y escribe las semanas y días que te dio ese día. Si no hubo corrección, la NOM-007 cuenta 280 días desde el primer día de tu última menstruación."),
    ("¿Qué pasa si mi ciclo es de 35 días?",
     "La NOM-007 solo cuenta 280 días desde la FUM, sin ajuste por ciclo. Si tu médico prefiere recorrer la fecha los días que tu ciclo pasa de 28, escribe 35 en «Duración de tu ciclo» y la fecha se mueve 7 días. Si no, déjalo en 28."),
    ("¿Cuántas consultas prenatales marca la norma?",
     "La NOM-007-SSA2-2016 pide promover al menos cinco consultas en un embarazo de bajo riesgo, y da un calendario de ocho: entre las semanas 6 y 8, 10 y 13.6, 16 y 18, luego en la 22, 28, 32 y 36, y la última entre la 38 y la 41."),
    ("¿Se pueden pasar semanas de la incapacidad prenatal a después del parto?",
     "Sí. La Ley Federal del Trabajo (art. 170) deja transferir hasta cuatro de las seis semanas previas para después del nacimiento, si tú lo pides y el médico del IMSS o del servicio de salud lo autoriza por escrito. El selector de semanas transferidas te muestra las fechas nuevas."),
    ("¿Desde qué semana un bebé se considera de término?",
     "Según la NOM-007, el parto de término ocurre entre las 37 semanas y antes de las 42 completas (259 a 293 días). Antes de 37 es pretérmino y desde la 42 es postérmino."),
]

R2_FORM = '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<label class="f"><span>Calcular con</span><select id="mo"><option value="fum">Mi última regla (FUM)</option><option value="eco">Un ultrasonido</option></select></label>
<div id="b_fum"><label class="f"><span>Primer día de tu última regla</span><input id="fum" type="date"></label>
<label class="f"><span>Duración de tu ciclo (días)</span><input id="cy" inputmode="numeric" value="28"><small>Déjalo en 28 si no lo sabes. La norma no ajusta por ciclo; si pones otro número la fecha se recorre esa diferencia.</small></label></div>
<div id="b_eco" class="mxc-hide"><label class="f"><span>Fecha del ultrasonido</span><input id="ef" type="date"></label>
<div class="mxc-row"><label class="f"><span>Semanas ese día</span><input id="es" inputmode="numeric" value="12"></label><label class="f"><span>Días</span><input id="ed" inputmode="numeric" value="0"></label></div></div>
<label class="f"><span>Semanas prenatales que pasarías a después del parto</span><select id="tr"><option value="0">Ninguna</option><option value="1">1 semana</option><option value="2">2 semanas</option><option value="3">3 semanas</option><option value="4">4 semanas (máximo)</option></select><small>Ley Federal del Trabajo, art. 170: con autorización escrita del médico.</small></label></form>'''

R2_JS = r"""
const DAY=864e5,CONS=[[6,8,'1ª'],[10,13.857,'2ª'],[16,18,'3ª'],[22,22,'4ª'],[28,28,'5ª'],[32,32,'6ª'],[36,36,'7ª'],[38,41,'8ª']];
function model(o){const fum=o.mode==='eco'?o.eco-((o.es*7+o.ed)*DAY):o.fum,adj=o.mode==='eco'?0:Math.max(-7,Math.min(17,o.cy-28)),ref=fum+adj*DAY;
 const fpp=ref+280*DAY,ga=Math.round((o.today-ref)/DAY),tr=Math.max(0,Math.min(4,o.tr|0));
 const inc=fpp-(42-7*tr)*DAY,post=fpp+(42+7*tr)*DAY,next=CONS.find(c=>ga<=Math.round(c[1]*7));
 return {ref,fpp,ga,w:Math.floor(ga/7),d:((ga%7)+7)%7,left:Math.round((fpp-o.today)/DAY),inc,post,incW:34+tr,t1:ref+259*DAY,t2:ref+293*DAY,t3:ref+294*DAY,next,cons:CONS.map(c=>[c[2],c[0],c[1],ref+c[0]*7*DAY,ref+Math.round(c[1]*7)*DAY])}}
if(typeof window==='undefined'){module.exports={model};return}
const D=t=>{const d=new Date(t);return String(d.getUTCDate()).padStart(2,'0')+'/'+String(d.getUTCMonth()+1).padStart(2,'0')+'/'+d.getUTCFullYear()};
const P=s=>{const m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(s||'');return m?Date.UTC(+m[1],m[2]-1,+m[3]):NaN};
const iso=t=>new Date(t).toISOString().slice(0,10);
function today(){const d=new Date();return Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())}
if(!$('fum').value)$('fum').value=iso(today()-70*DAY);if(!$('ef').value)$('ef').value=iso(today()-14*DAY);
function calc(){const mode=$('mo').value;$('b_fum').classList.toggle('mxc-hide',mode!=='fum');$('b_eco').classList.toggle('mxc-hide',mode!=='eco');
 const o={mode,fum:P($('fum').value),eco:P($('ef').value),es:Math.max(0,num('es')),ed:Math.max(0,Math.min(6,num('ed'))),cy:num('cy')||28,tr:num('tr'),today:today()};
 if(!isFinite(mode==='eco'?o.eco:o.fum))return '<p class="note">Escribe una fecha válida.</p>';
 const r=model(o);
 if(r.ga<0)return '<p class="note">La fecha que pusiste está en el futuro. Revísala.</p>';
 if(r.ga>44*7)return '<p class="note">Con esa fecha pasarían más de 44 semanas. Revisa el año de la fecha.</p>';
 const pl=(n,a,b)=>n+' '+(n==1?a:b);
 let h=big('Hoy tienes',pl(r.w,'semana','semanas')+' y '+pl(r.d,'día','días'),'≈ '+F(r.ga/30.4375,1)+' meses de calendario · fecha probable de parto '+D(r.fpp));
 const sc=r.ga<259?0:r.ga<=293?1:2;
 h+='<div class="mxc-sc" aria-hidden="true">'+[0,1,2,3].map(i=>'<div class="'+(r.ga>=[0,91,189,259][i]?'on':'')+'"></div>').join('')+'</div><div class="mxc-scl"><span>Semana 0</span><span>13</span><span>27</span><span>37 · término</span></div>';
 h+=kv([['Fecha probable de parto (280 días)',D(r.fpp),'t'],['Faltan',r.left>=0?pl(r.left,'día','días'):'la fecha ya pasó'],['Inicio de la incapacidad prenatal IMSS',D(r.inc)+' (semana '+r.incW+')'],['Fin de los días después del parto*',D(r.post)],['Parto de término (NOM-007)',D(r.t1)+' – '+D(r.t2)],['Postérmino desde',D(r.t3)]]);
 h+='<ul class="mxc-tl">'+r.cons.map(c=>'<li class="'+(r.next&&r.next[2]===c[0]?'on':'')+'"><span>'+c[0]+' consulta · semana '+(c[1]===c[2]?c[1]:c[1]+'–'+(c[2]>13.8&&c[2]<13.9?'13.6':c[2]))+'</span><span>'+(c[1]===c[2]?D(c[3]):D(c[3])+' – '+D(c[4]))+'</span></li>').join('')+'</ul>';
 h+='<p class="note">*Si el bebé nace en la fecha probable. El IMSS paga completos los 42 días posteriores aunque el parto se adelante o se atrase; las fechas oficiales son las de tu certificado de incapacidad. '+(sc==2?'Ya pasaste las 42 semanas: consulta a tu médico.':'')+'</p>';
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

R2_ART = f'''<p><b>En corto:</b> tu fecha probable de parto es el primer día de tu última regla más 280 días (NOM-007-SSA2-2016). Las semanas se cuentan desde ese mismo día. La incapacidad prenatal del IMSS empieza 42 días antes de esa fecha, en la semana 34, y la posnatal dura otros 42 días.</p>
<h2 id="contar">Cómo se cuentan las semanas</h2>
<p>En el control prenatal se usa la fecha de la última menstruación, la FUM. El conteo arranca el primer día del sangrado, no el día de la concepción, y así lo usan tu Cartilla, el IMSS y la NOM-007.</p>
<p>La norma oficial da dos formas de llegar a la fecha probable de parto. Una es sumar 280 días a la FUM, que es la que usa esta calculadora. La otra es la regla de Wahl y Naegele: al primer día de la FUM sumas de 7 a 10 días y le restas 3 meses.</p>
<p>Ejemplo: si tu última regla empezó el {larga(FUM0)}, con 280 días tu fecha probable es el {larga(FPP0)}; con la regla de Naegele de 7 días saldría el {larga(nag)}. Los dos métodos dan una fecha aproximada, no un día fijo.</p>
<h3>Si te hicieron un ultrasonido</h3>
<p>Cuando la medida del bebé en un ultrasonido temprano no coincide con tu FUM, el médico puede corregir la edad gestacional. Elige «Un ultrasonido», escribe la fecha del estudio y las semanas y días que te reportaron; la calculadora recorre todo a partir de ahí.</p>
<h2 id="meses">Semanas de embarazo a meses</h2>
<p>Las semanas no caben exactas en meses. Un mes de calendario tiene en promedio 30.4 días, así que dividimos los días entre ese número:</p>
{table(['Semanas', 'Días', 'Meses de calendario'], mes_rows)}
<p>Las 40 semanas son 9.2 meses de calendario.</p>
<h2 id="consultas">Consultas prenatales que marca la NOM-007</h2>
<p>La NOM-007-SSA2-2016 pide promover al menos cinco consultas prenatales en un embarazo de bajo riesgo e iniciar en las primeras 8 semanas. Este es su calendario, con las fechas del ejemplo anterior:</p>
{table(['Consulta', 'Semanas', 'Fechas con FUM del 10/05/2026'], cons_rows)}
<p>En el resultado de arriba la consulta que te toca enseguida aparece marcada. Lleva tu Cartilla Nacional de Salud o tu carnet de citas a cada una.</p>
<h2 id="imss">Incapacidad por maternidad del IMSS: las fechas</h2>
<p>La Ley del Seguro Social (art. 101) cubre 42 días antes y 42 después del parto. Si tu fecha probable es la semana 40, la incapacidad prenatal empieza al cumplir 34 semanas. En el ejemplo serían del {larga(INC0)} hasta el parto, y los 42 días posteriores terminarían el {larga(POST0)} si el bebé nace en la fecha calculada.</p>
<p>Si el parto llega antes o después, los 42 días posteriores se pagan completos; los días de más antes del parto se toman como continuación de la incapacidad. También puedes pedir un certificado único por los 84 días. La Ley Federal del Trabajo (art. 170) permite pasar hasta 4 de las 6 semanas previas para después del nacimiento, con autorización escrita del médico: con 4 semanas transferidas, la incapacidad empezaría en la semana 38.</p>
<p>Para saber cuánto dinero te toca con tu salario de cotización, usa la <a href="/mx/calculadora-incapacidad-maternidad-imss.html">calculadora de incapacidad por maternidad del IMSS</a>.</p>
<h2 id="termino">Pretérmino, término y postérmino</h2>
{table(['Tipo de parto (NOM-007)', 'Semanas', 'Días de gestación'], [['Pretérmino', 'Antes de 37 completas', 'Menos de 259'], ['De término', '37 a menos de 42', '259 a 293'], ['Postérmino', '42 completas o más', '294 o más']])}
<p>Las fechas de cada etapa salen en el resultado. Si llegas a la semana 41 sin trabajo de parto, tu médico te dirá qué sigue.</p>
{faq_block(R2_FAQ)}
{src_block([
    ('NOM-007-SSA2-2016, atención de la mujer durante el embarazo, parto y puerperio (DOF 7/04/2016)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5432289', 'Numerales 5.2.1.3 (FUM + 280 días; Wahl y Naegele), 5.2.1.15 (mínimo 5 consultas y calendario de 8) y 3.25 a 3.27 (pretérmino, término, postérmino). Consultado el ' + REV),
    ('Ley del Seguro Social, art. 101 (texto vigente del IMSS, última reforma DOF 15/01/2026)', 'https://www.imss.gob.mx/sites/all/statics/pdf/leyes/LSS.pdf', '42 días antes y 42 después del parto, posteriores completos si la fecha no coincide, certificado único de 84 días. Consultado el ' + REV),
    ('Ley Federal del Trabajo, art. 170 fr. II (última reforma DOF 14/05/2026)', 'https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf', 'Seis semanas antes y seis después; hasta cuatro semanas previas transferibles con autorización médica. Consultado el ' + REV),
], f'Información general revisada el {REV}. No sustituye la consulta prenatal: tu médico puede ajustar la edad gestacional, y las fechas de incapacidad que valen son las del certificado del IMSS.')}'''

PAGES.append(dict(
    path='/mx/embarazo/semanas-de-embarazo.html', cat_name='Embarazo e hijos', cat_url='/mx/categoria/embarazo-e-hijos.html', appcat='HealthApplication',
    title='Semanas de embarazo: fecha probable de parto e incapacidad IMSS',
    desc='Con tu última regla (FUM) o tu ultrasonido: cuántas semanas llevas, fecha probable de parto (280 días, NOM-007), tu próxima consulta prenatal y el día en que empieza la incapacidad prenatal del IMSS (42 días antes).',
    h1='Semanas de <b>embarazo</b>', h1_txt='Semanas de embarazo', flag='NOM-007',
    badge='NOM-007-SSA2-2016 · LSS ART. 101 · LFT ART. 170',
    sub='Pon el primer día de tu última regla o los datos de tu ultrasonido. Te damos las semanas de hoy, la fecha probable de parto y las fechas de tu incapacidad del IMSS.',
    form=R2_FORM, js=R2_JS, art=R2_ART, faq=R2_FAQ, must='id="fum"',
    foot=f'Información general con la NOM-007-SSA2-2016, la LSS y la LFT. Revisado el {REV}.'))

# ══════════════════════════════════════════════ 3) IMC ══════════════════════════════════════════════
def imc_class(imc, sexo, edad, talla_m):
    """NOM-008-SSA3-2017 부록 A + OMS(저체중 18.5)"""
    if edad < 20:
        return 'menor', None
    if edad >= 60:
        grp, sob, ob = 'mayor', 28, 32
    elif talla_m < (1.60 if sexo == 'h' else 1.50):
        grp, sob, ob = 'baja', 23, 25
    else:
        grp, sob, ob = 'general', 25, 30
    if imc < 18.5:
        c = 'bajo'
    elif imc < sob:
        c = 'normal'
    elif imc < ob:
        c = 'sobrepeso'
    else:
        c = 'obesidad'
    return grp, c


assert imc_class(52 / 1.48 ** 2, 'm', 35, 1.48) == ('baja', 'sobrepeso')
assert imc_class(52 / 1.48 ** 2, 'm', 35, 1.60) == ('general', 'normal')
assert imc_class(30.0, 'h', 65, 1.70) == ('mayor', 'sobrepeso')
assert 88 / 1.7 ** 2 >= 30 and imc_class(88 / 1.7 ** 2, 'h', 65, 1.70) == ('mayor', 'sobrepeso')
assert imc_class(24.0, 'h', 40, 1.58) == ('baja', 'sobrepeso')
ex_w = 52 / 1.48 ** 2
peso_rows = []
for h in (1.45, 1.48, 1.50, 1.55, 1.58, 1.60, 1.65, 1.70, 1.75, 1.80):
    tm = 23 if h < 1.50 else 25
    th = 23 if h < 1.60 else 25
    peso_rows.append([f'{h:.2f} m', f'{18.5 * h * h:.1f} kg', f'menos de {tm * h * h:.1f} kg', f'menos de {th * h * h:.1f} kg'])
r160 = (18.5 * 1.6 ** 2, 25 * 1.6 ** 2, 23 * 1.6 ** 2)

R3_FAQ = [
    ("¿Por qué mi IMC sale distinto con la norma mexicana?",
     "El número es el mismo: peso entre estatura al cuadrado. Lo que cambia es dónde empieza el sobrepeso. La NOM-008-SSA3-2017 baja los cortes para personas de talla baja (23 y 25) y los sube para mayores de 60 años (28 y 32), mientras que las tablas generales usan 25 y 30 para todos."),
    ("¿Qué se considera talla baja en México?",
     "Para la NOM-008, un hombre adulto de menos de 1.60 m o una mujer adulta de menos de 1.50 m. Una señora de 1.48 m con 52 kg tiene IMC de " + f"{ex_w:.1f}" + ": con la tabla general sería normal y con la norma mexicana ya es sobrepeso."),
    ("¿Cuál es el peso ideal para 1.60 m?",
     f"Con IMC normal, entre {r160[0]:.1f} kg y menos de {r160[1]:.1f} kg para una mujer, o para un hombre de 20 a 59 años de 1.60 m justos. Un hombre de 1.59 m ya entra en talla baja y su límite baja a unos {23 * 1.59 ** 2:.1f} kg."),
    ("¿El IMC sirve para adultos mayores?",
     "Sí, pero con otros cortes. Desde los 60 años la norma considera sobrepeso un IMC de 28 a 31.9 y obesidad desde 32, sin importar la estatura. Antes de esa edad aplican los cortes de 25 y 30, o de 23 y 25 en talla baja."),
    ("¿Con qué IMC empieza la obesidad en México?",
     "En adultos de 20 a 59 años con estatura promedio, desde 30. En talla baja, desde 25. En mayores de 60, desde 32. Las notas de la norma llaman obesidad grado II al IMC de 35 a 39.9 y obesidad mórbida al de más de 40."),
    ("¿Sirve el IMC si hago pesas?",
     "No del todo. La propia NOM-008 aclara que sus cortes no aplican a quien tiene el IMC alto por masa muscular y no por grasa. En ese caso la medida de cintura o un estudio de composición corporal dicen más."),
    ("¿Cómo calculo el IMC de mi hijo de 12 años?",
     "La fórmula es la misma, pero de 5 a 19 años la norma no usa cortes fijos: compara el IMC con las tablas de la OMS por edad y sexo, en desviaciones estándar. Esta calculadora te da el número y te avisa que la clasificación la hace el pediatra."),
]

R3_FORM = '''<form class="card" id="form" onsubmit="return false"><h2>Tus datos</h2>
<div class="mxc-row"><label class="f"><span>Sexo</span><select id="sx"><option value="m">Mujer</option><option value="h">Hombre</option></select></label>
<label class="f"><span>Edad (años)</span><input id="ed" inputmode="numeric" value="35"></label></div>
<label class="f"><span>Unidades</span><select id="un"><option value="si">Centímetros y kilos</option><option value="us">Pies, pulgadas y libras</option></select></label>
<div id="b_si" class="mxc-row"><label class="f"><span>Estatura (cm)</span><input id="cm" inputmode="decimal" value="148"></label><label class="f"><span>Peso (kg)</span><input id="kg" inputmode="decimal" value="52"></label></div>
<div id="b_us" class="mxc-row mxc-hide"><label class="f"><span>Pies</span><input id="ft" inputmode="numeric" value="4"></label><label class="f"><span>Pulgadas</span><input id="in" inputmode="decimal" value="10"></label><label class="f"><span>Libras</span><input id="lb" inputmode="decimal" value="115"></label></div></form>'''

R3_JS = r"""
const GRP={general:['20 a 59 años',25,30],baja:['talla baja',23,25],mayor:['60 años o más',28,32]};
function model(o){const imc=o.kg/(o.m*o.m);if(o.edad<20)return {imc,grp:'menor'};
 const grp=o.edad>=60?'mayor':(o.m<(o.sx==='h'?1.60:1.50)?'baja':'general'),g=GRP[grp];
 const cl=x=>x<18.5?'bajo':x<g[1]?'normal':x<g[2]?'sobrepeso':'obesidad',who=imc<18.5?'bajo':imc<25?'normal':imc<30?'sobrepeso':'obesidad';
 const lo=18.5*o.m*o.m,hi=g[1]*o.m*o.m;return {imc,grp,c:cl(imc),who,lo,hi,sob:g[1],ob:g[2],diff:o.kg<lo?lo-o.kg:o.kg>=hi?o.kg-hi:0}}
if(typeof window==='undefined'){module.exports={model};return}
const NAME={bajo:'Peso bajo',normal:'Peso normal',sobrepeso:'Sobrepeso',obesidad:'Obesidad'};
function calc(){const us=$('un').value==='us';$('b_si').classList.toggle('mxc-hide',us);$('b_us').classList.toggle('mxc-hide',!us);
 const m=us?(num('ft')*12+num('in'))*0.0254:num('cm')/100,kg=us?num('lb')*0.45359237:num('kg'),edad=num('ed');
 if(!(m>0.5&&m<2.6)||!(kg>2&&kg<400))return '<p class="note">Escribe una estatura y un peso válidos.</p>';
 const r=model({m,kg,edad,sx:$('sx').value});
 if(r.grp==='menor')return big('Tu IMC',F(r.imc,1),'kg/m²')+'<p class="note">De 5 a 19 años la NOM-008 no usa cortes fijos: compara el IMC con las tablas de la OMS por edad y sexo. Pide al pediatra que lo ubique en la gráfica.</p>';
 const g=GRP[r.grp];let h=big('Tu IMC',F(r.imc,1),NAME[r.c]+' con la NOM-008 · grupo '+g[0]);
 const pos=Math.max(0,Math.min(3,['bajo','normal','sobrepeso','obesidad'].indexOf(r.c)));
 h+='<div class="mxc-sc" aria-hidden="true">'+[0,1,2,3].map(i=>'<div class="'+(i===pos?'on':'')+'"></div>').join('')+'</div><div class="mxc-scl"><span>&lt; 18.5</span><span>18.5–'+F(r.sob-0.1,1)+'</span><span>'+r.sob+'–'+F(r.ob-0.1,1)+'</span><span>≥ '+r.ob+'</span></div>';
 h+=kv([['Clasificación NOM-008-SSA3-2017',NAME[r.c],'t'],['Con la tabla general (OMS)',NAME[r.who]],['Peso normal para tu estatura',F(r.lo,1)+' kg a menos de '+F(r.hi,1)+' kg'],[r.diff?(kg<r.lo?'Te faltan para el rango':'Te sobran para el rango'):'Distancia al rango',r.diff?F(r.diff,1)+' kg':'estás dentro'],['Estatura y peso usados',F(m*100,1)+' cm · '+F(kg,1)+' kg']]);
 if(r.c!==r.who)h+='<p class="note">La norma mexicana te clasifica distinto que la tabla general porque estás en el grupo de '+g[0]+'.</p>';
 if(r.imc>=35)h+='<p class="note">Las notas de la norma llaman obesidad grado II a un IMC de 35 a 39.9 y obesidad mórbida a más de 40.</p>';
 return h}
const run=()=>{try{$('out').innerHTML=calc()}catch(err){console.error(err)}};
$('form').addEventListener('input',run);$('form').addEventListener('change',run);run();"""

R3_ART = f'''<p><b>En corto:</b> el IMC es tu peso en kilos entre tu estatura en metros al cuadrado. Con la norma oficial mexicana NOM-008-SSA3-2017, de 20 a 59 años hay sobrepeso desde 25 y obesidad desde 30; si eres mujer de menos de 1.50 m u hombre de menos de 1.60 m, los cortes bajan a 23 y 25; desde los 60 años suben a 28 y 32.</p>
<h2 id="norma">Por qué la norma mexicana da otro resultado</h2>
<p>La Secretaría de Salud fijó en el Apéndice A de la NOM-008 cortes propios para tres grupos de adultos. La fórmula no cambia; cambia la frontera entre normal, sobrepeso y obesidad según tu edad y tu estatura.</p>
{table(['Grupo (NOM-008, Apéndice A)', 'Sobrepeso', 'Obesidad'], [['20 a 59 años, estatura sin talla baja', '25.0 a 29.9', '30 o más'], ['20 a 59 años con talla baja (hombre < 1.60 m, mujer < 1.50 m)', '23 a 24.9', '25 o más'], ['60 años o más', '28 a 31.9', '32 o más']])}
<p>La tabla de la norma no trae un valor de peso bajo; para ese tramo usamos el de la Organización Mundial de la Salud: menos de 18.5. Normal es de 18.5 hasta antes del corte de sobrepeso de tu grupo.</p>
<h3>Un ejemplo que cambia de categoría</h3>
<p>Una mujer de 35 años que mide 1.48 m y pesa 52 kg tiene IMC de {ex_w:.1f}. En una calculadora que usa la tabla general le saldría «normal»; con la NOM-008, por estar en talla baja, ya es sobrepeso. Son los valores que trae el formulario al abrir la página.</p>
<h2 id="peso">Peso normal por estatura</h2>
<p>El rango va de 18.5 × estatura² hasta antes del corte de sobrepeso. Para adultos de 20 a 59 años:</p>
{table(['Estatura', 'Desde', 'Mujer: hasta', 'Hombre: hasta'], peso_rows)}
<p>Entre 1.50 y 1.59 m la columna del hombre es más baja que la de la mujer: a esa estatura él ya está en talla baja y ella no.</p>
<h2 id="mayores">Desde los 60 años</h2>
<p>A partir de esa edad la norma no distingue estatura y mueve los cortes hacia arriba: sobrepeso de 28 a 31.9 y obesidad desde 32. Un hombre de 65 años con 1.70 m y 88 kg (IMC {88 / 1.7 ** 2:.1f}) sería obesidad con la tabla general y sobrepeso con la norma mexicana.</p>
<h2 id="limites">Cuándo el IMC no basta</h2>
<ul><li><b>Mucho músculo:</b> la NOM-008 excluye a quien tiene el IMC alto por masa muscular y no por grasa.</li>
<li><b>Niñas, niños y adolescentes:</b> de 5 a 19 años se usan las tablas de la OMS por edad y sexo, no estos cortes.</li>
<li><b>Embarazo:</b> el peso cambia cada semana; para fechas y semanas usa <a href="/mx/embarazo/semanas-de-embarazo.html">semanas de embarazo</a> y pregunta a tu médico por el aumento esperado.</li></ul>
<h2 id="unidades">Si tu peso viene en libras</h2>
<p>En la licencia o la visa de Estados Unidos la estatura viene en pies y pulgadas y el peso en libras. Elige esas unidades y la calculadora convierte con 1 pulgada = 2.54 cm y 1 libra = 0.45359237 kg. Por ejemplo, 4 pies 10 pulgadas son 147.3 cm y 115 libras son 52.2 kg.</p>
<p>Si vas a empezar un tratamiento para bajar de peso, el IMC suele ser uno de los datos que pide el médico; para el calendario de dosis está la <a href="/mx/calculadora-dosis-mounjaro.html">calculadora de dosis de Mounjaro</a>.</p>
{faq_block(R3_FAQ)}
{src_block([
    ('NOM-008-SSA3-2017, para el tratamiento integral del sobrepeso y la obesidad (DOF)', 'https://dof.gob.mx/nota_detalle_popup.php?codigo=5523105', 'Apéndice A: cortes de 20 a 59 años, talla baja (< 1.60 m hombre, < 1.50 m mujer) y 60 años o más; notas sobre masa muscular y grados de obesidad; tablas OMS de 5 a 19 años. Consultado el ' + REV),
    ('Organización Mundial de la Salud, Europa — Nutrition for a healthy life', 'https://who.int/europe/news-room/fact-sheets/item/nutrition---maintaining-a-healthy-lifestyle', 'Tabla de IMC de adultos: menos de 18.5 peso bajo, 18.5 a 24.9 normal, 25 a 29.9 preobesidad, 30 o más obesidad. Consultado el ' + REV),
], f'Información general revisada el {REV}. El IMC es una herramienta de tamizaje: no sustituye la valoración de un médico o nutriólogo.')}'''

PAGES.append(dict(
    path='/mx/salud/imc.html', cat_name='Salud y bienestar', cat_url='/mx/categoria/salud-y-bienestar.html', appcat='HealthApplication',
    title='IMC con la norma mexicana: talla baja y adultos mayores (NOM-008)',
    desc='Calcula tu IMC y tu clasificación con la NOM-008-SSA3-2017: en talla baja (hombres de menos de 1.60 m, mujeres de menos de 1.50 m) el sobrepeso empieza en 23 y la obesidad en 25; desde los 60 años, en 28 y 32.',
    h1='<b>IMC</b> con la norma mexicana', h1_txt='IMC con la norma mexicana', flag='NOM-008',
    badge='NOM-008-SSA3-2017 · APÉNDICE A · KG/M²',
    sub='Escribe tu estatura, tu peso y tu edad. Te damos tu índice de masa corporal con los cortes oficiales de México, que cambian si eres de talla baja o tienes 60 años o más.',
    form=R3_FORM, js=R3_JS, art=R3_ART, faq=R3_FAQ, must='id="kg"',
    foot=f'Información general con la NOM-008-SSA3-2017 y la OMS. Revisado el {REV}.'))

# 새 쪽 → 사이트맵·허브·기존 인기 쪽 안내 링크 (build/patch_newpages.py)
NEW = [
    {"url": PAGES[0]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-cetes.html", "label": "Dónde rinde más tu dinero",
     "from": ["/mx/calculadora-cetes.html", "/mx/cetes/cuanto-gana-10000-en-cetes.html", "/mx/aguinaldo/index.html", "/mx/calculadora-interes-compuesto.html"],
     "callout": "<b>¿Cajita o CETES?</b> Compara con tu monto la Cajita Turbo de Nu, Revolut y Klar contra CETES a 28 días, con topes de $25,000 e ISR →"},
    {"url": PAGES[1]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-incapacidad-maternidad-imss.html", "label": "Semanas de embarazo",
     "from": ["/mx/calculadora-incapacidad-maternidad-imss.html"],
     "callout": "<b>¿Qué día empieza tu incapacidad?</b> Con tu última regla calcula tus semanas, la fecha probable de parto y el inicio de los 42 días del IMSS →"},
    {"url": PAGES[2]['path'], "hub": "/mx/index.html", "after": "/mx/calculadora-dosis-mounjaro.html", "label": "IMC con la norma mexicana",
     "from": ["/mx/calculadora-dosis-mounjaro.html", "/mx/calculadora-incapacidad-enfermedad-imss.html"],
     "callout": "<b>IMC con la norma mexicana:</b> si mides menos de 1.50 m (mujer) o 1.60 m (hombre), el sobrepeso empieza en 23 →"},
]

ENGLISH = re.compile(r'\b(the|and|with|your|calculator|savings|weeks|pregnancy|weight|height|free|online)\b', re.I)

if __name__ == '__main__':
    for c in PAGES:
        out = build(c)
        body = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', open(out, encoding='utf-8').read().split('<body', 1)[1], flags=re.S)
        vis = re.sub(r'<[^>]+>', ' ', body)
        bad = [w for w in ENGLISH.findall(vis) if w.lower() not in ('online',)]
        assert not bad, (c['path'], bad[:10])
        # JS 문법 + 계산 함수 내보내기 확인 (node)
        js = "(function(){'use strict';\n" + COMMON_JS + c['js'] + "\n})();"
        jp = '/tmp/mx_common/js_' + c['path'].split('/')[-1].replace('.html', '.js')
        os.makedirs('/tmp/mx_common', exist_ok=True)
        open(jp, 'w').write("const module={exports:{}};\n" + js + "\nglobalThis.M=module.exports;")
        subprocess.run(['node', '--check', jp], check=True)
    npj = os.path.join(REPO, 'build', 'new_pages.json')
    cur = json.load(open(npj, encoding='utf-8'))
    have = {p['url'] for p in cur}
    add = [p for p in NEW if p['url'] not in have]
    if add:
        cur += add
        json.dump(cur, open(npj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('new_pages +', len(add))
