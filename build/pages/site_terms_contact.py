"""사이트 신뢰 페이지 (2026-12-15, 애드센스 심사 대비).

- 새로 만듦: /terms.html, /contact.html (영어), /ko/terms.html, /ko/contact.html (한국어)
  — 각 언어 소개 페이지(about.html)를 틀로 써서 머리말·글꼴·카드·꼬리말을 그대로 따른다.
- 고침: /about.html 의 '약 10,181페이지' 숫자(실제와 달라서 삭제),
  /privacy.html 의 유럽 동의 문구(동의 팝업이 아직 없는데 '동의를 받는다'고 적혀 있었음 → 사실대로).
Usage: HL_ORIG=/tmp/hl_orig python3 build/pages/site_terms_contact.py"""
import os, re

ORIG = os.environ.get('HL_ORIG', '/tmp/hl_orig')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'overlay')
MAIL = '85hongdongwoo@gmail.com'
UPD_EN = '15 December 2026'
UPD_KO = '2026년 12월 15일'


def rd(p):
    return open(os.path.join(ORIG, p), encoding='utf-8').read()


def wr(p, s):
    o = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(o), exist_ok=True)
    open(o, 'w', encoding='utf-8').write(s)
    print('wrote', o)


def page(tpl, path, title, desc, main):
    s = rd(tpl)
    s = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + title, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + desc, s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + 'https://honglifecalc.com' + path, s, count=1)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + 'https://honglifecalc.com' + path, s, count=1)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<main>.*?</main>', lambda m: '<main>' + main + '</main>', s, count=1, flags=re.S)
    return s


# ---------------- English ----------------
TERMS_EN = f'''<p class="top"><a href="/">← HongLife Calc</a></p><h1>Terms of use</h1>
<p class="lead">The short version: the calculators are free, the results are estimates, and you should check anything important with an official source. Last updated {UPD_EN}.</p>
<div class="card"><h2 style="margin-top:0">1. Who runs this site</h2>
<p>HongLife Calc (honglifecalc.com, also called Hong Life Calculators) is an independent project run by one person in South Korea. It is not a government website and is not linked to any government office, bank, insurer or employer. Using the site does not create any contract for advice or services.</p>
<h2>2. Results are estimates, not advice</h2>
<p>Every calculator shows an estimate based on the inputs you give and the rules we describe on the page. Real tax bills, benefits, loan offers and medical decisions depend on details a calculator cannot see. Nothing on this site is financial, tax, legal or medical advice. Before you sign, file, pay or change a treatment, confirm the numbers with the official body named on the page or with a qualified professional.</p>
<h2>3. How we keep pages accurate</h2>
<p>We take formulas and rates from official sources (tax authorities, statistics offices, central banks, laws and regulators) and show the date we last checked them. Rules change, sometimes in the middle of a year, and we can make mistakes. If you find an error, please tell us through the <a href="/report-error.html">error report form</a> or the <a href="/contact.html">contact page</a>. We aim to fix confirmed errors within a few days. We do not guarantee that every page is complete, current or free of errors, and we are not responsible for decisions made only on the basis of a result shown here.</p>
<h2>4. Your inputs and privacy</h2>
<p>Calculations run in your browser. The numbers you type are not sent to our server. How we use analytics and advertising cookies is explained in the <a href="/privacy.html">privacy policy</a>.</p>
<h2>5. Advertising and links</h2>
<p>The site is free because it shows ads served by Google. Ads are marked and are not recommendations. Some Korean pages contain affiliate links (Coupang Partners); if you buy through them we may earn a small commission at no extra cost to you. Links to other websites are given for reference. We do not control those sites and are not responsible for their content.</p>
<h2>6. Using our content</h2>
<p>You may use the calculators for personal and work purposes and link to any page. The images we made for the site (share cards, charts and illustrations) are licensed under <a href="https://creativecommons.org/licenses/by/4.0/" rel="license nofollow">CC BY 4.0</a>: you may reuse them if you credit Hong Life Calculators and link to the page. The page text and code are not covered by that licence — please do not copy whole pages or calculators to another site. Our free <a href="/embed/">calculator widgets</a> may be embedded as offered.</p>
<h2>7. Fair use of the site</h2>
<p>Please do not overload the site with automated requests, try to break its security, or use it to break the law.</p>
<h2>8. Changes</h2>
<p>We may update these terms when the site changes. The date at the top shows the latest version. Questions: <a href="mailto:{MAIL}">{MAIL}</a>.</p></div>'''

CONTACT_EN = f'''<p class="top"><a href="/">← HongLife Calc</a></p><h1>Contact us</h1>
<p class="lead">HongLife Calc is run by one person in South Korea. Every message is read by a human, usually within a few days.</p>
<div class="card"><h2 style="margin-top:0">Email</h2>
<p><a href="mailto:{MAIL}"><b>{MAIL}</b></a></p>
<p>Please write in English or Korean. If the message is about a calculator, paste the page address and the numbers you typed, and tell us what result you expected. It helps a lot to name the official source you compared with (for example a tax authority example or a payslip rule).</p>
<h2>Found a wrong number?</h2>
<p>The quickest way is the <a href="/report-error.html">error report form</a>. Confirmed errors are fixed within a few days, and the page's "checked" date is updated when we review it.</p>
<h2>What we can and cannot help with</h2>
<ul><li>We can: fix errors, explain how a calculator works, and consider ideas for new calculators or countries.</li>
<li>We cannot: give personal tax, legal, financial or medical advice, or file anything on your behalf. For your own case, contact the official body named on the calculator page.</li></ul>
<h2>Privacy</h2>
<p>We use your email address only to reply to you. See the <a href="/privacy.html">privacy policy</a> and the <a href="/terms.html">terms of use</a>.</p></div>'''

# ---------------- 한국어 ----------------
TERMS_KO = f'''<p><a href="./">← 계산기로 돌아가기</a></p>
<h1>이용약관</h1>
<p>짧게 말하면, 계산기는 무료이고 결과는 추정치이며 중요한 일은 공식 기관에서 꼭 다시 확인해 주세요. 시행일: {UPD_KO}</p>
<h2>1. 운영자</h2>
<p>홍라이프 계산기(honglifecalc.com)는 한국에서 개인이 운영하는 독립 사이트입니다. 정부·은행·보험사·회사와 관계가 없고, 사이트를 이용한다고 해서 상담이나 용역 계약이 생기지 않습니다.</p>
<h2>2. 결과는 추정치이며 자문이 아닙니다</h2>
<p>모든 계산 결과는 입력한 숫자와 페이지에 적힌 기준으로 낸 추정치입니다. 실제 세금, 지원금, 대출 조건, 건강 판단은 계산기가 알 수 없는 사정에 따라 달라집니다. 이 사이트의 내용은 세무·법률·금융·의료 자문이 아닙니다. 신고, 계약, 납부 전에는 페이지에 적힌 공식 기관이나 전문가에게 확인해 주세요.</p>
<h2>3. 정확성</h2>
<p>계산식과 세율은 국세청·통계청·한국은행·법령 같은 공식 자료에서 가져오고, 확인한 날짜를 페이지에 적습니다. 그래도 제도는 바뀌고 실수가 있을 수 있습니다. 틀린 곳은 <a href="report-error.html">오류 신고</a>나 <a href="contact.html">문의</a>로 알려 주시면 확인 뒤 며칠 안에 고칩니다. 모든 페이지가 완전하거나 최신이라고 보장하지 않으며, 결과만 보고 내린 결정에 대해 책임지지 않습니다.</p>
<h2>4. 입력값과 개인정보</h2>
<p>계산은 이용자의 브라우저 안에서 이뤄지고, 입력한 숫자는 서버로 보내지지 않습니다. 통계·광고 쿠키는 <a href="privacy.html">개인정보처리방침</a>에 적어 두었습니다.</p>
<h2>5. 광고와 외부 링크</h2>
<p>사이트는 Google 광고로 운영비를 마련합니다. 광고는 추천이 아닙니다. 일부 한국어 페이지에는 쿠팡 파트너스 제휴 링크가 있어, 이를 통해 구매하면 운영자가 일정액의 수수료를 받을 수 있습니다(이용자가 내는 가격은 같습니다). 다른 사이트 링크는 참고용이며 그 내용에 책임지지 않습니다.</p>
<h2>6. 콘텐츠 이용</h2>
<p>계산기는 개인·업무 용도로 자유롭게 쓰고 어느 페이지든 링크할 수 있습니다. 사이트가 직접 만든 이미지(공유 카드·그래프·그림)는 <a href="https://creativecommons.org/licenses/by/4.0/deed.ko" rel="license nofollow">CC BY 4.0</a>으로 공개하므로 출처(홍라이프 계산기와 페이지 링크)를 밝히면 다시 쓸 수 있습니다. 글과 코드는 여기에 포함되지 않으니 페이지나 계산기를 통째로 다른 사이트에 옮기지 말아 주세요.</p>
<h2>7. 금지 행위</h2>
<p>자동 프로그램으로 사이트에 과도한 요청을 보내거나, 보안을 뚫으려 하거나, 불법 목적으로 쓰는 일은 금지합니다.</p>
<h2>8. 변경</h2>
<p>사이트가 바뀌면 약관도 고칠 수 있으며, 위의 시행일로 최신 판을 알립니다. 문의: <a href="mailto:{MAIL}">{MAIL}</a></p>'''

CONTACT_KO = f'''<p><a href="./">← 계산기로 돌아가기</a></p>
<h1>문의</h1>
<p>홍라이프 계산기는 한국에서 한 사람이 운영해요. 보내 주신 메일은 사람이 직접 읽고, 보통 며칠 안에 답장해요.</p>
<h2>이메일</h2>
<p><a href="mailto:{MAIL}"><b>{MAIL}</b></a></p>
<p>계산기 관련 문의라면 페이지 주소와 입력한 숫자, 기대한 결과를 함께 적어 주세요. 비교한 공식 자료(국세청 예시, 급여명세서 기준 등)를 알려 주시면 훨씬 빨리 확인할 수 있어요.</p>
<h2>틀린 숫자를 찾았다면</h2>
<p><a href="report-error.html">오류 신고</a>가 가장 빨라요. 확인된 오류는 며칠 안에 고치고, 고친 페이지의 확인 날짜도 바꿔요.</p>
<h2>도와드릴 수 있는 것과 어려운 것</h2>
<p>계산 오류 수정, 계산기 사용법 설명, 새 계산기나 나라 추가 제안 검토는 할 수 있어요. 개인별 세무·법률·금융·의료 상담이나 신고 대행은 할 수 없어요. 본인 사정에 맞는 답은 계산기 페이지에 적힌 공식 기관에 문의해 주세요.</p>
<h2>개인정보</h2>
<p>이메일 주소는 답장하는 데만 써요. 자세한 내용은 <a href="privacy.html">개인정보처리방침</a>과 <a href="terms.html">이용약관</a>을 봐 주세요.</p>'''

if __name__ == '__main__':
    wr('terms.html', page('about.html', '/terms.html', 'Terms of Use – HongLife Calc',
                          'Terms of use for HongLife Calc: free calculators, results are estimates not advice, how we keep pages accurate, ads, links and reuse.', TERMS_EN))
    wr('contact.html', page('about.html', '/contact.html', 'Contact Us – HongLife Calc',
                            'Contact HongLife Calc by email or report a wrong number. Run by one person in South Korea; replies usually within a few days.', CONTACT_EN))
    wr('ko/terms.html', page('ko/about.html', '/ko/terms.html', '이용약관 – 홍라이프 계산기',
                             '홍라이프 계산기 이용약관: 무료 계산기, 결과는 추정치이며 자문이 아님, 정확성 관리, 광고·제휴 링크, 콘텐츠 이용 기준.', TERMS_KO))
    wr('ko/contact.html', page('ko/about.html', '/ko/contact.html', '문의 – 홍라이프 계산기',
                               '홍라이프 계산기 문의: 이메일, 오류 신고 방법, 도와드릴 수 있는 것과 어려운 것.', CONTACT_KO))
    # 소개: 실제와 다른 페이지 수 삭제
    a = rd('about.html').replace(' Around 10,181 pages in total.', '')
    a = a.replace('use the <a href="/report-error.html">report-an-error form</a>', 'use the <a href="/report-error.html">report-an-error form</a>, the <a href="/contact.html">contact page</a>')
    wr('about.html', a)
    # 개인정보처리방침: 유럽 동의 문구를 사실대로 + 약관 링크
    pv = rd('privacy.html')
    old = 'Visitors in the EEA, UK and Switzerland are asked for consent where required.'
    assert old in pv
    pv = pv.replace(old, 'For visitors in the EEA, the UK and Switzerland, ads are served only as allowed by Google\'s EU user consent policy. See also our <a href="/terms.html">terms of use</a>.')
    wr('privacy.html', pv)
    k = rd('ko/about.html').replace('<h2 id="contact">문의</h2>', '<h2 id="contact">문의</h2>\n<p><a href="contact.html">문의 페이지</a> · <a href="terms.html">이용약관</a></p>')
    wr('ko/about.html', k)
