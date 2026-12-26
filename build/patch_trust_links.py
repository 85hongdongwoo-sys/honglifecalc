"""꼬리말에 이용약관·문의 링크 넣기 + 홍라이프 도구 교차 링크 빼기 — 배포 때 실행 (2026-12-15).

- 모든 페이지 꼬리말의 신뢰 링크 줄(div.hl-trust)에 '이용약관 · 문의'를 그 페이지 언어로 덧붙인다.
  한국어 → /ko/terms.html, /ko/contact.html, 그 외 → /terms.html, /contact.html
- 한국어 꼬리말 sitelinks 의 '문의'(about.html#contact)를 문의 페이지로 바꾸고 이용약관을 더한다.
- 두 사이트를 따로 관리하기로 해서(2026-12-05) 한국어 페이지 꼬리말의 '홍라이프 도구' 안내(div.hl-xs)를 지운다.
멱등. Usage: python3 build/patch_trust_links.py _site"""
import os, re, sys
import multiprocessing
Pool = multiprocessing.get_context("fork").Pool

root = sys.argv[1] if len(sys.argv) > 1 else '_site'
L = {
    'ko': ('이용약관', '문의'), 'en': ('Terms', 'Contact'), 'de': ('Nutzungsbedingungen', 'Kontakt'), 'fr': ("Conditions d'utilisation", 'Contact'),
    'es': ('Términos de uso', 'Contacto'), 'pt': ('Termos de uso', 'Contato'), 'it': ("Termini d'uso", 'Contatti'), 'nl': ('Gebruiksvoorwaarden', 'Contact'),
    'pl': ('Regulamin', 'Kontakt'), 'ja': ('利用規約', 'お問い合わせ'), 'zh': ('使用条款', '联系我们'), 'zh-tw': ('使用條款', '聯絡我們'),
    'zh-hant': ('使用條款', '聯絡我們'), 'ru': ('Условия использования', 'Контакты'), 'tr': ('Kullanım koşulları', 'İletişim'),
    'id': ('Ketentuan penggunaan', 'Kontak'), 'vi': ('Điều khoản sử dụng', 'Liên hệ'), 'ar': ('شروط الاستخدام', 'اتصل بنا'),
    'sv': ('Användarvillkor', 'Kontakt'), 'da': ('Vilkår', 'Kontakt'), 'nb': ('Vilkår', 'Kontakt'), 'no': ('Vilkår', 'Kontakt'),
    'hi': ('उपयोग की शर्तें', 'संपर्क'), 'ms': ('Terma penggunaan', 'Hubungi kami'),
}
TRUST = re.compile(r'(<div class="hl-trust"[^>]*>)(.*?)(</div>)', re.S)
XS = re.compile(r'<div class="hl-xs"[^>]*>.*?</div>', re.S)


def labels(lang):
    lang = (lang or 'en').lower()
    # 'zh-Hant-TW'(대만 70쪽)이 'zh'(간체)로 떨어지던 것 → 앞 두 마디('zh-hant')도 찾음 (tw 2026-12-23)
    return L.get(lang) or L.get('-'.join(lang.split('-')[:2])) or L.get(lang.split('-')[0]) or L['en']


def work(p):
    try:
        s = open(p, encoding='utf-8').read()
    except Exception:
        return 0
    o = s
    lang = (re.search(r'<html[^>]*\blang="([^"]+)"', s) or [None, 'en'])[1]
    ko = lang.lower().startswith('ko')
    t, c = labels(lang)
    base = '/ko/' if ko else '/'
    if 'hl-trust' in s and 'terms.html">' not in (TRUST.search(s).group(2) if TRUST.search(s) else ''):
        s = TRUST.sub(lambda m: m.group(1) + m.group(2) + f' · <a href="{base}terms.html">{t}</a> · <a href="{base}contact.html">{c}</a>' + m.group(3), s, count=1)
    if ko:
        s = s.replace('<a href="about.html#contact">문의</a>', '<a href="/ko/contact.html">문의</a> · <a href="/ko/terms.html">이용약관</a>', 1)
        s = XS.sub('', s)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s)
        return 1
    return 0


files = [os.path.join(d, f) for d, _, fn in os.walk(root) for f in fn if f.endswith('.html')]
with Pool(8) as P:
    print('trust links (terms/contact) pages:', sum(P.map(work, files, chunksize=300)))
