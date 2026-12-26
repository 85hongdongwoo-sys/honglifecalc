"""말레이시아(/my/) 나라 데이터 만들기 (2026-12-23) — 인도네시아 파일(id.json)의 키 구조를 틀로 쓰고 화면 글자는 모두 말레이시아 말레이어(Bahasa Melayu)로 새로 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_my.py
끝에서 (1) 키가 인도네시아 파일과 같은지, (2) 스페인어 글자가 그대로 남은 곳이 없는지 검사함."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ID = json.load(open(os.path.join(HERE, 'id.json'), encoding='utf-8'))
ES = json.load(open(os.path.join(HERE, 'es.json'), encoding='utf-8'))
M = lambda f: '/my/%s.html' % f  # noqa

# ------------------------------------------------------------------ 공식 기관 바로가기 (홈 주소만)
LHDN = ['LHDN – Lembaga Hasil Dalam Negeri', 'https://www.hasil.gov.my/']
KASTAM = ['Jabatan Kastam Diraja Malaysia (SST)', 'https://mysst.customs.gov.my/']
KWSP = ['KWSP', 'https://www.kwsp.gov.my/']
PERKESO = ['PERKESO', 'https://www.perkeso.gov.my/']
KESUMA = ['Kementerian Sumber Manusia', 'https://www.mohr.gov.my/']
JTK = ['Jabatan Tenaga Kerja Semenanjung', 'https://jtksm.mohr.gov.my/']
AGC = ['Undang-Undang Malaysia (AGC)', 'https://lom.agc.gov.my/']
MYGOV = ['Portal MyGOV Malaysia', 'https://www.malaysia.gov.my/']
BNM = ['Bank Negara Malaysia', 'https://www.bnm.gov.my/']
AKPK = ['AKPK', 'https://www.akpk.org.my/']
PIDM = ['PIDM – Perbadanan Insurans Deposit', 'https://www.pidm.gov.my/']
SC = ['Suruhanjaya Sekuriti Malaysia', 'https://www.sc.com.my/']
BURSA = ['Bursa Malaysia', 'https://www.bursamalaysia.com/']
KPKT = ['Kementerian Perumahan dan Kerajaan Tempatan', 'https://www.kpkt.gov.my/']
JPJ = ['JPJ – Jabatan Pengangkutan Jalan', 'https://www.jpj.gov.my/']
KPDN = ['KPDN – Kementerian Perdagangan Dalam Negeri', 'https://www.kpdn.gov.my/']
LP = ['Lembaga Peperiksaan, KPM', 'https://lp.moe.gov.my/']
KPM = ['Kementerian Pendidikan Malaysia', 'https://www.moe.gov.my/']
KKM = ['Kementerian Kesihatan Malaysia', 'https://www.moh.gov.my/']

D = {
    'cc': 'my', 'lang': 'ms-MY', 'country': 'Malaysia', 'flag': '🇲🇾', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'ms-MY',
    '_note': 'Bahasa Melayu (/my/). 만드는 스크립트: data/_make_my.py',
    'cat_dir': 'kategori', 'exam_dir': 'peperiksaan', 'notices_slug': 'makluman-terkini.html', 'faq_slug': 'soalan-lazim.html',
    # 말레이시아: 천 단위 쉼표(RM5,000), 소수점 마침표, 날짜 일/월
    'thousands_sep': ',', 'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'ai': '/en/ai/', 'stock': '/en/money/', 'sci': '/en/science/', 'tech': '/en/tech/', 'conv': '/en/convert/', 'math': '/en/math/',
                'car': '/en/', 'games': '/en/'},
    # 지시: 왓츠앱 → 페이스북 → 텔레그램 → X → 링크 복사
    'share': ['whatsapp', 'facebook', 'telegram', 'x', 'copy'],
    'visitors_api': None,
    'news': [],
    # 분야에 넣지 않는 페이지(페이지 자체는 그대로 둠):
    #  - 영어(en-MY) 쌍둥이 페이지: 말레이어 페이지가 따로 있음 (hreflang 로 이어져 있음)
    #  - 미국 기준 계산기: 근무 시간(미국 FLSA·캘리포니아 초과근무, 달러) — 말레이시아는 kalkulator-kerja-lebih-masa
    #  - 전기요금: 나라별 요금표에 말레이시아가 없고 말레이어 브라우저에서 미국 요금(달러)이 기본 — 말레이시아 값이 아님
    #  - 달러 예시로 된 중복 판: faedah-kompaun-2 / pinjaman-2 (링깃 판 kalkulator-faedah-kompaun / kalkulator-pinjaman 이 있음)
    'exclude': [M(f) for f in (
        '50-30-20-budget-calculator', 'compound-interest-calculator', 'debt-payoff-calculator', 'emergency-fund-calculator',
        'epf-contribution-calculator', 'fuel-cost-calculator', 'income-tax-calculator', 'inflation-calculator',
        'loan-amortization-calculator', 'minimum-wage-calculator', 'overtime-calculator', 'rent-vs-buy-calculator',
        'retirement-savings-calculator', 'road-tax-calculator', 'savings-goal-calculator', 'sst-calculator',
        'termination-benefits-calculator', 'kalkulator-jam-kerja', 'kalkulator-kos-elektrik', 'kalkulator-faedah-kompaun-2', 'kalkulator-pinjaman-2')] + ['/my/benefits/'],
    # 환율 쪽(penukar-mata-wang)은 본문이 말레이어인데 생성 단계의 언어 표시가 en-MY → ms, 남은 영어 틀 글자(관련 계산기 제목·꼬리말) → 말레이어 (최종 검토 6)
    'lang_fix': {'/my/penukar-mata-wang.html': 'ms'},
    'page_sub': {'/my/penukar-mata-wang.html': [["<h2 class=\"hl-rel-t\" id=\"hl-rel-t\">You may also like</h2>", "<h2 class=\"hl-rel-t\" id=\"hl-rel-t\">Anda mungkin juga suka</h2>"], ["<footer><a href=\"/my/\">All calculators</a> · <a href=\"/privacy.html\">Privacy</a>", "<footer><a href=\"/my/\">Semua kalkulator Malaysia</a> · <a href=\"/privacy.html\">Privasi</a>"], ["\">Contact</a><br>Estimates for information only – not financial advice.", "\">Hubungi</a><br>Anggaran untuk maklumat sahaja – bukan nasihat cukai, undang-undang atau kewangan."], ["Last reviewed: November 2026 · <a href=\"/about.html\">About</a> · <a href=\"/editorial-policy.html\">Editorial policy</a> · <a href=\"/report-error.html\">Report an error</a> · <a href=\"/terms.html\">Terms</a> · <a href=\"/contact.html\">Contact</a>", "Kali terakhir disemak: November 2026 · <a href=\"/about.html\">Tentang kami</a> · <a href=\"/editorial-policy.html\">Dasar editorial</a> · <a href=\"/report-error.html\">Laporkan kesilapan</a> · <a href=\"/terms.html\">Terma penggunaan</a> · <a href=\"/contact.html\">Hubungi kami</a>"]]},
    'medical_cats': ['health', 'baby'],
    'medical_note': 'Keputusan ini untuk makluman sahaja dan bukan nasihat perubatan. Sila rujuk doktor atau pegawai kesihatan.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'stock'],
    'legal_note': 'Keputusan ini anggaran untuk perancangan sahaja, bukan nasihat cukai, undang-undang atau pelaburan. Peraturan dan kadar boleh berubah — sentiasa semak sumber rasmi atau rujuk perunding cukai.',
}

# ------------------------------------------------------------------ 분야 넣기
D['rules'] = [
    ['/my/bantuan/', 'benefits'],
    ['/my/money/', 'money'], ['/my/home/', 'tools'],
    ['/my/health/', 'health'], ['/my/iq/', 'games'], ['/my/mbti/', 'games'], ['/my/zodiac/', 'games'], ['/my/saju/', 'games'],
    ['/my/math/', 'math'], ['/my/science/', 'sci'], ['/my/tech/', 'tech'], ['/my/convert/', 'conv'],
    ['/my/peperiksaan/', 'exam'],
]
D['example_prefixes'] = ['/my/iq/', '/my/mbti/', '/my/zodiac/', '/my/saju/']
OV = {
    'gw': ['kalkulator-gaji-minimum', 'kalkulator-kerja-lebih-masa', 'kalkulator-faedah-penamatan',
           'money/kalkulator-gaji-sesaat', 'money/kalkulator-pendapatan-tahunan', 'home/tukar-jam-perpuluhan'],
    'tax': ['kalkulator-cukai-pendapatan', 'kalkulator-sst'],
    'benefits': ['kalkulator-caruman-kwsp'],
    'estate': ['kalkulator-sewa-atau-beli', 'money/kalkulator-deposit-rumah', 'money/harga-per-kaki-persegi', 'money/kalkulator-bahagi-sewa',
               'money/kalkulator-sewa-prorata', 'home/kalkulator-kaki-persegi', 'home/kira-jubin-lantai'],
    'save': ['kalkulator-faedah-kompaun', 'kalkulator-dana-kecemasan', 'kalkulator-sasaran-simpanan', 'kalkulator-simpanan-persaraan',
             'kalkulator-inflasi', 'money/kalkulator-dana-persaraan', 'money/kalkulator-faedah-kompaun-harian', 'money/kalkulator-jutawan',
             'money/kalkulator-kadar-simpanan', 'money/kalkulator-peraturan-72', 'money/tukar-apr-ke-apy'],
    'money': ['kalkulator-pinjaman', 'kalkulator-bayar-hutang', 'kalkulator-bajet-50-30-20', 'money/kalkulator-bajet-bulanan',
              'money/kalkulator-bajet-kahwin', 'money/kalkulator-konsolidasi-hutang', 'money/kalkulator-penggunaan-kredit',
              'money/kalkulator-pinjaman-faedah-mudah', 'money/kalkulator-nilai-bersih'],
    'car': ['kalkulator-cukai-jalan', 'kalkulator-kos-bahan-api', 'home/kalkulator-kos-minyak', 'home/kira-penggunaan-minyak',
            'convert/tukar-mpg-ke-l-100km'],
    'tools': ['berapa-hari-lagi-krismas', 'kira-perkataan', 'kalkulator-bajet-percutian', 'kira-hari-antara-tarikh',
              'kira-umur', 'jam-randik-online', 'nama-korea-saya'],
    'exam': ['home/kalkulator-gred', 'home/kalkulator-gred-akhir', 'home/kalkulator-markah-ujian'],
    'stock': ['money/kalkulator-cagr', 'money/kalkulator-hasil-dividen', 'money/kalkulator-jika-saya-melabur', 'money/kalkulator-kadar-pulangan',
              'money/kalkulator-roi'],
    'health': ['kalkulator-bmi', 'kalkulator-jangka-hayat', 'kalkulator-ovulasi'],
    'baby': ['kira-tarikh-bersalin', 'health/bila-buat-ujian-kehamilan', 'health/carta-pertumbuhan-bayi', 'health/kalkulator-implantasi',
             'health/kalkulator-jenis-darah-anak', 'health/kalkulator-tarikh-persenyawaan', 'health/kenaikan-berat-semasa-hamil',
             'health/ramalan-tinggi-anak', 'health/susu-bayi-sehari', 'health/umur-bayi-pramatang'],
    'math': ['kalkulator-pecahan', 'kalkulator-peratus', 'kalkulator-punca-kuasa-dua', 'kalkulator-saintifik', 'kalkulator-online'],
    'games': ['ujian-iq-percuma', 'ujian-personaliti-mbti', 'keserasian-mbti', 'ujian-keserasian-kpop', 'kalkulator-saju-korea',
              'ramalan-2027-tahun-kambing', 'math/kalkulator-persentil-iq'],
}
D['overrides'] = {M(f): cid for cid, fs in OV.items() for f in fs}
D['overrides']['/my/bantuan/'] = 'benefits'
# 제목이 길거나 괄호가 닫히지 않아 카드 이름이 어색한 것
D['cards'] = {
    M('home/kalkulator-gred-akhir'): {'name': 'Kalkulator Gred Akhir'},
    M('home/kalkulator-gred'): {'name': 'Kalkulator Gred'},
    M('home/kalkulator-markah-ujian'): {'name': 'Kalkulator Markah Ujian'},
    M('kalkulator-online'): {'name': 'Kalkulator Online'},
}
D['label_names'] = {
    M('home/kalkulator-gred-akhir'): 'Kalkulator Gred Akhir',
    M('home/kalkulator-gred'): 'Kalkulator Gred',
    M('home/kalkulator-markah-ujian'): 'Kalkulator Markah Ujian',
    # 제목(h1)이 소문자·'Malaysia' 꼬리로 끝나 다른 카드와 모양이 달랐던 것, 괄호가 닫히지 않던 것
    M('kalkulator-caruman-kwsp'): 'Kalkulator Caruman KWSP',
    M('kalkulator-faedah-penamatan'): 'Kalkulator Faedah Penamatan',
    M('kalkulator-gaji-minimum'): 'Kalkulator Gaji Minimum',
    M('kalkulator-kerja-lebih-masa'): 'Kalkulator Kerja Lebih Masa',
    M('kalkulator-sst'): 'Kalkulator SST',
    M('math/kalkulator-nilai-mutlak'): 'Kalkulator Nilai Mutlak',
    M('money/kalkulator-kadar-pulangan'): 'Kalkulator Kadar Pulangan',
    M('health/carta-pertumbuhan-bayi'): 'Carta Pertumbuhan Bayi WHO',
}

D['folds_default'] = [['Sumber rasmi', [LHDN, AGC]], ['Kewangan', [BNM, AKPK]], ['Keselamatan sosial', [KWSP, PERKESO]]]


def cat(cid, slug, name, icon, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': icon, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


D['categories'] = [
    cat('gw', 'gaji-dan-pekerjaan', 'Gaji & pekerjaan', 'ic-gw.svg', 'local',
        'Gaji minimum, kerja lebih masa, faedah penamatan dan pendapatan tahunan mengikut peraturan 2026.',
        'Kalkulator untuk pekerja di Malaysia: gaji minimum bulanan, harian dan sejam, bayaran kerja lebih masa pada kadar 1.5, 2 dan 3 kali ganda mengikut Akta Kerja 1955, faedah penamatan 10, 15 atau 20 hari setahun, serta pendapatan tahunan dan gaji sesaat.',
        'gaji minimum, OT',
        [['Gaji minimum', 'gaji-minimum'], ['Kerja lebih masa', 'lebih-masa|jam-perpuluhan'], ['Faedah penamatan', 'penamatan'],
         ['Pendapatan', 'pendapatan|gaji-sesaat']], [],
        [['Undang-undang kerja', [KESUMA, JTK]], ['Akta', [AGC]], ['Keselamatan sosial', [PERKESO]]]),
    cat('tax', 'cukai-pendapatan-dan-sst', 'Cukai & SST', 'ic-tax.svg', 'local',
        'Cukai pendapatan dan gaji bersih (PCB, KWSP, PERKESO), serta cukai jualan dan perkhidmatan (SST).',
        'Kalkulator cukai mengikut kadar 2026: cukai pendapatan individu pemastautin dengan pelepasan utama dan rebat, gaji bersih selepas PCB, KWSP dan PERKESO, serta SST — cukai jualan 5% atau 10% dan cukai perkhidmatan 6% atau 8%, sama ada ditambah pada harga atau dikeluarkan daripada harga yang sudah termasuk cukai.',
        'cukai pendapatan, SST',
        [['Cukai pendapatan', 'cukai-pendapatan'], ['SST', 'sst']], [],
        [['Cukai pendapatan', [LHDN]], ['SST', [KASTAM]], ['Akta', [AGC]]]),
    cat('benefits', 'kwsp-dan-bantuan', 'KWSP & bantuan', 'ic-benefit.svg', 'local',
        'Caruman KWSP pekerja dan majikan, serta panduan bantuan kerajaan 2026.',
        'Kalkulator dan panduan keselamatan sosial: caruman KWSP bulanan pekerja (11%) dan majikan (12% atau 13%), serta senarai bantuan kerajaan utama — siapa layak dan di mana memohon. Sentiasa semak syarat terkini di laman rasmi.',
        'KWSP, bantuan',
        [['KWSP', 'kwsp'], ['Bantuan kerajaan', 'bantuan']], [],
        [['Simpanan persaraan', [KWSP]], ['Keselamatan sosial', [PERKESO]], ['Bantuan', [MYGOV]]]),
    cat('estate', 'rumah-dan-sewa', 'Rumah & sewa', 'ic-estate.svg', 'local',
        'Sewa atau beli rumah, deposit rumah, harga per kaki persegi, bahagi sewa dan sewa prorata.',
        'Kalkulator untuk membeli dan menyewa rumah: perbandingan sewa atau beli dengan ansuran, duti setem dan OPR, deposit rumah dan nisbah LTV, harga per kaki persegi dan meter persegi, bahagi sewa ikut saiz bilik atau gaji, sewa prorata ikut hari, serta keluasan lantai dan jubin.',
        'sewa, deposit rumah',
        [['Beli rumah', 'sewa-atau-beli|deposit'], ['Sewa', 'sewa'], ['Keluasan & harga', 'kaki-persegi|jubin']], [],
        [['Perumahan', [KPKT]], ['Pinjaman', [BNM]], ['Akta', [AGC]]]),
    cat('save', 'simpanan-dan-persaraan', 'Simpanan & persaraan', 'ic-save.svg', 'local',
        'Faedah kompaun, dana kecemasan, sasaran simpanan, inflasi dan simpanan persaraan.',
        'Kalkulator untuk menyimpan: faedah kompaun bulanan dan harian, peraturan 72, sasaran simpanan, dana kecemasan, kadar simpanan, inflasi dan kuasa beli, serta berapa banyak yang diperlukan untuk bersara.',
        'faedah kompaun, persaraan',
        [['Faedah & kompaun', 'faedah|peraturan-72|apr'], ['Sasaran & kecemasan', 'sasaran|kecemasan|jutawan|kadar-simpanan'],
         ['Persaraan', 'persaraan'], ['Inflasi', 'inflasi']], [],
        [['Simpanan', [PIDM, BNM]], ['Persaraan', [KWSP]], ['Kewangan', [AKPK]]]),
    cat('money', 'pinjaman-dan-bajet', 'Pinjaman & bajet', 'ic-money.svg', 'local',
        'Ansuran pinjaman, faedah rata, bayar hutang, konsolidasi hutang, bajet 50/30/20 dan bajet kahwin.',
        'Kalkulator untuk mengurus hutang dan perbelanjaan: ansuran pinjaman bulanan dan jadual bayaran balik, pinjaman faedah rata, berapa lama hutang selesai, jimat daripada konsolidasi hutang, penggunaan kad kredit, bajet 50/30/20 dan bajet bulanan, bajet kahwin serta nilai bersih.',
        'pinjaman, hutang, bajet',
        [['Pinjaman', 'pinjaman'], ['Hutang & kredit', 'hutang|kredit'], ['Bajet', 'bajet'], ['Nilai bersih', 'nilai-bersih']], [],
        [['Pinjaman', [BNM]], ['Urus hutang', [AKPK]], ['Pengguna', [KPDN]]]),
    cat('car', 'kereta-dan-minyak', 'Kereta & minyak', 'ic-car.svg', 'local',
        'Cukai jalan kereta ikut cc, kos minyak perjalanan dan penggunaan minyak km/L.',
        'Kalkulator untuk pemilik kenderaan: cukai jalan JPJ bagi kereta persendirian ikut kapasiti enjin di Semenanjung dan Sabah atau Sarawak, kos minyak sekali jalan dan kos seorang, penggunaan minyak dalam km/L dan L/100 km, serta tukar MPG.',
        'cukai jalan, minyak',
        [['Cukai jalan', 'cukai-jalan'], ['Kos minyak', 'bahan-api|kos-minyak'], ['Penggunaan minyak', 'penggunaan-minyak|mpg']], [],
        [['Kenderaan', [JPJ]], ['Harga minyak', [KPDN]], ['Akta', [AGC]]]),
    cat('tools', 'alat-harian', 'Alat harian', 'ic-tools.svg', 'local',
        'Beza tarikh, umur, kira perkataan, bajet percutian, dapur, harga seunit dan haiwan peliharaan.',
        'Alat praktikal untuk kegunaan harian: beza hari antara tarikh dan umur tepat, kira detik ke Krismas, jam randik, kira perkataan, bajet percutian, resepi dan sukatan dapur, harga seunit, serta umur kucing dan anjing.',
        'tarikh, umur, resepi',
        [['Tarikh & masa', 'tarikh|umur|krismas|randik|masa|hari-bersama'],
         ['Belanja', 'harga-seunit|langganan|pizza|percutian'], ['Dapur', 'resepi|loyang|kopi|telur|beras|cawan|ayam-belanda'],
         ['Haiwan peliharaan', 'anjing|kucing'], ['Teks & bacaan', 'perkataan|ucapan|menaip|membaca|nama-korea']], [],
        [['Pengguna', [KPDN]], ['Kerajaan', [MYGOV]], ['Undang-undang', [AGC]]]),
    cat('exam', 'peperiksaan-dan-gred', 'Peperiksaan & gred', 'ic-exam.svg', 'local',
        'Kalkulator gred, markah peperiksaan akhir dan markah ujian. Semakan SPM sedang disediakan.',
        'Kalkulator untuk pelajar: purata berwajaran dan gred huruf, markah yang diperlukan dalam peperiksaan akhir untuk mencapai gred sasaran, serta peratus markah ujian daripada bilangan jawapan salah. Semakan peperiksaan awam seperti SPM sedang kami sediakan.',
        'gred, markah, SPM',
        [['Gred', 'gred'], ['Markah ujian', 'markah']], [],
        [['Peperiksaan awam', [LP]], ['Pendidikan', [KPM]], ['Kerajaan', [MYGOV]]], exam=True),
    cat('stock', 'saham-dan-pelaburan', 'Saham & pelaburan', 'ic-stock.svg', 'common',
        'CAGR, hasil dividen, pulangan pelaburan (ROI) dan “jika saya melabur dulu”.',
        'Kalkulator pelaburan: kadar pertumbuhan tahunan kompaun (CAGR), hasil dividen dan nisbah pembayaran, kadar pulangan dengan simpanan dan pengeluaran, ROI tahunan, serta nilai hari ini jika anda melabur dahulu. Nilai pelaburan boleh naik dan turun; prestasi lalu tidak menjamin hasil masa depan.',
        'dividen, CAGR, ROI',
        [['Dividen', 'dividen'], ['Pulangan', 'cagr|roi|pulangan|melabur']], [],
        [['Pasaran modal', [SC, BURSA]], ['Cukai', [LHDN]]]),
    cat('health', 'kesihatan', 'Kesihatan', 'ic-health.svg', 'common',
        'BMI, kalori, lemak badan, senaman, tidur dan kitaran haid.',
        'Kalkulator kesihatan dan kecergasan: BMI (termasuk had WHO Asia-Pasifik) dan berat ideal, keperluan kalori dan protein, lemak badan, pace larian, kadar jantung, tidur, kitaran haid dan ovulasi, serta berhenti merokok. Keputusan hanya anggaran dan tidak menggantikan nasihat doktor.',
        'BMI, kalori',
        [['Berat & pemakanan', 'bmi|berat|kalori|bmr|tdee|makro|protein|lemak|jisim|karbohidrat|minum-air|pinggang|rangka|bentuk'],
         ['Senaman', '1rm|rep|pace|larian|langkah|treadmill|jantung|mendaki|tindak-balas'], ['Tidur', 'tidur'],
         ['Haid & ovulasi', 'haid|ovulasi|luteal|pil-perancang'], ['Rokok & alkohol', 'rokok|merokok|alkohol|kafein'],
         ['Lain-lain', 'jangka-hayat|tekanan-darah|sunscreen']], [],
        [['Kesihatan', [KKM]]]),
    cat('baby', 'kehamilan-dan-anak', 'Kehamilan & anak', 'ic-baby.svg', 'common',
        'Tarikh bersalin, bila buat ujian kehamilan, kenaikan berat semasa hamil dan tumbesaran anak.',
        'Kalkulator kehamilan dan anak: tarikh jangkaan bersalin (EDD) dan usia kandungan, tarikh persenyawaan dan implantasi, bila boleh buat ujian kehamilan, kenaikan berat badan semasa hamil, susu bayi sehari, carta pertumbuhan bayi, umur bayi pramatang, ramalan tinggi dan jenis darah anak. Keputusan hanya anggaran dan tidak menggantikan pemeriksaan doktor.',
        'tarikh bersalin, bayi',
        [['Kehamilan', 'bersalin|hamil|kehamilan|persenyawaan|implantasi'], ['Bayi & anak', 'bayi|anak|pramatang']], [],
        [['Kesihatan', [KKM]]]),
    cat('math', 'matematik', 'Matematik', 'ic-math.svg', 'common',
        'Peratus, pecahan, geometri, persamaan, statistik dan kalkulator saintifik.',
        'Kalkulator matematik dan statistik dengan langkah pengiraan: peratus dan perbezaan peratus, pecahan, luas dan isi padu bentuk, persamaan dan matriks, kebarangkalian, purata, sisihan piawai, serta kalkulator saintifik.',
        'peratus, pecahan',
        [['Peratus', 'peratus'], ['Geometri', 'luas|isi-padu|isipadu|perimeter|segi|bulatan|pithagoras|trapezium|sfera|kon|silinder|kecerunan|sudut|trigonometri|sinus|darjah'],
         ['Algebra', 'persamaan|matriks|penentu|songsang|logaritma|eksponen|punca|faktorial|pecahan|modulo|nilai-mutlak|bentuk-piawai|fstb|perdana'],
         ['Statistik & kebarangkalian', 'purata|sisihan|statistik|persentil|kebarangkalian|dadu|syiling|rawak|regresi|skor-z|monty|loteri']], []),
    cat('sci', 'sains', 'Sains', 'ic-sci.svg', 'common',
        'Hukum Ohm, gas unggul, daya, tenaga, ketumpatan, kemolaran dan suhu.',
        'Kalkulator fizik dan kimia dengan formula yang ditunjukkan.',
        'hukum Ohm, ketumpatan'),
    cat('tech', 'teknologi', 'Teknologi', 'ic-tech.svg', 'common',
        'Tukar unit bait dan penjana kata laluan rawak.',
        'Alat teknologi: tukar KB, MB, GB dan TB (juga KiB dan MiB) serta penjana kata laluan yang kuat.',
        'bait, kata laluan'),
    cat('conv', 'penukar-unit', 'Penukar unit', 'ic-conv.svg', 'common',
        'Panjang, berat, luas tanah, juta-bilion-trilion, saiz baju, kasut dan skrin.',
        'Penukar unit untuk kegunaan harian: panjang, berat, isi padu, ekar ke hektar, juta ke bilion dan trilion, inci ke cm, saiz baju, kasut, cincin, tilam, kertas dan skrin TV.',
        'inci ke cm, ekar',
        [['Unit', 'unit|gelen|paun|kaki|inci|sudut|kuasa-kuda|cawan|mg-ke|celsius|gula|kolesterol'], ['Saiz', 'saiz'],
         ['Skrin & gambar', 'skrin|tv|resolusi|piksel|nisbah-aspek'], ['Nombor', 'juta|bilion'], ['Masa & tarikh', 'masa|zon|hari|lompat']], []),
    cat('games', 'ujian-dan-hiburan', 'Ujian & hiburan', 'ic-games.svg', 'common',
        'Ujian IQ, ujian MBTI, keserasian MBTI dan K-pop, saju Korea dan ramalan 2027.',
        'Ujian dan hiburan yang terus berjalan dalam pelayar: ujian IQ 120 soalan, ujian personaliti MBTI 16 jenis, carta keserasian MBTI, keserasian K-pop, saju Korea dan ramalan tahun kambing 2027. Keputusannya untuk hiburan.',
        'ujian IQ, MBTI',
        [['IQ', 'iq'], ['MBTI', 'mbti'], ['Saju & ramalan', 'saju|ramalan'], ['K-pop', 'kpop']], []),
    cat('ai', 'ai-dan-perniagaan', 'AI & perniagaan', 'ic-ai.svg', 'common',
        'Kos alat kecerdasan buatan dan pengiraan untuk perniagaan.',
        'Kalkulator tentang kos kecerdasan buatan (AI) dan pengiraan untuk perniagaan.',
        'kos AI'),
]

# ------------------------------------------------------------------ 첫 화면 묶음
D['seasons'] = [
    {'months': [11, 12, 1], 'title': 'Hujung tahun · cuti sekolah dan pelepasan cukai', 'sd': 'Paling banyak disemak sekarang',
     'items': [M('kalkulator-cukai-pendapatan'), M('kalkulator-bajet-percutian'), M('berapa-hari-lagi-krismas'), M('kalkulator-kos-bahan-api')]},
    {'months': [2, 3, 4], 'title': 'Musim e-Filing LHDN · Ramadan dan Hari Raya', 'sd': 'Paling banyak disemak sekarang',
     'items': [M('kalkulator-cukai-pendapatan'), M('kalkulator-caruman-kwsp'), M('kalkulator-kos-bahan-api'), M('kalkulator-bajet-percutian')]},
    {'months': [5, 6, 7, 8, 9, 10], 'title': 'Pertengahan tahun · simpanan, rumah dan peperiksaan', 'sd': 'Paling banyak disemak sekarang',
     'items': [M('kalkulator-sasaran-simpanan'), M('kalkulator-sewa-atau-beli'), M('home/kalkulator-gred-akhir'), M('kalkulator-cukai-jalan')]},
]
D['pick'] = {'title': 'Cukai pendapatan & gaji bersih 2026',
             'text': 'Masukkan gaji kasar bulanan anda dan lihat cukai setahun, PCB, caruman KWSP dan PERKESO, serta gaji bersih — sebelum tahun taksiran ditutup.',
             'href': M('kalkulator-cukai-pendapatan'), 'sec': 'Pilihan minggu ini', 'sd': 'Yang kami syorkan dahulu', 'omr_title': 'Gaji bersih anda'}
D['topics'] = [
    {'name': 'Gaji & cukai', 'icon': 'ic-gw.svg', 'items': [M('kalkulator-cukai-pendapatan'), M('kalkulator-gaji-minimum'), M('kalkulator-kerja-lebih-masa'), M('kalkulator-caruman-kwsp')]},
    {'name': 'KWSP & persaraan', 'icon': 'ic-benefit.svg', 'items': [M('kalkulator-caruman-kwsp'), M('kalkulator-simpanan-persaraan'), M('money/kalkulator-dana-persaraan'), '/my/bantuan/']},
    {'name': 'Beli rumah', 'icon': 'ic-estate.svg', 'items': [M('kalkulator-sewa-atau-beli'), M('money/kalkulator-deposit-rumah'), M('money/harga-per-kaki-persegi'), M('kalkulator-pinjaman')]},
    {'name': 'Kereta', 'icon': 'ic-car.svg', 'items': [M('kalkulator-cukai-jalan'), M('kalkulator-kos-bahan-api'), M('home/kira-penggunaan-minyak'), M('home/kalkulator-kos-minyak')]},
    {'name': 'Hutang & bajet', 'icon': 'ic-money.svg', 'items': [M('kalkulator-bayar-hutang'), M('kalkulator-bajet-50-30-20'), M('money/kalkulator-konsolidasi-hutang'), M('money/kalkulator-bajet-kahwin')]},
    {'name': 'Sekolah & peperiksaan', 'icon': 'ic-exam.svg', 'items': [M('home/kalkulator-gred'), M('home/kalkulator-gred-akhir'), M('home/kalkulator-markah-ujian'), M('math/purata-berwajaran')]},
]
D['flows'] = [
    {'title': 'Faham gaji anda', 'items': [M('kalkulator-cukai-pendapatan'), M('kalkulator-caruman-kwsp'), M('kalkulator-kerja-lebih-masa'), M('kalkulator-gaji-minimum')]},
    {'title': 'Berhenti atau diberhentikan', 'items': [M('kalkulator-faedah-penamatan'), M('kalkulator-dana-kecemasan'), M('kalkulator-bajet-50-30-20'), '/my/bantuan/']},
    {'title': 'Cukai & SST', 'items': [M('kalkulator-sst'), M('kalkulator-cukai-pendapatan')]},
    {'title': 'Membeli rumah', 'items': [M('money/kalkulator-deposit-rumah'), M('kalkulator-sewa-atau-beli'), M('kalkulator-pinjaman'), M('money/harga-per-kaki-persegi')]},
    {'title': 'Menyewa rumah', 'items': [M('money/kalkulator-bahagi-sewa'), M('money/kalkulator-sewa-prorata'), M('home/kalkulator-kaki-persegi')]},
    {'title': 'Memiliki kereta', 'items': [M('kalkulator-cukai-jalan'), M('kalkulator-kos-bahan-api'), M('home/kira-penggunaan-minyak'), M('convert/tukar-mpg-ke-l-100km')]},
    {'title': 'Menyimpan', 'items': [M('kalkulator-bajet-50-30-20'), M('kalkulator-dana-kecemasan'), M('kalkulator-sasaran-simpanan'), M('kalkulator-faedah-kompaun')]},
    {'title': 'Persaraan', 'items': [M('kalkulator-simpanan-persaraan'), M('money/kalkulator-dana-persaraan'), M('kalkulator-caruman-kwsp'), M('kalkulator-inflasi')]},
    {'title': 'Pelaburan', 'items': [M('money/kalkulator-hasil-dividen'), M('money/kalkulator-cagr'), M('money/kalkulator-kadar-pulangan'), M('money/kalkulator-jika-saya-melabur')]},
    {'title': 'Selesaikan hutang', 'items': [M('kalkulator-pinjaman'), M('kalkulator-bayar-hutang'), M('money/kalkulator-konsolidasi-hutang'), M('money/kalkulator-penggunaan-kredit')]},
    {'title': 'Markah & gred', 'items': [M('home/kalkulator-markah-ujian'), M('home/kalkulator-gred'), M('home/kalkulator-gred-akhir')]},
]

# ------------------------------------------------------------------ 화면 글자
S = {
    'all': 'Semua', 'all_title': 'Semua kategori', 'more': 'Lagi', 'close': 'Tutup', 'home': 'Laman utama',
    'search_ph': 'Cari kalkulator', 'search_main_ph': 'Cth: cukai, KWSP', 'search_cat_ph': 'Cari: {ex}', 'search_btn': 'Cari',
    'see_subcats': 'Subkategori', 'no_result': 'Tiada hasil dalam kategori ini.',
    'main_h1_html': '<em>Kalkulator</em> untuk Malaysia',
    'main_lead': 'Cukai pendapatan, KWSP, cukai jalan, SST dan pinjaman rumah — percuma, tanpa perlu mendaftar, boleh guna di telefon.',
    'cnt_calcs': 'kalkulator', 'cnt_exams': 'peperiksaan dengan skema jawapan', 'cnt_year': 'kadar baharu sebaik diumumkan',
    'mo_aria': 'Cara ia berfungsi', 'mo_steps': ['Langkah 1', 'Langkah 2', 'Langkah 3'],
    'mo_t1': 'Masukkan maklumat anda.', 'mo_f1a': 'Gaji bulanan (RM)', 'mo_f1a_v': 5000, 'mo_f1b': 'Tahun taksiran',
    'mo_t2': 'Lihat keputusan serta-merta.', 'mo_f2': 'Setiap baris pengiraan ditunjukkan',
    'mo_t3': 'Simpan, bandingkan dan pasang sebagai aplikasi.',
    'mo_f3a': '⤓ Aplikasi kategori', 'mo_f3a_v': 'Boleh guna di luar talian', 'mo_f3b': '☆ Disimpan', 'mo_f3b_v': 'Kekal dalam peranti ini',
    'sec_new': 'Baru dikemas kini', 'sec_new_sd': 'Kalkulator yang terakhir kami semak',
    'sec_top': 'Paling banyak digunakan', 'sec_top_sd': 'Percuma dan tanpa perlu mendaftar.',
    'sec_topic': 'Ikut topik', 'sec_topic_sd': 'Pilih apa yang anda mahu kira sekarang',
    'sec_cat': 'Ikut kategori', 'sec_cat_sd': 'Semua kategori untuk Malaysia',
    'sec_about': 'Tentang Hong Life Calculators',
    'about': 'Kalkulator yang dibina berdasarkan peraturan dan kadar rasmi Malaysia — akta dan peraturan kerajaan, LHDN, KWSP, PERKESO dan JPJ. Pengiraan berjalan dalam peranti anda dan tidak perlu mendaftar.',
    'sec_share': 'Simpan & kongsi', 'share_lead': 'Simpan supaya mudah dijumpai semula, atau hantar kepada orang yang memerlukannya.',
    'pick_tag': 'Pilihan', 'pick_btn': 'Kira sekarang →', 'use_now': 'Buka →', 'use_now_btn': 'Guna sekarang',
    'app_btn': '⤓ Pasang aplikasi', 'fav_btn': '☆ Simpan', 'fav_on': '★ Disimpan', 'share_btn': '↗ Kongsi',
    'copied': 'Pautan disalin', 'insta_tip': 'Pautan disalin — tampal di Instagram (story atau bio).',
    'share_names': {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'telegram': 'Telegram', 'instagram': 'Instagram',
                    'email': 'E-mel', 'sms': 'SMS', 'fav': '☆ Simpan', 'copy': 'Salin pautan'},
    'chips_card': ['Percuma', 'Tanpa daftar'], 'chip_top': 'Popular',
    'uses_default': ['Kira pantas dari telefon', 'Simpan dan bandingkan kemudian'],
    'sub_default': 'Masukkan maklumat anda dan lihat keputusan serta-merta.',
    'cat_n': 'kalkulator', 'cat_year': 'kadar baharu sebaik diumumkan', 'cat_zero': 'pendaftaran',
    'cat_steps': ['Masukkan maklumat anda', 'Lihat keputusan serta-merta', 'Pasang aplikasi kategori dan guna di luar talian'],
    'sub_type': 'Jenis', 'sub_ex': 'Contoh',
    'tab_all': 'Semua', 'tab_calc': 'Kalkulator', 'tab_ex': 'Jadual & panduan',
    'sort_top': 'Paling popular', 'sort_new': 'Terkini', 'sort_az': 'A–Z',
    'saved_h': '⭐ Kalkulator disimpan', 'saved_empty': 'Ketik ☆ Simpan pada mana-mana kalkulator dan ia akan muncul di sini.',
    'saved_note': 'Hanya disimpan dalam peranti ini.',
    'other_cats': 'Kategori lain', 'about_cat': 'Tentang kategori ini',
    'en_more': '{n} kalkulator lagi untuk topik ini dalam bahasa Inggeris →',
    'en_only': 'Belum ada kalkulator dalam bahasa Melayu bagi kategori ini. Anda boleh guna versi bahasa Inggeris:',
    'crumb_cat': 'Kategori', 'meta_cat': 'Kategori', 'meta_where': 'Boleh guna di', 'meta_where_v': 'web · Android · iPhone · komputer',
    'meta_price': 'Harga', 'meta_price_v': 'percuma · tanpa daftar',
    'chip_updated': 'Dikemas kini {y}', 'chip_offline': 'Boleh guna di luar talian',
    'how_h': 'Cara guna · 3 langkah', 'step_lbl': 'LANGKAH {n}', 'step1': 'Isi: {fields}', 'step1_default': 'Masukkan maklumat anda',
    'step2': 'Lihat keputusan serta-merta, baris demi baris', 'step3': 'Simpan atau kongsi',
    'flow_now': '(di sini)', 'flow_h': 'Langkah seterusnya',
    'inst_h': 'Pasang sebagai aplikasi', 'inst_tabs': ['Android', 'iPhone', 'Komputer'],
    'inst_android': ['Ketik ⤓ Pasang aplikasi (atau dalam Chrome: menu ⋮ → Pasang apl)', 'Sahkan “Pasang”', 'Ikon “{cat}” muncul di skrin utama'],
    'inst_iphone': ['Buka halaman ini dalam Safari', 'Ketik Kongsi (□↑)', 'Pilih “Tambah ke Skrin Utama”'],
    'inst_pc': ['Dalam Chrome atau Edge, klik ikon pasang di bar alamat', 'Atau menu → Pasang apl', 'Buka dari menu Mula atau Dock'],
    'app_note': 'Aplikasi ini menghimpunkan kalkulator “{cat}” dan masih boleh dibuka tanpa internet selepas lawatan pertama.',
    'similar_h': 'Kalkulator serupa',
    'vis': ['Sekarang', 'Hari ini', 'Semalam'], 'pop_tab': 'Popular', 'new_tab': 'Terkini',
    'news_tabs': {'news': 'Berita', 'dates': 'Tarikh peperiksaan', 'notices': 'Makluman'},
    'g12_notice': 'Makluman terkini', 'g12_notice_s': 'yang baharu', 'g12_faq': 'Soalan lazim', 'g12_faq_s': 'jawapan ringkas',
    'g12_req': 'Minta kalkulator', 'g12_req_s': 'hantar cadangan',
    'see_all': 'Lihat semua →', 'en_lbl': 'bahasa Inggeris', 'page_n': 'Halaman {n}',
    'notices_h1': 'Makluman terkini', 'notices_lead': 'Halaman yang terakhir kami semak, berserta tarikh semakannya.',
    'faq_h1': 'Soalan lazim', 'faq_lead': 'Jawapan ringkas tentang cara kalkulator ini berfungsi.',
    'faq': [
        ['Adakah kalkulator ini percuma?', 'Ya. Semua kalkulator percuma dan boleh digunakan tanpa perlu mendaftar.'],
        ['Adakah angka yang saya masukkan dihantar ke mana-mana?', 'Tidak. Pengiraan berjalan terus dalam pelayar anda.'],
        ['Dari mana datangnya peraturan dan kadar?', 'Daripada sumber rasmi yang dinyatakan pada setiap halaman — contohnya LHDN, KWSP, PERKESO, JPJ, Jabatan Kastam Diraja Malaysia dan undang-undang Malaysia.'],
        ['Bolehkah keputusannya digunakan sebagai angka rasmi?', 'Tidak. Keputusannya anggaran untuk perancangan, bukan nasihat cukai, undang-undang atau pelaburan. Sentiasa semak dengan agensi berkaitan, jabatan sumber manusia atau perunding cukai.'],
        ['Bagaimana cara menyimpan kalkulator?', 'Ketik ☆ Simpan. Kalkulator itu akan muncul dalam “Kalkulator disimpan” pada peranti ini.'],
        ['Saya jumpa kesilapan. Bagaimana hendak melaporkannya?', 'Melalui pautan “Laporkan kesilapan” di bahagian bawah setiap halaman. Kami akan membetulkannya secepat mungkin.'],
    ],
    'req_url': '/report-error.html',
    'share_text': 'Cuba kalkulator ini:',
}
assert set(S) == set(ID['s']), (set(S) ^ set(ID['s']))
D['s'] = S

# ------------------------------------------------------------------ 시험 글자
E = {
    'home_h1_html': 'Peperiksaan <b>& kalkulator gred</b>',
    'home_lead': 'Semakan jawapan peperiksaan awam seperti SPM sedang kami sediakan. Sementara itu, kira gred, markah peperiksaan akhir dan markah ujian anda di sini.',
    'search_ph': 'Cari peperiksaan: SPM…',
    'rows': [['Peperiksaan awam', 'group:outro,vestibular,servidor,policia,militar,professor,licenca'], ['Pintasan', 'links']],
    'subjects': [],
    'links': [['Kalkulator gred', M('home/kalkulator-gred')], ['Markah peperiksaan akhir', M('home/kalkulator-gred-akhir')],
              ['Markah ujian', M('home/kalkulator-markah-ujian')], ['Purata berwajaran', M('math/purata-berwajaran')]],
    'result_link': '',
    'groups': {'outro': 'Peperiksaan awam', 'vestibular': 'Peperiksaan awam', 'servidor': 'Peperiksaan awam', 'policia': 'Peperiksaan awam',
               'militar': 'Peperiksaan awam', 'professor': 'Peperiksaan awam', 'licenca': 'Peperiksaan awam'},
    'tabs': ['Peperiksaan awam', 'Semua'],
    'tabs_all': 'Semua',
    'names': {'spm': 'SPM (Sijil Pelajaran Malaysia)'},
    'orgs': {'spm': 'Lembaga Peperiksaan, KPM'},
    'notes': {},
    'k_nof': '{n} daripada {o}',
    'map_video_q': 'jawapan {exam} {year} soalan {q}',
    't_and': ' dan ',
    't_title_n': 'Skema jawapan {ex} {y} set {a} dan {b}: semak jawapan anda',
    't_title_1': 'Skema jawapan {ex} {y} set {a}: semak jawapan anda',
    't_title_0': 'Skema jawapan {ex} {y}{secs}: semak jawapan anda',
    't_desc': '{ex} {y} – {what}. Skema jawapan rasmi{cads}: tandakan jawapan anda pada kertas jawapan dalam talian dan lihat terus berapa yang betul.',
    't_desc_cads': ' bagi set {c}',
    't_nq': '{n} soalan', 't_q': 'soalan',
    't_cad_h': ': skema jawapan dan semakan',
    't_nopt': '{n} pilihan ({a}–{b})',
    't_secs': '{s}: soalan {a} hingga {b}',
    't_faq_score_q': 'Bagaimana {ex} dimarkahkan?',
    't_faq_tri_q': 'Berapa jawapan betul yang diperlukan dalam {ex} {y}?',
    't_faq_tri_a': 'Bergantung pada cara pemarkahan: {tri}',
    't_years_q': 'Tahun {ex} yang mana tersedia di sini?',
    't_years_a': 'Tahun yang skema jawapan rasminya sudah kami semak mempunyai butang ▶. Tahun lain dipaparkan sebagai “{prep}” sehingga skema rasminya selesai kami semak.',
    't_about_ex': 'Tentang {ex}',
    't_ncad': '{n} set soalan',
    't_home_title': '{cat}: kalkulator gred dan semakan peperiksaan | {site}',
    't_cad_faq_q': 'Bagaimana menyemak jawapan {ex} {y} {cad}?',
    't_cad_faq_a': 'Buka bahagian “{cad}” dalam halaman ini dan ketik ▶. Kertas jawapan sudah mengandungi skema rasmi bagi set itu{ann}.',
    't_cad_faq_ann': '; soalan yang dibatalkan ({q}) dikira betul untuk semua calon',
    't_card_only': 'Kertas jawapan dengan skema',
    't_card_only_note': 'Kertas soalan tidak diterbitkan. Tandakan jawapan yang anda pilih semasa peperiksaan, dan keputusannya keluar serta-merta.',
    'ban_new': 'Baharu: skema jawapan {exam} {year}',
    'ban_sub': '{n} set soalan · skema rasmi · keputusan serta-merta',
    'solve_h': 'Peperiksaan untuk disemak', 'solve_sd': 'Pilih ikut jenis atau nama peperiksaan',
    'latest_h': 'Baru ditambah', 'most_h': 'Paling kerap disemak',
    'most_empty': 'Peperiksaan yang paling kerap disemak akan muncul di sini.',
    'about_h': 'Tentang bahagian ini',
    'about': 'Kami hanya menerbitkan skema jawapan yang dikeluarkan secara rasmi oleh penganjur peperiksaan, selepas kami semak dahulu. Anda menandakan jawapan dalam pelayar, tanpa mendaftar, dan terus melihat berapa yang betul. Markah dan gred rasmi hanya ditentukan oleh penganjur peperiksaan. Peperiksaan dalam senarai ini dipaparkan sebagai “sedang disediakan” sehingga semakan kami selesai.',
    'prep': 'sedang disediakan',
    'resolve': '▶ Semak', 'write': '✎ Tulis',
    'year_col': 'Tahun', 'files_col': 'Soalan & skema jawapan', 'tab_all': 'Semua', 'essay_tab': 'Karangan',
    'list_h1': '{exam} <b>skema jawapan</b> {y0}–{y1}',
    'list_title': 'Skema jawapan {exam} {y0}–{y1}: semak jawapan anda dalam talian',
    'list_desc': 'Skema jawapan rasmi {exam} ({org}): tandakan jawapan anda pada kertas jawapan dalam talian dan lihat terus berapa yang betul.',
    'chips_org': '{org} · rasmi', 'chips_q': '{n} soalan', 'chips_opt': '{n} pilihan', 'chips_days': '{n} bahagian', 'chips_essay': 'Karangan',
    'saved_h': '⭐ Peperiksaan disimpan', 'saved_empty': 'Ketik ☆ pada sesuatu peperiksaan untuk menyimpannya di sini. Hanya disimpan dalam peranti ini.',
    'save': '☆ Simpan peperiksaan', 'saved': '★ Disimpan',
    'round_title': 'Skema jawapan rasmi {exam} {year}: semak jawapan anda',
    'round_desc': 'Skema jawapan rasmi {exam} {year} ({org}). Tandakan jawapan anda pada kertas jawapan dan lihat terus berapa yang betul.',
    'round_h1': '{exam} {year} <b>skema jawapan ikut set</b>',
    'round_lead': 'Skema jawapan rasmi {exam} {year} ({org}). Pilih set soalan anda; ▶ Semak membuka kertas jawapan dan keputusannya keluar serta-merta.',
    'applied': 'Peperiksaan pada {d}',
    'pick_part': 'Pilih set soalan anda (tertera pada kertas soalan). ▶ Semak membuka kertas jawapan; selepas selesai ditanda, keputusannya terus dipaparkan.',
    'file_prova': 'Kertas soalan', 'file_gab': 'Skema jawapan rasmi', 'file_essay': 'Karangan: tajuk dan teks ada dalam kertas soalan', 'official': 'fail rasmi',
    'whole': '▶ {part} penuh · {n} soalan{t}',
    'r_whole': 'Peperiksaan penuh',
    'map_h': 'Jawapan sepintas lalu', 'map_hint': 'Ketik nombor untuk melihat jawapannya',
    'map_info': 'Ketik nombor untuk melihat jawapan rasmi dan mencari penerangannya.',
    'annulled': 'dibatalkan', 'open_item': 'tidak dikira', 'gab': 'Jawapan',
    'vote_h': 'Bagaimana peperiksaan itu?', 'vote_note': 'Pilihan anda disimpan dalam peranti ini.',
    'votes': ['Sangat sukar', 'Sukar', 'Sederhana', 'Mudah', 'Sangat mudah'],
    'how_h': 'Bagaimana peperiksaan {exam} {year}',
    'how_resolver_h': 'Cara “Semak” berfungsi',
    'how_resolver': 'Ketik ▶ Semak di sebelah set soalan anda. Tetingkap baharu dibuka dengan kertas jawapan dan jam. Tandakan jawapan yang anda pilih semasa peperiksaan, kemudian ketik “Selesai” untuk terus melihat berapa yang betul.',
    'tri_h': 'Mengapa markah tidak sama dengan bilangan jawapan betul',
    'tri': 'Jika peperiksaan menggunakan markah berbeza bagi setiap soalan atau formula lain, markahnya tidak sama dengan bilangan jawapan betul. Oleh itu kami memaparkan bilangan betul, salah dan kosong.',
    'faq': [
        ['Dari mana datangnya skema jawapan?', 'Daripada skema jawapan rasmi yang dikeluarkan oleh {org}. Soalan yang dibatalkan dikira betul.'],
        ['Bolehkah saya menyemak sebahagian sahaja?', 'Boleh. Anda boleh menekan “Selesai” pada bila-bila masa; soalan yang belum ditanda dikira kosong.'],
        ['Set soalan saya berbeza. Masih boleh?', 'Pilih set soalan anda dalam senarai: setiap set mempunyai skema sendiri kerana susunan soalannya berbeza.'],
        ['Adakah keputusan ini menunjukkan saya lulus?', 'Tidak. Anda hanya melihat bilangan jawapan betul. Gred dan keputusan rasmi ditentukan oleh penganjur peperiksaan.'],
    ],
    'other_years': '{exam}: tahun lain', 'see_also': 'Lihat juga',
    'src': 'Sumber: {org} – skema jawapan rasmi ({lic}).',
    'lang_choice': 'Bahasa asing', 'lang_opts': {},
    'r_title': '{exam} {year} · {part}',
    'r_pause': 'Jeda', 'r_resume': 'Sambung', 'r_side': '⧉ Bersebelahan', 'r_newtab': 'Buka soalan dalam tab baharu', 'r_close': '✕ Tutup', 'r_finish': 'Selesai',
    'r_card': 'Kertas jawapan', 'r_card_hint': 'Tandakan jawapan anda. Ketik sekali lagi untuk memadam tanda.',
    'r_done': 'Semua sudah ditanda!', 'r_done_s': 'Selesaikan sekarang atau semak sekali lagi.', 'r_done_go': 'Semak sekarang', 'r_done_no': 'Semak semula',
    'r_tools': {'view': 'Lihat', 'tx': 'T Teks', 'pen': '✎ Pensel', 'pen2': 'Pen merah', 'ul': 'Garis bawah', 'hl': 'Penyerlah', 'er': 'Pemadam',
                'undo': '↶', 'redo': '↷', 'clear': 'Padam semua'},
    'r_page': 'hlm.',
    'r_iframe_note': 'Soalan dibuka dari laman rasmi. Jika tidak dipaparkan di sini, guna “Buka soalan dalam tab baharu” atau “Bersebelahan”. Pensel dan penyerlah melukis pada lapisan nota di atasnya.',
    'r_nopdf': 'Kertas soalan peperiksaan ini tidak diterbitkan. Tandakan di sebelah kanan jawapan yang anda pilih semasa peperiksaan: semakannya menggunakan skema jawapan rasmi.',
    'r_res_h': 'Keputusan', 'r_ok': 'Betul', 'r_wrong': 'Salah', 'r_blank': 'Kosong', 'r_by_area': 'Ikut bahagian',
    'r_wrong_list': 'Salah atau kosong', 'r_redo': 'Ulang yang salah sahaja', 'r_again': 'Mula dari awal',
    'r_video': '▶ Cari video penerangan', 'r_video_q': 'jawapan {exam} {year} soalan {q}', 'r_sisu': 'Kira gred',
    'r_hist_h': 'Sejarah', 'r_hist_empty': 'Keputusan semakan anda akan muncul di sini.',
    'r_autosave_h': 'Disimpan secara automatik',
    'r_autosave': ['Tanda jawapan dan baki masa disimpan: lain kali akan muncul “Sambung”.', 'Coretan pensel dan penyerlah disimpan bagi setiap peperiksaan.',
                   'Setiap semakan masuk ke dalam sejarah, lengkap dengan “Ulang yang salah sahaja”.'],
    'r_continue': 'Ada semakan yang belum selesai. Mahu sambung dari kali terakhir?', 'r_continue_yes': 'Sambung', 'r_continue_no': 'Mula dari awal',
    'r_other_years': 'Peperiksaan yang sama, tahun lain',
    'r_timeup': 'Masa tamat. Peperiksaan sudah disemak.',
    'r_annulled_note': 'Soalan yang dibatalkan dikira betul.',
    'e_title': '{exam} {year} · Karangan', 'e_start': 'Mula', 'e_theme': 'Tajuk',
    'e_theme_note': 'Tajuk dan teks ada dalam kertas soalan rasmi. Buka kertas itu untuk membaca arahannya.',
    'e_open_pdf': 'Buka kertas soalan rasmi', 'e_open_rubric': 'Kriteria pemarkahan rasmi', 'e_sheet': 'Kertas karangan', 'e_lines': '{n} baris',
    'e_modes': ['Baris', '✎ Pensel', '⌨ Papan kekunci'], 'e_ph': 'Tulis di sini seperti pada kertas rasmi…', 'e_count': '{l} baris · {w} patah perkataan', 'e_limit': '{lim}',
    'e_send': 'Selesai dan beri markah', 'e_self_h': 'Nilai sendiri dengan kriteria rasmi',
    'e_self_note': 'Bagi setiap kriteria, pilih tahap yang dicapai oleh karangan anda mengikut kriteria pemarkahan rasmi.',
    'e_total': 'Anggaran markah', 'e_tips_h': 'Sebelum selesai', 'e_video': '▶ Video tentang karangan', 'e_video_q': '{exam} {year} karangan',
    'e_clear': 'Padam kertas', 'e_saved': 'Draf disimpan dalam peranti ini',
    'side_upcoming': '📅 Peperiksaan akan datang', 'side_upcoming_sm': '· tarikh rasmi', 'side_solve': '⭐ Semak sekarang', 'side_saved': '⭐ Peperiksaan disimpan',
    'solve_slug': 'semak-jawapan.html', 'essay_slug': 'karangan.html',
    'upcoming': [],
}
missing = set(ID['exam']) - set(E) - {'abbr', 'full', 'abbr_fmt', 'full_fmt', 'names', 'orgs', 'notes'}  # 줄임말·정식 이름·화면 이름은 나라마다 고르는 칸 (2026-12-23)
assert not missing, missing
D['exam'] = E

# ------------------------------------------------------------------ 검사: 스페인어 글자가 그대로 남은 곳 없음
NEUTRAL = {'↶', '↷', 'A–Z', '{exam} {year} · {part}', '{lim}', 'WhatsApp', 'Facebook', 'X', 'Telegram', 'Instagram', 'SMS', 'Android', 'iPhone',
           'Popular', '/report-error.html'}


def walk(a, b, path=''):
    if isinstance(a, dict):
        for k in a:
            if isinstance(b, dict) and k in b:
                walk(a[k], b[k], path + '.' + k)
    elif isinstance(a, list):
        for i, x in enumerate(a):
            if isinstance(b, list) and i < len(b):
                walk(x, b[i], '%s[%d]' % (path, i))
    elif isinstance(a, str) and a == b and a not in NEUTRAL and re.search('[A-Za-z]{3}', a) and not re.match(r'^[a-z0-9:,/.\-_]+$', a):
        raise SystemExit('same as Spanish: %s = %r' % (path, a))


walk(S, ES['s'], 's')
walk(E, ES['exam'], 'exam')
# 한국어 글자가 화면 글자에 없어야 함
assert not re.search('[\uac00-\ud7a3]', json.dumps({'s': S, 'exam': E, 'c': D['categories'], 'x': [D['seasons'], D['pick'], D['topics'], D['flows']]}, ensure_ascii=False))

out = os.path.join(HERE, 'my.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
