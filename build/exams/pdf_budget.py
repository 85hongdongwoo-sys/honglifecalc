"""배포 때 시험지 PDF 정리 (2026-12-25) — pages.yml 에서 두 번 부른다.
  python3 build/exams/pdf_budget.py _site --gate   # data-pdf 를 _site 에 푼 직후(생성기 앞):
        _manifest.json 에 'ok' 로 적힌 파일 + pdf_allow.json 'allow' 에 있는 시험만 남기고 나머지 PDF 는 지움, 목록 파일은 사이트에서 뺌
  python3 build/exams/pdf_budget.py _site --trim   # 생성기 뒤, 올리기 앞:
        사이트 전체 크기가 site_max_bytes(GitHub Pages 1 GB 한도 아래, pdf_allow.json limits)를 넘으면
        우선순위가 낮은 시험·오래된 해·큰 파일부터 PDF 를 빼고, 회차 데이터(*/data/*.json)의 "local" 을 null 로 바꿔
        풀기 창이 공식 주소로 열리게 한다(깨진 링크가 남지 않게)."""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAN_TMP = '/tmp/provas-pdf-manifest.json'


def site_bytes(root):
    t = 0
    for dp, dn, fn in os.walk(root):
        for n in fn:
            try:
                t += os.path.getsize(os.path.join(dp, n))
            except OSError:
                pass
    return t


def allow():
    A = json.load(open(os.path.join(HERE, 'pdf_allow.json'), encoding='utf-8'))
    return A, {(e['cc'], e['slug']): i for i, e in enumerate(A['allow'])}


def gate(root):
    A, prio = allow()
    pd = os.path.join(root, 'provas-pdf')
    if not os.path.isdir(pd):
        print('provas-pdf 없음 — 공식 주소 연결만')
        return
    mp = os.path.join(pd, '_manifest.json')
    ok = set()
    if os.path.exists(mp):
        man = json.load(open(mp, encoding='utf-8'))
        for m in man.get('files', []):
            if m.get('status') == 'ok' and (m['cc'], m['slug']) in prio:
                ok.add(os.path.join(m['cc'], m['slug'], m['name']))
        os.replace(mp, MAN_TMP)  # 목록(보류 사유 포함)은 사이트에 올리지 않음
    n_keep = n_del = 0
    for dp, dn, fn in os.walk(pd):
        for n in fn:
            rel = os.path.relpath(os.path.join(dp, n), pd)
            if rel in ok:
                n_keep += 1
            else:
                os.remove(os.path.join(dp, n))
                n_del += 1
                print('  gate remove', rel)
    print('gate: keep %d, removed %d' % (n_keep, n_del))


def trim(root, mx=None):
    A, prio = allow()
    mx = mx or A.get('limits', {}).get('site_max_bytes', 950000000)
    pd = os.path.join(root, 'provas-pdf')
    total = site_bytes(root)
    print('site %.1f MB (limit %.1f MB)' % (total / 1e6, mx / 1e6))
    if total <= mx or not os.path.isdir(pd):
        return
    meta = {}
    if os.path.exists(MAN_TMP):
        for m in json.load(open(MAN_TMP, encoding='utf-8')).get('files', []):
            meta[os.path.join(m['cc'], m['slug'], m['name'])] = m
    files = []
    for dp, dn, fn in os.walk(pd):
        for n in fn:
            fp = os.path.join(dp, n)
            rel = os.path.relpath(fp, pd)
            cc, slug = rel.split(os.sep)[:2]
            m = meta.get(rel, {})
            files.append((prio.get((cc, slug), 999), -(m.get('year') or 0), os.path.getsize(fp), rel, fp))
    files.sort(reverse=True)  # 낮은 우선순위(큰 번호) → 오래된 해 → 큰 파일 먼저 뺌
    removed = set()
    for p, ny, sz, rel, fp in files:
        if total <= mx:
            break
        os.remove(fp)
        total -= sz
        removed.add('/provas-pdf/' + rel.replace(os.sep, '/'))
        print('  trim', rel, sz)
    if not removed:
        return
    import urllib.parse
    nrem = len(removed)
    removed |= set(urllib.parse.quote(u) for u in removed)
    n = 0
    back = {}  # 뺀 우리 서버 주소 → 공식 주소 (시험 쪽 HTML 의 PDF 연결도 바꾸기 위해, 최종 검토 16)
    for dp, dn, fn in os.walk(root):
        if os.path.basename(dp) != 'data':
            continue
        for f in fn:
            if not f.endswith('.json'):
                continue
            fp = os.path.join(dp, f)
            s = open(fp, encoding='utf-8').read()
            if '/provas-pdf/' not in s:
                continue
            d = json.loads(s)
            ch = False
            for r in d.get('rounds', []):
                for x in r.get('files', []):
                    if x.get('local') in removed:
                        if x.get('url'):
                            back[x['local']] = x['url']
                        x['local'] = None
                        ch = True
                if ch and r.get('pdf_src') and not any(x.get('local') for x in r.get('files', [])):
                    r.pop('pdf_src', None)
            if ch:
                open(fp, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
                n += 1
    # 시험 쪽 HTML 의 'PDF' 연결(gen_exams: href = local 또는 url)도 공식 주소로 — 깨진 연결이 남지 않게 (최종 검토 16)
    import html as _h
    nh = 0
    if back:
        pairs = [(('href="%s"' % _h.escape(k, quote=True)).encode(), ('href="%s"' % _h.escape(v, quote=True)).encode()) for k, v in back.items()]
        for dp, dn, fn in os.walk(root):
            if os.sep + 'provas-pdf' in dp + os.sep and dp.startswith(pd):
                continue
            for f in fn:
                if not f.endswith('.html'):
                    continue
                fp = os.path.join(dp, f)
                b = open(fp, 'rb').read()
                if b'/provas-pdf/' not in b:
                    continue
                b2 = b
                for a_, z_ in pairs:
                    b2 = b2.replace(a_, z_)
                if b2 != b:
                    open(fp, 'wb').write(b2)
                    nh += 1
    print('trim: removed %d PDF, rewrote %d data files + %d html, site now %.1f MB' % (nrem, n, nh, total / 1e6))
    if total > mx:
        print('WARNING: PDF 를 다 빼도 사이트가 한도를 넘음 — PDF 와 상관없는 크기 문제')


if __name__ == '__main__':
    root = sys.argv[1]
    if '--gate' in sys.argv:
        gate(root)
    if '--trim' in sys.argv:
        mx = next((int(x.split('=')[1]) for x in sys.argv if x.startswith('--max=')), None)  # 시험용
        trim(root, mx)
