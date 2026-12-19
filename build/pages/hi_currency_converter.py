"""/hi/currency-converter.html (2026-12-19) — Hindi, readers in India. Written for India (not a translation of the zh/jp pages).

THIS PAGE IS NOT AN OVERLAY PAGE. /hi/currency-converter.html does not exist in the original site: it is generated at every
deploy by build/fx/gen_fx_pages.py (lang 'hi') from the data-fx branch (ECB reference rates, fx/latest.json + fx/hist.json).
So this script runs AT DEPLOY, right after the "FX data + currency converter pages" step (next to the zh/jp steps):

    python3 build/pages/hi_currency_converter.py _site

It rewrites the generated page in place: title/description (ECB date instead of "आज"), byline + TOC, quick-pair chips
(USD/EUR/GBP/AUD/CAD → INR instead of INR → X, because Indians search "डॉलर का रेट" = rupees per dollar), fee note under the
fee field, table heading, answer-first summary box (computed from the data so it follows the ECB date; a summaries.json
entry for this path, if one is ever added, overrides it), the <article class="card help"> (every rate-dependent number is
computed from the same _site/fx/latest.json and fx/hist.json the page itself uses and labelled with the ECB date), and the
FAQPage JSON-LD. Idempotent (marker <!--hl:hifx-->). If the page or fx data is missing (FX step failed) it does nothing and
exits 0. Run without an argument it only prints this note.

Calculator: formula unchanged (/assets/fx.js): result = amount x R[to] / R[from] (R = ECB rates per 1 EUR);
with fee f: "pay amount x (1+f) to get result" / "pay amount, get result x (1-f)". Number input fix ("1,00,000" etc.)
is done by build/patch_fx_num.py (separate deploy step; its num() strips all commas when there is no dot, so Indian
grouping 1,00,000 reads as 100000 - checked in Playwright). No calculator bug found. ECB does not publish AED/SAR/QAR/KWD,
so Gulf currencies are not in the converter; the article says so instead of giving numbers.
Text fixes: the generator's fee note "बैंक और कार्ड आमतौर पर संदर्भ दर पर 1–3 % जोड़ते हैं" and FAQ "(अक्सर 1–3 %)" are not
verifiable on an official page - removed; its FAQ "आज 100 INR..." used the previous working day's ECB rate - now dated.

Official sources checked 2026-12-19:
- ECB, euro foreign exchange reference rates (published ~16:00 CET on TARGET working days, information only).
- RBI press release 4 Jul 2018 (https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=44393): FBIL computes and
  publishes the reference rate for USD/INR and other major currencies from 10 July 2018, every weekday except Saturdays,
  Sundays and Mumbai bank holidays, on www.fbil.org.in.
- RBI FAQ on LRS (https://www.rbi.org.in/SCRIPTS/FAQView.aspx?Id=115): resident individuals incl. minors, up to
  USD 2,50,000 per financial year (April-March); not for companies/firms/HUF/trusts; purposes incl. private visits (except
  Nepal, Bhutan), gift/donation, studies, maintenance of close relatives, medical treatment; PAN mandatory.
- Income Tax Dept, Income-tax Act 2025 s.394 (https://www.incometaxindia.gov.in/w/section-394-6): row 7 LRS remittance
  above ten lakh rupees (amount or aggregate): 2% for education or medical treatment, 20% other purposes; s.394(4): no
  TCS on an education loan from a financial institution, nor on amounts already taxed under row 8; row 8 overseas tour
  programme package: 2%. Act in force from 1 April 2026
  (https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026).
- Income Tax Dept, TCS page (https://www.incometaxindia.gov.in/w/tax-collection-at-source-tcs-): credit of TCS to the
  person it was collected from, shown in Form 26AS; for overseas remittance/tour packages credit in the year of collection;
  no/invalid PAN -> higher rate.
- RBI, FEMA 6(R)(5)/2026-RB of 23 Feb 2026 (https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13337&Mode=0): Currency
  Declaration Form not needed if foreign currency notes do not exceed USD 5,000 and notes + TCs do not exceed USD 10,000.
- CBIC, CGST Rules 2017 rule 32(2)(b)(i) (https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf):
  money changing up to Rs 1 lakh: value = 1% of gross amount, minimum Rs 250 (at supplier's option; (a) = spread over the
  RBI reference rate).
Left out (not verified on an official page today): GST rate on money-changing services, slabs (ii)/(iii) of rule 32(2)(b)
(wording ambiguous), any bank/card forex markup, FBIL publication time, historical USD/INR (2013/2014 queries), Indian
currency (rupee notes) limit for travellers, AED/SAR rates (not in ECB data).
"""
import html, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from enrich_lib import table, TBL_CSS, TOP_CSS  # noqa: E402

P = '/hi/currency-converter.html'
CHK = '19 दिसंबर 2026'
MARK = '<!--hl:hifx-->'
BOXSTYLE = 'background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6'
MON = ['जनवरी', 'फ़रवरी', 'मार्च', 'अप्रैल', 'मई', 'जून', 'जुलाई', 'अगस्त', 'सितंबर', 'अक्टूबर', 'नवंबर', 'दिसंबर']
NAMES = {'USD': 'अमेरिकी डॉलर', 'EUR': 'यूरो', 'GBP': 'ब्रिटिश पाउंड', 'AUD': 'ऑस्ट्रेलियन डॉलर', 'CAD': 'कैनेडियन डॉलर',
         'SGD': 'सिंगापुर डॉलर', 'JPY': 'जापानी येन', 'CNY': 'चीनी युआन', 'MYR': 'मलेशियाई रिंगित', 'THB': 'थाई बाट',
         'CHF': 'स्विस फ़्रैंक', 'NZD': 'न्यूज़ीलैंड डॉलर', 'HKD': 'हांगकांग डॉलर'}
PER = {'JPY': 100}


def ind(x, dp=0):
    """Indian digit grouping: 12,34,567.89"""
    neg = x < 0
    s = f'{abs(x):.{dp}f}'
    i, _, f = s.partition('.')
    if len(i) > 3:
        h, t = i[:-3], i[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        i = ','.join(g) + ',' + t
    return ('-' if neg else '') + i + (('.' + f) if f else '')


def rs(x, dp=0):
    return '₹' + ind(x, dp)


def dt_hi(d):
    y, m, dd = d.split('-')
    return f'{int(dd)} {MON[int(m) - 1]} {y}'


def make(R, DATE, H):
    DT = dt_hi(DATE)
    rt = lambda a, b: R[b] / R[a]
    usd = rt('USD', 'INR')
    eur = rt('EUR', 'INR')

    # ---- worked examples: v = a × R[to]/R[from]; fee f: pay a(1+f) → v, or pay a → v(1−f) ----
    e1 = 100 * usd                         # $100 online purchase
    e1c = e1 * 1.02                        # if 2 % more (illustration only)
    e2 = 20000 * usd                       # $20,000 tuition fee
    e2_tcs = max(0.0, e2 - 1e6) * 0.02     # TCS 2 % above ₹10 lakh (education, own money)
    e3 = 15000 * usd                       # $15,000 gift to sibling abroad
    e3_tcs = max(0.0, e3 - 1e6) * 0.20     # TCS 20 % above ₹10 lakh (other purposes)
    e4 = 1000 * rt('CAD', 'INR')           # CA$1,000 sent home from Canada
    e5 = 1500 * usd                        # freelancer receives $1,500
    e5_get = e5 * (1 - 0.01)               # fee field 1 → gets result × 0.99
    e6 = 50000 * rt('INR', 'THB')          # ₹50,000 → THB for Bangkok trip
    e7 = 2500 * rt('AUD', 'INR')           # A$2,500 for Australia
    lrs = 250000 * usd                     # LRS limit in rupees
    tour = 150000 * 0.02                   # ₹1.5 lakh tour package, 2 %
    gst_val = max(250.0, 0.01 * 500 * usd)  # rule 32(2)(b)(i): $500 cash ≈ value 1 %, min ₹250
    gst_txt = (f'1% यानी {rs(gst_val, 2)} बनेगा' if gst_val > 250 else
               f'1% यानी {rs(0.01 * 500 * usd, 2)} बनता, पर यह ₹250 से कम है, इसलिए ₹250 माना जाएगा')
    cdf5, cdf10 = 5000 * usd, 10000 * usd
    assert abs(e1 * rt('INR', 'USD') - 100) < 1e-9 and e2_tcs >= 0
    assert abs(e5_get - e5 * 0.99) < 1e-9

    # ---- tables ----
    cur = [c for c in ['USD', 'EUR', 'GBP', 'AUD', 'CAD', 'SGD', 'NZD', 'CHF', 'JPY', 'CNY', 'HKD', 'MYR', 'THB'] if c in R]
    t_rate = table(['मुद्रा', 'कितने रुपये', '₹1,00,000 में'],
                   [[f'{NAMES[c]} ({c})', f'{PER.get(c, 1)} {c} = {rs(PER.get(c, 1) * rt(c, "INR"), 2)}',
                     f'{ind(1e5 * rt("INR", c), 2)} {c}'] for c in cur])
    t_usd = table(['डॉलर', f'{DT} की ECB दर से', 'अगर 2% ज़्यादा लगे', 'फ़र्क'],
                  [[f'${ind(a)}', rs(a * usd), rs(a * usd * 1.02), rs(a * usd * 0.02)]
                   for a in (1, 10, 100, 500, 1000, 5000, 10000)])
    t_tcs = table(['भेजी गई रकम (कर वर्ष में कुल)', 'पढ़ाई / इलाज (अपने पैसे से)', 'दूसरे काम (गिफ़्ट, निवेश, रिश्तेदार का ख़र्च)'],
                  [[rs(a), rs(max(0, a - 1e6) * 0.02), rs(max(0, a - 1e6) * 0.20)]
                   for a in (500000, 1000000, 1500000, 2000000, 3000000)])
    rows90 = []
    for c in ['USD', 'EUR', 'GBP', 'AUD', 'CAD', 'SGD']:
        if c not in H['rates'] or 'INR' not in H['rates']:
            continue
        s = [H['rates']['INR'][i] / H['rates'][c][i] for i in range(len(H['dates']))
             if H['rates']['INR'][i] and H['rates'][c][i]]
        if len(s) < 2:
            continue
        ch = (s[-1] / s[0] - 1) * 100
        word = 'रुपया कमज़ोर' if ch > 0.05 else ('रुपया मज़बूत' if ch < -0.05 else 'लगभग बराबर')
        rows90.append([f'1 {c}', f'₹{s[0]:,.2f}', f'₹{s[-1]:,.2f}', f'₹{max(s):,.2f}', f'₹{min(s):,.2f}', f'{ch:+.2f}% ({word})'])
    t90 = table(['मुद्रा', H['dates'][0], H['dates'][-1], 'सबसे ऊँचा', 'सबसे नीचा', 'बदलाव'], rows90)
    us90 = [H['rates']['INR'][i] / H['rates']['USD'][i] for i in range(len(H['dates']))
            if H['rates']['INR'][i] and H['rates']['USD'][i]]
    hi, lo, s0, s1 = max(us90), min(us90), us90[0], us90[-1]
    move = 'महँगा' if s1 > s0 else ('सस्ता' if s1 < s0 else 'बराबर')

    ex = lambda a, b, d=4: f'1 {a} = {rt(a, b):,.{d}f} {b}'

    summary = (f'{DT} की यूरोपीय सेंट्रल बैंक (ECB) संदर्भ दर से <b>1 डॉलर = ₹{usd:,.2f}</b> और 1 यूरो = ₹{eur:,.2f} बैठता है। '
               'बैंक, फ़ॉरेक्स कार्ड या मनी चेंजर से डॉलर ख़रीदने पर इससे थोड़ा ज़्यादा रुपया लगता है। '
               'विदेश पैसा भेजने पर कर वर्ष में कुल ₹10 लाख से ऊपर की रकम पर TCS कटता है: पढ़ाई और इलाज के लिए 2%, बाक़ी कामों के लिए 20%।')

    art = f'''<h2 id="aaj">डॉलर का रेट आज कितना है</h2>
<p>{DT} की ECB संदर्भ दर से <b>1 अमेरिकी डॉलर = ₹{usd:,.2f}</b> है। उल्टा देखें तो ₹1 = {1 / usd:.5f} डॉलर, और ₹100 में करीब {100 / usd:.2f} डॉलर आते हैं।</p>
<p>यह रेट "लाइव" नहीं है। यूरोपीय सेंट्रल बैंक (ECB) हर कामकाजी दिन यूरोप के समय से शाम करीब 4 बजे एक बार दरें जारी करता है। भारत में उस वक़्त रात के करीब साढ़े आठ बजे होते हैं (यूरोप में गर्मी के समय में साढ़े सात)। उसके बाद यह पेज बदलता है। शनिवार-रविवार और यूरोप की बैंक छुट्टियों पर पिछले कामकाजी दिन की दर ही रहती है।</p>
<p>ECB सीधे "1 डॉलर = कितने रुपये" नहीं बताता। वह बताता है कि 1 यूरो कितने रुपये का है और 1 यूरो कितने डॉलर का। {ex('EUR', 'INR', 3)} और {ex('EUR', 'USD')} है, इसलिए डॉलर का रेट = {R['INR']:,.3f} ÷ {R['USD']:,.4f} = ₹{usd:,.4f}। ऊपर का कैलकुलेटर हर जोड़ी के लिए यही करता है: <b>नतीजा = रकम × जिसमें बदलना है उसकी दर ÷ जिससे बदलना है उसकी दर</b>।</p>
<p>ECB ख़ुद लिखता है कि ये दरें सिर्फ़ जानकारी के लिए हैं, लेन-देन के लिए नहीं। इसलिए इस पेज को अंदाज़ा लगाने के लिए इस्तेमाल करें: विदेश यात्रा का बजट, अमेज़न या किसी विदेशी साइट का बिल, विदेश से आने वाली सैलरी। असली सौदे की कीमत वही होगी जो बैंक या मनी चेंजर उस दिन लिखकर देगा।</p>

<h2 id="kaise">डॉलर का रेट कैसे तय होता है</h2>
<p>रुपया और डॉलर रोज़ बाज़ार में ख़रीदे-बेचे जाते हैं। जब देश में डॉलर की माँग ज़्यादा हो (तेल का आयात, विदेशी निवेशक पैसा निकालें, बहुत से लोग पढ़ाई या घूमने के लिए डॉलर ख़रीदें), तो डॉलर महँगा होता है और रुपया कमज़ोर कहलाता है। जब डॉलर ज़्यादा आएँ (निर्यात, विदेश से भेजा गया पैसा, विदेशी निवेश), तो रुपया मज़बूत होता है। कोई एक व्यक्ति या दफ़्तर रोज़ का भाव "तय" नहीं करता।</p>
<p>भारत में बैंकों और कंपनियों के हिसाब-किताब के लिए एक आधिकारिक संदर्भ दर भी निकलती है। पहले इसे RBI जारी करता था। 10 जुलाई 2018 से यह काम <b>FBIL</b> (Financial Benchmarks India Pvt. Ltd.) करता है। FBIL अमेरिकी डॉलर और कुछ दूसरी बड़ी मुद्राओं की रुपये में संदर्भ दर हर कामकाजी दिन अपनी वेबसाइट पर डालता है, शनिवार, रविवार और मुंबई की बैंक छुट्टियों को छोड़कर।</p>
<p>तो एक ही दिन आपको तीन-चार अलग "डॉलर रेट" दिख सकते हैं: FBIL की संदर्भ दर, ECB से निकली दर (यह पेज), बाज़ार का चलता भाव, और बैंक के काउंटर का ख़रीद-बिक्री भाव। पहले तीन "बीच" के भाव हैं और आपस में थोड़ा-बहुत ही अलग होते हैं, क्योंकि वे अलग समय पर लिए जाते हैं। बैंक का भाव आपके लिए हमेशा थोड़ा महँगा होता है, क्योंकि उसमें बैंक की कमाई जुड़ी होती है।</p>
<p>एक बात और: ECB की सूची में UAE दिरहम, सऊदी रियाल, क़तरी रियाल या कुवैती दीनार नहीं हैं। इसलिए खाड़ी देशों की मुद्राएँ इस कैलकुलेटर में नहीं मिलेंगी। उनके लिए अपने बैंक या FBIL की दर देखें।</p>

<h2 id="table">₹1 लाख में कितनी विदेशी मुद्रा मिलेगी</h2>
<p>नीचे की तालिका {DT} की ECB दर से बनी है। बीच वाला कॉलम बताता है कि एक डॉलर, यूरो या पाउंड कितने रुपये का है। जापानी येन का भाव छोटा होता है, इसलिए वह 100 येन के हिसाब से लिखा है। आख़िरी कॉलम बताता है कि एक लाख रुपये (₹1,00,000) में उस मुद्रा की कितनी इकाइयाँ आएँगी।</p>
<div id="hl-lakh">{t_rate}</div>
<p class="note">हिसाब: रकम × जिसमें बदलना है उसकी दर ÷ जिससे बदलना है उसकी दर। कोई शुल्क नहीं जोड़ा गया।</p>

<h2 id="udaharan">रोज़मर्रा के उदाहरण</h2>
<h3>अमेज़न या किसी विदेशी साइट पर 100 डॉलर की ख़रीद</h3>
<p>कैलकुलेटर में "USD → INR" चुनें और 100 लिखें। जवाब आएगा <b>{rs(e1, 2)}</b>। कार्ड से विदेशी मुद्रा में पेमेंट करने पर बैंक अपनी दर लगाता है और कई कार्ड पर अलग से फ़ॉरेक्स मार्कअप भी होता है। मान लीजिए सब मिलाकर 2% ज़्यादा लगा, तो बिल करीब {rs(e1c, 2)} आएगा। 2% यहाँ सिर्फ़ समझाने के लिए है, किसी बैंक का असली चार्ज नहीं। अपने कार्ड का चार्ज उसकी शर्तों (MITC) में लिखा होता है, वही संख्या शुल्क वाले खाने में डालें।</p>
<p>नीचे वही हिसाब अलग-अलग रकम के लिए है:</p>
<div id="hl-usd">{t_usd}</div>
<h3>अमेरिका की यूनिवर्सिटी को 20,000 डॉलर फ़ीस भेजनी है</h3>
<p>"USD → INR" में 20000 लिखें: करीब <b>{rs(e2)}</b>। यह रकम ₹10 लाख से ज़्यादा है, इसलिए बैंक TCS काटेगा। पढ़ाई के लिए अपने पैसे से भेजने पर ₹10 लाख से ऊपर वाले हिस्से का 2%, यानी करीब {rs(e2_tcs)}। अगर यही फ़ीस किसी वित्तीय संस्थान से लिए गए एजुकेशन लोन से जा रही है, तो उस लोन वाली रकम पर TCS नहीं कटेगा।</p>
<h3>विदेश में रहने वाले भाई को 15,000 डॉलर गिफ़्ट</h3>
<p>15,000 डॉलर करीब {rs(e3)} है। गिफ़्ट पढ़ाई या इलाज नहीं है, इसलिए ₹10 लाख से ऊपर वाले हिस्से पर 20% TCS: करीब <b>{rs(e3_tcs)}</b>। यह पैसा कहीं खोता नहीं, पर उतने समय के लिए अटक जाता है। आगे "TCS" वाले हिस्से में देखें कि इसे वापस कैसे लिया जाता है।</p>
<h3>कनाडा में पढ़ रहा बेटा 1,000 कैनेडियन डॉलर घर भेजे</h3>
<p>"CAD → INR" में 1000 डालें: करीब <b>{rs(e4)}</b> ({ex('CAD', 'INR', 2)})। भारत में पैसा आने पर TCS नहीं लगता; TCS सिर्फ़ बाहर भेजने पर है। पर भेजने वाला बैंक या ऐप अपना शुल्क और अपनी दर लगाता है, इसलिए खाते में आने वाली रकम इससे कुछ कम हो सकती है।</p>
<h3>फ्रीलांसर को अमेरिकी क्लाइंट से 1,500 डॉलर मिले</h3>
<p>"USD → INR" में 1500: करीब <b>{rs(e5)}</b>। शुल्क वाले खाने में 1 डालेंगे तो कैलकुलेटर दो बातें दिखाएगा: इतने रुपये पाने के लिए कितने डॉलर चाहिए, और 1,500 डॉलर पर 1% कटने के बाद कितना मिलेगा (करीब {rs(e5_get)})। बैंक के क्रेडिट एडवाइस में लिखी रुपये की रकम को इस नतीजे से भाग देकर देखें, कि असल में कितना प्रतिशत कम मिला।</p>
<h3>बैंकॉक घूमने के लिए ₹50,000 के थाई बाट</h3>
<p>"INR → THB" में 50000: करीब <b>{ind(e6)} बाट</b> ({ex('THB', 'INR', 3)})। थाईलैंड में किसी चीज़ पर 1,000 बाट लिखा हो, तो मन में करीब {rs(1000 * rt('THB', 'INR'))} समझ लें।</p>
<h3>ऑस्ट्रेलिया में 2,500 ऑस्ट्रेलियन डॉलर का ख़र्च</h3>
<p>"AUD → INR" में 2500: करीब <b>{rs(e7)}</b>। ऑस्ट्रेलियन डॉलर अमेरिकी डॉलर से अलग मुद्रा है, सिर्फ़ नाम मिलता है। {DT} को 1 ऑस्ट्रेलियन डॉलर ₹{rt('AUD', 'INR'):,.2f} और 1 कैनेडियन डॉलर ₹{rt('CAD', 'INR'):,.2f} का था, जबकि अमेरिकी डॉलर ₹{usd:,.2f} का।</p>

<h2 id="lrs">विदेश कितना पैसा भेज सकते हैं: LRS की सीमा</h2>
<p>RBI की उदारीकृत प्रेषण योजना (Liberalised Remittance Scheme, LRS) के तहत भारत में रहने वाला हर व्यक्ति, नाबालिग भी, एक वित्त वर्ष (अप्रैल से मार्च) में <b>2,50,000 अमेरिकी डॉलर</b> तक बाहर भेज सकता है। {DT} की दर से यह करीब {rs(lrs)} बैठता है, यानी लगभग ₹{lrs / 1e7:.2f} करोड़। कंपनी, फ़र्म, HUF या ट्रस्ट इस योजना में नहीं आते।</p>
<p>किन कामों के लिए? विदेश घूमना (नेपाल और भूटान छोड़कर), गिफ़्ट या दान, विदेश में पढ़ाई, विदेश में रहने वाले नज़दीकी रिश्तेदार का ख़र्च, और विदेश में इलाज। विदेश यात्रा के लिए ख़रीदा गया फ़ॉरेक्स भी इसी सीमा में गिना जाता है। हर LRS लेन-देन के लिए PAN देना ज़रूरी है।</p>
<p>सीमा डॉलर में है, रुपये में नहीं। इसलिए रुपया कमज़ोर हो तो उतने ही डॉलर के लिए ज़्यादा रुपये लगते हैं। बड़ी रकम भेजनी हो तो साल भर का हिसाब डॉलर में रखें।</p>

<h2 id="tcs">विदेश पैसा भेजने पर TCS (कर वर्ष 2026-27)</h2>
<p>TCS यानी "स्रोत पर कर संग्रह": पैसा भेजते समय बैंक आपसे कुछ रकम लेकर आपके PAN पर सरकार के पास जमा कर देता है। 1 अप्रैल 2026 से नया आयकर अधिनियम, 2025 लागू है और उसकी धारा 394 में ये दरें हैं:</p>
<p>LRS में भेजी गई रकम (एक बार में या कई बार मिलाकर) ₹10 लाख तक हो तो TCS नहीं। ₹10 लाख से ऊपर वाले हिस्से पर पढ़ाई या इलाज के लिए <b>2%</b>, बाक़ी कामों के लिए <b>20%</b>। किसी वित्तीय संस्थान के एजुकेशन लोन से भेजी गई रकम पर TCS नहीं। विदेश टूर पैकेज (यात्रा, होटल, खाना-रहना) बेचने वाला 2% TCS लेता है, और जिस रकम पर टूर पैकेज में TCS लग चुका, उस पर बैंक दोबारा नहीं काटता।</p>
<div id="hl-tcs">{t_tcs}</div>
<p class="note">ऊपर के आँकड़े धारा 394 के हिसाब से हैं: ₹10 लाख से ऊपर वाले हिस्से × 2% या 20%।</p>
<p>उदाहरण: ₹1,50,000 का विदेश टूर पैकेज लिया, तो 2% TCS = {rs(tour)}।</p>
<p>TCS आपकी जेब से गया पैसा नहीं, आपके आयकर का अग्रिम हिस्सा है। आयकर विभाग के मुताबिक यह उसी व्यक्ति के खाते में क्रेडिट होता है जिससे लिया गया, और फ़ॉर्म 26AS में दिखता है। विदेश भेजे पैसे और टूर पैकेज के मामले में क्रेडिट उसी साल मिलता है जिस साल TCS कटा। अगर आपका कर कम बनता है, तो रिटर्न भरकर बाक़ी पैसा रिफ़ंड लिया जा सकता है। PAN न देने या PAN निष्क्रिय होने पर TCS ऊँची दर से कटता है, इसलिए पैसा भेजने से पहले PAN-आधार लिंक जाँच लें।</p>

<h2 id="nakad">विदेश से नकद डॉलर लेकर लौटें तो</h2>
<p>भारत आते समय अगर आपके पास विदेशी मुद्रा के नोट 5,000 डॉलर से ज़्यादा हैं, या नोट और ट्रैवलर्स चेक मिलाकर 10,000 डॉलर से ज़्यादा हैं, तो हवाई अड्डे पर कस्टम्स को करेंसी डिक्लेरेशन फ़ॉर्म (CDF) देना होता है। यह नियम RBI की फ़रवरी 2026 की अधिसूचना में भी दोहराया गया है। {DT} की दर से 5,000 डॉलर करीब {rs(cdf5)} और 10,000 डॉलर करीब {rs(cdf10)} हैं। यूरो या पाउंड हों तो पहले उन्हें डॉलर में बदलकर देखें; ऊपर का कैलकुलेटर "EUR → USD" से यह बता देगा।</p>

<h2 id="gst">मनी चेंजर से डॉलर ख़रीदने पर GST किस पर लगता है</h2>
<p>फ़ॉरेक्स ख़रीदने-बेचने पर GST पूरी रकम पर नहीं लगता। CGST नियम 2017 के नियम 32(2) में बताया गया है कि किस "मूल्य" पर टैक्स बनेगा। एक तरीका है: बैंक के भाव और RBI संदर्भ दर का फ़र्क × इकाइयाँ। दूसरा तरीका, जिसे सेवा देने वाला चुन सकता है: ₹1 लाख तक के लेन-देन में पूरी रकम का 1%, पर कम से कम ₹250।</p>
<p>जैसे 500 डॉलर नकद ख़रीदे, जो {DT} की दर से करीब {rs(500 * usd)} हैं। दूसरे तरीके से मूल्य {gst_txt}। GST इसी मूल्य पर लगेगा, {rs(500 * usd)} पर नहीं। छोटी रकम, जैसे ₹10,000 के फ़ॉरेक्स पर 1% सिर्फ़ ₹100 होता है, इसलिए वहाँ न्यूनतम ₹250 वाला नियम लागू होगा।</p>

<h2 id="rujhan">90 दिन में रुपया कितना बदला</h2>
<p>नीचे ECB के आख़िरी {len(H['dates'])} कामकाजी दिनों ({H['dates'][0]} से {H['dates'][-1]}) का हिसाब है। रुपये की संख्या बढ़ी तो मतलब रुपया कमज़ोर हुआ, घटी तो मज़बूत।</p>
{t90}
<p>डॉलर के हिसाब से इस दौरान सबसे सस्ता दिन ₹{lo:,.2f} और सबसे महँगा ₹{hi:,.2f} पर था। 10,000 डॉलर की फ़ीस के लिए यह फ़र्क करीब <b>{rs((hi - lo) * 10000)}</b> का है। {H['dates'][0]} के मुकाबले {H['dates'][-1]} को डॉलर {move} था (₹{s0:,.2f} से ₹{s1:,.2f})।</p>
<p>कल भाव किधर जाएगा, यह कोई पक्का नहीं बता सकता। फ़ीस या EMI जैसा बड़ा भुगतान तय तारीख़ पर करना हो, तो पूरी रकम एक दिन में बदलने के बजाय दो-तीन हिस्सों में बदलना ज़्यादा सुरक्षित तरीका है।</p>

<h2 id="galti">आम गलतफ़हमियाँ</h2>
<p><b>"गूगल वाले रेट पर डॉलर मिल जाएँगे।"</b> नहीं। इंटरनेट पर दिखने वाला भाव बीच का भाव होता है। बैंक डॉलर बेचते समय उससे ऊँचा और ख़रीदते समय नीचा भाव लगाता है। नकद नोटों का भाव और अलग होता है।</p>
<p><b>"डॉलर ख़रीदकर तुरंत बेच दें तो उतना ही रुपया वापस।"</b> नहीं। ख़रीद और बिक्री के भाव का फ़र्क हर बार कटता है, भाव न भी बदले तो।</p>
<p><b>"₹ से $ और $ से ₹ एक ही बात है।"</b> दिशा उल्टी चुनी तो जवाब बिल्कुल ग़लत आएगा। 1 डॉलर = ₹{usd:,.2f}, पर ₹1 = {1 / usd:.5f} डॉलर। कैलकुलेटर में "से" और "में" ध्यान से चुनें, या ⇄ बटन दबाएँ।</p>
<p><b>"TCS एक तरह की फ़ीस है।"</b> नहीं, यह आपके टैक्स में गिना जाता है। बस इसे वापस पाने के लिए रिटर्न भरना पड़ता है।</p>

<h2 id="faq" style="margin-top:22px">अक्सर पूछे जाने वाले सवाल</h2>
'''
    faq = [
        ('डॉलर का रेट आज कितना है?',
         f'{DT} की ECB संदर्भ दर से 1 अमेरिकी डॉलर = ₹{usd:,.2f} है। बैंक या मनी चेंजर से ख़रीदने पर इससे कुछ ज़्यादा रुपया लगेगा।'),
        ('100 डॉलर कितने रुपये होते हैं?',
         f'{DT} की ECB दर से 100 डॉलर = {rs(e1, 2)}। कार्ड या बैंक का शुल्क जुड़ने पर बिल इससे थोड़ा ज़्यादा आता है।'),
        ('1 लाख रुपये में कितने डॉलर आएँगे?',
         f'{DT} की ECB दर से ₹1,00,000 = करीब {ind(1e5 / usd, 2)} डॉलर। असली सौदे में बैंक का मार्जिन कटने से थोड़ा कम मिलेगा।'),
        ('डॉलर रेट कैसे तय होता है?',
         'बाज़ार में डॉलर की माँग और आपूर्ति से। आयात, विदेशी निवेश का बाहर जाना और पढ़ाई-यात्रा के लिए डॉलर की ख़रीद डॉलर को महँगा करते हैं; निर्यात और विदेश से आया पैसा रुपये को मज़बूत करते हैं। आधिकारिक संदर्भ दर 10 जुलाई 2018 से FBIL जारी करता है।'),
        ('कैनेडियन और ऑस्ट्रेलियन डॉलर का रेट क्या है?',
         f'{DT} की ECB दर से 1 कैनेडियन डॉलर = ₹{rt("CAD", "INR"):,.2f} और 1 ऑस्ट्रेलियन डॉलर = ₹{rt("AUD", "INR"):,.2f}। ये अमेरिकी डॉलर से अलग मुद्राएँ हैं।'),
        ('इस पेज का रेट बैंक के रेट से अलग क्यों है?',
         'यह पेज यूरोपीय सेंट्रल बैंक की बीच वाली संदर्भ दर दिखाता है। बैंक डॉलर बेचते समय इससे ऊँचा भाव लगाता है और कार्ड पर फ़ॉरेक्स मार्कअप भी हो सकता है। वह फ़र्क प्रतिशत में शुल्क वाले खाने में डालें।'),
        ('विदेश में साल में कितना पैसा भेज सकते हैं?',
         f'RBI की LRS योजना में हर निवासी व्यक्ति एक वित्त वर्ष (अप्रैल–मार्च) में 2,50,000 डॉलर तक भेज सकता है, जो {DT} की दर से करीब {rs(lrs)} है। हर लेन-देन में PAN ज़रूरी है।'),
        ('विदेश पैसा भेजने पर कितना TCS लगता है?',
         'आयकर अधिनियम 2025 की धारा 394 के अनुसार LRS में ₹10 लाख से ऊपर की रकम पर पढ़ाई या इलाज के लिए 2% और दूसरे कामों के लिए 20% TCS। वित्तीय संस्थान के एजुकेशन लोन से भेजी रकम पर TCS नहीं। विदेश टूर पैकेज पर 2%।'),
        ('क्या TCS वापस मिलता है?',
         'हाँ, यह आपके आयकर में गिना जाता है। TCS फ़ॉर्म 26AS में दिखता है और रिटर्न भरकर इसका क्रेडिट लिया जाता है; टैक्स कम बनता हो तो बाक़ी रिफ़ंड मिलता है।'),
        ('विदेश से कितने डॉलर नकद लाने पर बताना पड़ता है?',
         'विदेशी नोट 5,000 डॉलर से ज़्यादा हों, या नोट और ट्रैवलर्स चेक मिलाकर 10,000 डॉलर से ज़्यादा हों, तो भारत पहुँचने पर कस्टम्स को करेंसी डिक्लेरेशन फ़ॉर्म देना होता है।'),
        ('UAE दिरहम या सऊदी रियाल का रेट यहाँ क्यों नहीं है?',
         'यह कैलकुलेटर यूरोपीय सेंट्रल बैंक की दरें इस्तेमाल करता है, और ECB दिरहम, रियाल या दीनार की दर जारी नहीं करता। इनके लिए अपने बैंक या FBIL की दर देखें।'),
    ]
    faq_html = ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in faq)
    src = ('<p class="note" style="overflow-wrap:anywhere">स्रोत (जाँच की तारीख़: ' + CHK + '): '
           '<a href="https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html" rel="nofollow">यूरोपीय सेंट्रल बैंक – यूरो संदर्भ विनिमय दरें</a>; '
           '<a href="https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=44393" rel="nofollow">RBI – संदर्भ दर FBIL को (2018)</a>; '
           '<a href="https://www.rbi.org.in/SCRIPTS/FAQView.aspx?Id=115" rel="nofollow">RBI – LRS के सवाल-जवाब</a>; '
           '<a href="https://www.incometaxindia.gov.in/w/section-394-6" rel="nofollow">आयकर विभाग – आयकर अधिनियम 2025, धारा 394</a>; '
           '<a href="https://www.incometaxindia.gov.in/w/income-tax-act-2025-comes-into-force-from-1st-april-2026" rel="nofollow">आयकर विभाग – नया अधिनियम 1 अप्रैल 2026 से</a>; '
           '<a href="https://www.incometaxindia.gov.in/w/tax-collection-at-source-tcs-" rel="nofollow">आयकर विभाग – TCS का क्रेडिट</a>; '
           '<a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13337&amp;Mode=0" rel="nofollow">RBI – FEMA 6(R)(5)/2026-RB, करेंसी डिक्लेरेशन</a>; '
           '<a href="https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf" rel="nofollow">CBIC – CGST नियम 2017, नियम 32</a>। '
           f'विनिमय दर वाले सभी आँकड़े {DT} की ECB दर से इसी पेज के सूत्र से निकाले गए अनुमान हैं, निवेश सलाह नहीं।</p>')
    article = art + faq_html + src
    toc = [('fx-out', 'कैलकुलेटर'), ('aaj', 'डॉलर का रेट आज'), ('kaise', 'रेट कैसे तय होता है'), ('table', '₹1 लाख में कितनी मुद्रा'),
           ('udaharan', 'उदाहरण'), ('lrs', 'LRS सीमा'), ('tcs', 'TCS 2026-27'), ('nakad', 'नकद डॉलर लाना'),
           ('gst', 'फ़ॉरेक्स पर GST'), ('rujhan', '90 दिन का रुझान'), ('galti', 'आम गलतफ़हमियाँ'), ('faq', 'सवाल-जवाब')]
    title = f'डॉलर का रेट आज: Dollar to Rupee कैलकुलेटर ({DT}, ECB दर)'
    desc = (f'{DT} की ECB संदर्भ दर से डॉलर, यूरो, पाउंड को रुपये में बदलें। 1 डॉलर कितने रुपये, शुल्क सहित रकम, '
            'LRS सीमा और विदेश भेजने पर TCS 2026-27 भी।')
    return dict(article=article, faq=faq, toc=toc, title=title, desc=desc, DT=DT, summary=summary,
                ex=dict(e1=e1, e2=e2, e3=e3, e4=e4, e5=e5, e5_get=e5_get, e6=e6, e7=e7, usd=usd, e2_tcs=e2_tcs, e3_tcs=e3_tcs))


def apply(site):
    page = os.path.join(site, P.lstrip('/'))
    fxd = os.path.join(site, 'fx')
    if not (os.path.isfile(page) and os.path.isfile(os.path.join(fxd, 'latest.json')) and os.path.isfile(os.path.join(fxd, 'hist.json'))):
        print('hi fx: page or fx data missing, skipped')
        return None
    s = open(page, encoding='utf-8').read()
    if MARK in s or 'FXCFG' not in s:
        print('hi fx: already done or not the generated fx page, skipped')
        return None
    L = json.load(open(os.path.join(fxd, 'latest.json'), encoding='utf-8'))
    H = json.load(open(os.path.join(fxd, 'hist.json'), encoding='utf-8'))
    need = ('INR', 'USD', 'EUR', 'GBP', 'CAD', 'AUD', 'THB')
    if any(c not in L['rates'] for c in need) or any(c not in H.get('rates', {}) for c in ('INR', 'USD')) or len(H.get('dates', [])) < 2:
        print('hi fx: fx data incomplete, skipped')
        return None
    c = make(L['rates'], L['date'], H)
    E = lambda x: html.escape(x, quote=True)
    sm = {}
    try:
        sm = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'summaries.json'), encoding='utf-8'))
    except Exception:
        pass
    box = f'<p class="hl-ans" style="{BOXSTYLE}">{sm.get(P, c["summary"])}</p>'
    art = f'<article class="card help">{MARK}{TBL_CSS}{box}{c["article"]}</article>'
    s, n = re.subn(r'(?s)<article class="card help">.*?</article>', lambda m: art, s, count=1)
    if not n:
        print('hi fx: no article found, skipped')
        return None
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{E(c["title"])}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{E(c["desc"])}">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{E(c["title"])}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{E(c["desc"])}">', s)
    s = re.sub(r'<meta property="og:image:alt" content="[^"]*">', lambda m: f'<meta property="og:image:alt" content="{E(c["title"])}">', s)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": re.sub('<[^>]+>', '', q), "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}}
        for q, a in c['faq']]}
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>', s, count=1, flags=re.S)
    # quick-pair chips: rupees per foreign unit (what Indians search), not INR → X
    pairs = [p for p in ('USD', 'EUR', 'GBP', 'AUD', 'CAD') if p in L['rates']]
    s = re.sub(r'(?s)<div class="fx-chips" id="fx-chips">.*?</div>',
               lambda m: '<div class="fx-chips" id="fx-chips">' + ''.join(
                   f'<button type="button" data-p="{p}-INR">{p} → INR</button>' for p in pairs) + '</div>', s, count=1)
    # fee note: drop the unverified "1–3 %"
    s = s.replace('<p class="fx-note">बैंक और कार्ड आमतौर पर संदर्भ दर पर 1–3 % जोड़ते हैं। असली राशि देखने के लिए अपना शुल्क डालें।</p>',
                  '<p class="fx-note">बैंक अपनी ख़रीद-बिक्री दर लगाता है और कार्ड पर फ़ॉरेक्स मार्कअप हो सकता है। '
                  'इस पेज से जितना प्रतिशत ज़्यादा लगा, वह डालें (जैसे 1.5) – देने और पाने वाली दोनों रकम दिखेंगी।</p>', 1)
    s = s.replace('<h2>आज प्रमुख मुद्राओं के मुकाबले INR</h2>', f'<h2>प्रमुख मुद्राएँ और रुपया ({c["DT"]}, ECB दर)</h2>', 1)
    if '<!--hl:deep-->' not in s:
        top = ('<!--hl:deep--><div class="hl-by">' + ''.join(f'<span>{a} <b>{b}</b></span>' for a, b in
               [('लेखक', 'Hong Life कैलकुलेटर टीम'), ('जाँच', CHK), ('स्रोत', 'ECB, RBI, आयकर विभाग, CBIC')]) + '</div>'
               '<details class="card hl-toc" open><summary>इस पेज पर</summary><ol>'
               + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in c['toc']) + '</ol></details>')
        s = s.replace('<section class="app">', top + '<section class="app">', 1)
        if 'id="hl-deep-css"' not in s:
            s = s.replace('</head>', TOP_CSS + '</head>', 1)
    s = s.replace('</body>', '<script src="/assets/hl-views.js?v=4" defer data-target="#hl-lakh" data-lang="hi"></script></body>', 1)
    open(page, 'w', encoding='utf-8').write(s)
    print('hi fx: enriched with ECB rates of', L['date'])
    return c


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__.split('\n\n')[1])
        sys.exit(0)
    c = apply(sys.argv[1])
    if c and os.environ.get('HL_SUM_OUT'):
        open(os.environ['HL_SUM_OUT'], 'w', encoding='utf-8').write(c['summary'] + '\n')
