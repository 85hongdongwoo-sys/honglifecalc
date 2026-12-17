"""나라 안내 띠("In 한국? See calculators for 한국 →")의 나라 이름을 방문자 언어로 — 배포 때 실행 (2026-12-18).
원래: 문장은 방문자 브라우저 언어, 나라 이름은 그 나라 말(NAT) → 영어 브라우저로 한국에서 보면 'In 한국? …'처럼 섞임.
고침: Intl.DisplayNames 로 나라 이름을 문장과 같은 언어로(예: 'In South Korea? …'). 못 하면 원래 이름.
Usage: python3 build/patch_cty_popup.py _site"""
import os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
OLD = "CH[vk][2].split('{c}').join(NAT[det.c]||det.c)"
NEW = ("CH[vk][2].split('{c}').join((function(c){try{var R={ko:'KR',jp:'JP',zh:'CN',tw:'TW',hk:'HK',hi:'IN',uk:'GB',arg:'AR',ar:'SA',vn:'VN'}[c]||(c.length===2?c.toUpperCase():'');"
       "if(R&&window.Intl&&Intl.DisplayNames){var n=new Intl.DisplayNames([vk==='zht'?'zh-Hant':vk],{type:'region'}).of(R);if(n&&n!==R)return n}}catch(e){}return NAT[c]||c})(det.c))")
n = 0
for rel in ('assets/hl-extras-g.js', 'ko/assets/hl-extras.js'):
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    if OLD in s:
        s = s.replace(OLD, NEW)
        open(p, 'w', encoding='utf-8').write(s)
        n += 1
print('country popup names patched:', n)
