#!/usr/bin/env python3
"""정답을 모른 채 쓴 해설(작업 폴더)을 공식 정답과 맞춰 같은 문항만 자료로 만든다.
사용: haeseol_merge.py <cc>/<slug> "<연도>|<회차 label_local>" <해설 json> [번호 더할 값]"""
import json, os, sys, datetime
B = os.path.dirname(os.path.abspath(__file__))
ex, lab, src = sys.argv[1:4]; off = int(sys.argv[4]) if len(sys.argv) > 4 else 0; yr, lab = lab.split('|', 1)
d = json.load(open(f'{B}/{ex}.json')); r = next(x for x in d['rounds'] if x['label_local'] == lab and str(x['year']) == yr)
assert r.get('key') and r.get('key_checked'), '확인된 정답이 없는 회차'
q0 = (r.get('sections') or [{'from': 1}])[0]['from']; key = list(r['key'])
norm = lambda s: ''.join(sorted(str(s).upper().replace(' ', '').replace(',', '')))
ok, bad = [], []
for x in json.load(open(src)):
    n = x['n'] + off; k = str(key[n - q0])
    if k in '*-?' or not x.get('sure') or norm(x['pick']) not in [norm(p) for p in k.split('|')] and k != 'num:' + str(x['pick']).replace('.', ''):
        bad.append((n, x['pick'], k, bool(x.get('sure')))); continue
    ok.append({'n': n, 'answer': str(x['pick']) if k.startswith('num:') else k, **{f: x.get(f) for f in ('area', 'why', 'wrong', 'key', 'summary') if x.get(f)}})
p = f'{B}/haeseol/{ex}.json'; os.makedirs(os.path.dirname(p), exist_ok=True)
o = json.load(open(p)) if os.path.exists(p) else {'rounds': {}}
old = {i['n']: i for i in o['rounds'].get(yr + '|' + lab, [])}; old.update({i['n']: i for i in ok})
o['made'] = datetime.date.today().isoformat(); o['rounds'][yr + '|' + lab] = [old[i] for i in sorted(old)]
json.dump(o, open(p, 'w'), ensure_ascii=False, indent=1)
print(ex, lab, '실음', len(ok), '뺌', bad)
