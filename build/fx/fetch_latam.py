# 유럽중앙은행이 발표하지 않는 네 나라 돈 → out/fx/latam.json (1달러당 값, 최근 90일)
#  콜롬비아 TRM(금융감독청, datos.gov.co) · 칠레 관찰환율(중앙은행, mindicador.cl) · 페루 SBS(중앙준비은행) · 아르헨티나 공식환율(중앙은행)
# 한 나라가 실패하면 지난 값(old)을 그대로 두고, 7일 넘게 묵은 값은 뺀다.
import datetime as D, json, os, re, ssl, sys, urllib.request
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
OLD = sys.argv[2] if len(sys.argv) > 2 else ''
UA = {'User-Agent': 'Mozilla/5.0 (honglifecalc.com currency converter)', 'Accept': 'application/json'}
T = D.date.today(); F = T - D.timedelta(days=92)
def get(u):
    for t in range(3):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read().decode('utf-8-sig'))
        except Exception as e: err = e
    raise err
def cop():
    r = {}
    for x in get('https://www.datos.gov.co/resource/32sa-8pi3.json?$order=vigenciadesde%20DESC&$limit=120'):
        a, b, v = D.date.fromisoformat(x['vigenciadesde'][:10]), D.date.fromisoformat(x['vigenciahasta'][:10]), float(x['valor'])
        while a <= b:
            r[a.isoformat()] = v; a += D.timedelta(days=1)
    return r
def clp():
    r = {}
    for y in sorted({F.year, T.year}):
        for x in get('https://mindicador.cl/api/dolar/%d' % y)['serie']: r[x['fecha'][:10]] = float(x['valor'])
    return r
def pen():
    M = dict(zip('Ene Feb Mar Abr May Jun Jul Ago Set Oct Nov Dic'.split(), range(1, 13))); M['Sep'] = 9
    r = {}
    for p in get('https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PD04639PD-PD04640PD/json/%s/%s' % (F, T))['periods']:
        m = re.match(r'(\d+)\.([A-Za-z]{3})\.(\d\d)$', p['name'].strip()); v = [float(x) for x in p['values'] if re.match(r'^[\d.]+$', x)]
        if m and v: r['20%s-%02d-%02d' % (m[3], M[m[2].title()], int(m[1]))] = sum(v) / len(v)
    return r
def ars():
    r = {}
    for x in get('https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Cotizaciones/USD?fechadesde=%s&fechahasta=%s' % (F, T))['results']:
        for q in x['detalle']:
            if q['codigoMoneda'] == 'USD' and q['tipoCotizacion']: r[x['fecha'][:10]] = float(q['tipoCotizacion'])
    return r
LIM = {'COP': (1500, 9000), 'CLP': (400, 2500), 'PEN': (2, 8), 'ARS': (300, 20000)}
SRC = {'COP': 'TRM, Superintendencia Financiera de Colombia', 'CLP': 'Dólar observado, Banco Central de Chile', 'PEN': 'SBS, Banco Central de Reserva del Perú', 'ARS': 'Banco Central de la República Argentina'}
old = json.load(open(OLD)) if OLD and os.path.isfile(OLD) else {}
out = {}
for c, f in (('COP', cop), ('CLP', clp), ('PEN', pen), ('ARS', ars)):
    try:
        a, b = LIM[c]
        r = {d: v for d, v in f().items() if F.isoformat() <= d <= T.isoformat() and a < v < b}
        if len(r) < 20: raise ValueError('값이 %d개뿐' % len(r))
    except Exception as e:
        print('실패', c, repr(e)[:200]); r = (old.get(c) or {}).get('hist') or {}
    if r and (T - D.date.fromisoformat(max(r))).days <= 7:
        out[c] = {'date': max(r), 'usd': round(r[max(r)], 6), 'src': SRC[c], 'hist': {d: round(v, 6) for d, v in sorted(r.items())}}
os.makedirs(os.path.join(OUT, 'fx'), exist_ok=True)
json.dump(out, open(os.path.join(OUT, 'fx', 'latam.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print({c: (v['date'], v['usd'], len(v['hist'])) for c, v in out.items()})
