#!/usr/bin/env python3
"""ENEM 1일차 1~5번: 영어 해설 칸에 스페인어 해설을 함께 넣는다(공식 정답과 같을 때만). 사용: haeseol_enem_lang.py <연도> <회차> <스페인어 해설 json>"""
import json, os, sys
if sys.argv[1] == 'map':  # map <연도> <바탕 회차> <옮길 회차> <영어 1~5 → 바탕 번호> <스페인어 1~5 → 바탕 번호> (예 35412 21543): 책자마다 두 언어의 순서가 따로 섞여 있어 다섯 문항은 책자별로 싣는다
    B = os.path.dirname(os.path.abspath(__file__)); y, a, b, en, es = sys.argv[2:7]; assert sorted(en) == sorted(es) == list('12345')
    r = next(r for r in json.load(open(f'{B}/br/enem.json'))['rounds'] if str(r['year']) == y and r['label_local'] == b); v = r['key_variants']
    p = f'{B}/haeseol/br/enem.json'; d = json.load(open(p)); m = {x['n']: x for x in d['rounds'][f'{y}|{a}'] if x.get('alt')}; o = []
    for i in range(5):
        x, z = m.get(int(en[i])), m.get(int(es[i]))
        if not x or not z: continue
        assert x['answer'] == v['1-5:ingles'][i] and z['alt']['espanhol']['answer'] == v['1-5:espanhol'][i], ('정답 다름', i + 1)
        o.append({**x, 'n': i + 1, 'alt': z['alt']})
    d['rounds'][f'{y}|{b}'] = o; json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1); print(y, b, '영어·스페인어 1~5번', len(o), '정답 일치'); sys.exit()
B = os.path.dirname(os.path.abspath(__file__)); y, lab, src = sys.argv[1:4]
r = next(r for r in json.load(open(f'{B}/br/enem.json'))['rounds'] if str(r['year']) == y and r['label_local'] == lab); v = r['key_variants']
assert ''.join(r['key'][:5]) == v['1-5:ingles'], '기본 정답이 영어가 아님'
p = f'{B}/haeseol/br/enem.json'; d = json.load(open(p)); m = {x['n']: x for x in d['rounds'][f'{y}|{lab}']}; ok = []
for x in json.load(open(src)):
    n = x['n']
    if n in m and x['sure'] and x['pick'] == v['1-5:espanhol'][n - 1]:
        m[n]['lang'] = 'ingles'; m[n]['alt'] = {'espanhol': {'answer': x['pick'], **{f: x[f] for f in ('why', 'wrong', 'key', 'summary') if x.get(f)}}}; ok.append(n)
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1); print(y, lab, '스페인어', ok)
