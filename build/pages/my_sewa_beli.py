"""Malaysia: kalkulator sewa atau beli (2026-12-09). Formula = pengiraan asal halaman (ekuiti pembeli ↔ pelaburan penyewa,
kompaun bulanan), dengan perubahan:
- medan baharu 'term' (tempoh pinjaman, tahun; dahulu tetap 25 tahun) dan 'rg' (kenaikan sewa; dahulu sama dengan kenaikan harga rumah);
- ansuran berhenti selepas tempoh pinjaman tamat (sama seperti build/patch_rvb_term.py), nilai negatif disekat;
- nilai lalai lebih munasabah untuk Malaysia: rumah RM500,000, sewa RM1,800, pendahuluan 10 %, pinjaman 35 tahun
  (had maksimum BNM 5.7.2013), harga rumah +3 %, sewa +2 %, kos pemilikan 1 %, pulangan pelaburan 5 % (andaian, bukan data rasmi).
Semakan (9 Disember 2026): BNM MPS 5.11.2026 (OPR 2.75 %), DOSM IHP Oktober 2026 (1.9 %; perumahan, air, elektrik 1.9 %),
LHDN slaid duti setem (Butiran 32(a) Jadual Pertama Akta Setem 1949: RM1/RM2/RM3/RM4 setiap RM100),
LHDN kadar CKHT (warganegara/PR: 30/20/15/0 %; bukan warganegara 30/30/30/10 %), BNM 3.11.2010 (LTV 70 % rumah ketiga),
BNM 5.7.2013 (tempoh maksimum 35 tahun).
Tidak dimasukkan (tidak dapat disahkan pada sumber rasmi hari ini): kadar duti setem perjanjian pinjaman, angka pengecualian
duti setem rumah pertama Belanjawan 2027 (hanya cadangan, dilaporkan media), Indeks Harga Rumah NAPIC terkini, kadar sewa purata."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/my/kalkulator-sewa-atau-beli.html'
CHK = '9 Disember 2026'


def rvb(pr, dp, mr, rent, yrs, app, own, inv, term, rg):
    L = pr * (1 - dp / 100); i = mr / 1200; n = term * 12
    pay = 0 if L <= 0 else (L * i / (1 - (1 + i) ** -n) if i else L / n)
    bal = L; port = pr * dp / 100; home = pr; ri = (1 + inv / 100) ** (1 / 12) - 1; ag = (1 + app / 100) ** (1 / 12)
    for k in range(round(yrs * 12)):
        pk = pay if k < n else 0
        bal = bal * (1 + i) - pay if k < n else 0
        o = home * own / 1200; port = port * (1 + ri) + (pk + o - rent); home *= ag
        if k % 12 == 11: rent *= 1 + rg / 100
    return home - max(0, bal), port, pay


def ansuran(L, r, yrs):
    i = r / 1200; n = yrs * 12
    return L * i / (1 - (1 + i) ** -n)


def g(x): return 'RM' + f'{x:,.0f}'


def setem(v):
    t = 0; bands = [(100000, .01), (400000, .02), (500000, .03), (float('inf'), .04)]; rest = v
    for w, r in bands:
        a = min(rest, w); t += a * r; rest -= a
        if rest <= 0: break
    return t


B = dict(pr=500000, dp=10, mr=4.2, rent=1800, yrs=10, app=3, own=1, inv=5, term=35, rg=2)


def run(**k):
    a = dict(B); a.update(k); return rvb(**a)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Angka anda</h2><label class="f"><span>Harga rumah (RM)</span><input id="pr" inputmode="decimal" value="500,000"></label><label class="f"><span>Bayaran pendahuluan (%)</span><input id="dp" inputmode="decimal" value="10"></label><label class="f"><span>Kadar pinjaman perumahan (% setahun)</span><input id="mr" inputmode="decimal" value="4.2"></label><label class="f"><span>Tempoh pinjaman (tahun)</span><input id="term" inputmode="decimal" value="35"></label><label class="f"><span>Sewa bulanan rumah setara (RM)</span><input id="rent" inputmode="decimal" value="1,800"></label><label class="f"><span>Berapa tahun anda akan tinggal</span><input id="yrs" inputmode="decimal" value="10"></label><label class="f"><span>Kenaikan harga rumah (%/tahun)</span><input id="app" inputmode="decimal" value="3"></label><label class="f"><span>Kenaikan sewa (%/tahun)</span><input id="rg" inputmode="decimal" value="2"></label><label class="f"><span>Kos pemilikan (cukai pintu, cukai tanah, insurans, penyelenggaraan, %/tahun)</span><input id="own" inputmode="decimal" value="1"></label><label class="f"><span>Pulangan pelaburan jika menyewa (%/tahun)</span><input id="inv" inputmode="decimal" value="5"></label></form>'''

calc = '''function calc(){const pr=Math.max(0,num('pr')),dp=Math.min(100,Math.max(0,num('dp'))),L=pr*(1-dp/100),i=num('mr')/1200,T=Math.max(1,Math.round(num('term')||35)),n=T*12,pay=L<=0?0:(i?L*i/(1-Math.pow(1+i,-n)):L/n),Y=Math.max(0,num('yrs')),M=Math.round(Y*12);
 let bal=L,port=pr*dp/100,rent=Math.max(0,num('rent')),home=pr;const ri=Math.pow(1+num('inv')/100,1/12)-1,ag=Math.pow(1+num('app')/100,1/12),rg=num('rg')/100,r0=rent,own0=pr*num('own')/1200;
 for(let k=0;k<M;k++){const pk=k<n?pay:0;bal=k<n?bal*(1+i)-pay:0;const own=home*num('own')/1200;port=port*(1+ri)+(pk+own-rent);home*=ag;if(k%12===11)rent*=1+rg}
 const buy=home-Math.max(0,bal),w=buy>=port;
 return big(w?'Membeli lebih menguntungkan sebanyak':'Menyewa lebih menguntungkan sebanyak',mf(Math.abs(buy-port)),'selepas '+nn(Y)+' tahun')+kv([['Ekuiti rumah (nilai rumah − baki pinjaman)',mf(buy),w?'pos':''],['Pelaburan penyewa',mf(port),w?'':'pos'],['Baki pinjaman ketika itu',mf(Math.max(0,bal))],['Ansuran bulanan ('+T+' tahun)',mf(pay)],['Kos sebulan pada bulan pertama jika membeli (ansuran + kos pemilikan)',mf(pay+own0)],['Sewa bulan pertama',mf(r0)]])+'<p class="note">Duti setem, yuran guaman, yuran penilaian dan kos pindah tidak dimasukkan.</p>'}'''

R = {}
cases = [('Nilai lalai (10 tahun)', {}), ('Tinggal 3 tahun sahaja', dict(yrs=3)), ('Tinggal 5 tahun', dict(yrs=5)),
         ('Tinggal 20 tahun', dict(yrs=20)), ('Kadar pinjaman 3.8%', dict(mr=3.8)), ('Kadar pinjaman 4.8%', dict(mr=4.8)),
         ('Pulangan pelaburan 7%', dict(inv=7)), ('Harga rumah naik 1% setahun', dict(app=1)),
         ('Sewa RM1,400 sahaja', dict(rent=1400)), ('Pendahuluan 20%', dict(dp=20)),
         ('3 tahun, harga rumah naik 1%', dict(yrs=3, app=1)), ('Harga naik 1% dan pulangan 7%', dict(app=1, inv=7))]
ex = []
for lab, k in cases:
    b, p, pay = run(**k); d = b - p; R[lab] = (b, p, pay, d)
    ex.append([lab, g(pay), g(b), g(p), ('Membeli ' if d >= 0 else 'Menyewa ') + g(abs(d))])
EXT = table(['Situasi', 'Ansuran bulanan', 'Ekuiti rumah', 'Pelaburan penyewa', 'Yang menang'], ex)
D = {k: v[3] for k, v in R.items()}
pay0 = R['Nilai lalai (10 tahun)'][2]

AN = []
for L in (300000, 450000, 600000, 900000):
    AN.append([g(L), g(ansuran(L, 4.0, 30)), g(ansuran(L, 4.0, 35)), g(ansuran(L, 4.5, 30)), g(ansuran(L, 4.5, 35))])
ANT = table(['Jumlah pinjaman', '4.0% – 30 tahun', '4.0% – 35 tahun', '4.5% – 30 tahun', '4.5% – 35 tahun'], AN)
tot30 = ansuran(450000, 4.0, 30) * 360; tot35 = ansuran(450000, 4.0, 35) * 420

ST = []
for v in (300000, 500000, 750000, 1000000, 1500000):
    ST.append([g(v), g(setem(v)), f'{setem(v) / v * 100:.2f}%'.replace('.', '.')])
STT = table(['Harga rumah', 'Duti setem surat cara pindah milik', 'Peratus daripada harga'], ST)

CK = table(['Bila rumah dijual', 'Warganegara / PR', 'Bukan warganegara'], [
    ['Dalam tempoh 3 tahun', '30%', '30%'], ['Tahun ke-4', '20%', '30%'], ['Tahun ke-5', '15%', '30%'], ['Tahun ke-6 dan seterusnya', '0%', '10%']])

yld = 1800 * 12 / 500000 * 100
art = f'''<h2 id="ringkas">Jawapan ringkas</h2>
<p>Dengan nilai lalai kalkulator ini (rumah RM500,000, pendahuluan 10%, pinjaman 35 tahun pada 4.2%, sewa rumah setara RM1,800 sebulan), selepas 10 tahun <b>{'membeli' if D['Nilai lalai (10 tahun)'] >= 0 else 'menyewa'}</b> menang lebih kurang {g(abs(D['Nilai lalai (10 tahun)']))}. Untuk 3 tahun sahaja, kelebihan membeli tinggal {g(D['Tinggal 3 tahun sahaja'])}, dan itu sebelum duti setem {g(setem(500000))} serta yuran guaman ditolak. Jika harga rumah pula naik hanya 1% setahun, kelebihan 3 tahun itu jatuh kepada {g(D['3 tahun, harga rumah naik 1%'])}, iaitu hampir sama, dan selepas kos membeli menyewa jelas lebih baik.</p>
<p>Di Malaysia ramai orang dibesarkan dengan nasihat “sewa itu bayar rumah orang lain”. Ada betulnya, tapi tak selalu. Jawapan sebenar bergantung pada tiga perkara: berapa lama anda akan duduk di rumah itu, kadar pinjaman yang bank beri, dan sama ada duit yang anda jimat dengan menyewa betul-betul dilaburkan.</p>

<h2 id="cara">Apa sebenarnya yang dibandingkan?</h2>
<p>Bayangkan dua orang kawan, Aina dan Hafiz, yang mahu tinggal di kawasan sama untuk tempoh yang sama.</p>
<p>Aina membeli. Dia bayar wang pendahuluan, kemudian ansuran bank setiap bulan. Dia juga tanggung cukai pintu, cukai tanah atau quit rent, insurans kebakaran, yuran penyelenggaraan kalau rumah strata, dan kos membaiki paip bocor atau cat semula. Semua kos ini dimasukkan sebagai peratus nilai rumah setahun (nilai lalai 1%). Di hujung tempoh, harta Aina ialah nilai rumah pada masa itu tolak baki pinjaman.</p>
<p>Hafiz menyewa. Duit pendahuluan yang tak dibelanjakan itu dilaburkan. Setiap bulan, kalau kos memiliki rumah lebih tinggi daripada sewa, Hafiz melaburkan bezanya. Kalau sewa pula lebih mahal, dia keluarkan daripada pelaburan. Hartanya di hujung tempoh ialah nilai pelaburan itu.</p>
<p>Kalkulator membandingkan kedua-dua jumlah. Satu syarat penting: Hafiz mesti disiplin. Kalau beza sebulan itu habis untuk makan di luar dan gajet baharu, kiraan penyewa hanya cantik di atas kertas.</p>

<h2 id="contoh">Contoh dengan andaian berbeza</h2>
<p>Semua baris bermula daripada nilai lalai di atas dan hanya menukar satu perkara. Angka dikira dengan formula halaman ini sendiri.</p>
<div id="examples">{EXT}</div>
<p>Perhatikan baris tempoh tinggal. Dalam 3 hingga 5 tahun pertama, sebahagian besar ansuran pergi kepada faedah, bukan pokok pinjaman. Bayaran bulan pertama untuk pinjaman RM450,000 pada 4.2% ialah {g(pay0)}, dan kira-kira {g(450000 * 4.2 / 1200)} daripadanya faedah. Itu sebabnya kelebihan membeli kecil pada tahun-tahun awal: {g(D['Tinggal 3 tahun sahaja'])} selepas 3 tahun dan {g(D['Tinggal 5 tahun'])} selepas 5 tahun, belum ditolak kos guaman dan duti setem.</p>
<p>Dalam contoh ini membeli menang kerana leveraj: dengan pendahuluan cuma 10%, setiap 1% kenaikan harga rumah dikira atas nilai penuh RM500,000. Kenaikan harga rumah ialah andaian paling penting. Jika ia hanya 1% setahun, kelebihan membeli selepas 10 tahun mengecil kepada {g(D['Harga rumah naik 1% setahun'])}. Jika pada masa sama Hafiz mendapat 7% daripada pelaburannya, menyewa pula ke depan {g(abs(D['Harga naik 1% dan pulangan 7%']))}. Jangan pilih satu nombor optimistik dan terus percaya.</p>

<h3 id="hasil">Sewa berbanding harga: semakan cepat</h3>
<p>Satu cara mudah: darabkan sewa sebulan dengan 12, kemudian bahagikan dengan harga rumah. Untuk contoh lalai, RM1,800 × 12 ÷ RM500,000 = <b>{yld:.1f}%</b> setahun. Ini dipanggil hasil sewa kasar. Apabila hasil sewa jauh lebih rendah daripada kadar pinjaman, menyewa biasanya lebih murah dalam jangka pendek. Banyak kondominium di Lembah Klang berada dalam situasi ini: harga tinggi, sewa agak rendah kerana banyak unit kosong bersaing mencari penyewa.</p>

<h2 id="ansuran">Berapa ansuran bulanan?</h2>
<p>Jadual di bawah dikira dengan formula pinjaman halaman ini. Insurans MRTA atau MLTA dan yuran pemprosesan tidak termasuk.</p>
{ANT}
<p>Tempoh lebih panjang menurunkan ansuran, tapi jumlah yang dibayar naik. Pinjaman RM450,000 pada 4.0% berjumlah kira-kira {g(tot30)} dalam 30 tahun, dan {g(tot35)} dalam 35 tahun. Lima tahun tambahan itu menelan lebih kurang {g(tot35 - tot30)} lagi. Kalau gaji mampu, pilih tempoh lebih pendek atau buat bayaran tambahan bila ada bonus.</p>
<p>Bank Negara Malaysia menetapkan tempoh maksimum pembiayaan hartanah <b>35 tahun</b> (langkah yang diumumkan pada 5 Julai 2013). Itulah sebab nilai lalai di sini 35 tahun. Bank juga menilai umur anda; tempoh sebenar mungkin lebih pendek jika anda sudah berumur.</p>

<h2 id="kadar">Kadar pinjaman dan OPR</h2>
<p>Kebanyakan pinjaman rumah di Malaysia berkadar terapung, dikira sebagai Kadar Asas Piawai (SBR) bank campur margin. SBR bergerak mengikut Kadar Dasar Semalaman (OPR) Bank Negara. Dalam Mesyuarat Jawatankuasa Dasar Monetari terakhir tahun ini pada 5 November 2026, BNM mengekalkan OPR pada <b>2.75%</b>.</p>
<p>Kalkulator ini menganggap kadar kekal sepanjang tempoh, jadi masukkan kadar sebenar dalam surat tawaran bank anda. Ingin menguji risiko? Naikkan kadar setengah mata peratus dan kira semula. Jika keputusan berubah daripada “beli” kepada “sewa” dengan perubahan sekecil itu, keputusan anda belum cukup kukuh.</p>

<h2 id="kos">Kos membeli yang tidak dalam kiraan</h2>
<p>Kalkulator hanya melihat ansuran, kos pemilikan dan nilai rumah. Kos sekali bayar semasa membeli perlu anda tolak sendiri daripada kelebihan membeli.</p>
<h3>Duti setem surat cara pindah milik (MOT)</h3>
<p>Mengikut Butiran 32(a) Jadual Pertama Akta Setem 1949, duti dikira atas harga belian atau nilai pasaran, yang mana lebih tinggi: RM1 bagi setiap RM100 untuk RM100,000 pertama, RM2 untuk RM400,000 berikutnya, RM3 untuk RM500,000 berikutnya, dan RM4 bagi baki melebihi RM1 juta.</p>
{STT}
<p>Rumah RM500,000 dikenakan {g(setem(500000))}. Jumlah ini dibayar secara tunai kerana lazimnya tidak dibiayai oleh bank. Perjanjian pinjaman juga dikenakan duti setem, dan pembeli rumah pertama mungkin layak dikecualikan. Kerajaan ada mencadangkan pengecualian rumah pertama dalam Belanjawan 2027; semak syarat terkini dengan LHDN atau peguam anda sebelum menandatangani SPA.</p>
<h3>Yuran guaman, penilaian dan pindah</h3>
<p>Ada yuran peguam untuk SPA dan perjanjian pinjaman, yuran penilai, deposit utiliti, kos lori pindah, langsir dan perabot. Untuk rumah subsale, cuba anggarkan sekitar beberapa peratus daripada harga, kemudian tolak daripada keputusan “membeli lebih menguntungkan”. Untuk tempoh pendek 2 hingga 5 tahun, kos inilah yang boleh memadamkan kelebihan kecil membeli, terutama jika harga rumah naik perlahan.</p>

<h2 id="jual">Kalau rumah dijual semula</h2>
<p>Keuntungan menjual hartanah dikenakan Cukai Keuntungan Harta Tanah (CKHT atau RPGT). Kadar untuk pelupusan mulai 1 Januari 2022 menurut LHDN:</p>
{CK}
<p>Maknanya, jika anda warganegara dan menjual dalam tahun ke-6 atau selepasnya, tiada CKHT. Jual dalam 3 tahun pertama dan untung RM60,000? Sebelum pelepasan dan kos yang dibenarkan ditolak, cukainya boleh mencecah RM18,000. Kalkulator ini menganggap rumah tidak dijual, jadi untuk tempoh pendek kesannya patut anda kira sendiri.</p>

<h2 id="rumah3">Rumah kedua, ketiga dan nisbah pinjaman</h2>
<p>Sejak November 2010, BNM mengehadkan nisbah pinjaman kepada nilai (LTV) maksimum <b>70%</b> untuk pembiayaan rumah ketiga dan seterusnya. Pelabur yang sudah ada dua pinjaman rumah perlu menyediakan sekurang-kurangnya 30% pendahuluan. Tukar medan pendahuluan kepada 30 untuk melihat kesannya: modal awal yang lebih besar bermakna penyewa juga ada lebih banyak wang untuk dilaburkan dalam perbandingan ini.</p>

<h2 id="inflasi">Berapa kenaikan harga dan sewa yang patut dimasukkan?</h2>
<p>Menurut Jabatan Perangkaan Malaysia (DOSM), inflasi keseluruhan Oktober 2026 ialah <b>1.9%</b> berbanding setahun lepas, dan kumpulan perumahan, air, elektrik, gas dan bahan api lain juga naik 1.9%. Nilai lalai di sini (harga rumah 3%, sewa 2%) ialah satu senario sederhana, bukan ramalan.</p>
<p>Harga rumah berbeza mengikut tempat. Teres di pinggir bandar yang permintaannya kuat boleh naik lebih cepat daripada kondominium di kawasan yang penuh unit baharu. Jika anda tidak pasti, cuba tiga senario: 1%, 3% dan 5%, kemudian lihat berapa banyak keputusan berubah.</p>

<h2 id="bila">Bila menyewa lebih masuk akal, dan bila membeli</h2>
<p>Menyewa biasanya menang bila anda mungkin bertukar kerja atau negeri dalam beberapa tahun, hasil sewa rendah berbanding harga rumah, kos sekali bayar semasa membeli besar, dan anda memang mampu melabur beza setiap bulan dengan konsisten.</p>
<p>Membeli lebih masuk akal bila anda pasti tinggal lama, katakan 10 tahun ke atas; pendahuluan sudah ada tanpa mengosongkan dana kecemasan; dan anda tak mahu risiko tuan rumah tiba-tiba menjual unit atau menaikkan sewa. Ketenangan itu sukar diletak harga, tapi ia nyata.</p>
<p>Nasihat jujur: sebelum membuat keputusan, kira semula dengan kadar pinjaman 0.5 mata lebih tinggi dan kenaikan harga rumah 2 mata lebih rendah. Jika membeli masih di depan, keputusan anda tahan senario buruk.</p>
'''

FAQ = [
    ('Lebih baik sewa atau beli rumah di Malaysia?', f'Bergantung pada tempoh tinggal, kadar pinjaman dan pulangan pelaburan. Untuk rumah RM500,000, pendahuluan 10%, pinjaman 4.2% selama 35 tahun dan sewa RM1,800, selepas 10 tahun {"membeli" if D["Nilai lalai (10 tahun)"] >= 0 else "menyewa"} menang kira-kira {g(abs(D["Nilai lalai (10 tahun)"]))}; untuk 3 tahun, {"membeli" if D["Tinggal 3 tahun sahaja"] >= 0 else "menyewa"} di depan {g(abs(D["Tinggal 3 tahun sahaja"]))} sebelum kos guaman dan duti setem.'),
    ('Berapa ansuran bulanan pinjaman rumah RM450,000?', f'Pada 4.0% selama 35 tahun kira-kira {g(ansuran(450000, 4.0, 35))} sebulan; selama 30 tahun {g(ansuran(450000, 4.0, 30))}. Insurans MRTA/MLTA tidak termasuk.'),
    ('Berapa duti setem untuk rumah RM500,000?', f'Duti setem surat cara pindah milik ialah {g(setem(500000))}: 1% untuk RM100,000 pertama (RM1,000) dan 2% untuk RM400,000 berikutnya (RM8,000), mengikut Butiran 32(a) Jadual Pertama Akta Setem 1949. Pengecualian rumah pertama mungkin terpakai.'),
    ('Berapa OPR sekarang?', 'Bank Negara Malaysia mengekalkan OPR pada 2.75% dalam mesyuarat 5 November 2026. Kadar pinjaman rumah terapung biasanya SBR bank campur margin.'),
    ('Berapa lama tempoh maksimum pinjaman rumah?', 'Bank Negara menetapkan tempoh maksimum 35 tahun untuk pembiayaan hartanah sejak Julai 2013. Bank mungkin memberi tempoh lebih pendek mengikut umur peminjam.'),
    ('Berapa pendahuluan minimum untuk rumah ketiga?', 'Untuk pinjaman rumah ketiga dan seterusnya, LTV maksimum ialah 70% (BNM, November 2010), jadi pendahuluan sekurang-kurangnya 30%.'),
    ('Adakah saya kena bayar cukai bila jual rumah?', 'Ya, CKHT dikenakan atas keuntungan. Bagi warganegara dan PR: 30% dalam 3 tahun pertama, 20% tahun ke-4, 15% tahun ke-5, 0% dari tahun ke-6. Bukan warganegara: 30% hingga tahun ke-5, 10% selepas itu.'),
    ('Kenapa kelebihan membeli kecil untuk tempoh pendek?', f'Pada tahun-tahun awal kebanyakan ansuran adalah faedah, jadi ekuiti bertambah perlahan, dan kos sekali bayar seperti duti setem belum terbayar balik. Dalam contoh lalai, kelebihan 3 tahun cuma {g(D["Tinggal 3 tahun sahaja"])}; jika harga rumah naik 1% setahun ia jatuh kepada {g(D["3 tahun, harga rumah naik 1%"])}.'),
    ('Apa yang berlaku selepas pinjaman habis dibayar?', 'Ansuran berhenti dan pemilik hanya menanggung kos pemilikan, manakala penyewa masih membayar sewa. Sebab itu tinggal lebih lama daripada tempoh pinjaman hampir selalu memihak kepada membeli.'),
    ('Berapa kenaikan sewa dan harga rumah yang patut saya masukkan?', 'Inflasi keseluruhan Malaysia ialah 1.9% pada Oktober 2026 (DOSM). Nilai lalai 3% untuk harga rumah dan 2% untuk sewa ialah senario sederhana; cuba juga 1% dan 5% untuk lihat julat keputusan.'),
]

art += '<h2 id="soalan" style="margin-top:22px">Soalan lazim</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Sumber (disemak pada {CHK}): <a href="https://www.bnm.gov.my/-/monetary-policy-statement-05112026" rel="nofollow">Bank Negara Malaysia – Kenyataan Dasar Monetari 5 November 2026</a>; <a href="https://www.dosm.gov.my/uploads/release-content/file_20261119071206.pdf" rel="nofollow">DOSM – Indeks Harga Pengguna Oktober 2026</a>; <a href="https://www.hasil.gov.my/wp-content/uploads/T2023_slaid-duti-setem.pdf" rel="nofollow">LHDN – Duti Setem (Butiran 32(a) Jadual Pertama Akta Setem 1949)</a>; <a href="https://www.hasil.gov.my/ckht/kadar-cukai-keuntungan-harta-tanah/" rel="nofollow">LHDN – Kadar Cukai Keuntungan Harta Tanah</a>; <a href="https://www.bnm.gov.my/-/langkah-langkah-untuk-menggalakkan-pasaran-harta-tanah-terus-stabil-dan-mampan-serta-pengurusan-kewangan-dan-hutang-isi-rumah-yang-kukuh" rel="nofollow">BNM – LTV 70% rumah ketiga (2010)</a>; <a href="https://www.bnm.gov.my/-/measures-to-further-promote-a-sound-and-sustainable-household-sector" rel="nofollow">BNM – tempoh maksimum 35 tahun (2013)</a>. Contoh dikira dengan formula kalkulator ini. Maklumat umum, bukan nasihat kewangan.</p>'''

TITLE = 'Kalkulator Sewa atau Beli Rumah 2026 – Ansuran, Duti Setem, OPR'
DESC = 'Bandingkan menyewa dan melabur dengan membeli rumah di Malaysia: tempoh pinjaman, kenaikan sewa, OPR 2.75%, duti setem, CKHT dan contoh angka sebenar.'
SUM = f'<b>Jawapan ringkas:</b> Untuk rumah RM500,000 dengan pendahuluan 10%, pinjaman 4.2% selama 35 tahun dan sewa RM1,800, selepas 10 tahun <b>{"membeli" if D["Nilai lalai (10 tahun)"] >= 0 else "menyewa"}</b> menang kira-kira <b>{g(abs(D["Nilai lalai (10 tahun)"]))}</b> (2026). Untuk 3 tahun kelebihan itu hanya {g(D["Tinggal 3 tahun sahaja"])} sebelum duti setem dan yuran guaman, dan boleh hilang jika harga rumah naik perlahan. OPR kini 2.75%.'

if __name__ == '__main__':
    print({k: round(v) for k, v in D.items()}, round(pay0))
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<p>Masukkan harga rumah, bayaran pendahuluan, kadar pinjaman perumahan, sewa rumah setara dan berapa lama anda akan tinggal.</p>',
                  '<p>Masukkan harga rumah, pendahuluan, kadar dan tempoh pinjaman, sewa rumah setara dan berapa lama anda akan tinggal.</p>')
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Disediakan oleh', 'Kalkulator Hong Life'), ('Disemak', CHK), ('Sumber', 'BNM, DOSM, LHDN')],
            [('form', 'Kalkulator'), ('ringkas', 'Jawapan ringkas'), ('cara', 'Apa yang dibandingkan'), ('contoh', 'Contoh'),
             ('ansuran', 'Jadual ansuran'), ('kadar', 'Kadar pinjaman dan OPR'), ('kos', 'Kos membeli'), ('jual', 'Jika rumah dijual'),
             ('rumah3', 'Rumah ketiga dan LTV'), ('inflasi', 'Kenaikan harga dan sewa'), ('bila', 'Bila sewa, bila beli'), ('soalan', 'Soalan lazim')],
            'Dalam halaman ini', ('#examples', 'ms'))
    print(out)
