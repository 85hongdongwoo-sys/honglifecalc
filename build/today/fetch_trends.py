"""오늘의 계산 주제 후보 모으기: 구글 트렌드(한국) 인기 검색어 + 구글 뉴스 경제 헤드라인 → trends.json"""
import json, re, sys, time, urllib.request, xml.etree.ElementTree as ET
UA = {'User-Agent': 'Mozilla/5.0'}
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode('utf-8', 'ignore')
    except Exception as e: print('ERR', u, e); return ''
out = {'built': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'trends': [], 'news': []}
t = get('https://trends.google.com/trending/rss?geo=KR')
if t:
    ns = {'ht': 'https://trends.google.com/trending/rss'}
    for it in ET.fromstring(t).iter('item'):
        g = lambda tag: (it.find(tag, ns).text if it.find(tag, ns) is not None else '')
        out['trends'].append({'q': it.findtext('title'), 'traffic': g('ht:approx_traffic'), 'date': it.findtext('pubDate'),
                              'news': [n.findtext('ht:news_item_title', namespaces=ns) for n in it.findall('ht:news_item', ns)][:3]})
for topic, q in [('경제', 'https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=ko&gl=KR&ceid=KR:ko'),
                 ('연금·세금', 'https://news.google.com/rss/search?q=%EC%97%B0%EA%B8%88+OR+%EC%84%B8%EA%B8%88+OR+%EC%97%B0%EB%A7%90%EC%A0%95%EC%82%B0+when:2d&hl=ko&gl=KR&ceid=KR:ko'),
                 ('금리·부동산', 'https://news.google.com/rss/search?q=%EA%B8%88%EB%A6%AC+OR+%EB%8C%80%EC%B6%9C+OR+%EC%B2%AD%EC%95%BD+when:2d&hl=ko&gl=KR&ceid=KR:ko'),
                 ('월급·수당', 'https://news.google.com/rss/search?q=%EC%B5%9C%EC%A0%80%EC%9E%84%EA%B8%88+OR+%EC%88%98%EB%8B%B9+OR+%EC%A7%80%EC%9B%90%EA%B8%88+when:2d&hl=ko&gl=KR&ceid=KR:ko')]:
    x = get(q)
    if not x: continue
    for it in list(ET.fromstring(x).iter('item'))[:25]:
        out['news'].append({'topic': topic, 'title': it.findtext('title'), 'link': it.findtext('link'), 'date': it.findtext('pubDate')})
# 미국판 (Today's Math US): 구글 트렌드 미국 + 구글 뉴스 미국 비즈니스·세금·금리·월급
out['us_trends'] = []; out['us_news'] = []
t = get('https://trends.google.com/trending/rss?geo=US')
if t:
    ns = {'ht': 'https://trends.google.com/trending/rss'}
    for it in ET.fromstring(t).iter('item'):
        g = lambda tag: (it.find(tag, ns).text if it.find(tag, ns) is not None else '')
        out['us_trends'].append({'q': it.findtext('title'), 'traffic': g('ht:approx_traffic'), 'date': it.findtext('pubDate'),
                                 'news': [n.findtext('ht:news_item_title', namespaces=ns) for n in it.findall('ht:news_item', ns)][:3]})
for topic, q in [('business', 'https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-US&gl=US&ceid=US:en'),
                 ('tax·benefits', 'https://news.google.com/rss/search?q=IRS+OR+tax+OR+%22Social+Security%22+OR+Medicare+when:2d&hl=en-US&gl=US&ceid=US:en'),
                 ('rates·housing', 'https://news.google.com/rss/search?q=mortgage+rates+OR+%22Fed%22+OR+%22interest+rates%22+when:2d&hl=en-US&gl=US&ceid=US:en'),
                 ('pay·jobs', 'https://news.google.com/rss/search?q=%22minimum+wage%22+OR+paycheck+OR+401k+OR+%22stimulus%22+when:2d&hl=en-US&gl=US&ceid=US:en')]:
    x = get(q)
    if not x: continue
    for it in list(ET.fromstring(x).iter('item'))[:25]:
        out['us_news'].append({'topic': topic, 'title': it.findtext('title'), 'link': it.findtext('link'), 'date': it.findtext('pubDate')})

# 나라별 (인구 많은 5개국: in·id·br·ru·mx): out['intl'][cc] = {'trends': [...], 'news': [...]}
import urllib.parse
INTL = {
 'in': ('IN', 'en-IN', 'IN:en', ['income tax OR EPF OR GST OR salary', 'RBI OR repo rate OR EMI OR "home loan"', 'pension OR "8th pay commission" OR DA hike OR scheme']),
 'id': ('ID', 'id', 'ID:id', ['pajak OR gaji OR UMP OR THR', 'BPJS OR bansos OR pensiun OR bantuan', 'suku bunga OR KPR OR cicilan OR BI rate']),
 'br': ('BR', 'pt-BR', 'BR:pt-419', ['salário mínimo OR INSS OR FGTS OR "imposto de renda"', 'Selic OR juros OR financiamento OR poupança', 'Bolsa Família OR benefício OR aposentadoria OR 13º']),
 'ru': ('RU', 'ru', 'RU:ru', ['НДФЛ OR налог OR зарплата OR МРОТ', 'пенсия OR пособие OR маткапитал OR выплаты', 'ключевая ставка OR ипотека OR вклад OR кредит']),
 'mx': ('MX', 'es-419', 'MX:es-419', ['salario mínimo OR ISR OR aguinaldo OR SAT', 'pensión OR Afore OR IMSS OR "programas del bienestar"', 'Banxico OR tasa OR crédito OR hipoteca OR Infonavit']),
}
out['intl'] = {}
for cc, (geo, hl, ceid, qs) in INTL.items():
    o = {'trends': [], 'news': []}
    t = get('https://trends.google.com/trending/rss?geo=' + geo)
    if t:
        try:
            ns = {'ht': 'https://trends.google.com/trending/rss'}
            for it in ET.fromstring(t).iter('item'):
                g = lambda tag: (it.find(tag, ns).text if it.find(tag, ns) is not None else '')
                o['trends'].append({'q': it.findtext('title'), 'traffic': g('ht:approx_traffic'), 'date': it.findtext('pubDate'),
                                    'news': [n.findtext('ht:news_item_title', namespaces=ns) for n in it.findall('ht:news_item', ns)][:3]})
        except Exception as e: print('ERR trends', cc, e)
    gl = geo
    feeds = [('business', f'https://news.google.com/rss/headlines/section/topic/BUSINESS?hl={hl}&gl={gl}&ceid={ceid}')]
    feeds += [(f'q{i+1}', 'https://news.google.com/rss/search?q=' + urllib.parse.quote(q + ' when:2d') + f'&hl={hl}&gl={gl}&ceid={ceid}') for i, q in enumerate(qs)]
    for topic, u in feeds:
        x = get(u)
        if not x: continue
        try:
            for it in list(ET.fromstring(x).iter('item'))[:20]:
                o['news'].append({'topic': topic, 'title': it.findtext('title'), 'link': it.findtext('link'), 'date': it.findtext('pubDate')})
        except Exception as e: print('ERR news', cc, topic, e)
    out['intl'][cc] = o
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'trends.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('trends', len(out['trends']), 'news', len(out['news']), 'us_trends', len(out['us_trends']), 'us_news', len(out['us_news']), {k: (len(v['trends']), len(v['news'])) for k, v in out['intl'].items()})
