"""Malaysia – Kalkulator Cukai Pendapatan (Bahasa Melayu), diperkaya 11 Disember 2026.
Contoh dikira dengan formula kalkulator (dibina semula dalam Python: kira()).

Pembetulan / tambahan kalkulator (id input m dan o kekal):
- Pelepasan PERKESO RM350 hanya ditolak daripada caruman PERKESO; LHDN menyatakan had RM350 meliputi caruman di bawah
  Akta 4 DAN Akta 800 (SIP). Kini min(PERKESO + SIP, 350). Pepijat yang sama ada di /my/income-tax-calculator.html
  -> build/patch_my_socso_eis.py.
- Caruman PERKESO/SIP dihadkan kepada jumlah maksimum rasmi RM29.75 dan RM11.90 sebulan (dahulu 0.5%/0.2% x RM6,000 =
  RM30.00/RM12.00).
- Baharu: pasangan tiada pendapatan (pelepasan RM4,000 + rebat RM800 jika pendapatan bercukai <= RM35,000),
  bilangan anak bawah 18 tahun (RM2,000 seorang), zakat/fitrah (rebat ringgit demi ringgit, setakat cukai).

Sumber rasmi, disemak 11 Disember 2026:
- hasil.gov.my Kadar Cukai (?p=8319): jadual TT 2023, 2024 & 2025: 0-5,000 0%; 5,001-20,000 1%; 20,001-35,000 3%;
  35,001-50,000 6%; 50,001-70,000 11%; 70,001-100,000 19%; 100,001-400,000 25%; 400,001-600,000 26%;
  600,001-2 juta 28%; > 2 juta 30%.
- MOF Belanjawan 2026 "Tax Measures" (belanjawan.mof.gov.my/pdf/belanjawan2026/ucapan/tax-measures.pdf): tiada perubahan
  kadar individu untuk TT 2026; pelepasan TT 2026: vaksin semua vaksin berdaftar NPRA (had RM1,000), yuran taska/tadika RM3,000
  kekal + pusat jagaan harian/transit anak hingga 12 tahun, intervensi awal kecacatan pembelajaran RM6,000 -> RM10,000,
  insurans hayat RM3,000 diperluas kepada anak, RM2,500 kelestarian alam + CCTV/pengisar sisa makanan (TT 2026-2027),
  yuran masuk tarikan pelancongan/program budaya hingga RM1,000.
- hasil.gov.my Pelepasan Cukai (TT 2025, dikemas kini 26/06/2026): individu RM9,000; KWSP RM4,000 + insurans hayat RM3,000
  (jumlah RM7,000); PERKESO RM350 (Akta 4 atau Akta 800 SIP 2017); gaya hidup RM2,500; sukan RM1,000; pasangan RM4,000;
  anak bawah 18 RM2,000; anak 18+ belajar sepenuh masa RM2,000 / pengajian tinggi RM8,000; anak OKU RM8,000; ibu bapa
  perubatan RM8,000; SSPN RM8,000; PRS/anuiti RM3,000; insurans pendidikan/perubatan RM4,000; yuran taska RM3,000;
  pendidikan sendiri RM7,000; perubatan penyakit serius RM10,000; OKU RM7,000; pinjaman rumah pertama RM7,000/RM5,000.
- hasil.gov.my Rebat: RM400 individu jika pendapatan bercukai tidak melebihi RM35,000; RM800 jika pasangan tiada
  pendapatan / taksiran bersama; zakat/fitrah setakat cukai kena dibayar.
- hasil.gov.my Pengenalan Cukai Pendapatan Individu: perlu daftar jika pendapatan penggajian melebihi RM37,333 setahun
  (RM3,111 sebulan) atau ada PCB; bukan pemastautin 30% rata tanpa pelepasan; PCB boleh jadi cukai muktamad.
- hasil.gov.my Program Memfail BN 2026: BE 30 April 2026 (e-Filing 15 Mei 2026); B 30 Jun (e-Filing 15 Julai).
- kwsp.gov.my Caruman: pekerja 11%; majikan 13% (gaji <= RM5,000) / 12% (> RM5,000), bawah 60 tahun; 60+ pekerja 0%.
- perkeso.gov.my Buku Panduan 2025: Jenis Pertama pekerja 0.5% (Keilatan), majikan 1.75%; SIP 0.2% + 0.2%; siling gaji
  RM6,000; caruman pekerja maksimum RM29.75 (Akta 4) dan RM11.90 (SIP).
- Bernama 9/10/2026: Belanjawan 2027 cadang pelepasan individu RM9,000 -> RM12,000 (cadangan; TT tidak dinyatakan).
Tidak dimasukkan (tak dapat disahkan daripada sumber rasmi hari ini): jadual kadar baharu Belanjawan 2027 (dokumen MOF
2027 tidak dapat dimuat), peraturan 182 hari pemastautin, jadual PCB/e-PCB tepat, pembundaran jadual KWSP/PERKESO.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/my/kalkulator-cukai-pendapatan.html'
CHK = '11 Disember 2026'

T = [(5000, 0), (20000, .01), (35000, .03), (50000, .06), (70000, .11), (100000, .19), (400000, .25), (600000, .26),
     (2000000, .28), (float('inf'), .30)]


def prog(x):
    t, lo = 0.0, 0.0
    for hi, r in T:
        if x > lo: t += (min(x, hi) - lo) * r
        lo = hi
    return max(0.0, t)


def kira(m, o=0, sp=0, k=0, z=0):
    g = 12 * m
    epf = .11 * g
    so = 12 * min(m * .005, 29.75)
    eis = 12 * min(m * .002, 11.90)
    rel = 9000 + min(epf, 4000) + min(so + eis, 350) + (4000 if sp else 0) + 2000 * k + o
    ch = max(0, g - rel)
    t0 = prog(ch)
    reb = min(t0, 800 if sp else 400) if ch <= 35000 else 0
    t1 = t0 - reb
    zr = min(t1, z)
    tax = t1 - zr
    net = (g - epf - so - eis - tax - z) / 12
    return dict(m=m, g=g, epf=epf, so=so, eis=eis, rel=rel, ch=ch, t0=t0, reb=reb, zr=zr, tax=tax, net=net,
                eff=tax / g if g else 0)


def rm(x, d=0):
    return f'RM{x:,.{d}f}'


AMTS = [2500, 3500, 4000, 5000, 6000, 7000, 10000, 15000, 20000]
R = {a: kira(a) for a in AMTS}
R7 = R[7000]
assert abs(R7['tax'] - 3823.5) < .01 and abs(R7['net'] - 5869.725) < .01, R7
K7 = kira(7000, sp=1, k=2)
L7 = kira(7000, o=2500 + 1000 + 3000)
Z7 = kira(7000, z=1200)
C1 = kira(4020); C2 = kira(4030)
P28 = kira(4000, sp=1)

ex_rows = [[rm(a), rm(r['epf'] / 12, 2), rm((r['so'] + r['eis']) / 12, 2), rm(r['ch']), rm(r['tax'], 2),
            (f"{r['eff'] * 100:.2f}%" if r['eff'] < .01 else f"{r['eff'] * 100:.1f}%"), '<b>' + rm(r['net'], 2) + '</b>'] for a, r in R.items()]

form = '''<form class="card" id="form" onsubmit="return false"><h2>Maklumat anda</h2><label class="f"><span>Gaji kasar bulanan (RM)</span><input id="m" inputmode="decimal" value="7,000"><small>Gaji pokok dan elaun tetap sebulan, sebelum KWSP dan PCB.</small></label><label class="f"><span>Pelepasan cukai lain setahun (RM), cth. gaya hidup, insurans</span><input id="o" inputmode="decimal" value="0"><small>Jangan masukkan pelepasan individu, KWSP, PERKESO, pasangan atau anak. Itu sudah dikira.</small></label><label class="f"><span>Pasangan tiada pendapatan</span><select id="sp"><option value="0" selected>Tidak / taksiran berasingan</option><option value="1">Ya (pelepasan pasangan RM4,000)</option></select></label><label class="f"><span>Bilangan anak bawah 18 tahun</span><input id="k" inputmode="decimal" value="0"><small>RM2,000 seorang (anak belum berkahwin).</small></label><label class="f"><span>Zakat atau fitrah setahun (RM)</span><input id="z" inputmode="decimal" value="0"><small>Ditolak terus daripada cukai (rebat), bukan daripada pendapatan.</small></label></form>'''

calc = '''function calc(){const m=num('m'),g=m*12,sp=$('sp')&&$('sp').value==='1',k=Math.max(0,Math.round(num('k'))),z=Math.max(0,num('z'));
 if(m<=0)return big('Gaji bersih sebulan','—','Masukkan gaji kasar bulanan');
 const epf=g*.11,so=Math.min(m*.005,29.75)*12,eis=Math.min(m*.002,11.9)*12,rso=Math.min(so+eis,350);
 const rel=9000+Math.min(epf,4000)+rso+(sp?4000:0)+2000*k+Math.max(0,num('o')),ch=Math.max(0,g-rel);
 const t0=prog(ch,T),reb=ch<=35000?Math.min(t0,sp?800:400):0,t1=t0-reb,zr=Math.min(t1,z),tax=t1-zr,net=g-epf-so-eis-tax-z;
 const rows=[['KWSP (11%)',mf(-epf/12,2)+' / bulan','neg'],['PERKESO (0.5%)',mf(-so/12,2)+' / bulan','neg'],['SIP (0.2%)',mf(-eis/12,2)+' / bulan','neg'],['Jumlah pelepasan',mf(rel)],['Pendapatan bercukai',mf(ch)],['Cukai mengikut kadar',mf(t0,2)]];
 if(reb>0)rows.push(['Rebat '+(sp?'RM800 (pasangan)':'RM400'),mf(-reb,2),'neg']);
 if(z>0)rows.push(['Rebat zakat',mf(-zr,2),'neg'],['Zakat dibayar',mf(-z/12,2)+' / bulan','neg']);
 rows.push(['Cukai pendapatan setahun',mf(tax,2),'neg'],['Kadar cukai efektif',g?pc(tax/g,1):'0%'],['Anggaran PCB sebulan',mf(tax/12,2)],['Gaji bersih setahun',mf(net,2),'t']);
 return big('Gaji bersih sebulan',mf(net/12,2),'cukai setahun '+mf(tax,2))+kv(rows)+'<p class="note">Kadar TT 2026 (sama seperti TT 2025), pekerja pemastautin bawah 60 tahun. Caruman PERKESO dan SIP dianggarkan daripada peratusan; jadual rasmi menggunakan julat gaji, jadi beza beberapa sen adalah biasa.</p>'}'''

FAQ = [
    ("Berapa cukai bagi gaji RM7,000 sebulan di Malaysia?",
     f"Tanpa pelepasan tambahan, cukai setahun ialah <b>{rm(R7['tax'], 2)}</b>, kira-kira RM319 sebulan. Pendapatan bercukai ialah {rm(R7['ch'])}, dan gaji bersih selepas KWSP, PERKESO, SIP dan cukai lebih kurang {rm(R7['net'], 2)} sebulan."),
    ("Gaji berapa baru kena bayar cukai pendapatan?",
     f"Mengikut kalkulator ini, pekerja bujang tanpa pelepasan lain mula ada cukai sekitar RM3,470 sebulan. Di bawah itu, rebat RM400 menghapuskan cukai. LHDN pula meminta anda mendaftar fail cukai jika pendapatan penggajian melebihi RM37,333 setahun (RM3,111 sebulan), walaupun cukai akhirnya sifar."),
    ("Adakah kadar cukai 2026 berubah berbanding 2025?",
     "Tidak. Belanjawan 2026 tidak mengubah kadar cukai individu pemastautin. Jadual 0% hingga 30% yang digunakan untuk TT 2023, 2024 dan 2025 terus terpakai bagi pendapatan tahun 2026."),
    ("Adakah KWSP mengurangkan cukai?",
     "Ya, tetapi hanya hingga RM4,000 setahun. Pada kadar 11%, had ini sudah penuh apabila gaji sekitar RM3,031 sebulan. Caruman sukarela atau insurans hayat boleh dituntut lagi hingga RM3,000, jadi jumlah bagi kumpulan ini ialah RM7,000."),
    ("Apa beza pelepasan dan rebat cukai?",
     "Pelepasan mengurangkan pendapatan sebelum cukai dikira, jadi nilainya bergantung pada kadar anda. Rebat ditolak terus daripada cukai. RM400 rebat bernilai RM400 penuh, manakala RM2,500 pelepasan gaya hidup hanya menjimatkan RM275 bagi orang dalam kadar 11%."),
    ("Kenapa gaji naik sedikit tetapi gaji bersih turun?",
     f"Kerana rebat RM400 hilang serta-merta sebaik pendapatan bercukai melepasi RM35,000. Contohnya, gaji {rm(4020)} memberi baki {rm(C1['net'], 2)} sebulan, tetapi {rm(4030)} hanya {rm(C2['net'], 2)}. Satu tuntutan pelepasan kecil sudah cukup untuk turun semula di bawah RM35,000."),
    ("Zakat ditolak daripada pendapatan atau daripada cukai?",
     f"Daripada cukai, ringgit demi ringgit, tetapi tidak boleh melebihi cukai yang perlu dibayar. Jika gaji RM7,000 dan anda membayar zakat RM1,200 setahun, cukai turun daripada {rm(R7['tax'], 2)} kepada {rm(Z7['tax'], 2)}."),
    ("Adakah PCB sama dengan cukai sebenar?",
     "PCB ialah potongan cukai bulanan yang dibuat majikan. Jika anda bekerja dengan seorang majikan sahaja dan tidak memilih taksiran bersama, PCB boleh menjadi cukai muktamad. Jika ada pelepasan yang tidak dimaklumkan kepada majikan, tuntutlah dalam Borang BE untuk mendapat bayaran balik."),
    ("Bila tarikh akhir hantar Borang BE?",
     "Bagi TT 2025, tarikh akhir Borang BE ialah 30 April 2026, dengan tempoh lanjutan e-Filing hingga 15 Mei 2026. Bagi TT 2026, LHDN biasanya mengumumkan program memfail pada awal tahun 2027."),
    ("Pelepasan individu naik kepada RM12,000?",
     "Itu cadangan Belanjawan 2027 yang dibentangkan pada 9 Oktober 2026. Ia masih cadangan dan perlu diluluskan dahulu, jadi kalkulator ini masih menggunakan RM9,000 untuk TT 2026. Kami akan mengemas kini selepas butiran rasminya diwartakan."),
]

summary = (f'<p><b>Ringkasnya:</b> bagi tahun taksiran 2026, kadar cukai pemastautin Malaysia kekal <b>0% hingga 30%</b>, '
           f'dengan pelepasan individu RM9,000 dan rebat RM400 jika pendapatan bercukai RM35,000 ke bawah. '
           f'Pekerja bujang bergaji <b>RM7,000</b> sebulan membayar kira-kira <b>{rm(R7["tax"], 2)}</b> cukai setahun dan membawa pulang '
           f'sekitar {rm(R7["net"], 2)} sebulan selepas KWSP, PERKESO dan SIP.</p>')

art = summary + f'''
<h2 id="contoh">Berapa cukai pada gaji biasa?</h2>
<p>Jadual di bawah dikira dengan kalkulator di atas untuk pekerja bujang, bawah 60 tahun, tiada anak dan tiada pelepasan selain yang automatik (individu, KWSP, PERKESO). "Kadar efektif" ialah cukai dibahagi gaji kasar setahun. Itulah peratusan sebenar yang anda bayar, bukan kadar kumpulan tertinggi anda.</p>
<div id="ex-table">{table(['Gaji kasar / bulan', 'KWSP', 'PERKESO + SIP', 'Pendapatan bercukai', 'Cukai setahun', 'Kadar efektif', 'Gaji bersih / bulan'], ex_rows)}</div>
<p>Perhatikan lompatan antara RM4,000 dan RM5,000. Pada RM4,000, pendapatan bercukai masih di bawah RM35,000, jadi rebat RM400 menurunkan cukai kepada kurang RM200 setahun. Pada RM5,000 rebat itu hilang dan sebahagian pendapatan sudah masuk kumpulan 6%. Pada RM20,000 sebulan, kadar tertinggi anda 25%, tetapi kadar efektif masih sekitar {R[20000]['eff'] * 100:.0f}%.</p>

<h2 id="cara">Cara cukai dikira, langkah demi langkah</h2>
<p>Ambil gaji RM7,000 sebulan, atau RM84,000 setahun.</p>
<ol>
<li>KWSP 11% ialah {rm(R7['epf'])} setahun, tetapi yang boleh dituntut sebagai pelepasan hanya <b>RM4,000</b>.</li>
<li>PERKESO dan SIP: {rm(R7['so'], 2)} + {rm(R7['eis'], 2)} = {rm(R7['so'] + R7['eis'], 2)}. Pelepasan dihadkan kepada RM350.</li>
<li>Pelepasan individu RM9,000 diberi kepada semua pemastautin secara automatik.</li>
<li>Pendapatan bercukai: 84,000 − 9,000 − 4,000 − 350 = <b>{rm(R7['ch'])}</b>.</li>
<li>Cukai: RM3,700 untuk RM70,000 pertama, ditambah 19% atas baki RM650 (RM123.50). Jumlah <b>{rm(R7['tax'], 2)}</b>.</li>
<li>Rebat RM400 tidak diberi kerana pendapatan bercukai melebihi RM35,000.</li>
</ol>
<p><i>Pendapatan bercukai</i> ialah pendapatan selepas semua pelepasan ditolak. Kadar cukai dikenakan pada jumlah ini, bukan pada gaji kasar. Sebab itulah setiap pelepasan yang anda tuntut dalam Borang BE benar-benar mengurangkan cukai.</p>

<h2 id="kadar">Jadual kadar cukai individu pemastautin (TT 2025 dan 2026)</h2>
<p>Malaysia menggunakan cukai berperingkat. Setiap kadar hanya dikenakan pada bahagian pendapatan dalam kumpulan itu. Lajur terakhir menunjukkan jumlah cukai jika pendapatan bercukai anda tepat di hujung kumpulan, sebelum rebat.</p>
{table(['Pendapatan bercukai', 'Kadar', 'Cukai terkumpul di hujung kumpulan'], [
    ['RM0 – RM5,000', '0%', 'RM0'],
    ['RM5,001 – RM20,000', '1%', 'RM150'],
    ['RM20,001 – RM35,000', '3%', 'RM600'],
    ['RM35,001 – RM50,000', '6%', 'RM1,500'],
    ['RM50,001 – RM70,000', '11%', 'RM3,700'],
    ['RM70,001 – RM100,000', '19%', 'RM9,400'],
    ['RM100,001 – RM400,000', '25%', 'RM84,400'],
    ['RM400,001 – RM600,000', '26%', 'RM136,400'],
    ['RM600,001 – RM2,000,000', '28%', 'RM528,400'],
    ['Melebihi RM2,000,000', '30%', 'RM528,400 + 30% atas lebihan'],
])}
<p>Jadual ini digunakan sejak TT 2023 dan tidak diubah dalam Belanjawan 2026. Bukan pemastautin dikenakan kadar rata 30% tanpa sebarang pelepasan, jadi kalkulator ini tidak sesuai untuk mereka.</p>

<h2 id="pelepasan">Pelepasan yang paling kerap dituntut pekerja</h2>
<p>Senarai penuh LHDN ada lebih 20 butiran. Yang di bawah ialah yang paling biasa bagi orang bergaji. Semua amaun ialah had maksimum setahun.</p>
{table(['Pelepasan', 'Had (RM)', 'Catatan'], [
    ['Individu dan saudara tanggungan', '9,000', 'Automatik'],
    ['KWSP (wajib atau sukarela)', '4,000', 'Bersama insurans hayat, had RM7,000'],
    ['Insurans hayat / takaful keluarga', '3,000', 'TT 2026: termasuk polisi untuk anak'],
    ['PERKESO dan SIP', '350', 'Caruman pekerja sahaja'],
    ['Gaya hidup: buku, telefon, komputer, internet, kursus kemahiran', '2,500', ''],
    ['Sukan: peralatan, yuran gim, pertandingan', '1,000', 'Tambahan kepada gaya hidup'],
    ['Insurans pendidikan dan perubatan', '4,000', ''],
    ['PRS dan anuiti tertangguh', '3,000', ''],
    ['SSPN (simpanan bersih)', '8,000', ''],
    ['Pasangan tiada pendapatan / nafkah bekas isteri', '4,000', ''],
    ['Anak belum berkahwin bawah 18 tahun', '2,000 seorang', ''],
    ['Anak 18+ di institusi pengajian tinggi', '8,000 seorang', 'Bersyarat; kursus sepenuh masa'],
    ['Yuran taska / tadika', '3,000', 'TT 2026: termasuk pusat jagaan harian dan transit, anak hingga 12 tahun'],
    ['Perubatan ibu bapa', '8,000', ''],
    ['Pendidikan sendiri', '7,000', ''],
    ['Faedah pinjaman rumah pertama', '7,000 / 5,000', 'Perjanjian 2025–2027, rumah hingga RM500,000 / RM750,000'],
])}
<p>Belanjawan 2026 menambah beberapa perkara untuk TT 2026: semua vaksin yang berdaftar dengan NPRA boleh dituntut (had RM1,000), had intervensi awal bagi anak berkecacatan pembelajaran naik daripada RM6,000 kepada RM10,000, dan pelepasan kelestarian alam RM2,500 kini termasuk pengisar sisa makanan dan CCTV rumah. Simpan resit dan dokumen sokongan bagi setiap pelepasan yang dituntut, kerana LHDN boleh memintanya semasa audit.</p>

<h2 id="rebat">Rebat RM400 dan perangkap RM35,000</h2>
<p>Rebat berbeza daripada pelepasan. Ia ditolak terus daripada cukai. Jika pendapatan bercukai anda RM35,000 ke bawah, LHDN memberi rebat RM400. Jika pasangan anda tiada pendapatan, atau anda memilih taksiran bersama, jumlahnya RM800.</p>
<p>Masalahnya, rebat ini hilang sekali gus. Pada pendapatan bercukai RM35,000, cukai ialah RM600 − RM400 = RM200. Tambah satu ringgit sahaja, cukai menjadi RM600.06. Bagi pekerja bujang, sempadan ini jatuh sekitar gaji RM4,025 sebulan:</p>
{table(['Gaji kasar / bulan', 'Pendapatan bercukai', 'Cukai setahun', 'Gaji bersih / bulan'], [
    [rm(4020), rm(C1['ch']), rm(C1['tax'], 2), rm(C1['net'], 2)],
    [rm(4030), rm(C2['ch']), rm(C2['tax'], 2), rm(C2['net'], 2)],
])}
<p>Kenaikan RM10 sebulan menyebabkan gaji bersih turun kira-kira {rm(C1['net'] - C2['net'], 2)}. Kalau anda berada dekat sempadan ini, tuntut walau satu pelepasan kecil, contohnya yuran internet rumah atau buku di bawah gaya hidup, untuk kekal di bawah RM35,000.</p>
<p>Zakat dan fitrah juga rebat. Ia mengurangkan cukai ringgit demi ringgit, tetapi tidak melebihi cukai yang perlu dibayar. Jika zakat anda melebihi cukai, bakinya tidak dipulangkan.</p>

<h2 id="potongan">Potongan gaji selain cukai: KWSP, PERKESO dan SIP</h2>
{table(['Caruman', 'Pekerja', 'Majikan', 'Had'], [
    ['KWSP, bawah 60 tahun, gaji RM5,000 ke bawah', '11%', '13%', 'Tiada siling gaji'],
    ['KWSP, bawah 60 tahun, gaji melebihi RM5,000', '11%', '12%', 'Tiada siling gaji'],
    ['KWSP, warganegara 60 tahun ke atas', '0%', '4%', ''],
    ['PERKESO Jenis Pertama (Bencana Pekerjaan + Keilatan)', '0.5%', '1.75%', 'Gaji hingga RM6,000; pekerja maks. RM29.75'],
    ['SIP (Sistem Insurans Pekerjaan)', '0.2%', '0.2%', 'Gaji hingga RM6,000; pekerja maks. RM11.90'],
])}
<p>KWSP tiada siling, jadi orang bergaji RM15,000 tetap mencarum RM1,650 sebulan. Tetapi pelepasan cukainya tetap berhenti pada RM4,000 setahun. PERKESO dan SIP pula berhenti naik selepas gaji RM6,000. Itu sebabnya jumlah potongan PERKESO + SIP dalam jadual contoh sama sahaja dari RM6,000 ke atas.</p>
<p>Jadual rasmi KWSP dan PERKESO menggunakan julat gaji, bukan peratusan tepat. Slip gaji anda mungkin berbeza beberapa sen atau seringgit daripada kalkulator.</p>

<h2 id="situasi">Apa berubah jika…</h2>
<h3>…anda berkahwin, pasangan tidak bekerja, dan ada dua anak kecil?</h3>
<p>Pada gaji RM7,000, pelepasan pasangan RM4,000 dan dua anak (RM2,000 seorang) mengurangkan pendapatan bercukai kepada {rm(K7['ch'])}. Cukai turun daripada {rm(R7['tax'], 2)} kepada <b>{rm(K7['tax'], 2)}</b>, jimat {rm(R7['tax'] - K7['tax'], 2)} setahun. Kebanyakan jimat datang daripada kumpulan 11%, sebab pendapatan bercukai anda turun ke bawah RM70,000.</p>
<h3>…anda menuntut gaya hidup, sukan dan insurans hayat sepenuhnya?</h3>
<p>RM2,500 + RM1,000 + RM3,000 = RM6,500 pelepasan tambahan. Masukkan 6,500 dalam ruangan "pelepasan lain". Pada gaji RM7,000, cukai jatuh kepada {rm(L7['tax'], 2)}. Itu jimat {rm(R7['tax'] - L7['tax'], 2)}, kerana sebahagian besar RM6,500 itu keluar daripada kumpulan 11% dan 19%.</p>
<h3>…anda membayar zakat RM100 sebulan?</h3>
<p>Zakat RM1,200 setahun menurunkan cukai daripada {rm(R7['tax'], 2)} kepada {rm(Z7['tax'], 2)}. Gaji bersih selepas zakat dan cukai kekal {rm(Z7['net'], 2)} sebulan, sama seperti sebelumnya. Dari segi wang tunai, zakat sehingga jumlah cukai anda tidak menambah kos; ia hanya mengalihkan bayaran daripada LHDN kepada pusat zakat negeri.</p>
<h3>…gaji RM4,000 dan pasangan tiada pendapatan?</h3>
<p>Pendapatan bercukai turun kepada {rm(P28['ch'])} dan rebat menjadi RM800. Cukai ialah {rm(P28['tax'], 2)}. Bagi keluarga satu pendapatan pada tahap gaji ini, cukai pendapatan biasanya tiada langsung.</p>
<h3>…Belanjawan 2027 diluluskan?</h3>
<p>Belanjawan 2027 yang dibentangkan pada 9 Oktober 2026 mencadangkan pelepasan individu naik daripada RM9,000 kepada RM12,000, kali pertama dalam lebih sedekad. Ini masih cadangan yang perlu diluluskan melalui Rang Undang-undang Kewangan, dan tahun taksiran mula berkuat kuasa belum diumumkan secara rasmi. Kalkulator ini kekal pada RM9,000 untuk TT 2026. Untuk melihat kesannya secara kasar, masukkan 3,000 dalam ruangan "pelepasan lain".</p>

<h2 id="pcb">PCB, Borang BE dan bila perlu daftar</h2>
<p>PCB (Potongan Cukai Bulanan) ialah cukai yang majikan potong setiap bulan dan hantar kepada LHDN. Kalkulator ini menunjukkan "anggaran PCB sebulan", iaitu cukai setahun dibahagi 12. Jadual PCB sebenar dikira sedikit berbeza, jadi angka slip gaji boleh lari sedikit.</p>
<p>LHDN meminta anda mendaftar fail cukai jika pendapatan penggajian melebihi RM37,333 setahun (RM3,111 sebulan), atau jika gaji anda sudah dipotong PCB. Daftar melalui MyTax. Selepas itu, isytihar pendapatan setiap tahun dengan Borang BE (pekerja tanpa perniagaan). Bagi TT 2025, tarikh akhirnya 30 April 2026 dan e-Filing dilanjutkan hingga 15 Mei 2026. Mereka yang ada perniagaan menggunakan Borang B, dengan tarikh akhir 30 Jun.</p>
<p>Jika anda hanya ada seorang majikan sepanjang tahun dan tidak memilih taksiran bersama, PCB boleh menjadi cukai muktamad. Namun kalau ada pelepasan yang majikan tidak tahu, contohnya SSPN, yuran gim atau perubatan ibu bapa, hantar juga Borang BE. Jika PCB yang dipotong lebih tinggi daripada cukai sebenar, anda layak mendapat bayaran balik.</p>

<h2 id="soalan" style="margin-top:22px">Soalan lazim</h2>
''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sumber (disemak pada {CHK}): <a href="https://www.hasil.gov.my/en/?p=8319" rel="nofollow">LHDN – Kadar cukai individu pemastautin</a>; <a href="https://www.hasil.gov.my/individu/pelepasan-cukai/" rel="nofollow">LHDN – Pelepasan cukai</a>; <a href="https://www.hasil.gov.my/individu/kitaran-cukai-individu/lapor-pendapatan/rebat/" rel="nofollow">LHDN – Rebat</a>; <a href="https://www.hasil.gov.my/individu/pengenalan-cukai-pendapatan-individu/" rel="nofollow">LHDN – Pengenalan cukai pendapatan individu</a>; <a href="https://www.hasil.gov.my/wp-content/uploads/program-memfail-bn-bagi-tahun-2026.pdf" rel="nofollow">LHDN – Program Memfail Borang Nyata 2026</a>; <a href="https://belanjawan.mof.gov.my/pdf/belanjawan2026/ucapan/tax-measures.pdf" rel="nofollow">MOF – Langkah cukai Belanjawan 2026</a>; <a href="https://www.kwsp.gov.my/en/member/overview/contribution" rel="nofollow">KWSP – Kadar caruman</a>; <a href="https://perkeso.gov.my/images/dokumen/risalah/2025-BOOKLET_PERKESO_BM.pdf" rel="nofollow">PERKESO – Buku panduan 2025</a>; <a href="https://bernama.com/bm/news.php?id=2619246" rel="nofollow">Bernama – Belanjawan 2027: pelepasan individu RM12,000</a>. Contoh dikira dengan formula kalkulator ini. Anggaran sahaja, bukan nasihat cukai.</p>'''

out = build(P, 'Kalkulator Cukai Pendapatan Malaysia 2026: Kadar, Pelepasan, PCB',
            'Kira cukai pendapatan TT 2026: kadar 0–30%, pelepasan RM9,000, KWSP RM4,000, rebat RM400, pasangan, anak dan zakat. Dengan contoh gaji RM2,500–RM20,000.',
            art, FAQ, form=form, calc=calc)
add_top(out, [('Disediakan oleh', 'Kalkulator Hong Life'), ('Disemak', CHK), ('Sumber', 'LHDN, MOF, KWSP, PERKESO')],
        [('form', 'Kalkulator'), ('contoh', 'Cukai pada gaji biasa'), ('cara', 'Cara cukai dikira'), ('kadar', 'Jadual kadar cukai'),
         ('pelepasan', 'Pelepasan utama'), ('rebat', 'Rebat dan had RM35,000'), ('potongan', 'KWSP, PERKESO, SIP'),
         ('situasi', 'Apa berubah jika…'), ('pcb', 'PCB dan Borang BE'), ('soalan', 'Soalan lazim')], 'Dalam halaman ini',
        views=('#ex-table', 'ms'))
print(out)
for a, r in R.items(): print(a, {k: round(v, 2) for k, v in r.items()})
print('K7', round(K7['tax'], 2), 'L7', round(L7['tax'], 2), 'Z7', round(Z7['tax'], 2), round(Z7['net'], 2), 'P28', P28['ch'], P28['tax'])
