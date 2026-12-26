"""data-pdf 내용 지문 (pdf-data.yml 이 바뀜 여부 판단용, 2026-12-25): PDF 파일 sha256 + 목록 파일의 상태(생성 시각 빼고)."""
import hashlib, json, os, sys

root = sys.argv[1]
h = hashlib.sha256()
for dp, dn, fn in sorted(os.walk(root)):
    dn.sort()
    if '.git' in dp.split(os.sep):
        continue
    for n in sorted(fn):
        fp = os.path.join(dp, n)
        rel = os.path.relpath(fp, root)
        if n == '_manifest.json':
            try:
                m = json.load(open(fp, encoding='utf-8'))
                m.pop('generated', None)
                b = json.dumps(m, sort_keys=True, ensure_ascii=False).encode()
            except Exception:
                b = open(fp, 'rb').read()
        else:
            b = open(fp, 'rb').read()
        h.update(rel.encode() + b'\0' + hashlib.sha256(b).digest())
print(h.hexdigest())
