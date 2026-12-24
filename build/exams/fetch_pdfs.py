"""시험지 PDF 재게시용 내려받기 (2026-12-23, 허용 목록 방식 2026-12-25).
받는 조건 (셋 다): build/exams/pdf_allow.json 'allow' 에 있음 + ready.json 이 'rehost' + 시험 파일 license.rehost == true.
받는 회차: 공개되는 회차(gen_exams.publishable, 최근 10년)만, 최신 연도부터 years_max 해까지, 시험마다 max_mb·전체 total_mb 안에서.
받은 뒤: PDF 머리 확인 → 글자 추출(pdftotext)로 남의 저작물 표시(marks) 찾기 → 있으면 보류(파일 안 둠, 사람이 보고 approve 에 sha 적으면 풀림)
         → compress 가 true 면 ghostscript /ebook 로 줄여 보고 15% 이상 줄 때만 바꿈(암호 걸린 PDF 는 그대로).
저장: <out>/<cc>/<slug>/<원래 파일 이름(%xx 풀어서)> + <out>/_manifest.json (우선순위 순서, 크기·sha256·상태·찾은 표시)
     허용 목록에서 빠진 시험·보류된 파일은 <out> 에서 지움 → 배포에 안 나감.
build/pages/gen_exams.py 는 _site/provas-pdf/... 에 파일이 있고 허용 목록에 있을 때만 풀기 창에서 우리 서버 PDF(pdf.js)를 연다.
사용:
  python3 build/exams/fetch_pdfs.py --allow --out out/provas-pdf            # 워크플로(pdf-data.yml)
  python3 build/exams/fetch_pdfs.py --allow --only jp/kihon-joho --dry-run   # 무엇을 받을지만
  python3 build/exams/fetch_pdfs.py --allow --mock /tmp/mockpdf --out /tmp/pp  # 시험용 가짜 PDF 로 전체 흐름
  python3 build/exams/fetch_pdfs.py jp kihon-joho --years 2026 2025          # 예전 방식(허용 목록 검사는 똑같이 함)"""
import argparse, datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(REPO, 'build', 'pages'))
import gen_exams as G  # noqa: E402  (공개 회차 판단을 생성기와 똑같이)

MB = 1024 * 1024
FILE_MAX = 40 * MB


def local_name(url):
    """원래 파일 이름 (주소 끝 조각, %20 등은 풀고 ?뒤는 버림) — gen_exams.rehost_file 과 같은 규칙"""
    p = urllib.parse.urlsplit(url or '').path.rstrip('/')
    return urllib.parse.unquote(p.rsplit('/', 1)[-1])


def load_allow():
    return json.load(open(os.path.join(HERE, 'pdf_allow.json'), encoding='utf-8'))


def have(cmd):
    return shutil.which(cmd) is not None


def scan(fp, marks, ignore):
    """남의 저작물 표시 찾기 → (찾은 줄 목록, 글자 수). pdftotext 가 없으면 None"""
    if not have('pdftotext'):
        return None, 0
    try:
        txt = subprocess.run(['pdftotext', '-q', '-layout', fp, '-'], capture_output=True, timeout=180).stdout.decode('utf-8', 'replace')
    except Exception:
        return None, 0
    hits = []
    mrx = re.compile(marks, re.I) if marks else None
    irx = re.compile(ignore, re.I) if ignore else None
    for line in txt.splitlines():
        if mrx and mrx.search(line) and not (irx and irx.search(line)):
            t_ = re.sub(r'\s+', ' ', line.strip())[:160]
            if t_ not in hits:
                hits.append(t_)
            if len(hits) >= 8:
                break
    return hits, len(txt.strip())


def pages_of(fp):
    if not have('pdfinfo'):
        return None
    try:
        out = subprocess.run(['pdfinfo', fp], capture_output=True, timeout=60).stdout.decode('utf-8', 'replace')
        m = re.search(r'^Pages:\s+(\d+)', out, re.M)
        return int(m.group(1)) if m else None
    except Exception:
        return None


def encrypted(fp):
    if have('qpdf'):
        return subprocess.run(['qpdf', '--is-encrypted', fp], capture_output=True).returncode == 0
    with open(fp, 'rb') as f:
        return b'/Encrypt' in f.read()


def compress(fp):
    """ghostscript /ebook 으로 줄여 보기 → (새 크기, 설명). 15% 이상 줄고 쪽 수가 같을 때만 바꿈"""
    if not have('gs'):
        return None, 'gs 없음'
    if encrypted(fp):
        return None, '암호 PDF — 그대로'
    n0, s0 = pages_of(fp), os.path.getsize(fp)
    tmp = fp + '.gs.pdf'
    r = subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-sDEVICE=pdfwrite', '-dCompatibilityLevel=1.5',
                        '-dPDFSETTINGS=/ebook', '-dDetectDuplicateImages=true', '-sOutputFile=' + tmp, fp], capture_output=True, timeout=600)
    if r.returncode != 0 or not os.path.exists(tmp):
        if os.path.exists(tmp):
            os.remove(tmp)
        return None, 'gs 실패'
    s1 = os.path.getsize(tmp)
    if (n0 is not None and pages_of(tmp) != n0) or s1 > s0 * 0.85:
        os.remove(tmp)
        return None, '줄지 않음(%d→%d)' % (s0, s1)
    os.replace(tmp, fp)
    return s1, 'gs /ebook %d→%d' % (s0, s1)


def get(url, fp, mock):
    if mock:
        src = os.path.join(mock, local_name(url))
        if not os.path.exists(src):
            src = os.path.join(mock, '_default.pdf')
        shutil.copyfile(src, fp)
        return
    last = None
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (compatible; exam-pdf-mirror/1.0)'})
            with urllib.request.urlopen(req, timeout=180) as resp, open(fp, 'wb') as o:
                n = 0
                while True:
                    b = resp.read(1 << 16)
                    if not b:
                        break
                    n += len(b)
                    if n > FILE_MAX:
                        raise ValueError('파일이 %d MB 넘음' % (FILE_MAX // MB))
                    o.write(b)
            return
        except Exception as e:  # noqa
            last = e
            time.sleep(3 * (i + 1))
    raise last


def plan(entry, ready, years_only=None):
    """받을 (회차, 파일) 목록 — 최신 연도부터"""
    cc, slug = entry['cc'], entry['slug']
    if ready.get(cc, {}).get(slug) != 'rehost':
        return None, 'ready.json 이 rehost 아님(공개 전이거나 링크만)'
    ex = next((e for e in G.load_exams(cc) if e.get('slug') == slug), None)
    if not ex:
        return None, '시험 파일 없음'
    if not (ex.get('license') or {}).get('rehost'):
        return None, 'license.rehost 가 true 아님'
    this_year = datetime.date.today().year
    win = set(range(this_year, this_year - G.YEARS, -1))
    rounds = [r for r in ex.get('rounds', []) if G.publishable(r) and r.get('year') in win]
    if years_only:
        rounds = [r for r in rounds if r.get('year') in years_only]
    rounds.sort(key=lambda r: -(r.get('year') or 0))
    keep_years = sorted(set(r['year'] for r in rounds), reverse=True)[:entry.get('years_max', 10)]
    out, seen = [], set()
    for r in rounds:
        if r['year'] not in keep_years:
            continue
        for f in r.get('files') or []:
            u = f.get('url') or ''
            if f.get('kind') != 'prova' or not local_name(u).lower().endswith('.pdf'):
                continue
            nm_ = local_name(u)  # 공식 http(s) 주소만, 파일 이름에 경로 조각 금지 (최종 검토 16)
            if urllib.parse.urlsplit(u).scheme not in ('https', 'http') or '/' in nm_ or '\\' in nm_ or nm_.startswith('.'):
                print('  bad url skipped:', u)
                continue
            if u in seen:
                continue
            seen.add(u)
            out.append((r, f))
    return out, ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cc', nargs='?')
    ap.add_argument('slug', nargs='?')
    ap.add_argument('--years', nargs='*', type=int)
    ap.add_argument('--allow', action='store_true', help='허용 목록 전체')
    ap.add_argument('--only', nargs='*', help='cc/slug 만')
    ap.add_argument('--out', default=os.path.join(REPO, 'overlay', 'provas-pdf'))
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--mock', help='내려받기 대신 이 폴더의 PDF(같은 이름 또는 _default.pdf)를 씀 — 시험용')
    ap.add_argument('--refresh', action='store_true', help='있는 파일도 다시 받기')
    a = ap.parse_args()

    A = load_allow()
    ready = json.load(open(os.path.join(HERE, 'ready.json'), encoding='utf-8'))
    allow = A['allow']
    deny = set('%s/%s' % (d['cc'], d['slug']) for d in A.get('deny', []))
    if a.cc:
        key = '%s/%s' % (a.cc, a.slug)
        if key in deny:
            sys.exit('%s 는 재게시 금지 목록(deny)에 있음' % key)
        allow = [e for e in allow if '%s/%s' % (e['cc'], e['slug']) == key]
        if not allow:
            sys.exit('%s 는 pdf_allow.json 허용 목록에 없음 — 라이선스 근거를 먼저 적을 것' % key)
    elif not a.allow:
        ap.error('cc slug 또는 --allow')
    if a.only:
        allow = [e for e in allow if '%s/%s' % (e['cc'], e['slug']) in set(a.only)]

    out = a.out
    os.makedirs(out, exist_ok=True)
    mpath = os.path.join(out, '_manifest.json')
    old = {}
    if os.path.exists(mpath):
        try:
            old = {(m['cc'], m['slug'], m['name']): m for m in json.load(open(mpath, encoding='utf-8')).get('files', [])}
        except Exception:
            old = {}
    approve = A.get('approve') or {}
    total_cap = A.get('limits', {}).get('total_mb', 150) * MB
    total = 0
    recs, skipped = [], []
    keep = set()
    order = {(x['cc'], x['slug']): i for i, x in enumerate(A['allow'])}
    for e in allow:
        cc, slug = e['cc'], e['slug']
        prio = order[(cc, slug)]
        items, why = plan(e, ready, a.years)
        if items is None:
            skipped.append({'cc': cc, 'slug': slug, 'why': why})
            print('skip %s/%s: %s' % (cc, slug, why))
            continue
        d = os.path.join(out, cc, slug)
        used = 0
        for r, f in items:
            name = local_name(f['url'])
            rec = {'cc': cc, 'slug': slug, 'prio': prio, 'year': r.get('year'), 'label': r.get('label_local', ''),
                   'file_label': f.get('label_local', ''), 'url': f['url'], 'name': name}
            fp = os.path.join(d, name)
            if a.dry_run:
                rec['status'] = 'plan'
                recs.append(rec)
                print('plan', cc, slug, r.get('year'), name)
                continue
            prev = old.get((cc, slug, name))
            try:
                if os.path.exists(fp) and prev and prev.get('status') == 'ok' and not a.refresh:
                    rec.update({k: prev[k] for k in ('bytes', 'orig_bytes', 'sha256', 'pages', 'note', 'hits') if k in prev})
                    rec['status'] = 'ok'
                    rec['bytes'] = os.path.getsize(fp)
                else:
                    os.makedirs(d, exist_ok=True)
                    tmp = fp + '.part'
                    print('get', f['url'])
                    get(f['url'], tmp, a.mock)
                    with open(tmp, 'rb') as h:
                        head = h.read(1024)
                    if b'%PDF' not in head:
                        os.remove(tmp)
                        raise ValueError('PDF 아님(머리글 없음)')
                    os.replace(tmp, fp)
                    rec['orig_bytes'] = os.path.getsize(fp)
                    rec['sha256'] = hashlib.sha256(open(fp, 'rb').read()).hexdigest()
                    rec['pages'] = pages_of(fp)
                    hits, nchar = scan(fp, e.get('marks', ''), e.get('ignore', ''))
                    rec['text_chars'] = nchar
                    ok_key = approve.get('%s/%s/%s' % (cc, slug, name), '')
                    if hits is None:
                        rec['status'], rec['note'] = 'hold', '글자 추출 도구(pdftotext) 없음 — 검사 못 함'
                    elif hits and not (ok_key and rec['sha256'].startswith(ok_key.split(':')[0].strip())):
                        rec['status'], rec['hits'] = 'hold', hits
                        rec['note'] = '남의 저작물 표시가 보임 — 사람이 확인 후 approve 에 "%s/%s/%s": "%s: 이유" 를 적으면 풀림' % (cc, slug, name, rec['sha256'][:12])
                    else:
                        rec['status'] = 'ok'
                        if hits:
                            rec['hits'], rec['note'] = hits, '사람 확인(approve)으로 허용'
                        if e.get('compress'):
                            s1, how = compress(fp)
                            rec['note'] = (rec.get('note', '') + ' ' + how).strip()
                    rec['bytes'] = os.path.getsize(fp)
                if rec['status'] == 'ok':
                    if used + rec['bytes'] > e.get('max_mb', 30) * MB or total + rec['bytes'] > total_cap:
                        rec['status'], rec['note'] = 'skip-budget', '크기 한도(시험 %s MB / 전체 %s MB)' % (e.get('max_mb', 30), total_cap // MB)
                    else:
                        used += rec['bytes']
                        total += rec['bytes']
                        keep.add(os.path.relpath(fp, out))
            except Exception as ex:  # noqa
                rec['status'], rec['note'] = 'error', str(ex)[:200]
                print('  error:', ex)
            if rec['status'] != 'ok' and os.path.exists(fp):
                os.remove(fp)
            recs.append(rec)
            print('  %-11s %8s  %s' % (rec['status'], rec.get('bytes', ''), name))
    if a.dry_run:
        print('dry-run: %d files' % len(recs))
        return
    # 허용 목록에 없는 파일·보류 파일 지우기 (deny 로 옮긴 시험이 남아 배포되지 않게)
    if a.allow and not a.only and not a.years:
        for dp, dn, fn in os.walk(out):
            for n in fn:
                rel = os.path.relpath(os.path.join(dp, n), out)
                if rel != '_manifest.json' and rel not in keep:
                    os.remove(os.path.join(dp, n))
                    print('remove', rel)
        for dp, dn, fn in sorted(os.walk(out), reverse=True):
            if dp != out and not os.listdir(dp):
                os.rmdir(dp)
    if a.only or a.years or a.cc:  # 일부만 돌린 경우: 이번에 안 다룬 시험의 지난 기록은 그대로 둠(배포 gate 가 지우지 않게)
        done = set((r_['cc'], r_['slug']) for r_ in recs) | set((x['cc'], x['slug']) for x in skipped)
        for k_, m_ in old.items():
            if (k_[0], k_[1]) not in done and os.path.exists(os.path.join(out, k_[0], k_[1], k_[2])):
                recs.append(m_)
                if m_.get('status') == 'ok':
                    total += m_.get('bytes') or 0
        recs.sort(key=lambda r_: (r_.get('prio', 999), -(r_.get('year') or 0)))
    man = {'generated': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), 'total_bytes': total,
           'files': recs, 'skipped_exams': skipped}
    with open(mpath, 'w', encoding='utf-8') as o:
        json.dump(man, o, ensure_ascii=False, indent=1)
    st = {}
    for r_ in recs:
        st[r_['status']] = st.get(r_['status'], 0) + 1
    print('done → %s  %s  total %.1f MB' % (out, st, total / MB))


if __name__ == '__main__':
    main()
