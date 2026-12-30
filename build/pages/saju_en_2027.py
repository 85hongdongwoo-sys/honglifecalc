"""영어 사주·2027 운세 쪽 보완 (2026-12-30): 2027 정미년(丁未) 섹션 + 연관 검색어 질문답 + 서로 잇는 내부 링크.
사용: python3 build/pages/saju_en_2027.py <사이트 폴더>   (이미 들어간 쪽은 건너뜀)"""
import os, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '_site'
MARK = '<!--saju-en-2027-->'

SAJU_BLOCK = MARK + '''
<section class="rd-sec" id="fire-goat-2027">
<h2>2027 Fire Goat year (丁未): how it fits your four pillars</h2>
<p>The Korean saju year changes at Ipchun (立春, the start of spring, around 4 February), not on 1 January. From around 4 February 2027 the year pillar becomes <b>丁未 (jeong-mi)</b>: <b>Fire</b> in the stem and <b>Earth</b> in the branch of the Goat. People search for this as the "2027 saju", "Fire Goat 2027" or "2027 fortune", and the result depends on how the year pillar meets your Day Master.</p>
<h3>Searches people use for 2027 saju</h3>
<ul>
<li><b>2027 saju fortune</b> and <b>2027 yearly fortune by birth date</b>: enter your birth date and time above, then open the yearly luck (seun) section, which uses the 2027 pillar.</li>
<li><b>Fire Goat 2027 meaning</b>: the year is strongly Fire, so it can raise energy, visibility and quick decisions, and it can also make things heat up. The Goat brings art, care and creative work, and a more gentle pace.</li>
<li><b>2027 Korean horoscope</b> and <b>Chinese zodiac 2027 Goat</b>: the Korean horoscope is built on the same 60-pillar cycle. <a href="/en/2027-korean-horoscope.html">Read the 2027 Korean horoscope by zodiac animal</a>.</li>
<li><b>Free saju calculator</b> and <b>four pillars calculator</b>: this page works out your year, month, day and hour pillars from your birth details, so you can check how 丁未 interacts with your own chart.</li>
</ul>
<h3>Questions about 2027 saju</h3>
<details><summary>Does the 2027 Fire Goat year suit every Day Master?</summary><p>No single answer fits everyone. Fire is a strong element in 2027, so people whose chart already has a lot of Fire may feel pressure, while those whose chart lacks Fire or lacks Wood (which feeds Fire) may find it supportive. The yearly luck section above compares your Day Master with 丁未 to show which side your chart leans toward.</p></details>
<details><summary>What time does the 2027 saju year start?</summary><p>The saju year starts at Ipchun, around 4 February 2027, not at the Gregorian or lunar New Year. A birth or a decision made in late January 2027 still belongs to the 2026 pillar, which is why the exact birth time matters.</p></details>
<details><summary>Is the 2027 saju reading accurate?</summary><p>Saju is a cultural and traditional reading. It describes patterns and tendencies from your birth details, and it is not a prediction or professional advice. Use it as a starting point for reflection, not as a basis for major financial, medical or legal decisions.</p></details>
<details><summary>Can I check 2027 saju for another person?</summary><p>Yes. Enter their birth date, time and sex in the form above. The result is a separate chart, and the 2027 section compares it with that person's Day Master.</p></details>
</section>
'''

HORO_LINK = MARK + '''
<p class="rd-note">Also read: <a href="/en/korean-saju-calculator.html">the Korean saju calculator</a> works out your four pillars from your birth details, and the 2027 Fire Goat section there shows how 丁未 meets your Day Master.</p>
'''

def patch(path, block, anchor):
    s = open(path, encoding='utf-8').read()
    if MARK in s:
        print('already patched:', path); return
    i = s.find(anchor)
    if i < 0:
        i = s.find('<footer')
    if i < 0:
        sys.exit('no insertion point in ' + path)
    s = s[:i] + block + s[i:]
    open(path, 'w', encoding='utf-8').write(s)
    print('patched:', path)

patch(os.path.join(ROOT, 'en', 'korean-saju-calculator.html'), SAJU_BLOCK, '<h2>You may also like')
patch(os.path.join(ROOT, 'en', '2027-korean-horoscope.html'), HORO_LINK, '<footer')
