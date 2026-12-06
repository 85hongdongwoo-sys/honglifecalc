"""Scientific calculator pages in vi, tr, ms (2026-12-05) — same calculator code as /de/scientific-calculator.html
(fixed at deploy by build/patch_sci_calc.py). Every result below was typed into the patched page in Playwright
(DEG mode unless noted) and matched the calculator output."""
import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
R=lambda *a:list(a)
L={}

# ---------------------------------------------------------------- Vietnamese
L['vi']=dict(P='/vn/scientific-calculator.html',chk='5/12/2026',
 title='Máy tính khoa học online – sin, cos, tan, log, căn, giai thừa',
 desc='Máy tính khoa học miễn phí: sin, cos, tan theo độ hoặc radian, log và ln, căn bậc hai, lũy thừa, giai thừa, tổ hợp. Có ví dụ và thứ tự phép tính.',
 EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1.024,5','Tính 2^10 = 1.024 và sin(30) = 0,5 trước'),
     R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
     R('2^3^2','2^(3²)','512','Lũy thừa tính từ phải sang trái: 3² = 9, 2⁹ = 512'),
     R('-2^2','−(2²)','-4','Lũy thừa được tính trước dấu trừ'),
     R('(-2)^2','(−2)²','4','Có ngoặc thì bình phương cả −2'),
     R('10/4','10 : 4','2,5','Dấu phẩy là dấu thập phân'),
     R('1,5*4','1,5 × 4','6','Có thể gõ dấu phẩy'),
     R('2pi','2π','6,2831853072','Không có dấu nhân vẫn hiểu là nhân')],
 FN=[R('sin(30)','sin của 30°','0,5'),R('cos(60)','cos của 60°','0,5'),R('tan(45)','tan của 45°','1'),
     R('cos(90)','cos của 90°','0'),R('asin(0,5)','Góc nào có sin bằng 0,5?','30 (độ)'),
     R('log(1000)','logarit cơ số 10','3'),R('ln(e)','logarit tự nhiên (cơ số e)','1'),R('logb(2;8)','logarit cơ số 2 của 8','3'),
     R('sqrt(2)','căn bậc hai','1,4142135624'),R('root(3;27)','căn bậc ba','3'),
     R('5!','giai thừa: 5 × 4 × 3 × 2 × 1','120'),R('nCr(5;2)','tổ hợp chập 2 của 5 (không xếp thứ tự)','10'),R('nPr(5;2)','chỉnh hợp chập 2 của 5 (có thứ tự)','20'),
     R('200*15%','15% của 200','30')],
 h_ex=['Bạn gõ','Nghĩa là','Kết quả','Vì sao'], h_fn=['Bạn gõ','Là gì','Kết quả'],
 note_ex='Tất cả kết quả được gõ vào chính máy tính này ngày {chk} (chế độ DEG).',
 s_ex='Ví dụ', s_fn='Các hàm và ý nghĩa', s_ord='Máy tính tính theo thứ tự nào?', s_tip='Cần biết', s_mis='Lỗi hay gặp', s_faq='Câu hỏi thường gặp',
 ord='''<p><b>Ví dụ trước:</b> 2^10 + sin(30). Máy tính 2^10 = 1.024 và sin(30) = 0,5 trước, rồi mới cộng: <b>1.024,5</b>.</p>
<ol><li><b>Ngoặc</b> trước tiên.</li>
<li><b>Hàm</b> (sin, log, sqrt…), <b>giai thừa</b> (!) và <b>phần trăm</b> (%).</li>
<li><b>Lũy thừa</b> (^), tính từ phải sang trái: 2^3^2 = 2^9 = 512.</li>
<li><b>Nhân và chia</b>, từ trái sang phải.</li>
<li><b>Cộng và trừ</b>, từ trái sang phải.</li></ol>
<p>Dễ nhớ: <b>ngoặc → lũy thừa → nhân chia → cộng trừ</b>, giống thứ tự học ở trường.</p>''',
 tips='''<ul><li><b>Lượng giác</b> là tính toán với góc (sin, cos, tan). Hãy chọn <b>DEG</b> (độ) hoặc <b>RAD</b> (radian) trước khi tính.</li>
<li><b>asin, acos, atan</b> tính ngược: từ giá trị ra góc. Trên máy Casio chúng là sin⁻¹, cos⁻¹, tan⁻¹ (SHIFT + sin). asin(0,5) = 30°.</li>
<li><b>π và e</b> có phím riêng. Gõ 2pi là 2 × π; trước ngoặc, π, e và hàm có thể bỏ dấu nhân.</li>
<li><b>%</b> chỉ chia cho 100: 15% = 0,15, nên 200*15% = 30. Muốn cộng thêm 10% vào 200, gõ 200*1,1 = 220.</li>
<li><b>Hàm hai số</b> như root, logb, nCr, nPr: ngăn hai số bằng dấu chấm phẩy, ví dụ root(3;27).</li>
<li><b>Số rất lớn</b> viết bằng e: 1e3 = 1.000. Kết quả rất lớn hoặc rất nhỏ cũng hiện như vậy, ví dụ 1e+15.</li>
<li><b>Lịch sử.</b> Nhấn = hoặc Enter để lưu phép tính. Bấm vào một dòng để lấy lại. Danh sách chỉ lưu trong trình duyệt của bạn.</li></ul>''',
 mis='''<ul><li><b>Sai chế độ góc.</b> sin(30) = −0,988 nghĩa là bạn đang ở RAD.</li>
<li><b>Quên ngoặc.</b> sqrt(16)+9 = 13, nhưng sqrt(16+9) = 5.</li>
<li><b>Dấu trừ và lũy thừa.</b> −2^2 = −4; muốn được 4, gõ (−2)^2.</li>
<li><b>Chia cho 0</b> và căn của số âm cho ra dấu gạch (—).</li></ul>''',
 FAQ=[("Vì sao sin(30) không bằng 0,5?","Vì máy đang ở <b>RAD</b> (radian). Khi đó 30 là 30 radian và sin(30) = −0,988. Chọn <b>DEG</b> (độ) thì sin(30) = 0,5. Bài tập ở trường hầu như dùng độ."),
  ("DEG và RAD khác nhau thế nào?","Đây là hai cách đo góc. <b>DEG</b> = độ: một vòng tròn là 360°. <b>RAD</b> = radian: một vòng tròn là 2π ≈ 6,28. 180° đúng bằng π. Ở RAD, sin(pi/2) = 1, giống sin(90) ở DEG."),
  ("Tính căn bậc hai, căn bậc ba thế nào?","Căn bậc hai: sqrt(2) hoặc phím √, ra 1,4142135624. Căn bậc n: root(n;x), ví dụ root(3;27) = 3. Cũng có thể dùng lũy thừa: 27^(1/3) = 3."),
  ("log và ln khác nhau thế nào?","log là logarit cơ số 10: log(1000) = 3 vì 10³ = 1000. ln là logarit cơ số e (≈ 2,718): ln(e) = 1. Cơ số khác thì gõ logb(cơ số;số): logb(2;8) = 3 vì 2³ = 8."),
  ("Vì sao −2^2 bằng −4?","Lũy thừa được tính trước dấu trừ, đúng quy ước toán học: −2² = −(2 × 2) = −4. Muốn bình phương −2, dùng ngoặc: (−2)^2 = 4."),
  ("Vì sao tan(90) không có kết quả?","tan 90° không xác định: tan = sin : cos, mà cos 90° = 0. Không chia được cho 0, nên máy hiện dấu gạch (—)."),
  ("Tính giai thừa, tổ hợp, chỉnh hợp thế nào?","Giai thừa: gõ số rồi dấu !, ví dụ 5! = 120 (chỉ dùng cho số nguyên từ 0, 0! = 1). Tổ hợp chập 2 của 5: nCr(5;2) = 10. Chỉnh hợp chập 2 của 5: nPr(5;2) = 20.")],
 end='Kiểm tra ngày {chk}. Quy tắc tính và định nghĩa theo toán phổ thông; mọi ví dụ được gõ vào chính máy tính này.',
 by=[('Thực hiện','Máy tính Hong Life'),('Kiểm tra','{chk}'),('Cách làm','gõ vào chính máy tính này')],
 toc=['Máy tính','Ví dụ','Các hàm','Thứ tự phép tính','Cần biết','Câu hỏi thường gặp'],toct='Trong trang này',
 sum='<b>Tóm tắt:</b> chọn <b>DEG</b> để tính theo độ (sin 30° = <b>0,5</b>, cos 60° = 0,5, tan 45° = 1). Máy tính theo thứ tự ngoặc → hàm → lũy thừa → nhân chia → cộng trừ, nên 2^10 + sin(30) = <b>1.024,5</b>. Dấu phẩy là dấu thập phân; hàm hai số dùng dấu chấm phẩy: root(3;27) = 3.')

# ---------------------------------------------------------------- Turkish
L['tr']=dict(P='/tr/bilimsel-hesap-makinesi.html',chk='5 Aralık 2026',
 title='Bilimsel Hesap Makinesi Online – sin, cos, tan, log, Karekök',
 desc='Ücretsiz bilimsel hesap makinesi: derece veya radyanla sin, cos, tan, log ve ln, karekök, üs, faktöriyel, kombinasyon. Örnekler ve işlem önceliği.',
 EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1.024,5','Önce 2^10 = 1.024 ve sin(30) = 0,5'),
     R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
     R('2^3^2','2^(3²)','512','Üsler sağdan sola: 3² = 9, 2⁹ = 512'),
     R('-2^2','−(2²)','-4','Üs, eksi işaretinden önce hesaplanır'),
     R('(-2)^2','(−2)²','4','Parantezle −2’nin karesi alınır'),
     R('10/4','10 : 4','2,5','Ondalık ayırıcı virgüldür'),
     R('1,5*4','1,5 × 4','6','Virgül yazabilirsiniz'),
     R('2pi','2π','6,2831853072','Çarpı işareti olmadan da çarpar')],
 FN=[R('sin(30)','30°’nin sinüsü','0,5'),R('cos(60)','60°’nin kosinüsü','0,5'),R('tan(45)','45°’nin tanjantı','1'),
     R('cos(90)','90°’nin kosinüsü','0'),R('asin(0,5)','Sinüsü 0,5 olan açı hangisi?','30 (derece)'),
     R('log(1000)','10 tabanında logaritma','3'),R('ln(e)','doğal logaritma (e tabanı)','1'),R('logb(2;8)','2 tabanında logaritma','3'),
     R('sqrt(2)','karekök','1,4142135624'),R('root(3;27)','küpkök (3. dereceden kök)','3'),
     R('5!','faktöriyel: 5 × 4 × 3 × 2 × 1','120'),R('nCr(5;2)','kombinasyon: 5’in 2’li seçimi (sıra önemsiz)','10'),R('nPr(5;2)','permütasyon: 5’in 2’li dizilişi (sıra önemli)','20'),
     R('200*15%','200’ün %15’i','30')],
 h_ex=['Yazdığınız','Anlamı','Sonuç','Neden'], h_fn=['Yazdığınız','Nedir','Sonuç'],
 note_ex='Tüm sonuçlar {chk} tarihinde bu hesap makinesine yazılarak bulundu (DEG modu).',
 s_ex='Örnekler', s_fn='Fonksiyonlar ve ne işe yaradıkları', s_ord='Hesap makinesi hangi sırayla hesaplar?', s_tip='Bilmeniz gerekenler', s_mis='Sık yapılan hatalar', s_faq='Sık sorulan sorular',
 ord='''<p><b>Önce bir örnek:</b> 2^10 + sin(30). Hesap makinesi önce 2^10 = 1.024 ve sin(30) = 0,5 bulur. Sonra toplar: <b>1.024,5</b>.</p>
<ol><li>Önce <b>parantezler</b>.</li>
<li><b>Fonksiyonlar</b> (sin, log, sqrt…), <b>faktöriyel</b> (!) ve <b>yüzde</b> (%).</li>
<li><b>Üsler</b> (^), sağdan sola: 2^3^2 = 2^9 = 512.</li>
<li><b>Çarpma ve bölme</b>, soldan sağa.</li>
<li><b>Toplama ve çıkarma</b>, soldan sağa.</li></ol>
<p>Kısaca: <b>parantez → üs → çarpma-bölme → toplama-çıkarma</b>. Okulda öğrenilen işlem önceliğinin aynısı.</p>''',
 tips='''<ul><li><b>Trigonometri</b> açılarla yapılan hesaptır (sin, cos, tan). Hesaptan önce <b>DEG</b> (derece) veya <b>RAD</b> (radyan) seçin.</li>
<li><b>asin, acos, atan</b> tersini bulur: değerden açıya. Okul hesap makinelerinde sin⁻¹, cos⁻¹, tan⁻¹ (arcsin) diye geçer. asin(0,5) = 30°.</li>
<li><b>π ve e</b> için ayrı tuş var. 2pi yazarsanız 2 × π olur; parantez, π, e ve fonksiyonların önünde çarpı işareti gerekmez.</li>
<li><b>%</b> yalnızca 100’e böler: %15 = 0,15, yani 200*15% = 30. 200’e %20 eklemek için 200*1,2 = 240 yazın.</li>
<li><b>İki sayılı fonksiyonlarda</b> (root, logb, nCr, nPr) sayıları noktalı virgülle ayırın: root(3;27).</li>
<li><b>Çok büyük sayılar</b> e ile yazılır: 1e3 = 1.000. Çok büyük veya çok küçük sonuçlar da böyle görünür, örneğin 1e+15.</li>
<li><b>Geçmiş.</b> = veya Enter ile işlem kaydedilir. Bir satıra tıklayınca geri gelir. Liste yalnızca kendi tarayıcınızda kalır.</li></ul>''',
 mis='''<ul><li><b>Yanlış açı modu.</b> sin(30) = −0,988 çıkıyorsa RAD modundasınız.</li>
<li><b>Parantezi unutmak.</b> sqrt(16)+9 = 13, ama sqrt(16+9) = 5.</li>
<li><b>Eksi ve üs.</b> −2^2 = −4; 4 için (−2)^2 yazın.</li>
<li><b>Sıfıra bölme</b> ve negatif sayının karekökü çizgi (—) verir.</li></ul>''',
 FAQ=[("sin(30) neden 0,5 çıkmıyor?","Hesap makinesi <b>RAD</b> (radyan) modundadır. O zaman 30, 30 radyan demektir ve sin(30) = −0,988 olur. <b>DEG</b> (derece) seçin: sin(30) = 0,5. Okulda neredeyse her zaman derece kullanılır."),
  ("DEG ile RAD arasındaki fark nedir?","Açıyı ölçmenin iki yolu. <b>DEG</b> = derece: tam bir çember 360°’dir. <b>RAD</b> = radyan: tam çember 2π ≈ 6,28’dir. 180° tam olarak π’dir. RAD modunda sin(pi/2) = 1, DEG modunda sin(90) = 1 ile aynıdır."),
  ("Karekök ve küpkök nasıl alınır?","Karekök: sqrt(2) ya da √ tuşu, sonuç 1,4142135624. Başka kökler: root(n;x), örneğin root(3;27) = 3. Üs olarak da yazılabilir: 27^(1/3) = 3."),
  ("log ile ln arasındaki fark nedir?","log 10 tabanında logaritmadır: log(1000) = 3, çünkü 10³ = 1000. ln, e (≈ 2,718) tabanındadır: ln(e) = 1. Başka bir taban için logb(taban;sayı) yazın: logb(2;8) = 3, çünkü 2³ = 8."),
  ("−2^2 neden −4?","Matematikte olduğu gibi üs, eksi işaretinden önce hesaplanır: −2² = −(2 × 2) = −4. “Eksi ikinin karesi” için parantez kullanın: (−2)^2 = 4."),
  ("tan(90) neden sonuç vermiyor?","tan 90° tanımsızdır: tan = sin ÷ cos ve cos 90° = 0. Sıfıra bölünemez, bu yüzden hesap makinesi çizgi (—) gösterir."),
  ("Faktöriyel, kombinasyon ve permütasyon nasıl hesaplanır?","Faktöriyel: sayıyı yazıp ! ekleyin, 5! = 120 (0’dan başlayan tam sayılar için; 0! = 1). 5’in 2’li kombinasyonu: nCr(5;2) = 10. 5’in 2’li permütasyonu: nPr(5;2) = 20.")],
 end='Kontrol: {chk}. Hesap kuralları ve tanımlar okul matematiğinden; tüm örnekler bu hesap makinesine yazıldı.',
 by=[('Hazırlayan','Hong Life Hesaplayıcılar'),('Kontrol','{chk}'),('Yöntem','bu hesap makinesine yazıldı')],
 toc=['Hesap makinesi','Örnekler','Fonksiyonlar','İşlem önceliği','Bilmeniz gerekenler','Sık sorulan sorular'],toct='Bu sayfada',
 sum='<b>Kısaca:</b> derece için <b>DEG</b> seçin (sin 30° = <b>0,5</b>, cos 60° = 0,5, tan 45° = 1). Hesap makinesi parantez → fonksiyon → üs → çarpma-bölme → toplama-çıkarma sırasıyla hesaplar; 2^10 + sin(30) = <b>1.024,5</b>. Ondalık için virgül, iki sayılı fonksiyonlarda noktalı virgül kullanılır: root(3;27) = 3.')

# ---------------------------------------------------------------- Malay
L['ms']=dict(P='/my/kalkulator-saintifik.html',chk='5 Disember 2026',
 title='Kalkulator Saintifik Online – sin, cos, tan, log, Punca Kuasa',
 desc='Kalkulator saintifik percuma: sin, cos, tan dalam darjah atau radian, log dan ln, punca kuasa, kuasa, faktorial dan kombinasi. Dengan contoh dan tertib operasi.',
 EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1,024.5','Mula-mula 2^10 = 1,024 dan sin(30) = 0.5'),
     R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
     R('2^3^2','2^(3²)','512','Kuasa dikira dari kanan ke kiri: 3² = 9, 2⁹ = 512'),
     R('-2^2','−(2²)','-4','Kuasa dikira sebelum tanda tolak'),
     R('(-2)^2','(−2)²','4','Dengan kurungan, −2 dikuasaduakan'),
     R('10/4','10 ÷ 4','2.5','Titik ialah tanda perpuluhan'),
     R('1.5*4','1.5 × 4','6','Tulis perpuluhan dengan titik'),
     R('2pi','2π','6.2831853072','Tanpa tanda darab pun tetap didarab')],
 FN=[R('sin(30)','sinus 30°','0.5'),R('cos(60)','kosinus 60°','0.5'),R('tan(45)','tangen 45°','1'),
     R('cos(90)','kosinus 90°','0'),R('asin(0.5)','Sudut manakah yang sinusnya 0.5?','30 (darjah)'),
     R('log(1000)','logaritma asas 10','3'),R('ln(e)','logaritma jati (asas e)','1'),R('logb(2,8)','logaritma asas 2 bagi 8','3'),
     R('sqrt(2)','punca kuasa dua','1.4142135624'),R('root(3,27)','punca kuasa tiga','3'),
     R('5!','faktorial: 5 × 4 × 3 × 2 × 1','120'),R('nCr(5,2)','gabungan: pilih 2 daripada 5 (tertib tidak penting)','10'),R('nPr(5,2)','pilih atur: susun 2 daripada 5 (tertib penting)','20'),
     R('200*15%','15% daripada 200','30')],
 h_ex=['Anda taip','Maksudnya','Jawapan','Sebab'], h_fn=['Anda taip','Apakah itu','Jawapan'],
 note_ex='Semua jawapan ditaip ke dalam kalkulator ini pada {chk} (mod DEG).',
 s_ex='Contoh', s_fn='Fungsi dan kegunaannya', s_ord='Dalam tertib apakah kalkulator mengira?', s_tip='Perlu tahu', s_mis='Kesilapan biasa', s_faq='Soalan lazim',
 ord='''<p><b>Contoh dahulu:</b> 2^10 + sin(30). Kalkulator mengira 2^10 = 1,024 dan sin(30) = 0.5 dahulu, kemudian menambah: <b>1,024.5</b>.</p>
<ol><li><b>Kurungan</b> dahulu.</li>
<li><b>Fungsi</b> (sin, log, sqrt…), <b>faktorial</b> (!) dan <b>peratus</b> (%).</li>
<li><b>Kuasa</b> (^), dari kanan ke kiri: 2^3^2 = 2^9 = 512.</li>
<li><b>Darab dan bahagi</b>, dari kiri ke kanan.</li>
<li><b>Tambah dan tolak</b>, dari kiri ke kanan.</li></ol>
<p>Mudah diingat: <b>kurungan → kuasa → darab-bahagi → tambah-tolak</b>, sama seperti yang diajar di sekolah.</p>''',
 tips='''<ul><li><b>Trigonometri</b> ialah pengiraan dengan sudut (sin, cos, tan). Pilih <b>DEG</b> (darjah) atau <b>RAD</b> (radian) sebelum mengira.</li>
<li><b>asin, acos, atan</b> mengira secara songsang: daripada nilai kepada sudut. Pada kalkulator sekolah ia ditulis sin⁻¹, cos⁻¹, tan⁻¹ (SHIFT + sin). asin(0.5) = 30°.</li>
<li><b>π dan e</b> ada butang sendiri. Taip 2pi untuk 2 × π; tanda darab boleh ditinggalkan sebelum kurungan, π, e dan fungsi.</li>
<li><b>%</b> hanya membahagi dengan 100: 15% = 0.15, jadi 200*15% = 30. Untuk menambah 10% pada 200, taip 200*1.1 = 220.</li>
<li><b>Fungsi dua nombor</b> (root, logb, nCr, nPr): pisahkan nombor dengan koma, contohnya root(3,27).</li>
<li><b>Nombor sangat besar</b> ditulis dengan e: 1e3 = 1,000. Jawapan yang sangat besar atau kecil juga dipaparkan begitu, contohnya 1e+15.</li>
<li><b>Sejarah.</b> Tekan = atau Enter untuk menyimpan pengiraan. Klik satu baris untuk memanggilnya semula. Senarai ini hanya disimpan dalam pelayar anda.</li></ul>''',
 mis='''<ul><li><b>Mod sudut salah.</b> Jika sin(30) = −0.988, anda berada dalam mod RAD.</li>
<li><b>Lupa kurungan.</b> sqrt(16)+9 = 13, tetapi sqrt(16+9) = 5.</li>
<li><b>Tolak dan kuasa.</b> −2^2 = −4; untuk mendapat 4, taip (−2)^2.</li>
<li><b>Koma sebagai perpuluhan.</b> Tulis 1.5, bukan 1,5. Koma memisahkan nombor dalam fungsi seperti root(3,27).</li>
<li><b>Bahagi dengan 0</b> dan punca kuasa nombor negatif memberi sengkang (—).</li></ul>''',
 FAQ=[("Mengapa sin(30) bukan 0.5?","Kalkulator berada dalam mod <b>RAD</b> (radian). Dalam mod ini 30 bermaksud 30 radian, dan sin(30) = −0.988. Pilih <b>DEG</b> (darjah): sin(30) = 0.5. Soalan sekolah hampir selalu menggunakan darjah."),
  ("Apakah beza DEG dan RAD?","Dua cara mengukur sudut. <b>DEG</b> = darjah: satu bulatan penuh ialah 360°. <b>RAD</b> = radian: satu bulatan penuh ialah 2π ≈ 6.28. 180° sama dengan π. Dalam mod RAD, sin(pi/2) = 1, sama seperti sin(90) dalam mod DEG."),
  ("Bagaimana mengira punca kuasa dua dan punca kuasa tiga?","Punca kuasa dua: sqrt(2) atau butang √, jawapannya 1.4142135624. Punca kuasa lain: root(n,x), contohnya root(3,27) = 3. Boleh juga sebagai kuasa: 27^(1/3) = 3."),
  ("Apakah beza log dan ln?","log ialah logaritma asas 10: log(1000) = 3 kerana 10³ = 1000. ln menggunakan asas e (≈ 2.718): ln(e) = 1. Untuk asas lain, taip logb(asas,nombor): logb(2,8) = 3 kerana 2³ = 8."),
  ("Mengapa −2^2 sama dengan −4?","Kuasa dikira sebelum tanda tolak, seperti peraturan matematik: −2² = −(2 × 2) = −4. Untuk “negatif dua kuasa dua”, gunakan kurungan: (−2)^2 = 4."),
  ("Mengapa tan(90) tiada jawapan?","tan 90° tidak tertakrif: tan = sin ÷ cos, dan cos 90° = 0. Tidak boleh bahagi dengan sifar, jadi kalkulator memaparkan sengkang (—)."),
  ("Bagaimana mengira faktorial, gabungan dan pilih atur?","Faktorial: taip nombor kemudian !, contohnya 5! = 120 (hanya nombor bulat dari 0; 0! = 1). Gabungan 2 daripada 5: nCr(5,2) = 10. Pilih atur 2 daripada 5: nPr(5,2) = 20.")],
 end='Disemak pada {chk}. Peraturan pengiraan dan takrif daripada matematik sekolah; semua contoh ditaip ke dalam kalkulator ini.',
 by=[('Oleh','Kalkulator Hong Life'),('Disemak','{chk}'),('Kaedah','ditaip ke dalam kalkulator ini')],
 toc=['Kalkulator','Contoh','Fungsi','Tertib operasi','Perlu tahu','Soalan lazim'],toct='Dalam halaman ini',
 sum='<b>Ringkasnya:</b> pilih <b>DEG</b> untuk darjah (sin 30° = <b>0.5</b>, cos 60° = 0.5, tan 45° = 1). Kalkulator mengira mengikut tertib kurungan → fungsi → kuasa → darab-bahagi → tambah-tolak, jadi 2^10 + sin(30) = <b>1,024.5</b>. Perpuluhan ditulis dengan titik; fungsi dua nombor dipisah dengan koma: root(3,27) = 3.')

# ---------------------------------------------------------------- Swedish (2026-12-06)
L['sv']=dict(P='/se/vetenskaplig-miniraknare.html',chk='6 december 2026',
 title='Vetenskaplig miniräknare online – sin, cos, tan, log, roten ur',
 desc='Gratis vetenskaplig miniräknare: sin, cos, tan i grader eller radianer, log och ln, roten ur, potenser, fakultet och kombinationer. Med exempel och räkneordning.',
 EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1 024,5','Först 2^10 = 1 024 och sin(30) = 0,5, sedan plus'),
     R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
     R('2^3^2','2^(3²)','512','Potenser räknas från höger: 3² = 9, 2⁹ = 512'),
     R('-2^2','−(2²)','−4','Potensen räknas före minustecknet'),
     R('(-2)^2','(−2)²','4','Med parentes kvadreras hela −2'),
     R('10/4','10 / 4','2,5','Decimaltecknet är komma'),
     R('1,5*4','1,5 · 4','6','Du kan skriva decimalkomma'),
     R('2pi','2π','6,2831853072','Gångertecknet behövs inte')],
 FN=[R('sin(30)','sinus för 30°','0,5'),R('cos(60)','cosinus för 60°','0,5'),R('tan(45)','tangens för 45°','1'),
     R('cos(90)','cosinus för 90°','0'),R('asin(0,5)','Vilken vinkel har sinus 0,5?','30 (grader)'),
     R('log(1000)','tiologaritm (lg)','3'),R('ln(e)','naturlig logaritm (bas e)','1'),R('logb(2;8)','logaritm med bas 2','3'),
     R('sqrt(2)','kvadratroten ur 2','1,4142135624'),R('root(3;27)','tredje roten ur 27','3'),
     R('5!','fakultet: 5 · 4 · 3 · 2 · 1','120'),R('nCr(5;2)','kombinationer: välj 2 av 5 (ordningen spelar ingen roll)','10'),R('nPr(5;2)','permutationer: 2 av 5 i ordning','20'),
     R('200*15%','15 procent av 200','30')],
 h_ex=['Du skriver','Betyder','Resultat','Varför'], h_fn=['Du skriver','Vad det är','Resultat'],
 note_ex='Alla resultat är inskrivna i just den här miniräknaren den {chk} (läge DEG).',
 s_ex='Exempel', s_fn='Funktionerna och vad de gör', s_ord='I vilken ordning räknar miniräknaren?', s_tip='Bra att veta', s_mis='Vanliga misstag', s_faq='Vanliga frågor',
 ord='''<p><b>Först ett exempel:</b> 2^10 + sin(30). Miniräknaren räknar först ut 2^10 = 1 024 och sin(30) = 0,5. Sedan lägger den ihop: <b>1 024,5</b>.</p>
<ol><li><b>Parenteser</b> först.</li>
<li><b>Funktioner</b> (sin, log, sqrt …), <b>fakultet</b> (!) och <b>procent</b> (%).</li>
<li><b>Potenser</b> (^), från höger till vänster: 2^3^2 = 2^9 = 512.</li>
<li><b>Gånger och delat</b>, från vänster till höger.</li>
<li><b>Plus och minus</b>, från vänster till höger.</li></ol>
<p>Lätt att minnas: <b>parentes → potens → gånger/delat → plus/minus</b>. Samma prioriteringsregler som i skolan.</p>''',
 tips='''<ul><li><b>Trigonometri</b> är räkning med vinklar (sin, cos, tan). Välj <b>DEG</b> (grader) eller <b>RAD</b> (radianer) innan du räknar.</li>
<li><b>asin, acos, atan</b> räknar baklänges: från värde till vinkel. På skolräknare heter de sin⁻¹, cos⁻¹, tan⁻¹ (ofta SHIFT + sin). asin(0,5) = 30°.</li>
<li><b>log är lg.</b> I svenska läroböcker skrivs tiologaritmen ofta lg. Här heter den log: log(1000) = 3.</li>
<li><b>π och e</b> har egna knappar. 2pi betyder 2 · π; före parentes, π, e och funktioner behövs inget gångertecken.</li>
<li><b>%</b> delar bara med 100: 15 % = 0,15, så 200*15% = 30. Vill du öka 200 med 25 %, skriv 200*1,25 = 250.</li>
<li><b>Funktioner med två tal</b> (root, logb, nCr, nPr): skilj talen åt med semikolon, till exempel root(3;27).</li>
<li><b>Mycket stora tal</b> skrivs med e: 1e3 = 1 000. Väldigt stora eller små svar visas likadant, till exempel 1e+15.</li>
<li><b>Historik.</b> Tryck = eller Enter för att spara uträkningen. Klicka på en rad för att hämta den igen. Listan sparas bara i din egen webbläsare.</li></ul>''',
 mis='''<ul><li><b>Fel vinkelläge.</b> Får du sin(30) = −0,988 står räknaren på RAD.</li>
<li><b>Glömd parentes.</b> sqrt(16)+9 = 13, men sqrt(16+9) = 5.</li>
<li><b>Minus och potens.</b> −2^2 = −4; vill du ha 4, skriv (−2)^2.</li>
<li><b>Division med noll</b> och roten ur ett negativt tal ger ett streck (—).</li></ul>''',
 FAQ=[("Varför blir sin(30) inte 0,5?","Räknaren står på <b>RAD</b> (radianer). Då betyder 30 just 30 radianer, och sin(30) = −0,988. Välj <b>DEG</b> (grader), så blir sin(30) = 0,5. I skolan räknar man nästan alltid i grader."),
  ("Vad är skillnaden mellan DEG och RAD?","Två sätt att mäta vinklar. <b>DEG</b> = grader: ett helt varv är 360°. <b>RAD</b> = radianer: ett helt varv är 2π ≈ 6,28. 180° är exakt π. På RAD ger sin(pi/2) = 1, precis som sin(90) på DEG."),
  ("Hur räknar jag roten ur och tredje roten?","Kvadratrot: sqrt(2) eller knappen √, svaret blir 1,4142135624. Andra rötter: root(n;x), till exempel root(3;27) = 3. Det går också med potens: 27^(1/3) = 3."),
  ("Vad är skillnaden mellan log och ln?","log är logaritmen med bas 10 (i svenska böcker ofta lg): log(1000) = 3 eftersom 10³ = 1 000. ln har basen e (≈ 2,718): ln(e) = 1. För en annan bas skriver du logb(bas;tal): logb(2;8) = 3 eftersom 2³ = 8."),
  ("Varför är −2^2 lika med −4?","Potensen räknas före minustecknet, precis som i matematiken: −2² = −(2 · 2) = −4. Vill du kvadrera −2, använd parentes: (−2)^2 = 4."),
  ("Varför ger tan(90) inget svar?","tan 90° är inte definierad: tan = sin / cos, och cos 90° = 0. Man kan inte dela med noll, därför visar räknaren ett streck (—)."),
  ("Hur räknar jag fakultet, kombinationer och permutationer?","Fakultet: skriv talet och ett utropstecken, 5! = 120 (för heltal från 0, och 0! = 1). Välja 2 av 5 utan ordning: nCr(5;2) = 10. Välja 2 av 5 i ordning: nPr(5;2) = 20.")],
 end='Kontrollerad {chk}. Räkneregler och definitioner enligt skolmatematiken; alla exempel är inskrivna i den här miniräknaren.',
 by=[('Av','Hong Life Räknare'),('Kontrollerad','{chk}'),('Metod','inskrivet i den här miniräknaren')],
 toc=['Miniräknare','Exempel','Funktioner','Räkneordning','Bra att veta','Vanliga frågor'],toct='På den här sidan',
 sum='<b>Kort sagt:</b> välj <b>DEG</b> för grader (sin 30° = <b>0,5</b>, cos 60° = 0,5, tan 45° = 1). Miniräknaren räknar parentes → funktion → potens → gånger/delat → plus/minus, så 2^10 + sin(30) = <b>1 024,5</b>. Decimaltecknet är komma, och funktioner med två tal skiljs med semikolon: root(3;27) = 3.')


# ---------------------------------------------------------------- Chinese (Simplified) (2026-12-06)
L['zh']=dict(P='/zh/scientific-calculator.html',chk='2026年12月6日',
 title='科学计算器在线 – sin、cos、tan、log、开根号、阶乘',
 desc='免费在线科学计算器：角度或弧度下的 sin、cos、tan，log 和 ln，开平方、开立方，乘方、阶乘、排列组合。附例题和运算顺序。',
 EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1,024.5','先算 2^10 = 1,024 和 sin(30) = 0.5，再相加'),
     R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
     R('2^3^2','2^(3²)','512','乘方从右往左算：3² = 9，2⁹ = 512'),
     R('-2^2','−(2²)','-4','先乘方，再加负号'),
     R('(-2)^2','(−2)²','4','加括号就是 −2 的平方'),
     R('10/4','10 ÷ 4','2.5','小数点用“.”'),
     R('1.5*4','1.5 × 4','6','小数直接输入'),
     R('2pi','2π','6.2831853072','省略乘号也会相乘')],
 FN=[R('sin(30)','30° 的正弦','0.5'),R('cos(60)','60° 的余弦','0.5'),R('tan(45)','45° 的正切','1'),
     R('cos(90)','90° 的余弦','0'),R('asin(0.5)','正弦等于 0.5 的角（反正弦）','30（度）'),
     R('log(1000)','以 10 为底的对数（常用对数 lg）','3'),R('ln(e)','以 e 为底的对数（自然对数）','1'),R('logb(2,8)','以 2 为底 8 的对数','3'),
     R('sqrt(2)','平方根','1.4142135624'),R('root(3,27)','立方根','3'),
     R('5!','阶乘：5 × 4 × 3 × 2 × 1','120'),R('nCr(5,2)','组合数 C(5,2)：5 个里选 2 个，不看顺序','10'),R('nPr(5,2)','排列数 A(5,2)：5 个里选 2 个排队，看顺序','20'),
     R('200*15%','200 的 15%','30')],
 h_ex=['输入','意思','结果','为什么'], h_fn=['输入','是什么','结果'],
 note_ex='以上结果均于 {chk} 在本计算器中实际输入得出（DEG 角度模式）。',
 s_ex='例题', s_fn='函数一览', s_ord='计算器按什么顺序计算？', s_tip='使用须知', s_mis='常见错误', s_faq='常见问题',
 ord='''<p><b>先看例子：</b>2^10 + sin(30)。计算器先算 2^10 = 1,024 和 sin(30) = 0.5，再相加，得 <b>1,024.5</b>。</p>
<ol><li>先算<b>括号</b>。</li>
<li>再算<b>函数</b>（sin、log、sqrt 等）、<b>阶乘</b>（!）和<b>百分号</b>（%）。</li>
<li>然后是<b>乘方</b>（^），从右往左：2^3^2 = 2^9 = 512。</li>
<li>再算<b>乘除</b>，从左往右。</li>
<li>最后算<b>加减</b>，从左往右。</li></ol>
<p>好记的口诀：<b>括号 → 乘方 → 乘除 → 加减</b>，和课本上的运算顺序一样。</p>''',
 tips='''<ul><li><b>三角函数</b>是和角度有关的计算（sin、cos、tan）。计算前先选 <b>DEG</b>（角度制）或 <b>RAD</b>（弧度制）。</li>
<li><b>asin、acos、atan</b> 是反三角函数：由函数值求角度。学生计算器上写作 sin⁻¹、cos⁻¹、tan⁻¹（SHIFT + sin）。asin(0.5) = 30°。</li>
<li><b>log 就是 lg。</b>课本里常用对数写作 lg，这里写作 log：log(1000) = 3。</li>
<li><b>π 和 e</b> 有专门的按键。输入 2pi 就是 2 × π；括号、π、e 和函数前面可以省略乘号。</li>
<li><b>%</b> 只是除以 100：15% = 0.15，所以 200*15% = 30。想在 200 上加 10%，输入 200*1.1 = 220。</li>
<li><b>两个数的函数</b>（root、logb、nCr、nPr）用逗号隔开，例如 root(3,27)。</li>
<li><b>很大的数</b>用 e 表示：1e3 = 1,000。很大或很小的结果也会这样显示，例如 1e+15。</li>
<li><b>历史记录。</b>按 = 或回车保存算式，点一行可以重新调出。记录只保存在你自己的浏览器里。</li></ul>''',
 mis='''<ul><li><b>角度模式选错。</b>sin(30) 得 −0.988，说明你在 RAD 模式。</li>
<li><b>漏了括号。</b>sqrt(16)+9 = 13，但 sqrt(16+9) = 5。</li>
<li><b>负号和乘方。</b>−2^2 = −4；想得到 4，输入 (−2)^2。</li>
<li><b>除以 0</b> 和负数开平方，结果显示横线（—）。</li></ul>''',
 FAQ=[("为什么 sin(30) 不等于 0.5？","因为计算器在 <b>RAD</b>（弧度）模式。这时 30 表示 30 弧度，sin(30) = −0.988。切换到 <b>DEG</b>（角度）后，sin(30) = 0.5。中学题目几乎都用角度。"),
  ("DEG 和 RAD 有什么区别？","这是两种量角的单位。<b>DEG</b> = 角度：一整圈是 360°。<b>RAD</b> = 弧度：一整圈是 2π ≈ 6.28。180° 正好等于 π。RAD 模式下 sin(pi/2) = 1，和 DEG 模式下 sin(90) = 1 一样。"),
  ("怎么开平方、开立方？","开平方：输入 sqrt(2) 或按 √，结果 1.4142135624。开 n 次方：root(n,x)，例如 root(3,27) = 3。也可以写成乘方：27^(1/3) = 3。"),
  ("log 和 ln 有什么区别？","log 是以 10 为底的常用对数（课本写作 lg）：log(1000) = 3，因为 10³ = 1000。ln 是以 e（≈ 2.718）为底的自然对数：ln(e) = 1。其他底数用 logb(底数,真数)：logb(2,8) = 3，因为 2³ = 8。"),
  ("为什么 −2^2 等于 −4？","和数学规定一样，先算乘方再加负号：−2² = −(2 × 2) = −4。想算“负 2 的平方”，要加括号：(−2)^2 = 4。"),
  ("为什么 tan(90) 没有结果？","tan 90° 没有定义：tan = sin ÷ cos，而 cos 90° = 0。不能除以 0，所以计算器显示横线（—）。"),
  ("怎么算阶乘、排列和组合？","阶乘：输入数字再加 !，例如 5! = 120（只用于 0 以上的整数，0! = 1）。组合数 C(5,2)：nCr(5,2) = 10。排列数 A(5,2)：nPr(5,2) = 20。")],
 end='检查日期：{chk}。运算规则和定义来自中学数学；所有例题都在本计算器中实际输入。',
 by=[('作者','Hong Life 计算器'),('检查日期','{chk}'),('方法','在本计算器中实际输入')],
 toc=['计算器','例题','函数','运算顺序','使用须知','常见问题'],toct='本页内容',
 sum='<b>简单说：</b>按角度计算请选 <b>DEG</b>（sin 30° = <b>0.5</b>，cos 60° = 0.5，tan 45° = 1）。计算器按 括号 → 函数 → 乘方 → 乘除 → 加减 的顺序计算，所以 2^10 + sin(30) = <b>1,024.5</b>。两个数的函数用逗号隔开：root(3,27) = 3。')

# ---------------------------------------------------------------- Hindi (2026-12-06)
L['hi']=dict(P='/hi/scientific-calculator.html',chk='6 दिसंबर 2026',
 title='साइंटिफिक कैलकुलेटर ऑनलाइन – sin, cos, tan, log, वर्गमूल, फैक्टोरियल',
 desc='मुफ़्त वैज्ञानिक कैलकुलेटर: डिग्री या रेडियन में sin, cos, tan, log और ln, वर्गमूल, घात, फैक्टोरियल, संचय और क्रमचय। उदाहरण और गणना का क्रम भी।',
 EX=[R('2^10 + sin(30)','2¹⁰ + sin 30°','1,024.5','पहले 2^10 = 1,024 और sin(30) = 0.5, फिर जोड़'),
     R('sqrt(16)+3^2','√16 + 3²','13','4 + 9'),
     R('2^3^2','2^(3²)','512','घात दाएँ से बाएँ: 3² = 9, 2⁹ = 512'),
     R('-2^2','−(2²)','-4','घात पहले, ऋण चिह्न बाद में'),
     R('(-2)^2','(−2)²','4','कोष्ठक से पूरे −2 का वर्ग'),
     R('10/4','10 ÷ 4','2.5','दशमलव के लिए बिंदु (.)'),
     R('1.5*4','1.5 × 4','6','दशमलव सीधे लिखें'),
     R('2pi','2π','6.2831853072','गुणा का चिह्न न हो तब भी गुणा')],
 FN=[R('sin(30)','30° का साइन','0.5'),R('cos(60)','60° का कोसाइन','0.5'),R('tan(45)','45° का टैन','1'),
     R('cos(90)','90° का कोसाइन','0'),R('asin(0.5)','किस कोण का साइन 0.5 है?','30 (डिग्री)'),
     R('log(1000)','आधार 10 का लघुगणक','3'),R('ln(e)','प्राकृतिक लघुगणक (आधार e)','1'),R('logb(2,8)','आधार 2 पर 8 का लघुगणक','3'),
     R('sqrt(2)','वर्गमूल','1.4142135624'),R('root(3,27)','घनमूल','3'),
     R('5!','फैक्टोरियल (क्रमगुणित): 5 × 4 × 3 × 2 × 1','120'),R('nCr(5,2)','संचय: 5 में से 2 चुनना (क्रम मायने नहीं)','10'),R('nPr(5,2)','क्रमचय: 5 में से 2 को क्रम में रखना','20'),
     R('200*15%','200 का 15%','30')],
 h_ex=['आप लिखें','मतलब','उत्तर','क्यों'], h_fn=['आप लिखें','यह क्या है','उत्तर'],
 note_ex='सभी उत्तर {chk} को इसी कैलकुलेटर में लिखकर निकाले गए (DEG मोड)।',
 s_ex='उदाहरण', s_fn='फ़ंक्शन और उनका काम', s_ord='कैलकुलेटर किस क्रम में गणना करता है?', s_tip='ज़रूरी बातें', s_mis='आम गलतियाँ', s_faq='अक्सर पूछे जाने वाले सवाल',
 ord='''<p><b>पहले एक उदाहरण:</b> 2^10 + sin(30)। कैलकुलेटर पहले 2^10 = 1,024 और sin(30) = 0.5 निकालता है, फिर जोड़ता है: <b>1,024.5</b>।</p>
<ol><li>सबसे पहले <b>कोष्ठक</b>।</li>
<li>फिर <b>फ़ंक्शन</b> (sin, log, sqrt …), <b>फैक्टोरियल</b> (!) और <b>प्रतिशत</b> (%)।</li>
<li>फिर <b>घात</b> (^), दाएँ से बाएँ: 2^3^2 = 2^9 = 512।</li>
<li>फिर <b>गुणा और भाग</b>, बाएँ से दाएँ।</li>
<li>आख़िर में <b>जोड़ और घटाना</b>, बाएँ से दाएँ।</li></ol>
<p>याद रखने का आसान तरीका: <b>कोष्ठक → घात → गुणा-भाग → जोड़-घटाना</b> — वही BODMAS जो स्कूल में पढ़ते हैं।</p>''',
 tips='''<ul><li><b>त्रिकोणमिति</b> कोणों से जुड़ी गणना है (sin, cos, tan)। गणना से पहले <b>DEG</b> (डिग्री) या <b>RAD</b> (रेडियन) चुनें।</li>
<li><b>asin, acos, atan</b> उल्टी गणना करते हैं: मान से कोण। स्कूल कैलकुलेटर पर इन्हें sin⁻¹, cos⁻¹, tan⁻¹ (SHIFT + sin) लिखा होता है। asin(0.5) = 30°।</li>
<li><b>π और e</b> के लिए अलग बटन हैं। 2pi लिखने का मतलब 2 × π; कोष्ठक, π, e और फ़ंक्शन से पहले गुणा का चिह्न ज़रूरी नहीं।</li>
<li><b>%</b> सिर्फ़ 100 से भाग देता है: 15% = 0.15, इसलिए 200*15% = 30। 200 में 10% जोड़ना हो तो 200*1.1 = 220 लिखें।</li>
<li><b>दो संख्याओं वाले फ़ंक्शन</b> (root, logb, nCr, nPr) में संख्याएँ अल्पविराम (,) से अलग करें, जैसे root(3,27)।</li>
<li><b>बहुत बड़ी संख्याएँ</b> e से लिखी जाती हैं: 1e3 = 1,000। बहुत बड़े या बहुत छोटे उत्तर भी ऐसे दिखते हैं, जैसे 1e+15।</li>
<li><b>इतिहास।</b> = या Enter दबाने पर गणना सेव होती है। किसी पंक्ति पर क्लिक करके उसे वापस लाएँ। सूची सिर्फ़ आपके ब्राउज़र में रहती है।</li></ul>''',
 mis='''<ul><li><b>गलत कोण मोड।</b> sin(30) = −0.988 आए तो आप RAD मोड में हैं।</li>
<li><b>कोष्ठक भूल जाना।</b> sqrt(16)+9 = 13, लेकिन sqrt(16+9) = 5।</li>
<li><b>ऋण चिह्न और घात।</b> −2^2 = −4; 4 पाने के लिए (−2)^2 लिखें।</li>
<li><b>शून्य से भाग</b> और ऋणात्मक संख्या का वर्गमूल डैश (—) दिखाते हैं।</li></ul>''',
 FAQ=[("sin(30) का उत्तर 0.5 क्यों नहीं आ रहा?","कैलकुलेटर <b>RAD</b> (रेडियन) मोड में है। तब 30 का मतलब 30 रेडियन है और sin(30) = −0.988। <b>DEG</b> (डिग्री) चुनें: sin(30) = 0.5। स्कूल के सवालों में लगभग हमेशा डिग्री होती है।"),
  ("DEG और RAD में क्या फ़र्क है?","कोण मापने के दो तरीके। <b>DEG</b> = डिग्री: पूरा चक्कर 360°। <b>RAD</b> = रेडियन: पूरा चक्कर 2π ≈ 6.28। 180° ठीक π के बराबर है। RAD में sin(pi/2) = 1, जैसे DEG में sin(90) = 1।"),
  ("वर्गमूल और घनमूल कैसे निकालें?","वर्गमूल: sqrt(2) या √ बटन, उत्तर 1.4142135624। n-वाँ मूल: root(n,x), जैसे root(3,27) = 3। घात से भी: 27^(1/3) = 3।"),
  ("log और ln में क्या अंतर है?","log आधार 10 वाला लघुगणक है: log(1000) = 3, क्योंकि 10³ = 1000। ln आधार e (≈ 2.718) वाला है: ln(e) = 1। दूसरे आधार के लिए logb(आधार,संख्या) लिखें: logb(2,8) = 3, क्योंकि 2³ = 8।"),
  ("−2^2 का उत्तर −4 क्यों है?","गणित के नियम के अनुसार घात पहले लगती है, ऋण चिह्न बाद में: −2² = −(2 × 2) = −4। “ऋण 2 का वर्ग” चाहिए तो कोष्ठक लगाएँ: (−2)^2 = 4।"),
  ("tan(90) का उत्तर क्यों नहीं आता?","tan 90° परिभाषित नहीं है: tan = sin ÷ cos, और cos 90° = 0। शून्य से भाग नहीं हो सकता, इसलिए कैलकुलेटर डैश (—) दिखाता है।"),
  ("फैक्टोरियल, संचय और क्रमचय कैसे निकालें?","फैक्टोरियल: संख्या के बाद ! लगाएँ, 5! = 120 (सिर्फ़ 0 या उससे बड़ी पूर्ण संख्याओं के लिए; 0! = 1)। 5 में से 2 का संचय (⁵C₂): nCr(5,2) = 10। 5 में से 2 का क्रमचय (⁵P₂): nPr(5,2) = 20।")],
 end='जाँच की तारीख़: {chk}। गणना के नियम और परिभाषाएँ स्कूल गणित से; सभी उदाहरण इसी कैलकुलेटर में लिखे गए।',
 by=[('लेखक','Hong Life कैलकुलेटर'),('जाँचा गया','{chk}'),('तरीका','इसी कैलकुलेटर में लिखकर')],
 toc=['कैलकुलेटर','उदाहरण','फ़ंक्शन','गणना का क्रम','ज़रूरी बातें','अक्सर पूछे जाने वाले सवाल'],toct='इस पेज पर',
 sum='<b>संक्षेप में:</b> डिग्री के लिए <b>DEG</b> चुनें (sin 30° = <b>0.5</b>, cos 60° = 0.5, tan 45° = 1)। कैलकुलेटर कोष्ठक → फ़ंक्शन → घात → गुणा-भाग → जोड़-घटाना के क्रम में गणना करता है, इसलिए 2^10 + sin(30) = <b>1,024.5</b>। दो संख्याओं वाले फ़ंक्शन में अल्पविराम लगाएँ: root(3,27) = 3।')


def page(cc):
    d=L[cc]; chk=d['chk']
    art=(f'<h2 id="ex">{d["s_ex"]}</h2><div id="examples">'+table(d['h_ex'],d['EX'])+'</div>'
         f'<p class="note">{d["note_ex"].format(chk=chk)}</p>'
         f'<h2 id="fn">{d["s_fn"]}</h2>'+table(d['h_fn'],d['FN'])+
         f'<h2 id="ord">{d["s_ord"]}</h2>'+d['ord']+
         f'<h2 id="tips">{d["s_tip"]}</h2>'+d['tips']+f'<h3>{d["s_mis"]}</h3>'+d['mis']+
         f'<h2 id="faq" style="margin-top:22px">{d["s_faq"]}</h2>'+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in d['FAQ'])+
         f'<p class="note">{d["end"].format(chk=chk)}</p>')
    out=build(d['P'],d['title'],d['desc'],art,d['FAQ'])
    add_top(out,[(a,b.format(chk=chk)) for a,b in d['by']],list(zip(['form','ex','fn','ord','tips','faq'],d['toc'])),d['toct'])
    print(out)

if __name__=='__main__':
    for cc in (sys.argv[1:] or L): page(cc)
