"""Indonesia – kalkulator rata-rata nilai rapor SNBP dan skor UTBK-SNBT (diperkaya 12 Desember 2026).

Rumus halaman (dibuat ulang di Python: rapor(), utbk()):
- Rata-rata rapor = jumlah nilai semester yang diisi (> 0) ÷ jumlah semester yang diisi. Semester kosong diabaikan.
- Rata-rata UTBK = jumlah skor subtes yang diisi (> 0) ÷ jumlah subtes yang diisi. Tambahan: rata-rata kelompok
  Tes Potensi Skolastik (4 subtes) dan Tes Literasi (3 subtes), subtes tertinggi/terendah, selisih semester terakhir − pertama.

Perubahan kalkulator (id r0–r4 dan u0–u6 tetap):
- Ditambah r5 dan r6 (semester 6 dan 7, opsional, kosong bawaan) untuk SMK 4 tahun: aturan SNPMB memakai semua semester
  kecuali semester terakhir, jadi SMK 4 tahun memakai 7 semester.
- Output lebih lengkap (rentang semester, tren, rata-rata TPS/Literasi, subtes tertinggi/terendah). Bukan bug, rumus inti sama.
- Label subtes disamakan dengan nama resmi SNPMB 2026.

Sumber resmi, diperiksa 12 Desember 2026:
- Permendiktisaintek Nomor 3 Tahun 2026 tentang Penerimaan Mahasiswa Baru pada Perguruan Tinggi (ditetapkan 18 Feb 2026)
  https://peraturan.go.id/files/permendiktisaintek-no-3-tahun-2026.pdf : Pasal 9 (SNBP paling sedikit 20%; SNBT 30% PTNBH,
  40% PTN selain PTNBH; sisa untuk mandiri), Pasal 15 (komponen 1 rata-rata rapor seluruh mapel ≥50%; komponen 2 ≤2 mapel
  pendukung + portofolio/prestasi ≤50%), Pasal 17 (siswa tahun terakhir, kuota peringkat terbaik berdasarkan akreditasi,
  ditetapkan Kementerian), Pasal 19 (lulus SNBP tidak boleh daftar SNBT), Pasal 22 (tes: potensi kognitif, penalaran
  matematika, literasi ilmu pengetahuan, literasi Bahasa Inggris; sekali setahun), Pasal 24 (lulusan paling lama 3 tahun
  terakhir), Pasal 45 (PMB 2026/2027 masih aturan lama).
- SNPMB – Paparan Informasi SNPMB 2026 untuk Peluncuran
  https://files.snpmb.id/web2026/Paparan%20Informasi%20SNPMB%202026%20untuk%20Peluncuran.pdf : rapor rata-rata semua mapel
  semua semester kecuali semester terakhir; kuota eligible A 40%, B 25%, C dan lainnya 5%, e-Rapor tambahan kuota 5%; wajib
  nilai TKA Kemdikdasmen; maks 2 prodi (aturan provinsi); bobot komponen; kuota jalur min 20%/20%, min 40%/30%, maks 30%/50%;
  UTBK 195 menit, subtes dan jumlah soal; UTBK hanya 1 kali; lulusan 2024–2026, Paket C maks 25 tahun per 1 Juli 2026;
  pengumuman SNBP 31 Mar 2026, UTBK 21–30 Apr 2026, hasil SNBT 25 Mei 2026; maks 4 prodi SNBT.
- SNPMB – Sosialisasi PDSS 2026 https://files.snpmb.id/web2026/Sosialisasi%20PDSS%202026.pdf : nilai TKA lengkap
  (3 wajib, 2 pilihan) syarat eligible; tidak boleh peringkat sama; e-Rapor kuota otomatis +5%; kurikulum merdeka tanpa KKM.
- SNPMB – Sosialisasi SNBP 2026 https://files.snpmb.id/web2026/Sosialisasi%20SNBP%202026.pdf : portofolio hanya prodi seni/
  olahraga; maks 3 prestasi.
- SNPMB – Paparan Hasil SNBP 2026 https://files.snpmb.id/web2026/Paparan%20Hasil%20SNBP%202026.pdf : eligible 987.248,
  pendaftar 806.242, daya tampung SNBP 189.017; akademik diterima 155.543 (20,09% pendaftar), vokasi 23.438 (30,34%).
Tidak bisa dibuka hari ini: snpmb.id (halaman utama, robots tidak terbaca / koneksi ditolak).
Dibiarkan keluar (tidak terverifikasi di sumber resmi hari ini): ketentuan teknis SNPMB 2027 (jadwal, kuota eligible 2027,
syarat TKA 2027 — belum ada dokumen resmi yang bisa dibuka), skala/rentang skor UTBK dan metode penskoran (IRT), biaya UTBK
dalam rupiah, nama tiga mapel wajib TKA, passing grade / nilai aman per prodi (tidak pernah dipublikasikan resmi),
cara pembulatan kuota eligible per sekolah.
"""
import sys
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/id/kalkulator-nilai-rapor-snbp.html'
CHK = '12 Desember 2026'


def n2(x, d=2):
    s = f'{x:,.{d}f}'
    s = s.replace(',', 'X').replace('.', ',').replace('X', '.')
    if d and ',' in s:
        s = s.rstrip('0').rstrip(',')
    return s


def rapor(v):
    v = [x for x in v if x and x > 0]
    return sum(v) / len(v) if v else None


def utbk(u):
    s = [x for x in u if x and x > 0]
    tps = [x for x in u[:4] if x and x > 0]
    lit = [x for x in u[4:] if x and x > 0]
    return (sum(s) / len(s) if s else None, sum(tps) / len(tps) if tps else None, sum(lit) / len(lit) if lit else None)


DEF_R = [86.5, 87.2, 88.0, 88.4, 89.1]
DEF_U = [640, 610, 620, 650, 600, 630, 660]
R1 = rapor(DEF_R)
U1 = utbk(DEF_U)
R_SMK = [82, 83.5, 84, 85, 85.5, 86, 86.4]
R2 = rapor(R_SMK)
R2_5 = rapor(R_SMK[:5])
UP = [86, 87, 88, 89, 90]; DOWN = [90, 89, 88, 87, 86]
R3u, R3d = rapor(UP), rapor(DOWN)
R4 = rapor([85, 85, 90, 90, 90])
W4 = (2 * 15 * 85 + 3 * 11 * 90) / (2 * 15 + 3 * 11)
R5a = rapor([84, 85, 85, 86, 86]); R5b = rapor([84, 85, 85, 86, 91])
R6 = rapor([88, 89, 0, 90, 91])
U_A = [700, 640, 650, 690, 560, 580, 610]; UA = utbk(U_A)
U_B = [580, 620, 610, 570, 680, 700, 590]; UB = utbk(U_B)

form = '''<form class="card" id="form" onsubmit="return false"><h2>Nilaimu</h2><h3>Rata-rata rapor per semester</h3><label class="f"><span>Rapor semester 1</span><input id="r0" inputmode="decimal" value="86.5"></label><label class="f"><span>Rapor semester 2</span><input id="r1" inputmode="decimal" value="87.2"></label><label class="f"><span>Rapor semester 3</span><input id="r2" inputmode="decimal" value="88.0"></label><label class="f"><span>Rapor semester 4</span><input id="r3" inputmode="decimal" value="88.4"></label><label class="f"><span>Rapor semester 5</span><input id="r4" inputmode="decimal" value="89.1"><small>SMA, MA dan SMK 3 tahun berhenti di sini: semester 6 adalah semester terakhir dan tidak dipakai.</small></label><div class="two"><label class="f"><span>Semester 6 (SMK 4 tahun)</span><input id="r5" inputmode="decimal" value="" placeholder="kosongkan"></label><label class="f"><span>Semester 7 (SMK 4 tahun)</span><input id="r6" inputmode="decimal" value="" placeholder="kosongkan"></label></div><h3>Skor UTBK-SNBT per subtes</h3><label class="f"><span>Penalaran Umum</span><input id="u0" inputmode="decimal" value="640"></label><label class="f"><span>Pengetahuan dan Pemahaman Umum</span><input id="u1" inputmode="decimal" value="610"></label><label class="f"><span>Pemahaman Bacaan dan Menulis</span><input id="u2" inputmode="decimal" value="620"></label><label class="f"><span>Pengetahuan Kuantitatif</span><input id="u3" inputmode="decimal" value="650"></label><label class="f"><span>Literasi dalam Bahasa Indonesia</span><input id="u4" inputmode="decimal" value="600"></label><label class="f"><span>Literasi dalam Bahasa Inggris</span><input id="u5" inputmode="decimal" value="630"></label><label class="f"><span>Penalaran Matematika</span><input id="u6" inputmode="decimal" value="660"><small>Kosongkan subtes yang belum kamu punya skornya. Desimal boleh pakai koma atau titik.</small></label></form>'''

calc = '''function calc(){const r=[];for(let i=0;i<7;i++){const v=num('r'+i);if(v>0)r.push([i+1,v])}
 const nm=['Penalaran Umum','Pengetahuan dan Pemahaman Umum','Pemahaman Bacaan dan Menulis','Pengetahuan Kuantitatif','Literasi Bahasa Indonesia','Literasi Bahasa Inggris','Penalaran Matematika'];
 const u=[];for(let i=0;i<7;i++){const v=num('u'+i);if(v>0)u.push([i,v])}
 const av=a=>a.length?a.reduce((s,x)=>s+x[1],0)/a.length:NaN;
 const ra=av(r),ua=av(u),tps=av(u.filter(x=>x[0]<4)),lit=av(u.filter(x=>x[0]>=4));
 let rows=[];
 if(r.length){const vs=r.map(x=>x[1]),mx=Math.max(...vs),mn=Math.min(...vs);
  rows.push(['Semester yang dihitung',r.length+' ('+r.map(x=>x[0]).join(', ')+')']);
  rows.push(['Nilai semester tertinggi / terendah',N(mx,2)+' / '+N(mn,2)]);
  if(r.length>1){const d=r[r.length-1][1]-r[0][1];rows.push(['Tren (semester '+r[r.length-1][0]+' − semester '+r[0][0]+')',(d>0?'+':'')+N(d,2),d>=0?'pos':''])}}
 if(u.length){rows.push(['Rata-rata UTBK ('+u.length+' subtes)',N(ua,2),'t']);
  if(isFinite(tps))rows.push(['Rata-rata Tes Potensi Skolastik',N(tps,2)]);
  if(isFinite(lit))rows.push(['Rata-rata Tes Literasi',N(lit,2)]);
  const hi=u.reduce((a,b)=>b[1]>a[1]?b:a),lo=u.reduce((a,b)=>b[1]<a[1]?b:a);
  if(u.length>1)rows.push(['Subtes tertinggi / terendah',nm[hi[0]]+' '+N(hi[1],2)+' / '+nm[lo[0]]+' '+N(lo[1],2)])}
 return big('Rata-rata rapor',r.length?N(ra,2):'—','Rata-rata UTBK '+(u.length?N(ua,2):'—'))+kv(rows)+'<p class="note">Rata-rata sederhana tiap semester. PTN memakai rata-rata semua mapel dari PDSS dan bobotnya sendiri, jadi angka ini patokan, bukan nilai seleksi.</p>'}'''

ex_rows = [
    ['Contoh bawaan: SMA, semester 1–5 naik pelan', '86,5 · 87,2 · 88 · 88,4 · 89,1', n2(R1)],
    ['SMK 4 tahun, semester 1–7', '82 · 83,5 · 84 · 85 · 85,5 · 86 · 86,4', n2(R2)],
    ['Nilai naik tiap semester', '86 · 87 · 88 · 89 · 90', n2(R3u)],
    ['Nilai turun tiap semester', '90 · 89 · 88 · 87 · 86', n2(R3d)],
    ['Satu semester melonjak 5 poin', '84 · 85 · 85 · 86 · 91', n2(R5b)],
    ['Semester 3 dikosongkan (lupa diisi)', '88 · 89 · – · 90 · 91', n2(R6) + ' (dari 4 semester)'],
]

utbk_rows = [
    ['Penalaran Umum', '30 (10 induktif, 10 deduktif, 10 kuantitatif)', 'Tes Potensi Skolastik'],
    ['Pengetahuan dan Pemahaman Umum', '20', 'Tes Potensi Skolastik'],
    ['Pemahaman Bacaan dan Menulis', '20', 'Tes Potensi Skolastik'],
    ['Pengetahuan Kuantitatif', '20', 'Tes Potensi Skolastik'],
    ['Literasi dalam Bahasa Indonesia', '20', 'Tes Literasi'],
    ['Literasi dalam Bahasa Inggris', '20', 'Tes Literasi'],
    ['Penalaran Matematika', '30', 'Tes Literasi'],
]

kuota_rows = [
    ['A', '40%', '120 siswa', '80 siswa'],
    ['B', '25%', '75 siswa', '50 siswa'],
    ['C dan lainnya', '5%', '15 siswa', '10 siswa'],
]

hasil_rows = [
    ['Siswa eligible', '900.018', '951.675', '987.248'],
    ['Pendaftar SNBP', '702.312', '776.515', '806.242'],
    ['Diterima di PTN akademik', '136.464', '150.547', '155.543'],
    ['Diterima di PTN vokasi', '19.970', '22.481', '23.438'],
]

jalur_rows = [
    ['SNBP (rapor)', 'minimal 20%', 'minimal 20%', 'paling sedikit 20%'],
    ['SNBT (UTBK)', 'minimal 40%', 'minimal 30%', 'paling sedikit 40% (non-PTNBH) / 30% (PTNBH)'],
    ['Mandiri', 'maksimal 30%', 'maksimal 50%', 'sisa daya tampung, tanpa batas atas tertulis'],
]

TB = lambda i, h, r: f'<div id="{i}">{table(h, r)}</div>'

art = f'''
<p>SNBP memakai rata-rata nilai rapor <b>semua mata pelajaran di semua semester kecuali semester terakhir</b>. Untuk SMA, MA dan SMK 3 tahun itu berarti semester 1 sampai 5; untuk SMK 4 tahun semester 1 sampai 7. Pada SNBP 2026 hanya 40% siswa terbaik di sekolah berakreditasi A yang eligible (B: 25%, C dan lainnya: 5%), dan semuanya wajib punya nilai TKA. Untuk SNPMB 2027 berlaku aturan baru, Permendiktisaintek Nomor 3 Tahun 2026, yang tetap menjadikan rata-rata rapor seluruh mapel sebagai komponen utama dengan bobot paling sedikit 50%.</p>

<h2 id="hitung">Cara menghitung rata-rata rapor untuk SNBP</h2>
<p>Ambil rata-rata nilai rapor tiap semester, jumlahkan, lalu bagi dengan banyaknya semester. Dengan angka bawaan kalkulator: 86,5 + 87,2 + 88 + 88,4 + 89,1 = 439,2. Dibagi 5 hasilnya <b>{n2(R1)}</b>. Itu saja.</p>
<p>Yang sering bikin bingung adalah semester mana yang masuk. Panitia SNPMB menulis aturannya begini: nilai rerata semua mata pelajaran pada semua semester, kecuali semester terakhir. Saat pendaftaran SNBP dibuka (Januari–Februari), siswa kelas 12 memang baru menyelesaikan semester 5, jadi semester 6 belum ada nilainya. Di SMK 4 tahun, siswa kelas 13 sudah menjalani 7 semester, dan ketujuhnya dihitung. Untuk kasus itu, isi kolom semester 6 dan 7 di kalkulator.</p>
<p>Nilai ini tidak kamu ketik sendiri ke sistem. Sekolah yang mengisinya di PDSS (Pangkalan Data Sekolah dan Siswa), dan kepala sekolah bertanggung jawab atas kebenarannya. Kamu hanya bisa melihat dan memeriksa setelah sekolah memfinalisasi. Kalau ada nilai yang salah, laporkan ke operator sekolah sebelum batas waktu PDSS ditutup, bukan setelahnya.</p>

<h3>Rata-rata per semester atau rata-rata semua mapel?</h3>
<p>Kalkulator ini merata-ratakan lima angka semester. PTN melihat rata-rata dari semua nilai mapel di PDSS. Hasilnya sama kalau jumlah mapel tiap semester sama. Kalau berbeda, bisa sedikit bergeser. Misalnya di Kurikulum Merdeka kamu punya 15 mapel di semester 1–2 dengan rata-rata 85, lalu 11 mapel di semester 3–5 dengan rata-rata 90 (karena sudah memilih mapel pilihan). Rata-rata lima semester: {n2(R4)}. Rata-rata seluruh nilai mapel: (2 × 15 × 85 + 3 × 11 × 90) ÷ 63 = <b>{n2(W4)}</b>. Selisihnya kecil, tapi ada. Kalau ingin angka yang paling dekat dengan PDSS, hitung dari daftar nilai per mapel.</p>

<h2 id="contoh">Contoh perhitungan dengan nilai yang sering muncul</h2>
<p>Semua angka di tabel ini dihitung dengan rumus kalkulator di atas.</p>
{TB('contoh-tabel', ['Situasi', 'Nilai semester', 'Rata-rata rapor'], ex_rows)}
<p>Baris ketiga dan keempat punya rata-rata yang sama persis, {n2(R3u)}. Rumus rata-rata tidak peduli urutan. Tapi kalkulator menampilkan tren (semester terakhir dikurangi semester pertama), karena banyak guru BK dan sebagian PTN memperhatikan apakah nilaimu konsisten atau menurun. Pasal 17 Permendiktisaintek 3/2026 pun menyebut syarat "prestasi yang konsisten". Nilai yang turun dari 90 ke 86 tetap bukan cerita yang bagus, meski rata-ratanya sama.</p>
<p>Baris kelima menunjukkan seberapa kecil pengaruh satu semester. Naik 5 poin di satu semester hanya menambah 1 poin pada rata-rata lima semester ({n2(R5a)} menjadi {n2(R5b)}). Artinya, kalau kamu sudah di kelas 12 semester 5, ruang untuk mengubah rata-rata tinggal sedikit. Kalau masih kelas 10, setiap semester masih berbobot seperlima.</p>
<p>Baris terakhir adalah jebakan kecil. Kolom yang kosong tidak dihitung sebagai nol, tapi dilewati. Rata-rata {n2(R6)} di situ berasal dari empat semester, bukan lima. Pastikan semua semester terisi sebelum membaca hasilnya.</p>

<h3>SMK 4 tahun</h3>
<p>Dengan tujuh semester 82; 83,5; 84; 85; 85,5; 86; 86,4 rata-ratanya {n2(R2)}. Kalau kamu keliru memakai lima semester saja, hasilnya {n2(R2_5)}. Pada contoh ini nilai naik terus, jadi menghitung tujuh semester justru menguntungkan.</p>

<h2 id="eligible">Siapa yang eligible SNBP: kuota menurut akreditasi</h2>
<p>Tidak semua siswa kelas 12 boleh mendaftar SNBP. Hanya siswa di peringkat teratas sekolahnya yang masuk kuota, dan besar kuota itu bergantung pada akreditasi sekolah. Untuk SNBP 2026 angkanya seperti ini (dua kolom terakhir dihitung dari persentase resmi):</p>
{table(['Akreditasi sekolah', 'Kuota siswa eligible', 'Sekolah dengan 300 siswa kelas 12', 'Sekolah dengan 200 siswa kelas 12'], kuota_rows)}
<p>Sekolah yang mengisi PDSS dengan e-Rapor mendapat tambahan kuota 5%. Kuota awal sekolah dihitung panitia dari data jumlah siswa dan akreditasi di Pusdatin, lalu diumumkan; pada siklus 2026 pengumumannya 29 Desember 2025 dan sekolah bisa mengajukan sanggahan sampai 15 Januari 2026. Cara pembulatan ke jumlah orang tidak dijelaskan dalam dokumen yang kami periksa, jadi angka 120 atau 75 di tabel hanya hitungan kasar.</p>
<p>Peringkat di sekolah disusun dari rata-rata rapor tadi, dan sekolah boleh memperhitungkan prestasi lain. Satu aturan teknis yang jarang diketahui: di PDSS tidak boleh ada dua siswa dengan peringkat yang sama. Selain itu, sejak SNBP 2026 hanya siswa yang punya nilai TKA (Tes Kemampuan Akademik dari Kemendikdasmen) lengkap, yaitu 3 mapel wajib dan 2 mapel pilihan, yang bisa dinyatakan eligible. TKA tidak menggantikan rapor; ia syarat tambahan.</p>
<p>Untuk SNPMB 2027, Pasal 17 Permendiktisaintek 3/2026 menulis syaratnya lebih umum: siswa tahun terakhir yang lulus tahun itu, punya prestasi yang konsisten, dan masuk kuota peringkat terbaik berdasarkan akreditasi sekolah. Berapa persennya ditetapkan Kementerian. Saat halaman ini diperiksa, kami belum bisa membuka dokumen resmi berisi persentase kuota atau ketentuan TKA untuk 2027, jadi angka 40/25/5 di atas adalah angka 2026. Cek pengumuman panitia di snpmb.id begitu SNPMB 2027 diluncurkan.</p>

<h2 id="bobot">Bagaimana PTN menilai rapor kamu</h2>
<p>Begitu eligible dan mendaftar, nilaimu dinilai dari dua komponen yang totalnya 100%:</p>
<ul>
<li>Komponen pertama: rata-rata nilai rapor seluruh mata pelajaran, bobot paling sedikit 50%.</li>
<li>Komponen kedua: nilai rapor paling banyak 2 mata pelajaran pendukung prodi yang dipilih, ditambah portofolio dan/atau prestasi, bobot paling banyak 50%.</li>
</ul>
<p>Setiap PTN menentukan sendiri pembagiannya. Satu PTN bisa memakai 50:50, yang lain 70:30, dan PTN tidak wajib mengumumkan rumusnya. Karena itu kalkulator ini berhenti di rata-rata, tidak mencoba menebak skor akhir. Yang bisa kamu lakukan: pastikan dua mapel yang paling relevan dengan prodi pilihanmu (misalnya Matematika dan Fisika untuk teknik, Biologi dan Kimia untuk farmasi) nilainya tidak di bawah rata-ratamu sendiri.</p>
<p>Portofolio hanya diisi siswa yang memilih prodi seni atau olahraga. Prestasi boleh diunggah paling banyak 3. Pada 2026 kamu boleh memilih maksimal 2 prodi; kalau memilih dua, salah satunya harus di PTN yang satu provinsi dengan sekolahmu. Memilih satu prodi saja bebas provinsi mana pun.</p>

<h2 id="utbk">Skor UTBK-SNBT: tujuh subtes</h2>
<p>Kalau SNBP tidak lolos atau kamu tidak eligible, jalannya SNBT. Seleksinya memakai UTBK, tes berbasis komputer. Pada SNBT 2026 durasinya 195 menit dengan susunan berikut:</p>
{table(['Subtes', 'Jumlah soal', 'Kelompok'], utbk_rows)}
<p>Totalnya 160 soal. Skor dilaporkan per subtes, dan kalkulator ini merata-ratakan angka yang kamu isi. Rata-rata sederhana memang paling sering dipakai siswa untuk membandingkan diri, tapi PTN boleh menimbang subtes secara berbeda. Dengan angka bawaan, rata-rata tujuh subtes adalah {n2(U1[0])}: Tes Potensi Skolastik {n2(U1[1])}, Tes Literasi {n2(U1[2])}.</p>
<p>Kenapa memisahkan dua kelompok itu berguna? Lihat dua profil ini. Siswa A: 700, 640, 650, 690 di TPS lalu 560, 580, 610 di literasi. Rata-ratanya {n2(UA[0])}, dengan TPS {n2(UA[1])} dan literasi {n2(UA[2])}. Siswa B kebalikannya: 580, 620, 610, 570 lalu 680, 700, 590. Rata-ratanya {n2(UB[0])}. Angka total keduanya mirip, tapi kelemahannya beda total, dan cara belajarnya juga harus beda. Menurut kami, melihat subtes terendah lebih berguna daripada terus memandangi rata-rata.</p>
<p>Ada dua batasan resmi untuk siklus 2026: UTBK hanya boleh diikuti satu kali, dan peserta boleh memilih maksimal 4 prodi dengan kombinasi tertentu antara program akademik (sarjana) dan vokasi. Yang boleh ikut: lulusan SMA, MA dan SMK tahun 2024, 2025 dan 2026, serta lulusan Paket C tahun yang sama dengan umur paling tinggi 25 tahun per 1 Juli 2026. Siswa yang sudah lulus SNBP tidak boleh ikut SNBT.</p>
<p>Halaman ini sengaja tidak menyebut skor maksimum atau rentang skor UTBK. Kami tidak menemukan angka itu di dokumen resmi SNPMB yang kami periksa, dan angka yang beredar di media sosial berbeda-beda.</p>

<h2 id="2027">Apa yang berubah untuk SNPMB 2027</h2>
<p>Peraturan lama (Permendikbud 48/2022 yang diubah dengan 62/2023) masih dipakai untuk penerimaan tahun akademik 2026/2027. Untuk penerimaan berikutnya, yaitu siswa yang lulus 2027, dasar hukumnya Permendiktisaintek Nomor 3 Tahun 2026 yang ditetapkan 18 Februari 2026. Isinya yang paling berpengaruh:</p>
{table(['Jalur', 'PTN BLU & Satker (2026)', 'PTNBH (2026)', 'Permendiktisaintek 3/2026'], jalur_rows)}
<p>Bagi pemakai kalkulator ini, intinya tidak berubah. Rata-rata rapor seluruh mapel tetap komponen utama SNBP dengan bobot paling sedikit 50%. Yang lebih terasa ada di SNBT. Pasal 22 menyebut tesnya mengukur potensi kognitif, penalaran matematika, literasi ilmu pengetahuan dan literasi Bahasa Inggris, sekali setahun. Literasi Bahasa Indonesia tidak tercantum dalam daftar itu, dan literasi ilmu pengetahuan baru muncul. Apakah susunan subtes 2027 benar-benar berubah, panitia belum mengumumkannya dalam dokumen yang bisa kami buka. Kalau berubah, kolom subtes di kalkulator ini tetap bisa dipakai: kosongkan subtes yang tidak ada.</p>
<p>Pasal 24 juga membolehkan lulusan sekolah menengah paling lama 3 tahun terakhir ikut SNBT, dan Pasal 7 mewajibkan PTN menerima paling sedikit 20% mahasiswa baru dari keluarga kurang mampu atau daerah 3T.</p>

<h2 id="persaingan">Seberapa ketat SNBP? Data resmi 2024–2026</h2>
<p>Pertanyaan "berapa rata-rata rapor yang aman" tidak punya jawaban resmi. SNPMB tidak menerbitkan passing grade, dan kami tidak mau mengarang angka. Yang dipublikasikan adalah data jumlah peserta:</p>
{table(['Data SNBP', '2024', '2025', '2026'], hasil_rows)}
<p>Pada 2026, dari 774.263 pendaftar PTN akademik, 155.543 diterima, atau 20,09%. Di PTN vokasi angkanya 30,34%. Daya tampung SNBP 2026 secara keseluruhan 189.017 kursi. Jadi kira-kira satu dari lima pendaftar SNBP akademik lolos. Peluang per prodi jauh lebih bervariasi: prodi favorit di PTN besar bisa jauh lebih ketat, prodi vokasi atau PTN di luar kota besar lebih longgar.</p>
<p>Saran praktis: bandingkan rata-ratamu dengan kakak kelas dari sekolahmu sendiri yang diterima di prodi yang kamu incar. Guru BK biasanya punya catatannya. Data itu lebih relevan daripada daftar "nilai aman" di internet, karena peringkat SNBP berangkat dari sekolahmu sendiri.</p>

<h2 id="kesalahan">Kesalahan yang sering terjadi</h2>
<p>Menghitung semester 6. Untuk SMA, MA dan SMK 3 tahun, semester 6 tidak dipakai, jadi jangan menunggu nilai semester 6 untuk "memperbaiki" rata-rata SNBP.</p>
<p>Memakai nilai rapor yang sudah dibulatkan. Kalau rapor menulis 87,25, isi 87,25, bukan 87. Selisih kecil bisa menentukan urutan di sekolah, apalagi peringkat sama tidak diperbolehkan.</p>
<p>Menganggap eligible berarti lulus. Eligible hanya berarti boleh mendaftar. Pada 2026 ada 987.248 siswa eligible, tapi yang diterima di PTN akademik dan vokasi jumlahnya 178.981.</p>
<p>Lupa TKA. Mulai SNBP 2026, tanpa nilai TKA lengkap kamu tidak bisa dinyatakan eligible meski peringkatmu tinggi. Tanyakan jadwal TKA ke sekolah sejak kelas 12 semester ganjil.</p>
'''

FAQ = [
    ('Semester berapa saja yang dihitung untuk SNBP?', 'Semua semester kecuali semester terakhir. Untuk SMA, MA dan SMK 3 tahun itu semester 1–5. Untuk SMK 4 tahun semester 1–7.'),
    ('Bagaimana cara menghitung rata-rata rapor SNBP?', f'Jumlahkan rata-rata nilai tiap semester lalu bagi dengan jumlah semester. Contoh: 86,5 + 87,2 + 88 + 88,4 + 89,1 = 439,2; dibagi 5 = {n2(R1)}. PTN memakai rata-rata semua mapel di PDSS, yang bisa sedikit berbeda kalau jumlah mapel per semester tidak sama.'),
    ('Berapa kuota siswa eligible SNBP menurut akreditasi?', 'Untuk SNBP 2026: akreditasi A 40% siswa, B 25%, C dan lainnya 5%. Sekolah yang memakai e-Rapor mendapat tambahan kuota 5%. Angka untuk 2027 ditetapkan Kementerian dan belum bisa kami pastikan saat halaman ini diperiksa.'),
    ('Berapa rata-rata rapor yang aman untuk SNBP?', 'Tidak ada angka resmi. SNPMB tidak menerbitkan passing grade. Pada 2026 sekitar 20,09% pendaftar SNBP PTN akademik diterima. Bandingkan rata-ratamu dengan alumni sekolahmu yang diterima di prodi yang sama.'),
    ('Apakah SNBP 2027 wajib TKA?', 'Pada SNBP 2026 nilai TKA Kemendikdasmen (3 mapel wajib dan 2 pilihan) menjadi syarat eligible. Permendiktisaintek 3/2026 tidak menyebut TKA secara langsung, jadi tunggu ketentuan resmi SNPMB 2027 di snpmb.id.'),
    ('Berapa bobot rapor dalam penilaian SNBP?', 'Rata-rata rapor seluruh mapel paling sedikit 50%. Sisanya, paling banyak 50%, untuk nilai paling banyak 2 mapel pendukung prodi ditambah portofolio dan/atau prestasi. Pembagian pastinya ditentukan masing-masing PTN.'),
    ('Apa saja subtes UTBK-SNBT?', 'Pada 2026: Penalaran Umum (30 soal), Pengetahuan dan Pemahaman Umum (20), Pemahaman Bacaan dan Menulis (20), Pengetahuan Kuantitatif (20), Literasi dalam Bahasa Indonesia (20), Literasi dalam Bahasa Inggris (20) dan Penalaran Matematika (30). Durasi total 195 menit.'),
    ('Bagaimana menghitung rata-rata skor UTBK?', f'Jumlahkan skor ketujuh subtes lalu bagi 7. Dengan skor 640, 610, 620, 650, 600, 630 dan 660 hasilnya {n2(U1[0])}. Ini patokan saja; PTN bisa memberi bobot berbeda per subtes.'),
    ('Berapa kali boleh ikut UTBK?', 'Pada SNBT 2026 UTBK hanya boleh diikuti satu kali. Yang boleh ikut adalah lulusan 2024, 2025 dan 2026, termasuk lulusan Paket C berumur paling tinggi 25 tahun per 1 Juli 2026.'),
    ('Kalau lulus SNBP, bisa ikut SNBT?', 'Tidak. Peserta yang diterima lewat SNBP tidak boleh mendaftar SNBT. Aturan ini juga tertulis di Pasal 19 Permendiktisaintek 3/2026.'),
    ('Berapa prodi yang bisa dipilih di SNBP dan SNBT?', 'Pada 2026 SNBP maksimal 2 prodi (kalau dua, salah satunya di PTN satu provinsi dengan sekolah). SNBT maksimal 4 prodi dengan kombinasi akademik dan vokasi tertentu.'),
]

src = f'''<p class="note">Sumber (diperiksa {CHK}): <a href="https://peraturan.go.id/files/permendiktisaintek-no-3-tahun-2026.pdf" rel="nofollow">Permendiktisaintek Nomor 3 Tahun 2026 tentang Penerimaan Mahasiswa Baru pada Perguruan Tinggi (Pasal 7, 9, 15, 17, 19, 22, 24, 45)</a>; <a href="https://files.snpmb.id/web2026/Paparan%20Informasi%20SNPMB%202026%20untuk%20Peluncuran.pdf" rel="nofollow">SNPMB – Paparan Informasi SNPMB 2026</a>; <a href="https://files.snpmb.id/web2026/Sosialisasi%20PDSS%202026.pdf" rel="nofollow">SNPMB – Sosialisasi PDSS 2026</a>; <a href="https://files.snpmb.id/web2026/Sosialisasi%20SNBP%202026.pdf" rel="nofollow">SNPMB – Sosialisasi SNBP 2026</a>; <a href="https://files.snpmb.id/web2026/Paparan%20Hasil%20SNBP%202026.pdf" rel="nofollow">SNPMB – Paparan Hasil SNBP 2026</a>. Contoh dihitung dengan rumus kalkulator ini. Hasil kalkulator adalah perkiraan; ketentuan resmi mengikuti panitia SNPMB.</p>'''

art += '<h2 id="faq" style="margin-top:22px">Pertanyaan yang sering ditanyakan</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + src

TITLE = 'Kalkulator Nilai Rapor SNBP & Skor UTBK-SNBT 2027'
DESC = 'Hitung rata-rata rapor semester 1–5 (SMK 4 tahun 1–7) untuk SNBP dan rata-rata skor UTBK-SNBT. Kuota eligible 40/25/5%, bobot rapor, aturan 2027.'

out = build(P, TITLE, DESC, art, FAQ, form=form)
_h = open(out, encoding='utf-8').read()
_i = _h.index('function calc(){'); _j = _h.index('\nconst run=', _i)
_h = _h[:_i] + calc + '\n' + _h[_j:]
open(out, 'w', encoding='utf-8').write(_h)
add_top(out, [('Oleh', 'Tim Kalkulator Hong Life'), ('Diperiksa', CHK), ('Sumber', 'SNPMB, Kemendiktisaintek')],
        [('hitung', 'Cara menghitung rata-rata rapor'), ('contoh', 'Contoh perhitungan'), ('eligible', 'Kuota eligible'),
         ('bobot', 'Bobot penilaian SNBP'), ('utbk', 'Subtes UTBK-SNBT'), ('2027', 'Aturan SNPMB 2027'),
         ('persaingan', 'Data persaingan SNBP'), ('kesalahan', 'Kesalahan umum'), ('faq', 'Pertanyaan umum')],
        toc_title='Di halaman ini', views=('#contoh-tabel', 'id'))
print(out)
print('R1', n2(R1), 'U1', [n2(x) for x in U1], 'R2', n2(R2), n2(R2_5), 'R4', n2(R4), 'W4', n2(W4), 'R5', n2(R5a), n2(R5b), 'R6', n2(R6), 'UA', [n2(x) for x in UA], 'UB', [n2(x) for x in UB])
