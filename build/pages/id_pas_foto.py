"""ID: Pas foto online — potong 2x3 / 3x4 / 4x6, ganti background merah/biru/putih, cetak 4R/3R/A4.
Sumber resmi (dicek 2026-12-18):
  Nikah: Kemenag Ditjen Bimas Islam, info-nikah/prosedur — "Pas foto 2x3 latar biru (4 lembar) beserta softcopynya".
  SKCK: Tribratanews Polri (18 Jan 2022) — pas foto berwarna 4x6 enam lembar latar merah, berkerah, tanpa aksesoris, tampak muka;
        WNA latar kuning. Polres Malang Kota — 4x6 sebanyak 4 lembar latar merah (jumlah beda per satuan).
  KIA: Permendagri No. 7 Tahun 2026 Pasal 6 ayat (3) huruf c — pas foto anak berwarna 2x3 cm 1 lembar.
  CPNS 2026: Setneg — pendaftaran dijadwalkan dibuka 27 November 2026. Aturan foto BKN tidak bisa dibuka (bkn.go.id/sscasn tidak terjangkau) → tidak ditulis angka.
  Contoh instansi: Komdigi, Pengumuman PJLP No. 6/DJTPD.3/PPBJ/KP.01.06/05/2026 — pas foto 4x6 latar merah JPG/JPEG.
  Latar KTP-el ganjil/genap: tidak ditemukan aturan tertulis (Permendagri 7/2026, blog Dukcapil) → disebut kebiasaan, bukan aturan.
Template: /id/kalkulator-diskon.html. Output: overlay/id/pas-foto.html"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from enrich_lib import ORIG, OUT, TBL_CSS, TOP_CSS, table, faq_html
import idphoto_ui as U

PATH = '/id/pas-foto.html'
URL = 'https://honglifecalc.com' + PATH
TITLE = 'Pas Foto Online 3x4, 4x6, 2x3 – Background Merah/Biru, Cetak 4R'
H1 = 'Buat Pas Foto Online: 2x3, 3x4, 4x6 dan Ganti Background'
DESC = ('Potong foto HP jadi pas foto 2x3, 3x4, 4x6, ganti background merah/biru/putih, simpan JPG (pixel & KB) '
        'dan cetak di 4R/A4. Gratis, foto tidak diunggah.')
CHK = '18 Desember 2026'


def px(mm, d=300):
    return round(mm / 25.4 * d)


assert (px(20), px(30), px(40), px(60)) == (236, 354, 472, 709) and (px(40, 600), px(60, 600)) == (945, 1417)

PRESETS = [
    {'id': 'p34', 'label': 'Pas foto 3x4 cm', 'w': 30, 'h': 40},
    {'id': 'p46', 'label': 'Pas foto 4x6 cm', 'w': 40, 'h': 60},
    {'id': 'p23', 'label': 'Pas foto 2x3 cm', 'w': 20, 'h': 30},
    {'id': 'skck', 'label': 'SKCK – 4x6 cm, latar merah', 'w': 40, 'h': 60, 'bg': 'red'},
    {'id': 'nikah', 'label': 'Nikah di KUA – 2x3 cm, latar biru', 'w': 20, 'h': 30, 'bg': 'blue'},
    {'id': 'kia', 'label': 'KIA anak – 2x3 cm berwarna', 'w': 20, 'h': 30},
]
COLORS = [('red', '#D2232A', 'Merah'), ('blue', '#1D5FB4', 'Biru'), ('white', '#FFFFFF', 'Putih')]
SHEETS = [
    {'id': '4R', 'label': 'Kertas foto 4R (10,2×15,2 cm) – JPG', 'name': 'kertas 4R', 'w': 101.6, 'h': 152.4, 'm': 3},
    {'id': '3R', 'label': 'Kertas foto 3R (8,9×12,7 cm) – JPG', 'name': 'kertas 3R', 'w': 88.9, 'h': 127, 'm': 3},
    {'id': 'A4', 'label': 'Kertas A4 ukuran asli – PDF', 'name': 'A4', 'w': 210, 'h': 297, 'm': 5, 'pdf': True},
]
UI = {
    'h2': 'Buat pas foto dari foto HP', 'priv': 'Foto diproses di browser HP/laptop Anda sendiri. Tidak ada yang diunggah atau disimpan di server.',
    'drop': 'Pilih foto (ketuk) atau tarik ke sini', 'dropsub': 'JPG · PNG · WebP · foto setengah badan menghadap depan',
    'size': 'Ukuran / keperluan', 'custom': 'Ukuran lain (mm atau pixel)', 'unit': 'Satuan', 'px': 'pixel', 'cw': 'Lebar', 'ch': 'Tinggi',
    'zoom': 'Perbesar', 'rot': 'Kemiringan', 'br': 'Kecerahan', 'bg': 'Background',
    'orig': 'Asli', 'pick': 'Pilih warna lain',
    'bghelp': 'Ketuk warna: orang di foto dikenali otomatis lalu hanya latarnya yang diganti (pertama kali memuat program pengenal ±6,3 MB).',
    'edge': 'Atur tepi', 'edgehelp': 'Geser ke kiri jika latar lama masih tersisa, ke kanan jika rambut atau bahu terpotong.',
    'dpi': 'Resolusi', 'kb': 'Batas ukuran file (unggah online)',
    'kbopts': [('', 'Tanpa batas'), ('100', 'maks. 100 KB'), ('200', 'maks. 200 KB'), ('300', 'maks. 300 KB'), ('500', 'maks. 500 KB'), ('1024', 'maks. 1 MB')],
    'one': 'Simpan pas foto (JPG)', 'sheet': 'Susun untuk dicetak', 'print': 'Simpan untuk cetak',
    'cvlabel': 'Pratinjau pas foto (geser untuk memindah, tombol panah untuk memindah, + dan − untuk memperbesar)',
    'hint': 'Geser foto agar wajah pas di garis tengah, lalu perbesar sampai wajah mengisi oval. Di HP bisa dicubit dua jari.',
}
T = {
    'dec': ',', 'info': '{w}×{h} mm · {dpi} dpi → {pw}×{ph} pixel', 'infoPx': 'Disimpan {pw}×{ph} pixel',
    'lowres': 'resolusi foto asli rendah, hasil cetak bisa buram',
    'gap': 'Foto belum menutupi seluruh bingkai sehingga ada pinggiran kosong. Perbesar atau geser fotonya.',
    'bgWarn': 'Latar foto terlihat {got}, sedangkan keperluan ini meminta latar {want}. Ketuk warna {want} di bagian Background.',
    'bgSoft': 'Latar foto terlihat {got}; yang dianjurkan {want}.',
    'bgNow': 'Latar sekarang: {c}', 'bgNames': {'red': 'merah', 'blue': 'biru', 'lblue': 'biru muda', 'white': 'putih', 'gray': 'abu-abu', 'other': 'bermotif/warna lain'},
    'gTop': 'puncak kepala', 'gChin': 'dagu ({a}–{b} mm)', 'gFace': 'paskan wajah di oval ini',
    'lay': 'Muat {n} foto di {sheet} ({c} kolom × {r} baris).', 'layPx': 'Ukuran pixel untuk unggah online. Untuk dicetak, pilih ukuran cm.',
    'sheetFoot': '{w}×{h} mm × {n} · gunting di garis abu-abu · garis kiri = 10 mm',
    'working': 'Sedang dibuat…', 'fail': 'Gagal membuat file. Coba browser lain (Chrome, Edge, Safari terbaru).',
    'loadErr': 'Foto ini tidak bisa dibuka. Simpan ulang sebagai JPG atau PNG lalu pilih lagi.',
    'mLoad': 'Memuat program pengenal orang… (±6,3 MB, hanya pertama kali)', 'mSeg': 'Memisahkan orang dan latar…',
    'mDone': 'Background sudah diganti ({s} detik). Jika tepinya kurang rapi, pakai “Atur tepi”.',
    'mFail': 'Program pengenal orang tidak bisa dijalankan. Coba Chrome, Edge atau Safari (16.4 ke atas) versi terbaru.',
    'noPerson': 'Orang di foto hampir tidak terdeteksi. Pastikan foto menghadap depan dan wajah serta bahu terlihat.',
    'kbOk': 'Disimpan {kb} KB, di bawah batas.', 'kbFail': 'Belum bisa di bawah batas walau kualitas diturunkan ({kb} KB).',
    'saved': 'Disimpan {pw}×{ph} pixel, {kb} KB.', 'savedSheet': '{n} foto disusun di {sheet} dan disimpan.',
}

CSS = '''<style id="pf-css">
.help .rei{background:var(--soft,#EEF3FC);border-radius:12px;padding:10px 14px;margin:10px 0}
.help .rei h3{margin-top:4px}
.help ol.steps li{margin:6px 0}
</style>'''

ANS = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Ukuran pas foto ditulis lebar × tinggi dalam cm: <b>2x3</b> = 20×30 mm, <b>3x4</b> = 30×40 mm, <b>4x6</b> = 40×60 mm. '
       'Pada 300 dpi, 3x4 menjadi 354×472 pixel dan 4x6 menjadi 472×709 pixel. Warna latar mengikuti instansi: SKCK meminta latar merah, '
       'pendaftaran nikah di KUA meminta 2x3 latar biru. Di sini Anda bisa memotong foto HP, mengganti background, lalu mencetaknya di kertas 4R atau A4.</p>')

SIZE_TBL = table(['Ukuran', 'Dalam mm (lebar × tinggi)', 'Pixel 300 dpi', 'Pixel 600 dpi', 'Muat di 4R', 'Muat di A4'], [
    ['2x3', '20 × 30 mm', '236 × 354', '472 × 709', '18', '81'],
    ['3x4', '30 × 40 mm', '354 × 472', '709 × 945', '9', '36'],
    ['4x6', '40 × 60 mm', '472 × 709', '945 × 1417', '4', '18'],
])

NEED_TBL = table(['Keperluan', 'Ukuran', 'Latar', 'Jumlah', 'Sumber resmi'], [
    ['Daftar nikah di KUA', '2x3', 'biru', '4 lembar + file (softcopy)', 'Kemenag, Ditjen Bimas Islam'],
    ['SKCK (WNI)', '4x6 berwarna', 'merah', '6 lembar di laman Polri; Polres Malang Kota meminta 4 lembar', 'Polri (Tribratanews), Polres Malang Kota'],
    ['SKCK (WNA)', '4x6', 'kuning', '6 lembar (Mabes Polri dan Polda)', 'Polri (Tribratanews)'],
    ['KIA untuk anak 5 sampai sebelum 17 tahun', '2x3 berwarna', 'tidak diatur', '1 lembar', 'Permendagri No. 7 Tahun 2026'],
    ['CPNS 2026', 'ikuti pengumuman instansi', 'ikuti pengumuman', '—', 'Panselnas/BKN dan instansi pembuka formasi'],
    ['Lamaran kerja swasta', 'biasanya 3x4 atau 4x6, sesuai lowongan', 'tidak ada aturan umum', 'sesuai lowongan', '—'],
])

FAQ = [
    ('Berapa ukuran pas foto 4x6 dalam pixel?', 'Pada 300 dpi, pas foto 4x6 (40×60 mm) berukuran 472×709 pixel. Pada 600 dpi menjadi 945×1417 pixel. Rumusnya: pixel = mm ÷ 25,4 × dpi.'),
    ('Berapa pas foto untuk SKCK?', 'Laman Tribratanews Polri menyebut pas foto berwarna 4x6 sebanyak 6 lembar dengan latar merah, berpakaian sopan dan berkerah, tanpa aksesoris wajah. Jumlahnya bisa berbeda di tiap Polres atau Polsek (Polres Malang Kota, misalnya, meminta 4 lembar), jadi cek pengumuman kantor tempat Anda mengurus.'),
    ('Berapa pas foto untuk nikah dan warnanya apa?', 'Menurut laman Ditjen Bimas Islam Kemenag, calon pengantin membawa pas foto 2x3 latar biru sebanyak 4 lembar beserta softcopy-nya. Pilih “Nikah di KUA” di alat di atas, ketuk warna biru jika latarnya belum biru, lalu simpan file dan versi cetaknya.'),
    ('Apakah background pas foto harus sesuai tahun lahir ganjil atau genap?', 'Kami tidak menemukan aturan tertulis resmi yang mewajibkan warna latar menurut tahun lahir. Itu kebiasaan yang sering disebut untuk foto KTP-el, padahal foto KTP-el diambil petugas Disdukcapil saat perekaman. Untuk pas foto lain, pakai warna yang diminta instansi.'),
    ('Bagaimana cara membuat pas foto 3x4 di Word?', 'Simpan pas foto 3x4 dari alat ini, lalu di Word pilih Insert > Pictures. Karena file sudah berisi informasi 300 dpi, Word biasanya langsung menampilkan 3×4 cm. Jika belum, klik foto, buka Picture Format > Size, centang Lock aspect ratio, isi tinggi 4 cm (lebar akan 3 cm).'),
    ('Berapa ukuran pas foto 4x6 di Canva?', 'Buat desain ukuran khusus 4×6 cm, atau 472×709 pixel jika memakai pixel. Lebih praktis lagi, potong fotonya di sini lalu unggah hasil JPG ke Canva bila masih ingin menambah sesuatu.'),
    ('Bisakah pas foto hitam putih?', 'Bisa jika instansinya tidak meminta foto berwarna. SKCK dan KIA menyebut pas foto berwarna, jadi untuk keduanya jangan hitam putih.'),
    ('Apakah foto saya diunggah ke server?', 'Tidak. Memotong, mengganti latar dan menyusun foto untuk dicetak semuanya dikerjakan di browser Anda. Saat pertama kali mengganti background, browser hanya mengunduh program pengenal orang (±6,3 MB) dari situs ini; foto Anda tidak dikirim.'),
    ('Bagaimana cara mengecilkan ukuran file pas foto (KB)?', 'Pilih “Batas ukuran file”, misalnya maks. 200 KB, lalu ketuk Simpan pas foto. Kualitas JPG diturunkan sedikit demi sedikit sampai filenya di bawah batas, sementara ukuran pixelnya tetap.'),
    ('Apa itu pas foto?', 'Pas foto adalah foto setengah badan dengan wajah menghadap depan, latar polos, dan ukuran tetap seperti 2x3, 3x4 atau 4x6 cm. Foto ini dipakai untuk dokumen dan pendaftaran resmi supaya wajah pemohon mudah dikenali.'),
]

SRC = (f'<p class="note" style="font-size:13px">Sumber (dicek {CHK}): '
       '<a href="https://bimasislam.kemenag.go.id/info-nikah/prosedur" rel="nofollow">Kemenag Ditjen Bimas Islam – Prosedur nikah</a>; '
       '<a href="https://tribratanews.polri.go.id/blog/nasional-3/mau-bikin-skck-online-di-skck-polri-go-id-ini-syarat-dan-dokumen-yang-harus-disiapkan-21384" rel="nofollow">Tribratanews Polri – Syarat dan dokumen SKCK online</a>; '
       '<a href="https://restamalangkota.jatim.polri.go.id/pelayanan-skck/" rel="nofollow">Polres Malang Kota – Pelayanan SKCK</a>; '
       '<a href="https://peraturan.go.id/files/permendagri-no-7-tahun-2026.pdf" rel="nofollow">Permendagri No. 7 Tahun 2026 tentang Kartu Identitas Anak, Pasal 6</a>; '
       '<a href="https://setneg.go.id/baca/index/pemerintah_umumkan_pembukaan_seleksi_cpns_2026_siapkan_154052_formasi" rel="nofollow">Kemensetneg – Pembukaan seleksi CPNS 2026</a>; '
       '<a href="https://seleksi.komdigi.go.id/downloadLanding/a6c697d3-ad1e-4774-b620-eac05b0f205f" rel="nofollow">Komdigi – Pengumuman PJLP Mei 2026 (contoh syarat pas foto instansi)</a>; '
       '<a href="https://dukcapil.kemendagri.go.id/blog/read/bolehkah-mengganti-pas-foto-di-ktp-el-begini-aturannya-sesuai-permendagri" rel="nofollow">Dukcapil Kemendagri – Mengganti foto KTP-el</a>. '
       'Syarat bisa berubah; ikuti pengumuman terbaru dari instansi yang meminta pas foto.</p>')

ART = ANS + '''
<h2 id="ukuran">Ukuran pas foto 2x3, 3x4 dan 4x6 (cm dan pixel)</h2>
<p>Angka pada nama pas foto adalah sentimeter, ditulis lebar dulu lalu tinggi. Jadi pas foto 3x4 lebarnya 3 cm dan tingginya 4 cm, sedangkan 4x6 lebarnya 4 cm dan tingginya 6 cm. Ketiga ukuran ini dipakai hampir di semua keperluan di Indonesia, mulai dari lamaran kerja sampai berkas di kantor pemerintah. Ukuran lain seperti 3,5×4,5 cm kadang diminta untuk visa atau ujian tertentu; untuk itu pilih “Ukuran lain” di alat di atas dan isi angkanya sendiri.</p>
''' + SIZE_TBL + '''
<p>Kolom “muat di 4R” dan “muat di A4” adalah jumlah foto yang disusun alat ini dengan jarak potong 2 mm dan pinggiran kertas minimal 3 mm. Untuk file yang akan diunggah, 300 dpi sudah cukup tajam. Pilih 600 dpi hanya jika instansi meminta resolusi tinggi atau Anda ingin mencetak di percetakan.</p>
<h3 id="artinya">Pas foto artinya apa?</h3>
<p>Pas foto adalah foto setengah badan, wajah menghadap lurus ke depan, dengan latar polos dan ukuran tertentu. Kata “pas” di sini berarti ukurannya pas untuk ditempel pada dokumen. Yang membedakannya dari foto biasa: posisi wajah di tengah, kepala tidak miring, tidak ada benda lain di belakang, dan seluruh wajah terlihat jelas. Pas foto formal biasanya memakai kemeja berkerah atau pakaian rapi.</p>

<h2 id="keperluan">Pas foto untuk SKCK, nikah, KIA, CPNS dan lamaran kerja</h2>
<p>Setiap instansi menentukan ukuran, warna latar dan jumlah lembarnya sendiri. Tabel ini hanya memuat syarat yang kami temukan di laman resmi pemerintah atau Polri pada {CHK}.</p>
'''.replace('{CHK}', CHK) + NEED_TBL + '''
<p>Laman Polri juga meminta pemohon berpakaian sopan dan berkerah, tidak memakai aksesoris wajah, dan bagi yang berjilbab wajah harus terlihat utuh. Untuk lamaran kerja di perusahaan swasta tidak ada aturan umum; ikuti tulisan di iklan lowongan. Jika iklan hanya menulis “pas foto terbaru”, ukuran 3x4 atau 4x6 dengan latar polos sudah lazim.</p>

<h2 id="cpns">Pas foto CPNS 2026</h2>
<p>Pemerintah menjadwalkan pendaftaran seleksi CPNS 2026 mulai <b>27 November 2026</b> melalui portal SSCASN (sscasn.bkn.go.id). Ketentuan dokumen, termasuk pas foto atau swafoto, ditulis di pengumuman Panselnas/BKN dan di pengumuman masing-masing instansi yang membuka formasi. Saat kami memeriksa pada {CHK}, laman BKN tidak bisa kami buka, jadi kami sengaja tidak menuliskan angka ukuran file atau warna latar untuk CPNS di sini. Lebih aman Anda membaca langsung pengumuman instansi yang Anda lamar.</p>
<p>Yang bisa dilakukan alat ini untuk CPNS: memotong ke 3x4 atau 4x6, mengganti latar ke merah atau warna lain yang diminta, dan menyimpan JPG di bawah batas ukuran file (misalnya maks. 200 KB atau 500 KB). Sebagai gambaran, instansi pemerintah memang sering meminta latar merah. Contohnya pengumuman Komdigi untuk tenaga PJLP (Mei 2026, bukan seleksi CPNS) meminta pas foto 4x6 berlatar merah dalam format JPG/JPEG. Tetap cek pengumumannya, karena ada instansi yang meminta warna lain.</p>
'''.replace('{CHK}', CHK) + '''
<h2 id="background">Background pas foto: merah, biru atau putih?</h2>
<p>Tidak ada satu warna yang berlaku untuk semua keperluan. Pegangan sederhananya: ikuti instansi. SKCK meminta merah, nikah di KUA meminta biru, dan banyak pengumuman lowongan menulis warnanya sendiri. Jika tidak disebutkan sama sekali, latar polos merah, biru atau putih sama-sama aman, asal bersih dan tanpa bayangan.</p>
<h3 id="tahun-lahir">Background sesuai tahun lahir ganjil atau genap, aturan atau bukan?</h3>
<p>Banyak orang mendengar bahwa yang lahir di tahun ganjil memakai latar merah dan tahun genap latar biru. Kami mencari aturan tertulisnya di laman resmi, termasuk peraturan Mendagri terbaru dan blog Dukcapil, dan tidak menemukannya. Jadi anggap saja ini kebiasaan, bukan aturan. Lagi pula foto KTP-el diambil langsung oleh petugas saat perekaman, sehingga Anda tidak perlu menyiapkan pas foto dengan warna tertentu untuk KTP. Untuk keperluan lain, warna yang berlaku adalah warna yang ditulis instansi.</p>
<h3 id="ganti-background">Cara ganti background pas foto di HP (gratis, online)</h3>
<ol class="steps">
<li>Pilih foto di alat di atas. Foto setengah badan yang terang dan tidak buram memberi hasil paling rapi.</li>
<li>Di bagian Background, ketuk Merah, Biru, Putih, atau kotak warna terakhir untuk memilih warna sendiri.</li>
<li>Pertama kali, browser memuat program pengenal orang (±6,3 MB). Setelah itu, mengganti warna hanya butuh sekejap.</li>
<li>Jika di sekitar rambut masih ada sisa latar lama, geser “Atur tepi” ke kiri. Jika bahu atau rambut ikut terpotong, geser ke kanan.</li>
<li>Ketuk “Asli” kapan saja untuk kembali ke latar foto semula.</li>
</ol>
<p>Hasil terbaik didapat jika latar asli polos dan warnanya berbeda jelas dari baju serta rambut. Kemeja putih di depan tembok putih, misalnya, membuat batas bahu sulit dikenali.</p>

<h2 id="contoh">Contoh: membuat pas foto untuk keperluan tertentu</h2>
<div class="rei"><h3>Contoh 1 – SKCK: 4x6 latar merah, dicetak di 4R</h3>
<p>Pilih “SKCK – 4x6 cm, latar merah”. Jika foto Anda berlatar tembok putih, alat akan memberi peringatan bahwa latarnya belum merah; ketuk Merah. Pastikan wajah tegak di garis tengah, lalu di “Susun untuk dicetak” pilih kertas 4R. Satu lembar 4R memuat 4 pas foto 4x6, jadi untuk 6 lembar cetak dua lembar 4R. Simpan juga file JPG-nya untuk berjaga-jaga jika Anda diminta mengunggah foto saat mendaftar SKCK online.</p></div>
<div class="rei"><h3>Contoh 2 – Nikah di KUA: 2x3 latar biru, 4 lembar + softcopy</h3>
<p>Pilih “Nikah di KUA”. Simpan pas foto (JPG) untuk softcopy, lalu susun di kertas 4R: satu lembar memuat 18 foto 2x3, lebih dari cukup untuk kedua calon pengantin. Masing-masing tetap perlu foto sendiri, jadi ulangi langkahnya dengan foto calon pasangan.</p></div>
<div class="rei"><h3>Contoh 3 – Lamaran kerja: 3x4 dan file di bawah 300 KB</h3>
<p>Lowongan sering meminta pas foto 3x4 untuk ditempel di CV dan file foto untuk diunggah. Pilih “Pas foto 3x4 cm”, atur “Batas ukuran file” ke maks. 300 KB, lalu simpan. File berukuran 354×472 pixel ini juga bisa dimasukkan ke CV di Word dan akan tampil sekitar 3×4 cm. Untuk versi cetak, satu lembar 4R memuat 9 foto.</p></div>
<div class="rei"><h3>Contoh 4 – KIA untuk anak sekolah: 2x3 berwarna</h3>
<p>Permendagri No. 7 Tahun 2026 meminta satu lembar pas foto anak berwarna ukuran 2x3 cm untuk anak usia 5 tahun sampai sebelum 17 tahun. Warna latarnya tidak diatur di sana. Foto anak di depan tembok polos, pilih “KIA anak”, lalu cetak di 4R. Sisa fotonya bisa dipakai untuk kartu pelajar atau berkas sekolah.</p></div>

<h2 id="cara">Cara membuat pas foto sendiri di rumah pakai HP</h2>
<ol class="steps">
<li>Atur tempat. Berdiri sekitar setengah meter di depan tembok polos supaya bayangan tidak jatuh di belakang kepala. Hadapkan wajah ke jendela agar cahaya rata.</li>
<li>Minta orang lain memotret. Kamera setinggi mata, jarak 1 sampai 2 meter, sedikit zoom. Selfie dari dekat membuat hidung tampak lebih besar dan wajah terlihat lebar.</li>
<li>Foto setengah badan. Sisakan ruang di atas kepala dan sampai dada. Lebih mudah memotong foto yang longgar daripada foto yang terlalu rapat.</li>
<li>Potong di alat ini. Pilih ukuran, geser foto agar wajah di garis tengah, perbesar sampai wajah mengisi oval, luruskan dengan “Kemiringan” jika kepala miring.</li>
<li>Simpan. “Simpan pas foto (JPG)” untuk unggah online, atau “Simpan untuk cetak” untuk kertas 4R, 3R atau A4.</li>
</ol>

<h2 id="cetak">Cara mencetak pas foto 4x6 dan 3x4 di kertas 4R atau A4</h2>
<p>File cetak 4R dari alat ini berukuran persis 10,2×15,2 cm (300 dpi). Bawa ke tempat cetak foto dan minta dicetak ukuran 4R tanpa diperbesar atau dipotong. Setelah jadi, ukur garis 10 mm di bagian bawah kertas dengan penggaris. Jika panjangnya 10 mm, semua pas foto sudah berukuran benar. Guntinglah mengikuti garis abu-abu tipis.</p>
<p>Untuk printer di rumah, pilih kertas A4. Hasilnya PDF dengan foto berukuran asli. Saat mencetak, pilih <b>Actual size / 100%</b>, bukan “Fit to page”, karena pilihan itu akan memperkecil foto. Kertas foto glossy memberi hasil paling mirip cetakan studio, tetapi HVS tebal pun cukup untuk berkas yang hanya difotokopi.</p>
<h3 id="word">Ukuran pas foto 4x6 di Word dan Canva</h3>
<p>Jika Anda terbiasa menyusun pas foto di Word, masukkan file JPG dari alat ini lewat Insert > Pictures. Karena file sudah membawa informasi dpi, ukurannya langsung mendekati 4×6 cm. Bila perlu, atur di Picture Format > Size dengan Lock aspect ratio aktif: tinggi 6 cm, lebar 4 cm (untuk 3x4: tinggi 4 cm, lebar 3 cm). Di Canva, buat desain ukuran khusus 4×6 cm atau 472×709 pixel. Cara cek ukuran pas foto yang sudah jadi: buka properti file. Ukuran 472×709 pixel pada 300 dpi berarti 4x6.</p>

<h2 id="ditolak">Kenapa pas foto bisa ditolak</h2>
<ul>
<li>Warna latar tidak sesuai permintaan, misalnya biru untuk SKCK yang meminta merah.</li>
<li>Latar berbayang, bermotif, atau ada benda di belakang.</li>
<li>Wajah terlalu kecil atau terlalu besar, kepala miring, atau tidak menghadap depan.</li>
<li>Memakai kacamata hitam, topi, masker, atau aksesoris yang menutupi wajah.</li>
<li>Foto buram atau pecah karena diperbesar dari foto beresolusi rendah. Alat ini memberi peringatan jika resolusi aslinya kurang.</li>
<li>Ada pinggiran putih karena foto tidak menutupi seluruh bingkai.</li>
<li>Ukuran file melebihi batas unggah. Gunakan “Batas ukuran file”.</li>
</ul>
<p>Alat ini sengaja tidak menghaluskan kulit atau mengubah bentuk wajah. Pas foto dipakai untuk mengenali Anda, jadi foto yang terlalu banyak diedit justru berisiko ditolak.</p>
''' + faq_html(FAQ, heading='Pertanyaan yang sering diajukan').replace('<h2 style="margin-top:22px">Pertanyaan yang sering diajukan</h2>', '<h2 id="faq" style="margin-top:22px">Pertanyaan yang sering diajukan</h2>') + SRC

TOC = [('alat', 'Alat pas foto online'), ('ukuran', 'Ukuran 2x3, 3x4, 4x6 dan pixel'), ('keperluan', 'SKCK, nikah, KIA, lamaran kerja'),
       ('cpns', 'Pas foto CPNS 2026'), ('background', 'Background merah, biru, putih'), ('contoh', 'Contoh per keperluan'),
       ('cara', 'Cara membuat pas foto di HP'), ('cetak', 'Mencetak di 4R, A4, Word, Canva'), ('ditolak', 'Kenapa pas foto ditolak'),
       ('faq', 'Pertanyaan umum')]


def main():
    s = open(os.path.join(ORIG, 'id/kalkulator-diskon.html'), encoding='utf-8').read()
    old = 'https://honglifecalc.com/id/kalkulator-diskon.html'
    s = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', s, count=1, flags=re.S)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + DESC, s, count=1)
    s = re.sub(r'(<meta property="og:image:alt" content=")[^"]*', lambda m: m.group(1) + H1, s, count=1)
    s = s.replace(old, URL)
    assert old not in s
    s = re.sub(r'<meta name="(robots|googlebot)"[^>]*>', '', s)
    s = re.sub(r'<link rel="alternate" hreflang[^>]*>', '', s)
    s = s.replace('/assets/og/en-loan-calculator.png', '/assets/og/id-pas-foto.png')
    ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": H1, "url": URL, "description": DESC,
           "applicationCategory": "MultimediaApplication", "operatingSystem": "Any", "inLanguage": "id-ID", "isAccessibleForFree": True,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "IDR"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Hong Life", "item": "https://honglifecalc.com/"},
              {"@type": "ListItem", "position": 2, "name": "Semua kalkulator", "item": "https://honglifecalc.com/id/"},
              {"@type": "ListItem", "position": 3, "name": H1, "item": URL}]},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', a)}} for q, a in FAQ]}]
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = s.replace('</head>', ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
                  + U.CSS + CSS + TOP_CSS + '</head>', 1)
    s = re.sub(r'<header class="hero">.*?</header>', '<header class="hero"><div class="in"><span class="year">Gratis · foto tidak diunggah</span>'
               f'<h1>{H1}</h1><p>Ubah foto dari HP menjadi pas foto ukuran resmi, ganti latar merah, biru atau putih, lalu simpan untuk unggah online atau cetak di 4R dan A4.</p></div></header>', s, count=1, flags=re.S)
    tool = U.markup(UI, PRESETS, COLORS, SHEETS, 'p34', '4R')
    s = re.sub(r'<section class="app">.*?</section></section>', lambda m: '<section class="app idp-app">' + tool + '</section>', s, count=1, flags=re.S)
    top = (f'<!--hl:deep--><div class="hl-by"><span>Oleh <b>Hong Life Calculators</b></span><span>Dicek <b>{CHK}</b></span>'
           '<span>Sumber <b>Kemenag, Polri, Kemendagri, Kemensetneg</b></span></div><details class="card hl-toc" open><summary>Isi halaman</summary><ol>'
           + ''.join(f'<li><a href="#{i}">{n}</a></li>' for i, n in TOC) + '</ol></details>')
    s = s.replace('<section class="app idp-app">', top + '<section class="app idp-app">', 1)
    s = re.sub(r'<article class="card help">.*?</article>', lambda m: '<article class="card help">' + TBL_CSS + ART + '</article>', s, count=1, flags=re.S)
    s = re.sub(r"<script>\n\(function\(\)\{'use strict';.*?</script>", lambda m: U.conf_script(PRESETS, COLORS, SHEETS, T, 'pas-foto', 'idp-id'), s, count=1, flags=re.S)
    s = re.sub(r'<script src="/assets/hl-viz\.js[^"]*" defer></script>', '', s)
    s = s.replace('Terakhir ditinjau: November 2026', 'Terakhir ditinjau: Desember 2026')
    s = s.replace('Perhitungan perkiraan, bukan nasihat keuangan.', 'Foto diproses di perangkat Anda. Syarat pas foto mengikuti instansi yang memintanya.')
    body = s.split('<body>')[1]
    assert 'id="idp-cv"' in s and 'IDP_CONF' in s and 'noindex' not in s and 'hl-ans' in s and 'Diskon' not in body and 'diskon' not in body, 'template leftover'
    out = os.path.join(OUT, PATH.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(s)
    print(out, len(s))


main()
