"""아랍어 페이지 입력칸에 아라비아-인도 숫자(아랍어 키보드의 ٣٫٦ · ١٢٬٠٠٠)를 넣으면 0이나 '빈칸'으로 계산되던 오류 고치기 — 배포 때 실행 (2026-12-13).
원인: 공통 입력 읽기 함수 num()/val()이 parseFloat만 써서 아랍 숫자를 숫자로 못 읽음(이집트 일부 페이지는 [^\\d.,-] 로 아예 지워 버림).
고침: <html lang="ar…"> 페이지 가운데 num()/val()에 아랍 숫자 처리가 없는 것만, 입력값을 읽은 직후
٠-٩·۰-۹ → 0-9, ٫(아랍 소수점) → '.', ٬·،(아랍 천 단위) → ',' 로 바꾼다. 그다음 처리(쉼표 천 단위 제거 등)는 그대로.
이미 아랍 숫자를 처리하는 페이지는 건드리지 않는다. 두 번 실행해도 같은 결과.
Usage: python3 build/patch_ar_digits.py _site"""
import os, re, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
CHAIN = (".replace(/[\\u0660-\\u0669]/g,d=>d.charCodeAt(0)-0x660).replace(/[\\u06F0-\\u06F9]/g,d=>d.charCodeAt(0)-0x6F0)"
         ".replace(/\\u066B/g,'.').replace(/[\\u066C\\u060C]/g,',')")
FN = re.compile(r'const (?:num|val)=id=>\{.*?\};')
n = f_n = 0
for dp, dn, fn in os.walk(root):
    for f in fn:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf-8').read()
        if not re.search(r'<html lang="ar', s[:3000]):
            continue
        t = s
        for m in FN.finditer(s):
            body = m.group(0)
            if re.search(r'[٠-٩]|u0660', body) or '.value)' not in body:
                continue
            t = t.replace(body, body.replace('.value)', '.value)' + CHAIN, 1), 1); f_n += 1
        if t != s:
            open(p, 'w', encoding='utf-8').write(t); n += 1
print('arabic-indic digit input fix: pages', n, 'functions', f_n)
