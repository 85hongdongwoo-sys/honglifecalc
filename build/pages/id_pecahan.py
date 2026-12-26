"""/id/fraction-calculator.html (2026-12-15) — Bahasa Indonesia, kalkulator pecahan.

Rumus = kode kalkulator halaman ini (× ÷ dulu, lalu + −; hasil disederhanakan dengan FPB; pecahan campuran
diubah ke pecahan biasa). Semua contoh dihitung dengan Python fractions dan dicocokkan dengan #out di Playwright.
Patch deploy build/patch_frac_sign.py (tanda minus di pembilang/penyebut) tetap berlaku di halaman ini.

Sumber resmi, dicek 15 Desember 2026:
- Kemendikbudristek, Buku Panduan Guru Matematika untuk SD/MI Kelas IV (Hobri dkk., 2022), Bab 2 Pecahan;
  CP Fase B: "membandingkan dan mengurutkan antarpecahan, serta dapat mengenali pecahan senilai".
  https://static.buku.kemdikbud.go.id/content/pdf/bukuteks/kurikulum21/Matematika-BG-KLS-IV.pdf
- Kemendikbudristek, Matematika untuk SD/MI Kelas V (2022), Bab 3 Bilangan Pecahan: membandingkan/mengurutkan,
  penjumlahan (penyebut sama, beda penyebut, pecahan campuran diubah ke pecahan biasa), pengurangan.
  https://static.buku.kemdikbud.go.id/content/pdf/bukuteks/kurikulum21/Matematika-BS-KLS-V.pdf
Tidak dipakai (tidak bisa dibuka/diverifikasi hari ini): dokumen CP Matematika di kurikulum.kemdikbud.go.id
(fase/kelas untuk perkalian & pembagian pecahan), keputusan Kepala BSKAP terbaru tentang CP.
"""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from fractions import Fraction as Fr
from enrich_lib import build, table, add_top

P = '/id/fraction-calculator.html'
CHK = '15 Desember 2026'


def mixed(x):
    s = '−' if x < 0 else ''; a = abs(x); w = a.numerator // a.denominator; r = a - w
    if r == 0: return s + str(w)
    return s + (f'{w} {r.numerator}/{r.denominator}' if w else f'{r.numerator}/{r.denominator}')


def frs(x):
    return (('−' if x < 0 else '') + f'{abs(x.numerator)}/{x.denominator}') if x.denominator != 1 else str(x.numerator)


def dec(x, k=4):
    s = f'{float(x):.{k}f}'.rstrip('0').rstrip('.')
    return s.replace('.', ',').replace('-', '−')


# ---- contoh, dihitung dengan aturan kalkulator ----
E = [
    ('1/2 + 1/3', Fr(1, 2) + Fr(1, 3), 'KPK 6: 3/6 + 2/6'),
    ('3/4 − 1/6', Fr(3, 4) - Fr(1, 6), 'KPK 12: 9/12 − 2/12'),
    ('2 1/2 + 1 3/4', Fr(5, 2) + Fr(7, 4), '5/2 + 7/4 = 10/4 + 7/4'),
    ('2/3 × 3/5', Fr(2, 3) * Fr(3, 5), '(2 × 3)/(3 × 5) = 6/15'),
    ('3/4 ÷ 1/8', Fr(3, 4) / Fr(1, 8), '3/4 × 8/1 = 24/4'),
    ('1/2 + 1/3 × 3/4', Fr(1, 2) + Fr(1, 3) * Fr(3, 4), 'kali dulu: 1/3 × 3/4 = 1/4, lalu 1/2 + 1/4'),
    ('5/6 − 7/8', Fr(5, 6) - Fr(7, 8), 'KPK 24: 20/24 − 21/24'),
    ('3 1/2 ÷ 3/4', Fr(7, 2) / Fr(3, 4), '7/2 × 4/3 = 28/6'),
]
assert [x for _, x, _ in E] == [Fr(5, 6), Fr(7, 12), Fr(17, 4), Fr(2, 5), Fr(6), Fr(3, 4), Fr(-1, 24), Fr(14, 3)]
ex_rows = [[q, how, frs(x), mixed(x), dec(x)] for q, x, how in E]

# resep, kain, diskon, uang patungan
tepung = Fr(9, 4) * Fr(18, 12)          # 2 1/4 gelas untuk 12 kue -> 18 kue
kain = Fr(7, 2) / Fr(3, 4)              # 3 1/2 m dipotong 3/4 m
sisa_kain = Fr(7, 2) - 4 * Fr(3, 4)
bayar = Fr(3, 4) * 120000                # diskon 1/4 dari Rp120.000
pizza = Fr(1, 3) + Fr(1, 4)              # dua orang makan
sisa_pizza = 1 - pizza
gula = Fr(1, 2) + Fr(3, 4) + Fr(2, 3)   # tiga resep
assert tepung == Fr(27, 8) and kain == Fr(14, 3) and sisa_kain == Fr(1, 2) and bayar == 90000
assert pizza == Fr(7, 12) and sisa_pizza == Fr(5, 12) and gula == Fr(23, 12)

kpk_rows = [
    ['2 dan 3', '6', '1/2 = 3/6, 1/3 = 2/6'],
    ['4 dan 6', '12', '3/4 = 9/12, 1/6 = 2/12'],
    ['6 dan 8', '24', '5/6 = 20/24, 7/8 = 21/24'],
    ['4 dan 8', '8', '3/4 = 6/8 (8 sudah kelipatan 4)'],
    ['3 dan 5', '15', '2/3 = 10/15, 1/5 = 3/15'],
    ['10 dan 15', '30', '7/10 = 21/30, 2/15 = 4/30'],
]
assert Fr(7, 10) - Fr(2, 15) == Fr(17, 30)

conv = [Fr(1, 2), Fr(1, 4), Fr(3, 4), Fr(1, 5), Fr(2, 5), Fr(1, 8), Fr(3, 8), Fr(1, 10), Fr(1, 3), Fr(2, 3)]
conv_rows = []
for c in conv:
    d = dec(c, 3) + ('…' if c.denominator == 3 else '')
    pct = c * 100
    p = (dec(pct, 1) + ('…' if c.denominator == 3 else '')) + '%'
    conv_rows.append([frs(c), d, p])

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       'Pecahan dijumlah atau dikurang setelah penyebutnya disamakan dengan KPK: <b>1/2 + 1/3 = 3/6 + 2/6 = 5/6</b>. '
       'Untuk perkalian, pembilang dikali pembilang dan penyebut dikali penyebut; untuk pembagian, pecahan kedua dibalik lalu dikalikan '
       '(3/4 ÷ 1/8 = 3/4 × 8/1 = 6). Kalkulator di bawah mengerjakan × dan ÷ lebih dulu, lalu menyederhanakan hasil dengan FPB.</p>')

FAQ = [
    ('Bagaimana cara menjumlahkan pecahan yang penyebutnya berbeda?',
     'Cari KPK dari kedua penyebut, ubah tiap pecahan ke penyebut itu, lalu jumlahkan pembilangnya. 3/4 + 1/6: KPK 4 dan 6 adalah 12, '
     'jadi 9/12 + 2/12 = 11/12. Penyebutnya tidak ikut dijumlahkan.'),
    ('Bagaimana cara mengubah pecahan campuran ke pecahan biasa?',
     'Kalikan bilangan bulat dengan penyebut, tambahkan pembilang, penyebutnya tetap. 2 1/2 = (2 × 2 + 1)/2 = 5/2, dan 3 3/4 = (3 × 4 + 3)/4 = 15/4.'),
    ('Bagaimana cara mengubah pecahan biasa ke pecahan campuran?',
     'Bagi pembilang dengan penyebut. Hasil bagi menjadi bilangan bulat, sisanya menjadi pembilang baru. 17/4: 17 ÷ 4 = 4 sisa 1, jadi 4 1/4.'),
    ('Bagaimana cara membagi pecahan?',
     'Pecahan pertama dikali kebalikan pecahan kedua. 3 1/2 ÷ 3/4 = 7/2 × 4/3 = 28/6 = 14/3 = 4 2/3. Ini sama dengan pertanyaan: ada berapa potong 3/4 di dalam 3 1/2?'),
    ('Apa bedanya KPK dan FPB dalam pecahan?',
     'KPK (kelipatan persekutuan terkecil) dipakai untuk menyamakan penyebut sebelum menjumlah atau mengurang. FPB (faktor persekutuan terbesar) '
     'dipakai untuk menyederhanakan hasil: 6/15 dibagi FPB 3 menjadi 2/5.'),
    ('Bagaimana cara mengubah pecahan ke desimal dan persen?',
     'Bagi pembilang dengan penyebut: 3/8 = 3 ÷ 8 = 0,375. Kalikan 100 untuk persen: 37,5%. Pecahan seperti 1/3 tidak pernah berhenti (0,333…), '
     'jadi untuk hitungan yang harus tepat lebih aman tetap memakai bentuk pecahan.'),
    ('Kenapa hasil 5/6 − 7/8 negatif?',
     '7/8 sedikit lebih besar dari 5/6. Setelah disamakan ke penyebut 24, hitungannya 20/24 − 21/24 = −1/24. Kalkulator menampilkan tanda minus di depan hasil.'),
    ('Bagaimana memasukkan pecahan negatif di kalkulator?',
     'Tulis minus di kotak bilangan bulat untuk pecahan campuran (−2 dan 1/4 berarti −9/4), atau di pembilang jika tidak ada bilangan bulat (pembilang −1 dan penyebut 2 berarti −1/2).'),
    ('Apakah kalkulator ini bisa menghitung lebih dari dua pecahan?',
     'Bisa. Tekan "+ Tambah pecahan" sampai lima pecahan. Urutannya tetap seperti di sekolah: kali dan bagi dulu, baru tambah dan kurang, dari kiri ke kanan.'),
    ('Kenapa tidak bisa memasukkan 0,5 sebagai pembilang?',
     'Kotak-kotaknya hanya menerima bilangan bulat, supaya hasilnya tetap pecahan yang tepat. Ganti 0,5 dengan 1/2, 0,25 dengan 1/4, dan 0,75 dengan 3/4.'),
]

SRC = (f'<p class="note">Sumber (dicek {CHK}): '
       '<a href="https://static.buku.kemdikbud.go.id/content/pdf/bukuteks/kurikulum21/Matematika-BG-KLS-IV.pdf" rel="nofollow">Kemendikbudristek – Buku Panduan Guru Matematika SD/MI Kelas IV (2022), Bab 2 Pecahan</a>; '
       '<a href="https://static.buku.kemdikbud.go.id/content/pdf/bukuteks/kurikulum21/Matematika-BS-KLS-V.pdf" rel="nofollow">Kemendikbudristek – Matematika untuk SD/MI Kelas V (2022), Bab 3 Bilangan Pecahan</a>. '
       'Semua contoh dihitung dengan rumus kalkulator ini. Aturan operasi pecahan adalah aritmetika sekolah yang baku.</p>')

ART = BOX + f'''<h2 id="cara">Cara memakai kalkulator</h2>
<p>Setiap pecahan punya tiga kotak. Kotak kiri untuk bilangan bulat, dipakai kalau Anda menulis pecahan campuran seperti 2 1/2. Kotak kecil di atas adalah <b>pembilang</b>, angka di atas garis. Kotak di bawahnya adalah <b>penyebut</b>, angka di bawah garis yang menunjukkan dibagi menjadi berapa bagian.</p>
<p>Kalau tidak ada bilangan bulat, biarkan kotak kiri kosong. Pilih operasi (+, −, ×, ÷) di antara pecahan. Hasil langsung muncul tanpa perlu menekan tombol: dalam bentuk pecahan paling sederhana, pecahan campuran, dan desimal. Tombol "+ Tambah pecahan" menambah pecahan sampai lima buah, dan "Ulang" mengembalikan isian awal.</p>
<p>Satu hal yang sering terlewat: kalkulator mengikuti urutan operasi yang sama dengan buku sekolah. Perkalian dan pembagian dikerjakan lebih dulu, baru penjumlahan dan pengurangan. Jadi 1/2 + 1/3 × 3/4 hasilnya 3/4, bukan 5/8.</p>

<h2 id="contoh">Contoh soal dan jawabannya</h2>
<p>Delapan soal di bawah ini mencakup semua jenis operasi. Coba masukkan salah satunya ke kalkulator untuk memeriksa langkah Anda.</p>
<div id="ex-table">{table(['Soal', 'Langkah', 'Hasil', 'Pecahan campuran', 'Desimal'], ex_rows)}</div>
<p>Soal nomor tiga menunjukkan kenapa pecahan campuran sebaiknya diubah dulu ke pecahan biasa. 2 1/2 menjadi 5/2, 1 3/4 menjadi 7/4. Setelah itu tinggal samakan penyebut: 10/4 + 7/4 = 17/4, yaitu 4 1/4. Cara lain, jumlahkan bulatnya (2 + 1 = 3) lalu pecahannya (1/2 + 3/4 = 1 1/4), hasilnya sama: 4 1/4.</p>
<p>Soal nomor tujuh hasilnya negatif. Banyak siswa kaget, padahal wajar: 7/8 itu 0,875, sedangkan 5/6 kira-kira 0,833. Yang dikurangi lebih besar, jadi hasilnya di bawah nol.</p>

<h2 id="jumlah">Menjumlah dan mengurang: samakan penyebut dulu</h2>
<p>Bayangkan satu loyang martabak dipotong enam. Setengah loyang sama dengan 3 potong, sepertiga loyang sama dengan 2 potong. Total 5 potong dari 6, atau 5/6. Itulah arti menyamakan penyebut: kita menghitung dengan potongan yang ukurannya sama.</p>
<p>Penyebut bersama yang paling kecil adalah <b>KPK</b> (kelipatan persekutuan terkecil) dari kedua penyebut. Sebenarnya penyebut bersama apa pun boleh, misalnya 12 untuk 1/2 dan 1/3, tetapi angkanya jadi lebih besar dan nanti harus disederhanakan lagi. Tabel ini bisa jadi contekan:</p>
{table(['Penyebut', 'KPK', 'Pecahan senilai'], kpk_rows)}
<p>Kesalahan paling umum di kelas adalah menjumlahkan penyebut: 1/2 + 1/3 ditulis 2/5. Coba cek dengan akal sehat. Setengah ditambah sepertiga pasti lebih dari setengah, sedangkan 2/5 justru kurang dari setengah. Jadi jawaban itu pasti salah.</p>
<p>Pecahan yang nilainya sama walau angkanya berbeda disebut <b>pecahan senilai</b>. 1/2, 2/4, 3/6 dan 50/100 semuanya senilai. Mengenali pecahan senilai, membandingkan, dan mengurutkan pecahan termasuk capaian pembelajaran Fase B (kelas III–IV SD) di Kurikulum Merdeka, dan di Buku Panduan Guru kelas IV terbitan Kemendikbudristek dibahas di Bab 2 Pecahan. Penjumlahan dan pengurangan pecahan berbeda penyebut, termasuk pecahan campuran, muncul di Bab 3 buku siswa kelas V.</p>

<h2 id="kali">Mengali dan membagi pecahan</h2>
<p>Perkalian justru lebih mudah. Penyebut tidak perlu disamakan. Pembilang dikali pembilang, penyebut dikali penyebut: 2/3 × 3/5 = 6/15, lalu disederhanakan menjadi 2/5. Kalau mau hemat hitungan, coret dulu angka yang sama di atas dan di bawah. Angka 3 di pembilang dan 3 di penyebut saling habis, langsung tersisa 2/5.</p>
<p>Pembagian punya trik "balik lalu kali". 3/4 ÷ 1/8 berarti: ada berapa gelas 1/8 liter di dalam 3/4 liter? Balik pecahan kedua menjadi 8/1, lalu kalikan: 3/4 × 8 = 24/4 = 6. Enam gelas. Jawaban ini masuk akal, karena 3/4 liter sama dengan 6/8 liter.</p>
<p>Membagi dengan pecahan yang lebih kecil dari 1 selalu membuat hasil lebih besar. Ini kebalikan dari kebiasaan kita dengan bilangan bulat, dan itulah sebabnya banyak orang merasa hasilnya "aneh". Kalau ragu, ingat pertanyaan "ada berapa potong di dalamnya".</p>

<h2 id="sederhana">Menyederhanakan dengan FPB</h2>
<p>Pecahan paling sederhana adalah pecahan yang pembilang dan penyebutnya tidak bisa lagi dibagi angka yang sama selain 1. Caranya, cari <b>FPB</b> (faktor persekutuan terbesar), lalu bagi keduanya dengan FPB itu.</p>
<p>Contoh: 24/36. FPB dari 24 dan 36 adalah 12. 24 ÷ 12 = 2 dan 36 ÷ 12 = 3, jadi 24/36 = 2/3. Kalau belum hafal FPB, bagi saja berkali-kali dengan angka kecil. 24/36 dibagi 2 menjadi 12/18, dibagi 2 lagi menjadi 6/9, dibagi 3 menjadi 2/3. Hasilnya sama, hanya langkahnya lebih banyak. Kalkulator ini selalu menyederhanakan otomatis, jadi hasil 6/15 akan tampil sebagai 2/5.</p>

<h2 id="campuran">Pecahan biasa, campuran, dan desimal</h2>
<p>Pecahan biasa yang pembilangnya lebih besar dari penyebut, seperti 17/4, sering disebut pecahan tidak sejati. Bentuk ini paling enak untuk dihitung. Untuk dibaca, orang lebih suka pecahan campuran: 4 1/4. Caranya, bagi 17 dengan 4. Hasilnya 4 sisa 1, jadi 4 bulat dan 1/4.</p>
<p>Desimal didapat dengan membagi pembilang dengan penyebut. Di Indonesia koma dipakai sebagai tanda desimal, jadi 3/8 ditulis 0,375, bukan 0.375. Kalkulator ini juga menampilkan desimal dengan koma. Daftar ini sering keluar di soal dan berguna sehari-hari:</p>
{table(['Pecahan', 'Desimal', 'Persen'], conv_rows)}
<p>Pecahan dengan penyebut 3, 6, 7, 9 atau 11 menghasilkan desimal berulang. 1/3 = 0,333… tidak pernah selesai. Kalau angka itu dibulatkan lalu dipakai lagi untuk menghitung, hasil akhirnya bisa sedikit meleset. Untuk tugas sekolah yang meminta jawaban tepat, tulis jawabannya dalam bentuk pecahan.</p>

<h2 id="sehari">Pecahan dalam kehidupan sehari-hari</h2>
<p>Resep kue adalah tempat pecahan paling sering muncul. Misalnya resep untuk 12 kue butuh 2 1/4 gelas tepung, dan Anda ingin membuat 18 kue. 18 kue adalah 18/12 = 3/2 kali resep. Jadi tepungnya 9/4 × 3/2 = 27/8 gelas, atau <b>{mixed(tepung)}</b> gelas. Masukkan "2 1/4 × 3/2" ke kalkulator dan hasilnya sama.</p>
<p>Di tukang jahit: kain 3 1/2 meter mau dipotong-potong 3/4 meter untuk taplak kecil. 3 1/2 ÷ 3/4 = {frs(kain)} = {mixed(kain)}. Artinya Anda dapat 4 potong penuh, dan sisa kainnya 3 1/2 − 4 × 3/4 = {frs(sisa_kain)} meter. Potongan kelima tidak cukup.</p>
<p>Diskon juga pecahan, hanya ditulis sebagai persen. "Diskon 25%" sama dengan potongan 1/4 harga, jadi yang dibayar 3/4 harga. Baju Rp120.000 dengan diskon 1/4 menjadi Rp90.000. Diskon bertingkat seperti "50% + 20%" juga bekerja dengan perkalian: 1/2 × 4/5 = 2/5 dari harga, bukan potongan 70%.</p>
<p>Membagi makanan: satu pizza, Budi makan 1/3 dan Sari makan 1/4. Bersama-sama mereka makan 1/3 + 1/4 = {frs(pizza)} bagian, sisanya {frs(sisa_pizza)}. Kalau pizzanya dipotong 12, itu 7 potong dimakan dan 5 potong tersisa.</p>

<h2 id="salah">Kesalahan yang sering terjadi</h2>
<p>Pertama, menjumlahkan penyebut, seperti sudah dibahas di atas. Kedua, lupa mengubah pecahan campuran sebelum mengali. Ada yang menghitung 2 1/2 × 2 hanya dengan mengali bulatnya, lalu menulis 4 1/2. Ubah dulu ke 5/2, maka 5/2 × 2 = 5. Ketiga, membagi tanpa membalik pecahan kedua. 5/6 ÷ 4/3 = 5/6 × 3/4 = 5/8, bukan 5/6 × 4/3.</p>
<p>Keempat, penyebut nol. Pembagian dengan nol tidak ada artinya, jadi kalkulator akan menulis "Periksa isian". Kelima, urutan operasi. Kalau soal Anda punya tanda kurung, misalnya (1/2 + 1/3) × 3/4, hitung dulu isi kurungnya secara terpisah (5/6), baru kalikan dengan 3/4 di baris berikutnya. Kalkulator ini tidak punya tombol kurung.</p>
<p>Saran kecil untuk orang tua yang menemani anak belajar: minta anak menebak dulu apakah hasilnya lebih dari 1 atau kurang dari 1, baru menghitung. Kebiasaan menaksir ini menangkap sebagian besar kesalahan sebelum terlanjur ditulis di buku.</p>
<h2 id="faq" style="margin-top:22px">Pertanyaan yang sering diajukan</h2>''' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Kalkulator Pecahan – Penjumlahan, Pengurangan, Perkalian, Pembagian'
DESC = ('Hitung pecahan biasa dan pecahan campuran: tambah, kurang, kali, bagi. Hasil paling sederhana, '
        'pecahan campuran dan desimal, dengan contoh soal dan cara KPK/FPB.')

if __name__ == '__main__':
    print(len(TITLE), len(DESC))
    for r in ex_rows: print(r)
    out = build(P, TITLE, DESC, ART, FAQ)
    add_top(out, [('Oleh', 'Kalkulator Hong Life'), ('Dicek', CHK), ('Sumber', 'buku Matematika SD Kemendikbudristek')],
            [('form', 'Kalkulator'), ('cara', 'Cara memakai'), ('contoh', 'Contoh soal'), ('jumlah', 'Menjumlah & mengurang'),
             ('kali', 'Mengali & membagi'), ('sederhana', 'Menyederhanakan (FPB)'), ('campuran', 'Campuran & desimal'),
             ('sehari', 'Dalam kehidupan sehari-hari'), ('salah', 'Kesalahan umum'), ('faq', 'Pertanyaan umum')],
            'Di halaman ini', views=('#ex-table', 'id'))
    print(out)
