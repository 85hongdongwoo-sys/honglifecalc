"""시험지 PDF 재게시용 내려받기 (2026-12-23) — ready.json 에서 'rehost' 인 시험만.
받은 파일은 overlay/provas-pdf/<cc>/<slug>/<원래 파일 이름> 에 저장 → 배포 때 _site 로 복사되고,
build/pages/gen_exams.py 가 그 파일이 있으면 풀기 창에서 우리 서버 PDF(pdf.js, 필기 도구 쪽마다 저장)로 연다.
없으면 공식 주소로 연결(iframe + 새 탭)만 한다.
주의: ENEM 한 회차 caderno 하나가 수 MB~십수 MB. 저장소 크기를 보고 연도·caderno를 골라 받기.
사용: python3 build/exams/fetch_pdfs.py br enem --years 2026 2025 [--kinds prova]"""
import argparse, json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ap = argparse.ArgumentParser()
ap.add_argument('cc'); ap.add_argument('slug')
ap.add_argument('--years', nargs='*', type=int)
ap.add_argument('--kinds', nargs='*', default=['prova'])
a = ap.parse_args()
ready = json.load(open(os.path.join(HERE, 'ready.json'), encoding='utf-8')).get(a.cc, {})
if ready.get(a.slug) != 'rehost':
    sys.exit('not marked rehost in ready.json')
d = json.load(open(os.path.join(HERE, a.cc, a.slug + '.json'), encoding='utf-8'))
if not (d.get('license') or {}).get('rehost'):
    sys.exit('license.rehost is not true')
out = os.path.join(REPO, 'overlay', 'provas-pdf', a.cc, a.slug)
os.makedirs(out, exist_ok=True)
for r in d.get('rounds', []):
    if a.years and r.get('year') not in a.years:
        continue
    for f in r.get('files') or []:
        if f.get('kind') not in a.kinds or not f.get('url', '').lower().endswith('.pdf'):
            continue
        fp = os.path.join(out, f['url'].rsplit('/', 1)[-1])
        if os.path.exists(fp):
            continue
        print('get', f['url'])
        req = urllib.request.Request(f['url'], headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=120) as resp, open(fp, 'wb') as o:
            o.write(resp.read())
print('done →', out)
