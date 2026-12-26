"""Retirement-savings pages nl / id / ar (2026-12-06) — same calc as /sg/retirement-savings-calculator.html
(target = yearly amount ÷ withdrawal rate; savings grow monthly). Examples use the page's own formula (re-implemented
below, cross-checked in Playwright). '0 %' and 'never reached' messages fixed at deploy by build/patch_retire_never.py.
Official figures checked 6 Dec 2026 (see sources line of each page)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from decimal import Decimal, ROUND_HALF_UP
from enrich_lib import build, table, add_top


def years(E, w, S, m, r):
    t = E / (w / 100); i = r / 1200; b = S; k = 0
    while b < t and k < 1200: b = b * (1 + i) + m; k += 1
    return t, Decimal(k) / 12


def y1(x, sep):
    v = str(x.quantize(Decimal('0.1'), ROUND_HALF_UP))
    return (v[:-2] if v.endswith('.0') else v).replace('.', sep)


L = {}
# ------------------------------------------------------------------ Dutch
def eur(x): return '€ ' + f"{round(x):,}".replace(',', '.')
NLX = [('Klein gat: € 1.000 per maand', 12000, 4, 45000, 900, 6), ('Gat van € 2.000 per maand', 24000, 4, 45000, 900, 6),
       ('Standaardvoorbeeld: € 3.000 per maand', 36000, 4, 45000, 900, 6), ('Voorzichtig: 3,5 % opnemen', 36000, 3.5, 45000, 900, 6),
       ('€ 2.000 per maand, rendement 4 %', 24000, 4, 45000, 900, 4)]
L['nl'] = dict(P='/nl/pensioengat-berekenen.html', chk='6 december 2026', lang='nl', sep=',', X=NLX, money=eur,
 head=['Voorbeeld', 'Gat per jaar', 'Opname', 'Rendement', 'Benodigd vermogen', 'Jaren tot het doel'],
 note='Alle voorbeelden: huidig vermogen € 45.000 en € 900 inleg per maand. Berekend met de formule van deze rekenhulp.',
 title='Pensioengat berekenen 2026 – hoeveel vermogen heb ik nodig naast AOW?',
 desc='Bereken uw pensioengat en het vermogen dat u nodig hebt met de 4%-regel. Met AOW-leeftijd 2026–2032, AOW-opbouw, box 3 2026 en rekenvoorbeelden.',
 s_fig='AOW en officiële cijfers (2026)',
 fig=table(['Onderwerp', 'Cijfer', 'Wat betekent het?'], [
     ['AOW-leeftijd 2026 en 2027', '67 jaar', 'Vanaf deze leeftijd krijgt u AOW, de basispensioen-uitkering van de overheid.'],
     ['AOW-leeftijd 2028 t/m 2032', '67 jaar en 3 maanden', 'Voor 2032 is op 13 november 2026 besloten dat de leeftijd niet verder stijgt.'],
     ['AOW-opbouw', '2 % per jaar, 50 jaar lang', 'De opbouw begint 50 jaar vóór uw AOW-leeftijd. Elk jaar niet verzekerd (bijvoorbeeld in het buitenland) = 2 % minder AOW.'],
     ['Hoogte AOW', 'alleenstaand 70 %, samenwonend 50 % van het minimumloon (per persoon)', 'Het bedrag wordt elk halfjaar aangepast. Zie de SVB voor de actuele euro’s.'],
     ['Box 3: heffingsvrij vermogen 2026', '€ 59.357 per persoon', 'Fiscale partners samen € 118.714.'],
     ['Box 3: forfaitair rendement 2026', 'spaargeld 1,28 % (voorlopig), beleggingen 6,00 %', 'Over dit veronderstelde rendement betaalt u 36 % belasting.'],
     ['Inflatie november 2026 (CBS, snelle raming)', '3,4 %', 'Prijzen stijgen. Reken daarom met bedragen in euro’s van nu.']]),
 s_ex='Rekenvoorbeelden', s_how='Hoe werkt de berekening?',
 how='''<p><b>Eerst een voorbeeld.</b> Na AOW en werkgeverspensioen komt u € 2.000 per maand tekort, dus € 24.000 per jaar. Met de 4%-regel hebt u € 24.000 ÷ 0,04 = <b>€ 600.000</b> nodig. Met € 45.000 nu, € 900 inleg per maand en 6 % rendement bereikt u dat in ongeveer <b>20,8 jaar</b>.</p>
<ul><li><b>Pensioengat</b> = wat u per jaar wilt uitgeven − AOW − pensioen van uw werkgever.</li>
<li><b>4%-regel</b> = een vuistregel: u neemt in het eerste jaar 4 % van uw vermogen op, daarna ongeveer hetzelfde bedrag plus inflatie.</li>
<li><b>Benodigd vermogen</b> = pensioengat per jaar ÷ opnamepercentage.</li>
<li><b>Rendement op rendement:</b> de rekenhulp telt elke maand rente bij uw vermogen en daarna uw inleg.</li></ul>''',
 s_tip='Tips en veelgemaakte fouten',
 tips='''<ul><li><b>Vul alleen het gat in.</b> Trek AOW en werkgeverspensioen eerst af. Uw opgebouwde pensioen ziet u op mijnpensioenoverzicht.nl.</li>
<li><b>Jaren in het buitenland?</b> Elk jaar dat u niet verzekerd was, kost 2 % AOW. Dat vergroot uw gat.</li>
<li><b>Reken in euro’s van nu.</b> De rekenhulp rekent zonder inflatie. Gebruik daarom een rendement ná inflatie, bijvoorbeeld 3–4 %.</li>
<li><b>Denk aan box 3.</b> Vermogen boven € 59.357 per persoon wordt belast. Dat drukt uw netto rendement.</li>
<li><b>Probeer 3,5 %.</b> Een lager opnamepercentage geeft meer zekerheid, maar vraagt meer vermogen.</li></ul>''',
 s_faq='Veelgestelde vragen',
 faq=[('Hoeveel vermogen heb ik nodig voor mijn pensioen?', 'Deel uw jaarlijkse pensioengat door 4 %. Komt u € 1.000 per maand (€ 12.000 per jaar) tekort, dan hebt u € 300.000 nodig. Bij € 3.000 per maand is dat € 900.000.'),
      ('Wanneer krijg ik AOW?', 'In 2026 en 2027 op 67 jaar. Van 2028 tot en met 2032 op 67 jaar en 3 maanden. Uw eigen datum ziet u bij de SVB.'),
      ('Hoeveel AOW krijg ik?', 'Woont u alleen, dan is de AOW 70 % van het minimumloon. Woont u samen, dan krijgt ieder 50 %. Hebt u niet alle 50 jaar opgebouwd, dan krijgt u 2 % minder per ontbrekend jaar.'),
      ('Wat is de 4%-regel?', 'Een vuistregel uit Amerikaans onderzoek: neem in het eerste jaar 4 % van uw vermogen op en daarna hetzelfde bedrag plus inflatie. Dat hield in het verleden meestal zo’n 30 jaar stand. Wie zekerder wil zijn, rekent met 3–3,5 %.'),
      ('Hoe lang duurt het om mijn pensioengat te dichten?', 'Met de standaardwaarden – € 45.000 nu, € 900 per maand en 6 % rendement – duurt het ongeveer 26,3 jaar om € 900.000 te bereiken. Bij een gat van € 1.000 per maand is het € 300.000, in ongeveer 12,7 jaar.'),
      ('Moet ik belasting betalen over mijn pensioenvermogen?', 'Vrij belegd vermogen valt in box 3. In 2026 is € 59.357 per persoon vrijgesteld. Over de rest betaalt u 36 % over een vast verondersteld rendement (beleggingen 6,00 %). Lijfrente en pensioen bij uw werkgever vallen niet in box 3.')],
 src='Bronnen (gecontroleerd op {chk}): <a href="https://www.rijksoverheid.nl/themas/belastingen-uitkeringen-en-toeslagen/algemene-ouderdomswet-aow/aow-leeftijd" rel="nofollow">Rijksoverheid – AOW-leeftijd</a>; <a href="https://www.rijksoverheid.nl/actueel/nieuws/2026/11/13/aow-leeftijd-stijgt-niet-in-2032" rel="nofollow">Rijksoverheid – AOW-leeftijd stijgt niet in 2032</a>; <a href="https://www.rijksoverheid.nl/documenten/vraag-en-antwoord/algemene-ouderdomswet-aow/hoe-hoog-is-mijn-aow" rel="nofollow">Rijksoverheid – Hoe hoog is mijn AOW?</a>; <a href="https://www.svb.nl/nl/aow/wat-is-aow/hoe-gaat-de-opbouw-van-de-aow" rel="nofollow">SVB – opbouw AOW</a>; <a href="https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2026" rel="nofollow">Belastingdienst – box 3 2026</a>; <a href="https://www.cbs.nl/nl-nl/nieuws/2026/49/inflatie-in-november-3-4-procent-bij-snelle-raming" rel="nofollow">CBS – inflatie november 2026</a>. Voorbeelden met de formule van deze rekenhulp. Algemene informatie, geen financieel advies.',
 by=[('Door', 'Hong Life Rekenhulpen'), ('Gecontroleerd', '{chk}'), ('Bronnen', 'Rijksoverheid, SVB, Belastingdienst, CBS')],
 toc=['Rekenhulp', 'AOW en cijfers 2026', 'Voorbeelden', 'Zo werkt het', 'Tips', 'Vragen'], toct='Op deze pagina',
 sum='<b>Kort antwoord:</b> deel uw pensioengat per jaar door 4 %. Een gat van <b>€ 2.000 per maand</b> (€ 24.000 per jaar) vraagt <b>€ 600.000</b> vermogen. De AOW-leeftijd is 67 jaar in 2026–2027 en 67 jaar en 3 maanden in 2028–2032; de AOW is 70 % (alleenstaand) of 50 % (samenwonend) van het minimumloon.')

# ------------------------------------------------------------------ Indonesian
def rp(x): return 'Rp' + f"{round(x):,}".replace(',', '.')
IDX = [('Rp10 juta per bulan', 120e6, 4, 100e6, 3e6, 6), ('Rp10 juta per bulan, penarikan 3,5%', 120e6, 3.5, 100e6, 3e6, 6),
       ('Rp20 juta per bulan', 240e6, 4, 100e6, 3e6, 6), ('Rp10 juta per bulan, dana awal Rp800 juta, setoran Rp16 juta', 120e6, 4, 800e6, 16e6, 6),
       ('Nilai bawaan kalkulator', 640e6, 4, 800e6, 16e6, 6)]
L['id'] = dict(P='/id/kalkulator-dana-pensiun.html', chk='6 Desember 2026', lang='id', sep=',', X=IDX, money=rp,
 head=['Contoh', 'Biaya hidup per tahun', 'Penarikan', 'Imbal hasil', 'Dana dibutuhkan', 'Tahun untuk mencapainya'],
 note='Empat contoh pertama: dana saat ini Rp100 juta dan setoran Rp3 juta per bulan (kecuali yang disebut lain). Dihitung dengan rumus kalkulator ini.',
 title='Kalkulator Dana Pensiun 2026 – Berapa yang Dibutuhkan? (JHT & JP BPJS)',
 desc='Hitung dana pensiun yang dibutuhkan dengan aturan 4% dan berapa tahun untuk mencapainya. Lengkap dengan iuran JHT 5,7%, JP 3%, usia pensiun 59 tahun dan contoh.',
 s_fig='Angka resmi BPJS Ketenagakerjaan dan BI (2026)',
 fig=table(['Hal', 'Angka', 'Artinya'], [
     ['Iuran Jaminan Hari Tua (JHT)', '5,7% dari upah', 'Perusahaan 3,7%, pekerja 2%. Dibayar sekaligus saat pensiun atau berhenti kerja.'],
     ['Iuran Jaminan Pensiun (JP)', '3% dari upah', 'Perusahaan 2%, pekerja 1%. Memberi uang pensiun bulanan.'],
     ['Usia pensiun JP', '59 tahun (2025–2027)', 'Naik 1 tahun setiap 3 tahun sampai 65 tahun. Menurut aturan itu, 60 tahun mulai 2028.'],
     ['Syarat pensiun bulanan JP', 'iuran minimal 15 tahun (180 bulan)', 'Jika kurang, iuran dikembalikan sekaligus beserta hasil pengembangannya.'],
     ['Manfaat JP bulanan 2026', 'minimum Rp411.400, maksimum Rp4.932.300', 'Disesuaikan setiap tahun.'],
     ['Klaim JHT', 'usia 56 tahun, atau 1 bulan setelah berhenti kerja', 'Termasuk mengundurkan diri dan PHK.'],
     ['BI-Rate', '6,00% (RDG 17–18 November 2026)', 'Suku bunga acuan Bank Indonesia. Memengaruhi bunga deposito dan pinjaman.']]),
 s_ex='Contoh perhitungan', s_how='Cara kerja kalkulator',
 how='''<p><b>Contoh dulu.</b> Anda ingin biaya hidup Rp10 juta per bulan, yaitu Rp120 juta per tahun. Dengan aturan 4%, dana yang dibutuhkan Rp120 juta ÷ 0,04 = <b>Rp3 miliar</b>. Dengan dana awal Rp100 juta, setoran Rp3 juta per bulan dan imbal hasil 6%, target tercapai dalam sekitar <b>27,4 tahun</b>.</p>
<ul><li><b>Aturan 4%</b> = patokan umum: tahun pertama Anda menarik 4% dari dana, lalu jumlah yang sama ditambah inflasi.</li>
<li><b>Dana dibutuhkan</b> = biaya hidup per tahun ÷ tingkat penarikan.</li>
<li><b>Bunga berbunga:</b> kalkulator menambah imbal hasil setiap bulan, lalu setoran Anda.</li>
<li><b>Masukkan kekurangan saja.</b> Jika JP BPJS sudah membayar sebagian, kurangi biaya hidup dengan manfaat itu.</li></ul>''',
 s_tip='Tips dan kesalahan umum',
 tips='''<ul><li><b>Kurangi dengan manfaat JP.</b> Setiap Rp1 juta per bulan dari JP = Rp12 juta per tahun = Rp300 juta lebih sedikit dana yang perlu Anda kumpulkan (pada 4%).</li>
<li><b>JHT bukan pensiun bulanan.</b> JHT dibayar sekaligus. Anda bisa menambahkannya ke “Dana saat ini” saat dihitung.</li>
<li><b>Pakai harga hari ini.</b> Kalkulator tidak menghitung inflasi, jadi gunakan imbal hasil setelah inflasi.</li>
<li><b>Coba imbal hasil lebih rendah.</b> 6% bukan janji. Coba 4% untuk melihat hasil yang lebih aman.</li>
<li><b>Siapkan biaya kesehatan.</b> Biaya berobat biasanya naik seiring usia.</li></ul>''',
 s_faq='Pertanyaan yang sering diajukan',
 faq=[('Berapa dana pensiun yang saya butuhkan?', 'Bagi biaya hidup per tahun dengan 4%. Rp10 juta per bulan (Rp120 juta per tahun) butuh Rp3 miliar. Rp20 juta per bulan butuh Rp6 miliar.'),
      ('Berapa iuran JHT dan JP BPJS Ketenagakerjaan?', 'JHT 5,7% dari upah (perusahaan 3,7%, pekerja 2%). JP 3% dari upah (perusahaan 2%, pekerja 1%). Jadi pekerja sendiri menanggung 3% dari upah untuk keduanya.'),
      ('Berapa usia pensiun di BPJS Ketenagakerjaan tahun 2026?', 'Untuk Jaminan Pensiun, 59 tahun pada 2025–2027. Usia ini naik 1 tahun setiap 3 tahun sampai 65 tahun, jadi 60 tahun mulai 2028. JHT dapat dicairkan pada usia 56 tahun.'),
      ('Berapa uang pensiun bulanan dari BPJS?', 'Manfaat JP bulanan tahun 2026 paling sedikit Rp411.400 dan paling banyak Rp4.932.300. Untuk menerimanya setiap bulan, iuran minimal 15 tahun.'),
      ('Kapan JHT bisa dicairkan?', 'Saat mencapai usia pensiun atau usia 56 tahun, cacat total tetap, atau meninggal dunia. Pekerja yang mengundurkan diri atau terkena PHK dapat mencairkannya setelah masa tunggu 1 bulan.'),
      ('Apa itu aturan 4%?', 'Patokan dari penelitian di Amerika Serikat: menarik 4% dana pada tahun pertama lalu menyesuaikan dengan inflasi biasanya cukup sekitar 30 tahun. Agar lebih aman, banyak orang memakai 3–3,5%.')],
 src='Sumber (dicek {chk}): <a href="https://www.bpjsketenagakerjaan.go.id/penerima-upah.html" rel="nofollow">BPJS Ketenagakerjaan – penerima upah (iuran dan manfaat JP 2026)</a>; <a href="https://www.bpjsketenagakerjaan.go.id/assets/uploads/peraturan/15122015_104556_PP%2046%20Tahun%202015.pdf" rel="nofollow">PP 46/2015 (JHT)</a>; <a href="https://www.bpjsketenagakerjaan.go.id/assets/uploads/peraturan/PP_Nomor_45_Tahun_2015_-_English.pdf" rel="nofollow">PP 45/2015 (JP)</a>; <a href="https://www.bpjsketenagakerjaan.go.id/artikel/18905/artikel-prosedur-klaim-jaminan-pensiun-(jp)-bpjs-ketenagakerjaan.bpjs" rel="nofollow">BPJS – usia pensiun JP</a>; <a href="https://jdih.kemnaker.go.id/asset/data_puu/2022PMNaker004.pdf" rel="nofollow">Permenaker 4/2022 (klaim JHT)</a>; <a href="https://www.bi.go.id/id/publikasi/ruang-media/news-release/Pages/sp_2825426.aspx" rel="nofollow">Bank Indonesia – BI-Rate November 2026</a>. Contoh dihitung dengan rumus kalkulator ini. Informasi umum, bukan saran keuangan.',
 by=[('Oleh', 'Kalkulator Hong Life'), ('Dicek', '{chk}'), ('Sumber', 'BPJS Ketenagakerjaan, Kemnaker, Bank Indonesia')],
 toc=['Kalkulator', 'Angka resmi 2026', 'Contoh', 'Cara kerja', 'Tips', 'Tanya jawab'], toct='Di halaman ini',
 sum='<b>Jawaban singkat:</b> bagi biaya hidup per tahun dengan 4%. Untuk <b>Rp10 juta per bulan</b> (Rp120 juta per tahun) Anda butuh sekitar <b>Rp3 miliar</b>. Iuran BPJS 2026: JHT 5,7% dan JP 3% dari upah; usia pensiun JP 59 tahun, manfaat JP bulanan Rp411.400–Rp4.932.300.')

# ------------------------------------------------------------------ Arabic (Saudi Arabia)
def sar(x): return f"{round(x):,}" + ' ر.س.'
ARX = [('5,000 ر.س. شهرياً', 60000, 4, 190000, 3800, 6), ('10,000 ر.س. شهرياً', 120000, 4, 190000, 3800, 6),
       ('القيم الافتراضية: 12,500 ر.س. شهرياً', 150000, 4, 190000, 3800, 6), ('سحب حذر 3.5%', 150000, 3.5, 190000, 3800, 6),
       ('5,000 ر.س. شهرياً بعائد 4%', 60000, 4, 190000, 3800, 4)]
L['ar'] = dict(P='/ar/retirement-savings-calculator.html', chk='6 ديسمبر 2026', lang='ar', sep='.', X=ARX, money=sar,
 head=['المثال', 'المصروف الإضافي سنوياً', 'نسبة السحب', 'العائد', 'المبلغ المطلوب', 'سنوات الوصول إليه'],
 note='كل الأمثلة: مدخرات حالية 190,000 ر.س. وادخار شهري 3,800 ر.س. محسوبة بمعادلة هذه الحاسبة.',
 title='حاسبة مدخرات التقاعد 2026 – كم أحتاج للتقاعد في السعودية؟',
 desc='احسب المبلغ الذي تحتاجه للتقاعد بقاعدة 4% وكم سنة تحتاج للوصول إليه، مع أرقام التأمينات الاجتماعية: سن 65، اشتراك 11%، معادلة المعاش وأمثلة.',
 s_fig='أرقام رسمية: نظام التأمينات الاجتماعية الجديد',
 fig=table(['البند', 'الرقم', 'ماذا يعني؟'], [
     ['سن التقاعد النظامية (للمشتركين الجدد)', '65 سنة', 'في النظام الجديد الساري من 3 يوليو 2024. يمكن التقاعد قبلها بحتى 10 سنوات عند 360 شهر اشتراك.'],
     ['اشتراك فرع المعاشات', '11% على الموظف + 11% على صاحب العمل (النسبة النهائية)', 'تبدأ من 9% لكل طرف وتزيد 0.5 نقطة كل سنة، وأول زيادة في 1 يوليو 2025.'],
     ['معادلة المعاش', '2.25% × متوسط الأجر × سنوات الاشتراك', 'المتوسط هو متوسط أعلى أجور 180 شهراً. لا يزيد المعاش على 100% من المتوسط.'],
     ['الحد الأدنى لمدة الاشتراك', '180 شهراً', 'أي 15 سنة اشتراك لاستحقاق معاش الشيخوخة.'],
     ['الحد الأدنى للمعاش', '2,000 ر.س. شهرياً؛ 4,000 ر.س. عند 480 شهر اشتراك', 'حسب المادة 17 من النظام.'],
     ['الحد الأعلى للأجر الخاضع للاشتراك', '45,000 ر.س. شهرياً', 'لا تُحسب الاشتراكات على ما فوقه.'],
     ['التضخم السنوي (أكتوبر 2026)', '1.7%', 'الهيئة العامة للإحصاء. الأسعار ترتفع، فاحسب بأسعار اليوم.'],
     ['معدل اتفاقيات إعادة الشراء (الريبو)', '4.50% (قرار 16 سبتمبر 2026)', 'سعر الفائدة الرئيسي للبنك المركزي السعودي.']]),
 s_ex='أمثلة محسوبة', s_how='كيف تعمل الحاسبة؟',
 how='''<p><b>مثال أولاً:</b> تحتاج 10,000 ر.س. شهرياً فوق معاشك، أي 120,000 ر.س. سنوياً. بقاعدة 4% تحتاج 120,000 ÷ 0.04 = <b>3,000,000 ر.س.</b> إذا كان لديك 190,000 ر.س. وتدّخر 3,800 ر.س. شهرياً بعائد 6%، تصل إليه في نحو <b>23 سنة</b>.</p>
<ul><li><b>قاعدة 4%</b>: قاعدة تقريبية. تسحب 4% من مدخراتك في السنة الأولى، ثم المبلغ نفسه تقريباً مع زيادة التضخم.</li>
<li><b>المبلغ المطلوب</b> = المصروف الإضافي السنوي ÷ نسبة السحب.</li>
<li><b>العائد المركّب</b>: تضيف الحاسبة العائد كل شهر ثم ادخارك الشهري.</li>
<li><b>أدخل ما لا يغطيه المعاش فقط.</b> مثال على معاش التأمينات: متوسط أجر 15,000 ر.س. × 2.25% × 30 سنة = 10,125 ر.س. شهرياً.</li></ul>''',
 s_tip='نصائح وأخطاء شائعة',
 tips='''<ul><li><b>اطرح معاش التأمينات أولاً.</b> كل 1,000 ر.س. شهرياً من المعاش = 12,000 ر.س. سنوياً = 300,000 ر.س. أقل تحتاج ادخارها (بنسبة 4%).</li>
<li><b>احسب بأسعار اليوم.</b> الحاسبة لا تضيف التضخم، فاستخدم عائداً بعد التضخم.</li>
<li><b>جرّب عائداً أقل.</b> 6% ليس وعداً. جرّب 4% لترى نتيجة أكثر حذراً.</li>
<li><b>سنوات الاشتراك مهمة.</b> كل سنة اشتراك إضافية ترفع المعاش بنسبة 2.25% من متوسط الأجر.</li>
<li><b>خطط للرعاية الصحية.</b> تكاليف العلاج ترتفع غالباً مع العمر.</li></ul>''',
 s_faq='الأسئلة الشائعة',
 faq=[('كم أحتاج من المال للتقاعد؟', 'اقسم مصروفك الإضافي السنوي على 4%. إذا احتجت 5,000 ر.س. شهرياً (60,000 سنوياً) فوق معاشك، فأنت تحتاج 1,500,000 ر.س. ولـ 10,000 ر.س. شهرياً تحتاج 3,000,000 ر.س.'),
      ('ما سن التقاعد في نظام التأمينات الاجتماعية الجديد؟', '65 سنة للمشتركين الجدد في النظام الساري من 3 يوليو 2024. ويمكن التقاعد المبكر قبلها بحتى 10 سنوات إذا بلغ الاشتراك 360 شهراً.'),
      ('كيف يُحسب معاش التقاعد في التأمينات؟', 'المعاش = 2.25% × متوسط أعلى أجور 180 شهراً × عدد سنوات الاشتراك، ولا يزيد على 100% من المتوسط. مثال: متوسط 15,000 ر.س. و30 سنة يعطي 10,125 ر.س. شهرياً.'),
      ('كم نسبة اشتراك التقاعد في التأمينات الاجتماعية؟', 'في النظام الجديد تصل إلى 11% على الموظف و11% على صاحب العمل. تبدأ من 9% لكل طرف وتزيد 0.5 نقطة كل سنة، وكانت أول زيادة في 1 يوليو 2025.'),
      ('ما الحد الأدنى لمعاش التقاعد؟', '2,000 ر.س. شهرياً، و4,000 ر.س. لمن لديه 480 شهر اشتراك. ويحتاج معاش الشيخوخة إلى 180 شهر اشتراك على الأقل.'),
      ('ما هي قاعدة 4%؟', 'قاعدة من دراسات أمريكية: سحب 4% من المدخرات في السنة الأولى ثم تعديلها حسب التضخم كفى غالباً نحو 30 سنة. للحذر يستخدم كثيرون 3–3.5%.')],
 src='المصادر (تم التحقق في {chk}): <a href="https://beta.gosi.gov.sa/new-system" rel="nofollow">التأمينات الاجتماعية – النظام الجديد</a>؛ <a href="https://awareness.gosi.gov.sa/businessJourney.html" rel="nofollow">التأمينات الاجتماعية – رحلة النظام الجديد</a>؛ <a href="https://stats.gov.sa/documents/20117/2435267/CPI-Oct+2026-AR.pdf/c0380e68-eb62-a5d4-644a-7c639c39ad56?t=1794389261621" rel="nofollow">الهيئة العامة للإحصاء – الرقم القياسي لأسعار المستهلك أكتوبر 2026</a>؛ <a href="https://www.sama.gov.sa/en-us/MediaCenter/News/Pages/news-1169.aspx" rel="nofollow">البنك المركزي السعودي – قرار الريبو</a>. الأمثلة محسوبة بمعادلة هذه الحاسبة. معلومات عامة وليست نصيحة مالية.',
 by=[('إعداد', 'حاسبات Hong Life'), ('تاريخ التحقق', '{chk}'), ('المصادر', 'التأمينات الاجتماعية، الهيئة العامة للإحصاء، البنك المركزي السعودي')],
 toc=['الحاسبة', 'أرقام التأمينات', 'أمثلة', 'طريقة الحساب', 'نصائح', 'أسئلة شائعة'], toct='في هذه الصفحة',
 sum='<b>باختصار:</b> اقسم ما تحتاجه سنوياً فوق معاشك على 4%. لـ <b>10,000 ر.س. شهرياً</b> (120,000 سنوياً) تحتاج نحو <b>3,000,000 ر.س.</b> في نظام التأمينات الجديد: سن التقاعد 65 للمشتركين الجدد، والاشتراك يصل إلى 11% + 11%، والمعاش = 2.25% × متوسط الأجر × سنوات الاشتراك.')


def page(cc):
    d = L[cc]; chk = d['chk']; M = d['money']
    rows = []
    for lab, E, w, S, m, r in d['X']:
        t, k = years(E, w, S, m, r)
        rows.append([lab, M(E), f'{w:g}%'.replace('.', d['sep']), f'{r:g}%', M(t), y1(k, d['sep'])])
    art = (f'<h2 id="fig">{d["s_fig"]}</h2>' + d['fig'] +
           f'<h2 id="ex">{d["s_ex"]}</h2><div id="examples">' + table(d['head'], rows) + f'</div><p class="note">{d["note"]}</p>'
           f'<h2 id="how">{d["s_how"]}</h2>' + d['how'] + f'<h2 id="tips">{d["s_tip"]}</h2>' + d['tips'] +
           f'<h2 id="faq" style="margin-top:22px">{d["s_faq"]}</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in d['faq']) +
           f'<p class="note">{d["src"].format(chk=chk)}</p>')
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[d['P']] = d['sum']
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(d['P'], d['title'], d['desc'], art, d['faq'])
    add_top(out, [(a, b.format(chk=chk)) for a, b in d['by']], list(zip(['form', 'fig', 'ex', 'how', 'tips', 'faq'], d['toc'])),
            d['toct'], ('#examples', d['lang']))
    print(out, rows)


if __name__ == '__main__':
    for cc in (sys.argv[1:] or L): page(cc)
