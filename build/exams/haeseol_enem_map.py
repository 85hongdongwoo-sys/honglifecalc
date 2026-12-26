#!/usr/bin/env python3
"""ENEM: 한 색 책자의 해설에 다른 색 책자 번호를 잇는다(같은 문항, 번호만 다름 — 해설은 되풀이해 싣지 않음). 정답이 같을 때만.
사용: haeseol_enem_map.py <연도> <바탕 회차> <옮길 회차> <대응표 json {"옮길 번호": 바탕 번호}>"""
import json, os, sys
B = os.path.dirname(os.path.abspath(__file__)); y, a, b, mp = sys.argv[1:5]
ex = json.load(open(f'{B}/br/enem.json')); R = lambda l: next(r for r in ex['rounds'] if str(r['year']) == y and r['label_local'] == l)
ra, rb = R(a), R(b); q0 = ra['sections'][0]['from']; m = {int(k): int(v) for k, v in json.load(open(mp)).items()}
assert sorted(m) == sorted(m.values()) == list(range(q0, q0 + 90)), '1대1 대응이 아님'
bad = [(k, v) for k, v in m.items() if rb['key'][k - q0] != ra['key'][v - q0]]; assert not bad, bad
p = f'{B}/haeseol/br/enem.json'; d = json.load(open(p)); src = {x['n'] for x in d['rounds'][f'{y}|{a}'] if not x.get('alt')}  # 외국어 1~5번은 haeseol_enem_lang.py map 으로
d.setdefault('same', {})[f'{y}|{b}'] = {'of': f'{y}|{a}', 'map': {str(k): m[k] for k in sorted(m) if m[k] in src}}
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1); print(y, b, '90문항 정답 일치 · 이은 해설', len(d['same'][f'{y}|{b}']['map']))
