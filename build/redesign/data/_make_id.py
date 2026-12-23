"""인도네시아(/id/) 나라 데이터 만들기 (2026-12-23) — 스페인 파일(es.json)의 키 구조를 틀로 쓰고 화면 글자는 모두 인도네시아어로 새로 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_id.py
끝에서 스페인어 글자가 그대로 남은 키가 없는지 검사함."""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ES = json.load(open(os.path.join(HERE, 'es.json'), encoding='utf-8'))
I = lambda f: '/id/%s.html' % f  # noqa

# ------------------------------------------------------------------ 공식 기관 바로가기 (홈 주소 위주)
DJP = ['Direktorat Jenderal Pajak', 'https://www.pajak.go.id/']
JDIH = ['Database Peraturan BPK', 'https://peraturan.bpk.go.id/']
KEMNAKER = ['Kementerian Ketenagakerjaan', 'https://kemnaker.go.id/']
BPJSTK = ['BPJS Ketenagakerjaan', 'https://www.bpjsketenagakerjaan.go.id/']
BPJSKES = ['BPJS Kesehatan', 'https://www.bpjs-kesehatan.go.id/']
KEMENSOS = ['Kementerian Sosial', 'https://kemensos.go.id/']
OJK = ['Otoritas Jasa Keuangan (OJK)', 'https://www.ojk.go.id/']
BI = ['Bank Indonesia', 'https://www.bi.go.id/']
LPS = ['Lembaga Penjamin Simpanan (LPS)', 'https://www.lps.go.id/']
TAPERA = ['BP Tapera', 'https://www.tapera.go.id/']
ATR = ['Kementerian ATR/BPN', 'https://www.atrbpn.go.id/']
BAZNAS = ['BAZNAS', 'https://baznas.go.id/']
IDX = ['Bursa Efek Indonesia', 'https://www.idx.co.id/']
OSS = ['OSS – Perizinan Berusaha', 'https://oss.go.id/']
KORLANTAS = ['Korlantas Polri', 'https://korlantas.polri.go.id/']
ESDM = ['Kementerian ESDM', 'https://www.esdm.go.id/']
SNPMB = ['SNPMB (SNBP & SNBT)', 'https://snpmb.id/']
SSCASN = ['SSCASN BKN', 'https://sscasn.bkn.go.id/']
MENPAN = ['Kementerian PANRB', 'https://www.menpan.go.id/']
BKN = ['Badan Kepegawaian Negara', 'https://www.bkn.go.id/']
KEMENKES = ['Kementerian Kesehatan', 'https://www.kemkes.go.id/']

D = {
    'cc': 'id', 'lang': 'id', 'country': 'Indonesia', 'flag': '🇮🇩', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'id-ID',
    '_note': 'Bahasa Indonesia (/id/). 만드는 스크립트: data/_make_id.py',
    'cat_dir': 'kategori', 'exam_dir': 'ujian', 'notices_slug': 'info-terbaru.html', 'faq_slug': 'tanya-jawab.html',
    'thousands_sep': '.', 'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'biz', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'ai': '/en/ai/', 'stock': '/en/money/', 'sci': '/en/science/', 'tech': '/en/tech/', 'conv': '/en/convert/', 'math': '/en/math/',
                'biz': '/en/biz/', 'car': '/en/', 'games': '/en/'},
    # 인도네시아에서 많이 쓰는 순서: 왓츠앱 → 페이스북 → X → 텔레그램 → 링크 복사
    'share': ['whatsapp', 'facebook', 'x', 'telegram', 'copy'],
    'visitors_api': None,
    'news': [],
    # 다른 나라 기준 계산기 (미국 근로시간법 FLSA·캘리포니아 초과근무 / 미국 평균 전기요금·달러) — 인도네시아 분야에 넣지 않음
    'exclude': [I('kalkulator-jam-kerja'), I('kalkulator-biaya-listrik-2')],
    'medical_cats': ['health', 'baby'],
    'medical_note': 'Hasil hanya untuk informasi, bukan nasihat medis. Konsultasikan dengan dokter atau tenaga kesehatan.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'biz'],
    'legal_note': 'Hasil berupa perkiraan untuk perencanaan, bukan nasihat pajak, hukum, atau investasi. Aturan dan tarif bisa berubah — selalu cek sumber resmi atau konsultan pajak.',
}

# ------------------------------------------------------------------ 분야 넣기
D['rules'] = [
    ['/id/gaji/', 'gw'], ['/id/lembur/', 'gw'],
    ['/id/ppn/', 'tax'],
    ['/id/benefits/', 'benefits'], ['/id/jht-bpjs/', 'benefits'],
    ['/id/bphtb/', 'estate'],
    ['/id/pajak-umkm/', 'biz'],
    ['/id/money/', 'money'], ['/id/home/', 'tools'],
    ['/id/health/', 'health'], ['/id/iq/', 'games'], ['/id/mbti/', 'games'], ['/id/zodiac/', 'games'], ['/id/saju/', 'games'],
    ['/id/math/', 'math'], ['/id/science/', 'sci'], ['/id/tech/', 'tech'], ['/id/convert/', 'conv'],
    ['/id/ujian/', 'exam'],
]
D['example_prefixes'] = ['/id/gaji/gaji-', '/id/iq/', '/id/mbti/', '/id/zodiac/', '/id/saju/']
OV = {
    'gw': ['kalkulator-lembur', 'kalkulator-pesangon', 'kalkulator-thr', 'kalkulator-gaji-korea',
           'money/kalkulator-gaji-per-detik', 'money/kalkulator-penghasilan-tahunan', 'home/konversi-jam-ke-desimal'],
    'tax': ['kalkulator-pph21', 'kalkulator-ppn', 'kalkulator-zakat'],
    'benefits': ['kalkulator-jht-bpjs', 'kalkulator-jkp-bpjs', 'kalkulator-cuti-melahirkan'],
    'estate': ['kalkulator-kpr', 'kalkulator-bphtb', 'kalkulator-pph-jual-tanah-bangunan', 'money/kalkulator-dp-rumah', 'money/kalkulator-harga-per-meter',
               'money/kalkulator-patungan-sewa', 'money/kalkulator-sewa-prorata', 'home/kalkulator-luas-lantai', 'home/hitung-kebutuhan-keramik'],
    'save': ['kalkulator-deposito', 'kalkulator-bunga-majemuk', 'kalkulator-dana-darurat', 'kalkulator-target-tabungan', 'kalkulator-dana-pensiun',
             'kalkulator-inflasi', 'money/aturan-72', 'money/kalkulator-apr-ke-apy', 'money/kalkulator-bunga-majemuk-harian', 'money/kalkulator-dana-pensiun',
             'money/kalkulator-jutawan', 'money/kalkulator-rasio-tabungan'],
    'money': ['kalkulator-kredit', 'kalkulator-pelunasan-utang', 'kalkulator-anggaran-50-30-20'],
    'biz': ['kalkulator-pajak-umkm', 'kalkulator-pph21-bukan-pegawai', 'money/kalkulator-roi'],
    'car': ['kalkulator-biaya-bensin', 'home/hitung-konsumsi-bbm', 'home/kalkulator-bensin', 'convert/konversi-mpg-ke-km-l'],
    'tools': ['kalkulator-biaya-listrik', 'pas-foto', 'berapa-hari-lagi-natal', 'hitung-jumlah-kata', 'kalkulator-budget-liburan', 'kalkulator-diskon',
              'kalkulator-selisih-tanggal', 'kalkulator-tanggal', 'kalkulator-umur', 'stopwatch-online', 'generator-nama-korea'],
    'exam': ['cek-pilihan-prodi-snbt', 'kalkulator-kuota-snbp', 'kalkulator-nilai-rapor-snbp', 'simulasi-nilai-snbp',
             'home/kalkulator-nilai-rata-rata', 'home/kalkulator-nilai-uas', 'home/kalkulator-nilai-ujian'],
    'stock': ['kalkulator-reksa-dana', 'kalkulator-pajak-saham', 'money/kalkulator-cagr', 'money/kalkulator-dividend-yield',
              'money/kalkulator-imbal-hasil', 'money/kalkulator-seandainya-investasi'],
    'health': ['kalkulator-bmi', 'kalkulator-harapan-hidup', 'kalkulator-masa-subur'],
    'baby': ['pregnancy-due-date-calculator', 'health/golongan-darah-anak', 'health/kalkulator-kebutuhan-asi', 'health/kalkulator-pertumbuhan-bayi',
             'health/kalkulator-tanggal-pembuahan', 'health/kapan-waktu-test-pack', 'health/kenaikan-berat-badan-hamil',
             'health/prediksi-tinggi-badan-anak', 'health/usia-koreksi-bayi-prematur', 'health/kalkulator-implantasi'],
    'math': ['kalkulator-persen', 'fraction-calculator', 'root-exponent-calculator', 'calculator', 'scientific-calculator'],
    'games': ['tes-iq-gratis', 'tes-kepribadian-mbti', 'kecocokan-mbti', 'tes-kecocokan-kpop', 'kalkulator-saju-korea', 'ramalan-shio-2027',
              'math/kalkulator-persentil-iq'],
}
D['overrides'] = {I(f): cid for cid, fs in OV.items() for f in fs}
# 첫 화면 탭에는 BPHTB 안내 글이 '세금' 칸에 있었지만, 집 살 때 내는 세금이라 'Rumah & KPR' 분야로 모음
for f in ('bphtb-rumah-500-juta', 'bphtb-waris-dan-hibah', 'ppn-dtp-rumah-2026', 'total-biaya-pajak-beli-rumah-pertama'):
    D['overrides']['/id/bphtb/%s.html' % f] = 'estate'
# 제목에서 잘려 보이던 카드 이름 (괄호가 닫히지 않음 등)
D['cards'] = {I('math/nilai-mutlak'): {'name': 'Kalkulator Nilai Mutlak'},
              I('money/kalkulator-imbal-hasil'): {'name': 'Kalkulator Imbal Hasil Investasi'},
              I('calculator'): {'name': 'Kalkulator Online'},
              I('home/kalkulator-nilai-rata-rata'): {'name': 'Kalkulator Nilai Rata-rata Tertimbang'},
              I('home/kalkulator-nilai-uas'): {'name': 'Kalkulator Nilai UAS'}}

D['folds_default'] = [['Sumber resmi', [DJP, JDIH]], ['Keuangan', [OJK, BI]], ['Jaminan sosial', [BPJSTK, BPJSKES]]]


def cat(cid, slug, name, icon, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': icon, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


D['categories'] = [
    cat('gw', 'gaji-dan-kerja', 'Gaji & kerja', 'ic-gw.svg', 'local',
        'Gaji bersih, upah lembur, THR, pesangon, dan gaji kerja di Korea dengan aturan 2026.',
        'Kalkulator untuk pekerja di Indonesia: gaji bersih setelah PPh 21 dan iuran BPJS, upah lembur sesuai PP 35/2021, THR proporsional, pesangon dan UPMK karena PHK, serta perkiraan gaji kerja di Korea. Tabel gaji bersih per nominal ada di bagian contoh.',
        'gaji bersih, lembur, THR',
        [['Gaji bersih', 'gaji|penghasilan|per-detik'], ['Lembur', 'lembur|jam-ke-desimal'], ['THR', 'thr'], ['Pesangon', 'pesangon'], ['Kerja di Korea', 'korea']],
        [['Gaji bersih per nominal', 'gaji/gaji-\\d']],
        [['Aturan kerja', [KEMNAKER, JDIH]], ['Pajak gaji', [DJP]], ['Jaminan sosial', [BPJSTK]]]),
    cat('tax', 'pajak-dan-zakat', 'Pajak & zakat', 'ic-tax.svg', 'local',
        'PPh 21 dan gaji bersih, PPN 12% dengan DPP nilai lain, serta zakat penghasilan.',
        'Kalkulator pajak dengan aturan 2026: PPh 21 tarif efektif rata-rata (TER) dan gaji bersih, PPN 12% dengan DPP nilai lain 11/12, cara menghitung PPN dari harga yang sudah termasuk pajak, serta zakat penghasilan dengan nisab 85 gram emas.',
        'PPh 21, PPN, zakat',
        [['PPh 21', 'pph21'], ['PPN', 'ppn'], ['Zakat', 'zakat']], [],
        [['Pajak', [DJP]], ['Peraturan', [JDIH]], ['Zakat', [BAZNAS]]]),
    cat('benefits', 'bpjs-dan-bantuan', 'BPJS & bantuan', 'ic-benefit.svg', 'local',
        'Saldo dan pencairan JHT, manfaat JKP, gaji cuti melahirkan, dan bantuan pemerintah 2026.',
        'Kalkulator dan panduan jaminan sosial: simulasi saldo JHT BPJS Ketenagakerjaan dan pajak pencairannya, uang tunai JKP saat kehilangan pekerjaan, gaji selama cuti melahirkan menurut UU KIA, serta daftar bantuan pemerintah. Selalu cek kembali syaratnya di situs resmi.',
        'JHT, JKP, bantuan',
        [['JHT', 'jht'], ['JKP', 'jkp'], ['Cuti melahirkan', 'cuti-melahirkan'], ['Bantuan pemerintah', 'benefits/']],
        [['Contoh saldo JHT', 'jht-bpjs/saldo|jht-bpjs/simulasi']],
        [['Jaminan sosial', [BPJSTK, BPJSKES]], ['Bantuan', [KEMENSOS]], ['Aturan kerja', [KEMNAKER]]]),
    cat('estate', 'rumah-dan-kpr', 'Rumah & KPR', 'ic-estate.svg', 'local',
        'Cicilan KPR fixed dan floating, BPHTB, PPh jual tanah, DP rumah, dan patungan sewa.',
        'Kalkulator untuk membeli, menjual, dan menyewa rumah: simulasi cicilan KPR bunga fixed dan floating, BPHTB dan total pajak beli rumah pertama, PPh final jual tanah dan bangunan, uang muka (DP) dan plafon KPR, harga per meter persegi, serta patungan dan prorata sewa.',
        'KPR, BPHTB, DP rumah',
        [['KPR & DP', 'kpr|dp-rumah'], ['Pajak rumah', 'bphtb|ppn-dtp|jual-tanah|pajak-beli'], ['Sewa', 'sewa'], ['Luas & harga', 'meter|luas|keramik']],
        [['Contoh BPHTB', 'bphtb/']],
        [['Pajak properti', [DJP, ATR]], ['Pembiayaan rumah', [TAPERA, OJK]], ['Peraturan', [JDIH]]]),
    cat('save', 'tabungan-dan-pensiun', 'Tabungan & pensiun', 'ic-save.svg', 'local',
        'Bunga deposito setelah pajak, bunga majemuk, dana darurat, target tabungan, dan dana pensiun.',
        'Kalkulator untuk menabung: bunga bersih deposito setelah pajak 20% dibanding SBN, bunga majemuk bulanan dan harian, aturan 72, target tabungan, dana darurat, inflasi, serta dana pensiun dengan JHT dan JP BPJS.',
        'deposito, dana darurat',
        [['Deposito & bunga', 'deposito|bunga|aturan-72|apr'], ['Target & dana darurat', 'target|darurat|jutawan|rasio-tabungan'], ['Pensiun', 'pensiun'], ['Inflasi', 'inflasi']],
        [],
        [['Simpanan', [LPS, OJK]], ['Pensiun', [BPJSTK]], ['Suku bunga', [BI]]]),
    cat('money', 'kredit-dan-anggaran', 'Kredit & anggaran', 'ic-money.svg', 'local',
        'Simulasi cicilan kredit, bunga flat, pelunasan dan konsolidasi utang, serta anggaran 50/30/20.',
        'Kalkulator untuk mengatur utang dan pengeluaran: cicilan kredit per bulan, bunga flat pinjaman, berapa lama utang lunas, hemat dari konsolidasi utang, utilisasi kartu kredit, anggaran 50/30/20, kekayaan bersih, dan biaya pernikahan.',
        'cicilan, utang, anggaran',
        [['Kredit & cicilan', 'kredit|bunga-flat'], ['Utang', 'utang'], ['Anggaran', 'anggaran|pernikahan'], ['Kekayaan', 'kekayaan']],
        [],
        [['Pinjaman', [OJK]], ['Perbankan', [BI]], ['Peraturan', [JDIH]]]),
    cat('biz', 'umkm-dan-freelancer', 'UMKM & freelancer', 'ic-biz.svg', 'local',
        'Pajak UMKM 0,5% (PP 20/2026), PPh 21 bukan pegawai untuk freelancer, dan ROI usaha.',
        'Kalkulator untuk pelaku usaha dan pekerja lepas: PPh final UMKM 0,5% dari omzet (omzet sampai Rp500 juta setahun bebas pajak), cara bayar dengan kode billing, PPh 21 honorarium dan freelancer, serta ROI investasi usaha.',
        'pajak UMKM, freelancer',
        [['Pajak UMKM', 'umkm|omzet|pp-20'], ['Freelancer', 'bukan-pegawai'], ['ROI', 'roi']],
        [['Contoh pajak UMKM', 'pajak-umkm/']],
        [['Pajak', [DJP]], ['Perizinan', [OSS]], ['Peraturan', [JDIH]]]),
    cat('car', 'kendaraan-dan-bbm', 'Kendaraan & BBM', 'ic-car.svg', 'local',
        'Biaya bensin per perjalanan, konsumsi BBM km/L, dan patungan ongkos per orang.',
        'Kalkulator untuk kendaraan: biaya bensin sekali jalan dan per orang, konsumsi BBM dalam km/L dan L/100 km, serta konversi MPG ke km/L.',
        'bensin, BBM, km/L',
        [['Biaya bensin', 'bensin'], ['Konsumsi BBM', 'bbm|mpg']], [],
        [['Kendaraan', [KORLANTAS]], ['Energi & BBM', [ESDM]], ['Peraturan', [JDIH]]]),
    cat('tools', 'alat-sehari-hari', 'Alat sehari-hari', 'ic-tools.svg', 'local',
        'Biaya listrik, pas foto online, diskon, selisih tanggal, umur, hitung kata, dan dapur.',
        'Alat praktis untuk sehari-hari: biaya listrik alat elektronik, pas foto 2x3, 3x4, dan 4x6, harga setelah diskon, selisih tanggal dan umur, hitung mundur Natal, stopwatch, hitung jumlah kata, budget liburan, resep, serta umur hewan peliharaan.',
        'listrik, pas foto, diskon',
        [['Listrik & rumah', 'listrik|keramik|luas'], ['Tanggal & waktu', 'tanggal|umur-|kalkulator-umur|natal|stopwatch|jam|waktu|jadian'],
         ['Belanja', 'diskon|harga-satuan|langganan|pizza|liburan'], ['Dapur', 'resep|loyang|kopi|telur|beras|cup|kalkun'],
         ['Hewan peliharaan', 'anjing|kucing'], ['Teks & foto', 'kata|pidato|mengetik|membaca|foto|nama']], [],
        [['Listrik', [ESDM]], ['Peraturan', [JDIH]], ['Konsumen', [OJK]]]),
    cat('exam', 'ujian-dan-seleksi', 'Ujian & seleksi', 'ic-exam.svg', 'local',
        'Nilai rapor SNBP, skor UTBK-SNBT, kuota siswa eligible, pilihan prodi, dan SKD CPNS.',
        'Kalkulator untuk masuk perguruan tinggi negeri: rata-rata nilai rapor SNBP dan skor UTBK-SNBT, simulasi nilai seleksi SNBP, kuota siswa eligible menurut akreditasi sekolah, dan aturan pilihan prodi SNBT. Kunci jawaban resmi SKD CPNS dan Sekolah Kedinasan sedang kami siapkan.',
        'SNBP, UTBK, CPNS',
        [['SNBP', 'snbp'], ['SNBT & UTBK', 'snbt|utbk'], ['Nilai & rata-rata', 'nilai']], [],
        [['Masuk PTN', [SNPMB]], ['CPNS & kedinasan', [SSCASN, BKN]], ['Kebijakan ASN', [MENPAN]]], exam=True),
    cat('stock', 'saham-dan-investasi', 'Saham & investasi', 'ic-stock.svg', 'common',
        'Reksa dana dan investasi bulanan, pajak saham dan dividen, CAGR, dan dividend yield.',
        'Kalkulator investasi: simulasi reksa dana dan investasi rutin, pajak saham final 0,1% dan dividen, CAGR, dividend yield dan payout ratio, imbal hasil dengan setoran dan penarikan, serta “seandainya dulu investasi”. Nilai investasi bisa naik dan turun; hasil masa lalu tidak menjamin hasil di masa depan.',
        'reksa dana, saham, CAGR',
        [['Reksa dana', 'reksa'], ['Saham & dividen', 'saham|dividend'], ['Imbal hasil', 'cagr|imbal|seandainya']], [],
        [['Pasar modal', [IDX, OJK]], ['Pajak investasi', [DJP]]]),
    cat('health', 'kesehatan', 'Kesehatan', 'ic-health.svg', 'common',
        'BMI standar Kemenkes, kalori, lemak tubuh, olahraga, tidur, dan siklus haid.',
        'Kalkulator kesehatan dan kebugaran: BMI dan berat badan ideal, kebutuhan kalori dan protein, lemak tubuh, pace lari, detak jantung, tidur, siklus haid dan masa subur, serta berhenti merokok. Hasil hanya perkiraan dan tidak menggantikan saran dokter.',
        'BMI, kalori',
        [['Berat & gizi', 'bmi|berat|kalori|bmr|tdee|makro|protein|lemak|lean|carbs|diet|air-minum|pinggang|rangka|bentuk'],
         ['Olahraga', '1rm|repetisi|pace|lari|langkah|treadmill|detak|pendakian|reaksi'], ['Tidur', 'tidur'],
         ['Haid & masa subur', 'menstruasi|masa-subur|luteal|pil-kb'], ['Rokok & alkohol', 'rokok|merokok|alkohol|kafein'],
         ['Lainnya', 'harapan-hidup|tekanan-darah|sunscreen']], []),
    cat('baby', 'kehamilan-dan-anak', 'Kehamilan & anak', 'ic-baby.svg', 'common',
        'HPL dan usia kehamilan, waktu test pack, kenaikan berat badan hamil, dan tumbuh kembang anak.',
        'Kalkulator kehamilan dan anak: hari perkiraan lahir (HPL), tanggal pembuahan dan implantasi, kapan test pack, kenaikan berat badan saat hamil, kebutuhan ASI, pertumbuhan bayi, usia koreksi bayi prematur, prediksi tinggi badan, dan golongan darah anak. Hasil hanya perkiraan dan tidak menggantikan pemeriksaan dokter atau bidan.',
        'HPL, ASI',
        [['Kehamilan', 'pregnancy|hamil|pembuahan|implantasi|test-pack'], ['Bayi & anak', 'asi|bayi|anak|prematur']], [],
        [['Kesehatan', [KEMENKES, BPJSKES]]]),
    cat('math', 'matematika', 'Matematika', 'ic-math.svg', 'common',
        'Persen, pecahan, geometri, persamaan, statistik, dan kalkulator ilmiah.',
        'Kalkulator matematika dan statistik dengan langkah pengerjaan: persen dan selisih persen, pecahan, luas dan volume bangun, persamaan dan matriks, peluang, rata-rata, standar deviasi, serta kalkulator ilmiah.',
        'persen, pecahan',
        [['Persen', 'persen|persentase'], ['Geometri', 'luas|volume|keliling|segitiga|lingkaran|pythagoras|trapesium|persegi|bola|kerucut|tabung|gradien|sudut|trigonometri|sinus'],
         ['Aljabar', 'persamaan|matriks|determinan|invers|spldv|logaritma|pangkat|akar|root|faktorial|fraction|pecahan|modulo'],
         ['Statistik & peluang', 'rata-rata|deviasi|statistik|persentil|peluang|dadu|koin|acak|regresi|z-score|monty|lotre']], []),
    cat('sci', 'sains', 'Sains', 'ic-sci.svg', 'common',
        'Hukum Ohm, gas ideal, gaya, energi, massa jenis, molaritas, dan suhu.',
        'Kalkulator fisika dan kimia dengan rumus yang ditampilkan.',
        'hukum Ohm, massa jenis'),
    cat('tech', 'teknologi', 'Teknologi', 'ic-tech.svg', 'common',
        'Konversi satuan byte dan generator password acak.',
        'Alat teknologi: konversi KB, MB, GB, dan TB (juga KiB dan MiB) serta generator kata sandi yang kuat.',
        'byte, password'),
    cat('conv', 'konversi-satuan', 'Konversi satuan', 'ic-conv.svg', 'common',
        'Panjang, berat, luas tanah, juta-miliar-triliun, ukuran baju, sepatu, dan layar.',
        'Konversi satuan untuk sehari-hari: panjang, berat, volume, luas tanah, juta ke miliar dan triliun, inci ke cm, ukuran baju, sepatu, cincin, kasur, kertas, dan layar TV.',
        'inci ke cm, luas tanah',
        [['Satuan', 'satuan|galon|pound|feet|inci|derajat|hp-ke|cup|mg-ke'], ['Ukuran', 'ukuran|baju|kasur|kertas|tinggi'],
         ['Layar & foto', 'layar|tv|resolusi|pixel'], ['Angka', 'juta|miliar'], ['Waktu & tanggal', 'jam|zona|hari|kabisat']], []),
    cat('games', 'tes-dan-hiburan', 'Tes & hiburan', 'ic-games.svg', 'common',
        'Tes IQ, tes MBTI, kecocokan MBTI dan K-pop, saju Korea, dan ramalan shio 2027.',
        'Tes dan hiburan yang langsung jalan di browser: tes IQ 120 soal, tes kepribadian MBTI 16 tipe, tabel kecocokan MBTI, kecocokan K-pop, saju Korea, dan ramalan shio. Hasilnya untuk hiburan.',
        'tes IQ, MBTI, shio',
        [['IQ', 'iq'], ['MBTI', 'mbti'], ['Saju & shio', 'saju|shio|zodiac'], ['K-pop', 'kpop']],
        [['Arti skor IQ', 'iq/'], ['Kecocokan MBTI', 'mbti/'], ['Shio per tahun', 'zodiac/'], ['Saju', 'saju/']]),
    cat('ai', 'ai-dan-bisnis', 'AI & bisnis', 'ic-ai.svg', 'common',
        'Biaya alat kecerdasan buatan dan hitungan untuk bisnis.',
        'Kalkulator tentang biaya kecerdasan buatan (AI) dan hitungan untuk bisnis.',
        'biaya AI'),
]

# ------------------------------------------------------------------ 첫 화면 묶음
D['seasons'] = [
    {'months': [11, 12, 1], 'title': 'Akhir tahun · liburan dan persiapan SNBP', 'sd': 'Yang paling banyak dicek sekarang',
     'items': [I('kalkulator-nilai-rapor-snbp'), I('kalkulator-kuota-snbp'), I('kalkulator-budget-liburan'), I('berapa-hari-lagi-natal')]},
    {'months': [2, 3, 4], 'title': 'Ramadan dan Lebaran · THR, zakat, dan SPT', 'sd': 'Yang paling banyak dicek sekarang',
     'items': [I('kalkulator-thr'), I('kalkulator-zakat'), I('kalkulator-pph21'), I('kalkulator-budget-liburan')]},
    {'months': [5, 6, 7, 8, 9, 10], 'title': 'Musim UTBK dan pendaftaran CPNS', 'sd': 'Yang paling banyak dicek sekarang',
     'items': [I('cek-pilihan-prodi-snbt'), I('simulasi-nilai-snbp'), I('kalkulator-pph21'), I('kalkulator-kpr')]},
]
D['pick'] = {'title': 'Nilai rapor SNBP & skor UTBK-SNBT 2027',
             'text': 'Masukkan nilai rapor semester 1–5 dan lihat langsung rata-ratanya, lalu perkirakan skor UTBK-SNBT untuk prodi pilihanmu.',
             'href': I('kalkulator-nilai-rapor-snbp'), 'sec': 'Pilihan minggu ini', 'sd': 'Yang kami sarankan dulu', 'omr_title': 'Nilai rapormu'}
D['topics'] = [
    {'name': 'Gaji & pajak', 'icon': 'ic-gw.svg', 'items': [I('kalkulator-pph21'), '/id/gaji/', I('kalkulator-lembur'), I('kalkulator-thr')]},
    {'name': 'BPJS & pensiun', 'icon': 'ic-benefit.svg', 'items': [I('kalkulator-jht-bpjs'), I('kalkulator-jkp-bpjs'), I('kalkulator-dana-pensiun'), '/id/benefits/']},
    {'name': 'Beli rumah', 'icon': 'ic-estate.svg', 'items': [I('kalkulator-kpr'), I('kalkulator-bphtb'), I('money/kalkulator-dp-rumah'), '/id/bphtb/total-biaya-pajak-beli-rumah-pertama.html']},
    {'name': 'UMKM & freelancer', 'icon': 'ic-biz.svg', 'items': [I('kalkulator-pajak-umkm'), I('kalkulator-pph21-bukan-pegawai'), I('kalkulator-ppn'), '/id/pajak-umkm/cara-bayar-pajak-umkm-0-5-persen.html']},
    {'name': 'Ramadan & Lebaran', 'icon': 'ic-save.svg', 'items': [I('kalkulator-thr'), I('kalkulator-zakat'), I('kalkulator-budget-liburan'), I('kalkulator-biaya-bensin')]},
    {'name': 'Masuk PTN', 'icon': 'ic-exam.svg', 'items': [I('kalkulator-nilai-rapor-snbp'), I('simulasi-nilai-snbp'), I('kalkulator-kuota-snbp'), I('cek-pilihan-prodi-snbt')]},
]
D['flows'] = [
    {'title': 'Memahami gajimu', 'items': [I('kalkulator-pph21'), '/id/gaji/', I('kalkulator-lembur'), I('kalkulator-thr')]},
    {'title': 'Berhenti atau kena PHK', 'items': [I('kalkulator-pesangon'), I('kalkulator-jkp-bpjs'), I('kalkulator-jht-bpjs'), I('kalkulator-dana-darurat')]},
    {'title': 'Saldo JHT', 'items': [I('kalkulator-jht-bpjs'), '/id/jht-bpjs/pencairan-jht-10-persen-30-persen.html', '/id/jht-bpjs/pajak-pencairan-jht.html', '/id/jht-bpjs/simulasi-jht-sampai-usia-56.html']},
    {'title': 'Membeli rumah', 'items': [I('money/kalkulator-dp-rumah'), I('kalkulator-kpr'), I('kalkulator-bphtb'), '/id/bphtb/ppn-dtp-rumah-2026.html']},
    {'title': 'Menjual rumah atau tanah', 'items': [I('kalkulator-pph-jual-tanah-bangunan'), I('money/kalkulator-harga-per-meter'), '/id/bphtb/bphtb-waris-dan-hibah.html']},
    {'title': 'Pajak usaha', 'items': [I('kalkulator-pajak-umkm'), '/id/pajak-umkm/omzet-500-juta-bebas-pajak.html', '/id/pajak-umkm/cara-bayar-pajak-umkm-0-5-persen.html', I('kalkulator-ppn')]},
    {'title': 'Menabung', 'items': [I('kalkulator-anggaran-50-30-20'), I('kalkulator-dana-darurat'), I('kalkulator-target-tabungan'), I('kalkulator-deposito')]},
    {'title': 'Pensiun', 'items': [I('kalkulator-dana-pensiun'), I('kalkulator-jht-bpjs'), I('kalkulator-deposito'), I('kalkulator-inflasi')]},
    {'title': 'Investasi', 'items': [I('kalkulator-reksa-dana'), I('kalkulator-pajak-saham'), I('money/kalkulator-dividend-yield'), I('money/kalkulator-cagr')]},
    {'title': 'Masuk PTN', 'items': [I('kalkulator-nilai-rapor-snbp'), I('simulasi-nilai-snbp'), I('kalkulator-kuota-snbp'), I('cek-pilihan-prodi-snbt')]},
    {'title': 'Melunasi utang', 'items': [I('kalkulator-kredit'), I('kalkulator-pelunasan-utang'), I('money/kalkulator-konsolidasi-utang'), I('money/kalkulator-utilisasi-kredit')]},
]

# ------------------------------------------------------------------ 화면 글자
S = {
    'all': 'Semua', 'all_title': 'Semua kategori', 'more': 'Lainnya', 'close': 'Tutup', 'home': 'Beranda',
    'search_ph': 'Cari kalkulator', 'search_main_ph': 'Contoh: PPh 21, KPR', 'search_cat_ph': 'Cari: {ex}', 'search_btn': 'Cari',
    'see_subcats': 'Subkategori', 'no_result': 'Tidak ada hasil di kategori ini.',
    'main_h1_html': 'Kalkulator <em>Online Gratis</em>',
    'main_lead': 'PPh 21, gaji bersih, THR, JHT BPJS, dan KPR — gratis, tanpa daftar, bisa dipakai di HP.',
    'cnt_calcs': 'kalkulator', 'cnt_exams': 'ujian dengan kunci jawaban', 'cnt_year': 'angka baru begitu terbit',
    'mo_aria': 'Cara kerjanya', 'mo_steps': ['Langkah 1', 'Langkah 2', 'Langkah 3'],
    'mo_t1': 'Masukkan datamu.', 'mo_f1a': 'Gaji per bulan (Rp)', 'mo_f1a_v': 10000000, 'mo_f1b': 'Tahun pajak',
    'mo_t2': 'Lihat hasilnya langsung.', 'mo_f2': 'Setiap baris hitungan ditampilkan',
    'mo_t3': 'Simpan, bandingkan, dan pasang sebagai aplikasi.',
    'mo_f3a': '⤓ Aplikasi kategori', 'mo_f3a_v': 'Bisa dipakai offline', 'mo_f3b': '☆ Tersimpan', 'mo_f3b_v': 'Tetap di perangkat ini',
    'sec_new': 'Baru diperbarui', 'sec_new_sd': 'Kalkulator yang terakhir kami periksa',
    'sec_top': 'Paling banyak dipakai', 'sec_top_sd': 'Gratis dan tanpa daftar.',
    'sec_topic': 'Menurut topik', 'sec_topic_sd': 'Pilih yang ingin kamu hitung sekarang',
    'sec_cat': 'Menurut kategori', 'sec_cat_sd': 'Semua kategori untuk Indonesia',
    'sec_about': 'Tentang Hong Life Calculators',
    'about': 'Kalkulator yang dibuat berdasarkan aturan dan tarif resmi Indonesia — undang-undang dan peraturan pemerintah, Direktorat Jenderal Pajak, BPJS, dan Kementerian Ketenagakerjaan. Hitungan berjalan di perangkatmu dan tidak perlu daftar.',
    'sec_share': 'Simpan & bagikan', 'share_lead': 'Simpan agar mudah ditemukan lagi, atau kirim ke orang yang membutuhkannya.',
    'pick_tag': 'Pilihan', 'pick_btn': 'Hitung sekarang →', 'use_now': 'Buka →', 'use_now_btn': 'Pakai sekarang',
    'app_btn': '⤓ Pasang aplikasi', 'fav_btn': '☆ Simpan', 'fav_on': '★ Tersimpan', 'share_btn': '↗ Bagikan',
    'copied': 'Tautan disalin', 'insta_tip': 'Tautan disalin — tempel di Instagram (story atau bio).',
    'share_names': {'whatsapp': 'WhatsApp', 'facebook': 'Facebook', 'x': 'X', 'telegram': 'Telegram', 'instagram': 'Instagram',
                    'email': 'Email', 'sms': 'SMS', 'fav': '☆ Simpan', 'copy': 'Salin tautan'},
    'chips_card': ['Gratis', 'Tanpa daftar'], 'chip_top': 'Populer',
    'uses_default': ['Hitung cepat dari HP', 'Simpan dan bandingkan nanti'],
    'sub_default': 'Masukkan datamu dan lihat hasilnya langsung.',
    'cat_n': 'kalkulator', 'cat_year': 'angka baru begitu terbit', 'cat_zero': 'pendaftaran',
    'cat_steps': ['Masukkan datamu', 'Lihat hasilnya langsung', 'Pasang aplikasi kategori dan pakai offline'],
    'sub_type': 'Jenis', 'sub_ex': 'Contoh',
    'tab_all': 'Semua', 'tab_calc': 'Kalkulator', 'tab_ex': 'Tabel & panduan',
    'sort_top': 'Terpopuler', 'sort_new': 'Terbaru', 'sort_az': 'A–Z',
    'saved_h': '⭐ Kalkulator tersimpan', 'saved_empty': 'Ketuk ☆ Simpan di kalkulator mana pun dan kalkulator itu muncul di sini.',
    'saved_note': 'Hanya tersimpan di perangkat ini.',
    'other_cats': 'Kategori lain', 'about_cat': 'Tentang kategori ini',
    'en_more': '{n} kalkulator lain untuk topik ini dalam bahasa Inggris →',
    'en_only': 'Belum ada kalkulator berbahasa Indonesia di kategori ini. Kamu bisa memakai versi bahasa Inggris:',
    'crumb_cat': 'Kategori', 'meta_cat': 'Kategori', 'meta_where': 'Bisa dipakai di', 'meta_where_v': 'web · Android · iPhone · komputer',
    'meta_price': 'Harga', 'meta_price_v': 'gratis · tanpa daftar',
    'chip_updated': 'Diperbarui {y}', 'chip_offline': 'Bisa offline',
    'how_h': 'Cara pakai · 3 langkah', 'step_lbl': 'LANGKAH {n}', 'step1': 'Isi: {fields}', 'step1_default': 'Masukkan datamu',
    'step2': 'Lihat hasilnya langsung, baris demi baris', 'step3': 'Simpan atau bagikan',
    'flow_now': '(di sini)', 'flow_h': 'Langkah berikutnya',
    'inst_h': 'Pasang sebagai aplikasi', 'inst_tabs': ['Android', 'iPhone', 'Komputer'],
    'inst_android': ['Ketuk ⤓ Pasang aplikasi (atau di Chrome: menu ⋮ → Instal aplikasi)', 'Konfirmasi “Instal”', 'Ikon “{cat}” muncul di layar utama'],
    'inst_iphone': ['Buka halaman ini di Safari', 'Ketuk Bagikan (□↑)', 'Pilih “Tambah ke Layar Utama”'],
    'inst_pc': ['Di Chrome atau Edge, klik ikon instal di bilah alamat', 'Atau menu → Instal aplikasi', 'Buka dari menu Start atau Dock'],
    'app_note': 'Aplikasi ini mengumpulkan kalkulator “{cat}” dan tetap bisa dibuka tanpa internet setelah kunjungan pertama.',
    'similar_h': 'Kalkulator serupa',
    'vis': ['Sekarang', 'Hari ini', 'Kemarin'], 'pop_tab': 'Populer', 'new_tab': 'Terbaru',
    'news_tabs': {'news': 'Berita', 'dates': 'Jadwal ujian', 'notices': 'Info'},
    'g12_notice': 'Info terbaru', 'g12_notice_s': 'yang baru', 'g12_faq': 'Tanya jawab', 'g12_faq_s': 'jawaban singkat',
    'g12_req': 'Minta kalkulator', 'g12_req_s': 'kirim usulan',
    'see_all': 'Lihat semua →', 'en_lbl': 'bahasa Inggris', 'page_n': 'Halaman {n}',
    'notices_h1': 'Info terbaru', 'notices_lead': 'Halaman yang terakhir kami periksa, beserta tanggal pemeriksaannya.',
    'faq_h1': 'Tanya jawab', 'faq_lead': 'Jawaban singkat tentang cara kerja kalkulator.',
    'faq': [
        ['Apakah kalkulatornya gratis?', 'Ya. Semua kalkulator gratis dan bisa dipakai tanpa daftar.'],
        ['Apakah angka yang saya masukkan dikirim ke mana-mana?', 'Tidak. Hitungan berjalan langsung di browser kamu.'],
        ['Dari mana aturan dan tarifnya?', 'Dari sumber resmi yang dicantumkan di setiap halaman — misalnya Direktorat Jenderal Pajak, BPJS Ketenagakerjaan, Kementerian Ketenagakerjaan, dan database peraturan BPK.'],
        ['Apakah hasilnya bisa dipakai sebagai angka resmi?', 'Tidak. Hasilnya perkiraan untuk perencanaan, bukan nasihat pajak, hukum, atau investasi. Selalu cek ke instansi terkait, HRD, atau konsultan pajak.'],
        ['Bagaimana cara menyimpan kalkulator?', 'Ketuk ☆ Simpan. Kalkulator itu akan muncul di “Kalkulator tersimpan” di perangkat ini.'],
        ['Saya menemukan kesalahan. Bagaimana melaporkannya?', 'Lewat halaman “Laporkan kesalahan” di bagian bawah setiap halaman. Kami memperbaikinya secepat mungkin.'],
    ],
    'req_url': '/report-error.html',
    'share_text': 'Coba kalkulator ini:',
}
assert set(S) == set(ES['s']), (set(S) ^ set(ES['s']))
D['s'] = S

# ------------------------------------------------------------------ 시험 글자
E = {
    'home_h1_html': 'Ujian & seleksi: <b>SKD CPNS, UTBK-SNBT dan SNBP</b>',
    'home_lead': 'Kami sedang menyiapkan kunci jawaban resmi SKD (Seleksi Kompetensi Dasar) CPNS dan SKD Sekolah Kedinasan untuk dicocokkan secara online. Sementara itu, hitung nilai rapor SNBP, skor UTBK-SNBT, dan kuota siswa eligible.',
    'search_ph': 'Cari ujian: SKD CPNS, kedinasan…',
    'rows': [['Seleksi CPNS', 'group:servidor,policia,militar,professor,licenca'], ['Sekolah kedinasan', 'group:vestibular,outro'], ['Pintasan', 'links']],
    'subjects': [],
    'links': [['Nilai rapor SNBP & skor UTBK', I('kalkulator-nilai-rapor-snbp')], ['Simulasi nilai SNBP', I('simulasi-nilai-snbp')],
              ['Kuota siswa eligible SNBP', I('kalkulator-kuota-snbp')], ['Aturan pilihan prodi SNBT', I('cek-pilihan-prodi-snbt')]],
    'result_link': '',
    'groups': {'servidor': 'Seleksi CPNS', 'policia': 'Seleksi CPNS', 'militar': 'Seleksi CPNS', 'professor': 'Seleksi CPNS', 'licenca': 'Seleksi CPNS',
               'vestibular': 'Sekolah kedinasan', 'outro': 'Sekolah kedinasan'},
    'tabs': ['Seleksi CPNS', 'Sekolah kedinasan', 'Semua'],
    'tabs_all': 'Semua',
    'names': {'skd-cpns': 'SKD CPNS', 'skd-sekolah-kedinasan': 'SKD Sekolah Kedinasan'},
    'orgs': {'skd-cpns': 'Kementerian PANRB / BKN', 'skd-sekolah-kedinasan': 'Kementerian PANRB'},
    'notes': {},
    'k_nof': '{n} dari {o}',
    'map_video_q': 'pembahasan {exam} {year} soal {q}',
    't_and': ' dan ',
    't_title_n': 'Kunci jawaban {ex} {y} paket {a} dan {b}: cocokkan jawabanmu',
    't_title_1': 'Kunci jawaban {ex} {y} paket {a}: cocokkan jawabanmu',
    't_title_0': 'Kunci jawaban {ex} {y}{secs}: cocokkan jawabanmu',
    't_desc': '{ex} {y} – {what}. Kunci jawaban resmi{cads}: tandai jawabanmu di lembar jawaban online dan lihat langsung berapa yang benar.',
    't_desc_cads': ' paket {c}',
    't_nq': '{n} soal', 't_q': 'soal',
    't_cad_h': ': kunci jawaban dan koreksi',
    't_nopt': '{n} pilihan ({a}–{b})',
    't_secs': '{s}: soal {a} sampai {b}',
    't_faq_score_q': 'Bagaimana cara penilaian {ex}?',
    't_faq_tri_q': 'Berapa jawaban benar yang dibutuhkan di {ex} {y}?',
    't_faq_tri_a': 'Tergantung cara penilaiannya: {tri}',
    't_years_q': 'Tahun berapa saja {ex} yang tersedia di sini?',
    't_years_a': 'Tahun yang kunci jawaban resminya sudah kami cocokkan punya tombol ▶. Tahun lain tampil sebagai “{prep}” sampai kunci resminya selesai kami periksa.',
    't_about_ex': 'Tentang {ex}',
    't_ncad': '{n} paket soal',
    't_home_title': 'SKD CPNS & UTBK-SNBT: kunci jawaban dan kalkulator nilai | {site}',
    't_cad_faq_q': 'Bagaimana mencocokkan jawaban {ex} {y} {cad}?',
    't_cad_faq_a': 'Buka bagian “{cad}” di halaman ini lalu ketuk ▶. Lembar jawaban sudah berisi kunci resmi untuk paket itu{ann}.',
    't_cad_faq_ann': '; soal yang dianulir ({q}) dihitung benar untuk semua peserta',
    't_card_only': 'Lembar jawaban dengan kunci',
    't_card_only_note': 'Naskah soal tidak dipublikasikan. Tandai jawaban yang kamu pilih saat ujian, lalu hasilnya langsung keluar.',
    'ban_new': 'Baru: kunci jawaban {exam} {year}',
    'ban_sub': '{n} paket soal · kunci resmi · hasil langsung',
    'solve_h': 'Ujian untuk dicocokkan', 'solve_sd': 'Pilih menurut jenis atau nama ujian',
    'latest_h': 'Baru ditambahkan', 'most_h': 'Paling sering dicocokkan',
    'most_empty': 'Ujian yang paling sering dicocokkan akan muncul di sini.',
    'about_h': 'Tentang bagian ini',
    'about': 'Kami mengumpulkan kunci jawaban resmi yang diterbitkan penyelenggara ujian dan mencocokkannya dulu sebelum dipublikasikan. Kamu menandai jawaban di browser, tanpa daftar, dan langsung melihat berapa yang benar. Nilai resmi dan kelulusan hanya ditentukan oleh panitia seleksi. Ujian di daftar ini tampil sebagai “dalam persiapan” sampai kunci resminya selesai kami periksa.',
    'prep': 'dalam persiapan',
    'resolve': '▶ Cocokkan', 'write': '✎ Tulis',
    'year_col': 'Tahun', 'files_col': 'Soal & kunci jawaban', 'tab_all': 'Semua', 'essay_tab': 'Esai',
    'list_h1': '{exam} <b>kunci jawaban</b> {y0}–{y1}',
    'list_title': 'Kunci jawaban {exam} {y0}–{y1}: cocokkan jawabanmu online',
    'list_desc': 'Kunci jawaban resmi {exam} ({org}): tandai jawabanmu di lembar jawaban online dan lihat langsung berapa yang benar.',
    'chips_org': '{org} · resmi', 'chips_q': '{n} soal', 'chips_opt': '{n} pilihan', 'chips_days': '{n} bagian', 'chips_essay': 'Esai',
    'saved_h': '⭐ Ujian tersimpan', 'saved_empty': 'Ketuk ☆ di sebuah ujian untuk menyimpannya di sini. Hanya tersimpan di perangkat ini.',
    'save': '☆ Simpan ujian', 'saved': '★ Tersimpan',
    'round_title': 'Kunci jawaban resmi {exam} {year}: cocokkan jawabanmu',
    'round_desc': 'Kunci jawaban resmi {exam} {year} ({org}). Tandai jawabanmu di lembar jawaban dan lihat langsung berapa yang benar.',
    'round_h1': '{exam} {year} <b>kunci jawaban per paket</b>',
    'round_lead': 'Kunci jawaban resmi {exam} {year} ({org}). Pilih paket soalmu; ▶ Cocokkan membuka lembar jawaban dan hasilnya langsung keluar.',
    'applied': 'Ujian tanggal {d}',
    'pick_part': 'Pilih paket soalmu (tertera di naskah soal). ▶ Cocokkan membuka lembar jawaban; setelah selesai diisi, hasilnya langsung terlihat.',
    'file_prova': 'Naskah soal', 'file_gab': 'Kunci jawaban resmi', 'file_essay': 'Esai: topik dan teks ada di naskah soal', 'official': 'file resmi',
    'whole': '▶ {part} lengkap · {n} soal{t}',
    'r_whole': 'Ujian lengkap',
    'map_h': 'Jawaban sekilas', 'map_hint': 'Ketuk nomor untuk melihat jawabannya',
    'map_info': 'Ketuk nomor untuk melihat jawaban resmi dan mencari pembahasannya.',
    'annulled': 'dianulir', 'open_item': 'tidak dinilai', 'gab': 'Kunci',
    'vote_h': 'Bagaimana ujiannya?', 'vote_note': 'Pilihanmu disimpan di perangkat ini.',
    'votes': ['Sangat sulit', 'Sulit', 'Sedang', 'Mudah', 'Sangat mudah'],
    'how_h': 'Seperti apa ujian {exam} {year}',
    'how_resolver_h': 'Cara kerja “Cocokkan”',
    'how_resolver': 'Ketuk ▶ Cocokkan di samping paket soalmu. Jendela baru terbuka dengan lembar jawaban dan jam. Tandai jawaban yang kamu pilih saat ujian, lalu dengan “Selesai” kamu langsung melihat berapa yang benar.',
    'tri_h': 'Kenapa nilai tidak sama dengan jumlah jawaban benar',
    'tri': 'Kalau ujian memakai nilai berbeda per soal atau rumus lain, nilainya tidak sama dengan jumlah jawaban benar. Karena itu kami menampilkan jumlah benar, salah, dan kosong.',
    'faq': [
        ['Dari mana kunci jawabannya?', 'Dari kunci jawaban resmi yang diterbitkan {org}. Soal yang dianulir dihitung benar.'],
        ['Bisakah saya mencocokkan sebagian saja?', 'Bisa. Kamu boleh menekan “Selesai” kapan saja; soal yang belum ditandai dihitung kosong.'],
        ['Paket soal saya berbeda. Apakah tetap bisa?', 'Pilih paket soalmu di daftar: setiap paket punya kunci sendiri karena urutan soalnya berbeda.'],
        ['Apakah hasilnya menunjukkan saya lulus?', 'Tidak. Kamu hanya melihat jumlah jawaban benar. Kelulusan dan nilai resmi ditentukan oleh panitia seleksi.'],
    ],
    'other_years': '{exam}: tahun lain', 'see_also': 'Lihat juga',
    'src': 'Sumber: {org} – kunci jawaban resmi ({lic}).',
    'lang_choice': 'Bahasa asing', 'lang_opts': {},
    'r_title': '{exam} {year} · {part}',
    'r_pause': 'Jeda', 'r_resume': 'Lanjut', 'r_side': '⧉ Berdampingan', 'r_newtab': 'Buka soal di tab baru', 'r_close': '✕ Tutup', 'r_finish': 'Selesai',
    'r_card': 'Lembar jawaban', 'r_card_hint': 'Tandai jawabanmu. Ketuk lagi untuk menghapus tanda.',
    'r_done': 'Semua sudah ditandai!', 'r_done_s': 'Selesaikan sekarang atau periksa sekali lagi.', 'r_done_go': 'Cocokkan sekarang', 'r_done_no': 'Periksa lagi',
    'r_tools': {'view': 'Lihat', 'tx': 'T Teks', 'pen': '✎ Pensil', 'pen2': 'Pulpen merah', 'ul': 'Garis bawah', 'hl': 'Stabilo', 'er': 'Penghapus',
                'undo': '↶', 'redo': '↷', 'clear': 'Hapus semua'},
    'r_page': 'hlm.',
    'r_iframe_note': 'Soal dibuka dari situs resmi. Kalau tidak tampil di sini, pakai “Buka soal di tab baru” atau “Berdampingan”. Pensil dan stabilo menggambar di lapisan catatan di atasnya.',
    'r_nopdf': 'Naskah soal ujian ini tidak dipublikasikan. Tandai di kanan jawaban yang kamu pilih saat ujian: koreksinya memakai kunci jawaban resmi.',
    'r_res_h': 'Hasil', 'r_ok': 'Benar', 'r_wrong': 'Salah', 'r_blank': 'Kosong', 'r_by_area': 'Per bagian',
    'r_wrong_list': 'Salah atau kosong', 'r_redo': 'Ulangi yang salah saja', 'r_again': 'Mulai dari awal',
    'r_video': '▶ Cari video pembahasan', 'r_video_q': 'pembahasan {exam} {year} soal {q}', 'r_sisu': 'Hitung nilai',
    'r_hist_h': 'Riwayat', 'r_hist_empty': 'Hasil koreksimu akan muncul di sini.',
    'r_autosave_h': 'Tersimpan otomatis',
    'r_autosave': ['Tanda jawaban dan sisa waktu disimpan: lain kali akan muncul “Lanjut”.', 'Coretan pensil dan stabilo disimpan per ujian.',
                   'Setiap koreksi masuk ke riwayat, lengkap dengan “Ulangi yang salah saja”.'],
    'r_continue': 'Ada koreksi yang belum selesai. Mau lanjut dari terakhir kali?', 'r_continue_yes': 'Lanjut', 'r_continue_no': 'Mulai dari awal',
    'r_other_years': 'Ujian yang sama, tahun lain',
    'r_timeup': 'Waktu habis. Ujian sudah dikoreksi.',
    'r_annulled_note': 'Soal yang dianulir dihitung benar.',
    'e_title': '{exam} {year} · Esai', 'e_start': 'Mulai', 'e_theme': 'Topik',
    'e_theme_note': 'Topik dan teks ada di naskah soal resmi. Buka naskahnya untuk membaca perintahnya.',
    'e_open_pdf': 'Buka naskah soal resmi', 'e_open_rubric': 'Kriteria penilaian resmi', 'e_sheet': 'Lembar esai', 'e_lines': '{n} baris',
    'e_modes': ['Baris', '✎ Pensil', '⌨ Keyboard'], 'e_ph': 'Tulis di sini seperti di lembar resmi…', 'e_count': '{l} baris · {w} kata', 'e_limit': '{lim}',
    'e_send': 'Selesai dan nilai', 'e_self_h': 'Nilai sendiri dengan kriteria resmi',
    'e_self_note': 'Untuk setiap kriteria, pilih tingkat yang dicapai tulisanmu menurut kriteria penilaian resmi.',
    'e_total': 'Perkiraan nilai', 'e_tips_h': 'Sebelum selesai', 'e_video': '▶ Video tentang esai', 'e_video_q': '{exam} {year} esai',
    'e_clear': 'Hapus lembar', 'e_saved': 'Draf tersimpan di perangkat ini',
    'side_upcoming': '📅 Ujian mendatang', 'side_upcoming_sm': '· tanggal resmi', 'side_solve': '⭐ Cocokkan sekarang', 'side_saved': '⭐ Ujian tersimpan',
    'solve_slug': 'cocokkan.html', 'essay_slug': 'esai.html',
    'upcoming': [],
}
missing = set(ES['exam']) - set(E) - {'abbr', 'full', 'abbr_fmt', 'full_fmt', 'names', 'orgs', 'notes'}  # 줄임말·정식 이름·화면 이름은 나라마다 고르는 칸 (2026-12-23)
assert not missing, missing
D['exam'] = E

# ------------------------------------------------------------------ 검사: 스페인어 글자가 그대로 남은 곳 없음
NEUTRAL = {'↶', '↷', 'A–Z', '{exam} {year} · {part}', '{lim}', 'WhatsApp', 'Facebook', 'X', 'Telegram', 'Instagram', 'SMS', 'Android', 'iPhone', 'Email', 'Gratis', '/report-error.html'}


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

out = os.path.join(HERE, 'id.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
