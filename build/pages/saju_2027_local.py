"""나라별 사주·2027 쪽 보완 (2026-12-31): build/pages/saju_2027/<cc>.json 의 블록을 그 나라 사주 계산기·2027 운세 쪽에 넣는다.
JSON 키: "saju" (사주 계산기 쪽 파일 이름), "saju_block" (2027 정미년 섹션 HTML), "horo" (2027 운세 쪽 파일 이름), "horo_block" (내부 링크 HTML).
사용: python3 build/pages/saju_2027_local.py <사이트 폴더>   (이미 들어간 쪽은 건너뜀)"""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
MARK = '<!--saju-2027-local-->'
ANCHOR_SAJU = ['<footer']  # 블록은 푸터 앞에 넣는다 (스크립트 안이 아님)
for jf in sorted(glob.glob(os.path.join(HERE, 'saju_2027', '*.json'))):
    cc = os.path.splitext(os.path.basename(jf))[0]
    d = json.load(open(jf, encoding='utf-8'))
    for key, blk in (('saju', 'saju_block'), ('horo', 'horo_block')):
        name = d.get(key)
        if not name:
            continue
        path = os.path.join(ROOT, cc, name)
        if not os.path.exists(path):
            print('missing:', path); continue
        s = open(path, encoding='utf-8').read()
        if MARK in s:
            print('already:', path); continue
        i = s.find('<footer')
        if i < 0:
            print('no footer:', path); continue
        s = s[:i] + MARK + d[blk] + '\n' + s[i:]
        open(path, 'w', encoding='utf-8').write(s)
        print('patched:', path)
