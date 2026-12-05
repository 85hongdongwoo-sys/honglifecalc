import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/tr/hesap-makinesi.html'
CHK='5 Aralık 2026'
R=lambda *a:list(a)
# Tüm sonuçlar 5.12.2026'da bu hesap makinesinde tuşlanarak denendi (build/patch_calc_tokfmt.py ile).
ex_basic=[R('2 + 3 × 4','2 + 3 × 4 =','14','Önce 3 × 4 = 12, sonra 2 + 12'),
          R('10 − 4 − 3','10 − 4 − 3 =','3','Soldan sağa: 6 − 3'),
          R('8 ÷ 2 × 4','8 ÷ 2 × 4 =','16','Soldan sağa: 4 × 4'),
          R('0,1 + 0,2','0,1 + 0,2 =','0,3','Küçük yuvarlama hatası giderilir'),
          R('7 ÷ 3','7 ÷ 3 =','2,3333333333','En fazla 10 ondalık basamak'),
          R('2 × 3, bir kez daha ×3','2 × 3 = =','18','Her yeni = son işlemi tekrarlar')]
ex_pct=[R('%10 ekle','50 + 10 % =','55','50 + (50’nin %10’u)'),
        R('%25 indirim','80 − 25 % =','60','80 − 20'),
        R('Bir tutarın %15’i','200 × 15 % =','30','200 × 0,15'),
        R('KDV %20 ekle','100 + 20 % =','120','100 + 20'),
        R('KDV %20’yi çıkar (KDV hariç fiyat)','120 ÷ 1,2 =','100','120 − %20 değil!'),
        R('KDV %10 ekle','250 + 10 % =','275','250 + 25'),
        R('KDV %1 ekle','1000 + 1 % =','1.010','1.000 + 10'),
        R('%15 indirim, 1.200 TL','1200 − 15 % =','1.020','1.200 − 180')]
FAQ=[
("Hesap makinesiyle KDV nasıl hesaplanır?","KDV eklemek için KDV hariç tutarı yazın, sonra <b>+ 20 %</b> ve <b>=</b> tuşlayın: 100 TL, 120 TL olur. KDV’yi çıkarmak için KDV dahil tutarı <b>1,2</b>’ye bölün: 120 ÷ 1,2 = 100. %10’luk oranda 1,1’e, %1’lik oranda 1,01’e bölersiniz."),
("Neden 120 − %20 sonucu 100 değil?","Çünkü 120’nin %20’si, 100’ün %20’sinden fazladır. 120 − %20 = 120 − 24 = 96. KDV hariç tutarı bulmak için çıkarma değil bölme yapılır: 120 ÷ 1,2 = 100."),
("2 + 3 × 4 neden 20 değil de 14?","Bu hesap makinesi işlem önceliğine uyar: çarpma ve bölme, toplama ve çıkarmadan önce yapılır. Önce 3 × 4 = 12, sonra 2 + 12 = 14. Basit cep hesap makineleri adım adım hesaplar ve 20 verir."),
("% tuşu nasıl çalışır?","+ veya − tuşundan sonra % tuşu, önceki sayının yüzdesini alır: 50 + 10 % = 55. × veya ÷ tuşundan sonra yüzde ondalık sayıya çevrilir: 200 × 15 % = 200 × 0,15 = 30. Telefonlardaki hesap makinesi de böyle çalışır."),
("0,1 + 0,2 neden tam 0,3 çıkıyor?","Bilgisayarlar ondalık sayıları ikilik sistemde tutar; bu yüzden 0,1 + 0,2 içeride 0,30000000000000004 olur. Bu hesap makinesi sonucu 12 anlamlı basamağa yuvarlar, siz de doğru sonucu, yani 0,3’ü görürsünüz."),
("Klavyeyle kullanabilir miyim?","Evet. Rakamlar, + − * /, virgül veya nokta, Enter (=), Backspace (⌫), Esc (AC) ve % tuşlarının hepsi çalışır."),
("Geçmişim kaydediliyor mu?","Son 30 hesap yalnızca kendi tarayıcınızda kalır, bize gönderilmez. Bir satıra tıklayıp o sonuçla devam edebilir ya da listenin altındaki düğmeyle hepsini silebilirsiniz."),
]
art='''<h2 id="oncelik">İşlem önceliği: hangisi önce yapılır?</h2>
<p>Bu hesap makinesi okulda öğrendiğiniz gibi hesaplar.</p>
<ul><li><b>× ve ÷, + ve −’den önce yapılır.</b> 2 + 3 × 4 = 2 + 12 = 14.</li>
<li><b>× ile ÷ aynı önceliktedir.</b> O zaman soldan sağa gidilir: 8 ÷ 2 × 4 = 4 × 4 = 16.</li>
<li><b>+ ile − de aynı önceliktedir.</b> Yine soldan sağa: 10 − 4 − 3 = 3.</li>
<li>Bu hesap makinesinde parantez yoktur. Parantez içini önce hesaplayın, sonra geçmişteki sonuca tıklayıp devam edin.</li></ul>
<h2 id="ornek">Örnekler</h2>
<div id="examples">'''+table(['İşlem','Tuşlar','Sonuç','Neden'],ex_basic)+'''</div>
<p class="note">Tüm sonuçlar '''+CHK+''' tarihinde bu hesap makinesinde tuşlanarak bulundu.</p>
<h2 id="yuzde">Yüzde ve KDV hesaplama</h2>
<p>Türkiye’de <b>KDV</b> (katma değer vergisi, satış fiyatına eklenen vergi) oranları <b>%20</b> (genel oran), <b>%10</b> ve <b>%1</b>’dir. Hangi ürüne hangi oranın uygulandığı Katma Değer Vergisi Kanunu’na ekli listelerde yazar: I sayılı listedekiler %1, II sayılı listedekiler %10, diğerleri %20.</p>
'''+table(['Ne bulmak istiyorsunuz?','Tuşlar','Sonuç','Açıklama'],ex_pct)+'''
<h2 id="tuslar">Hangi tuş ne yapar?</h2>
'''+table(['Tuş','Ne yapar','Klavye'],[R('AC','Her şeyi siler, baştan başlar','Esc'),R('⌫','Son rakamı siler','Backspace'),
R('%','Yüzde: + veya −’den sonra önceki sayının yüzdesi, yoksa ÷ 100','%'),R('±','Artıyı eksi, eksiyi artı yapar','—'),R('÷ × − +','Bölme, çarpma, çıkarma, toplama','/ * - +'),
R('.','Ondalık ayırıcı: ekranda virgül olarak görünür (2,5)','virgül veya nokta'),R('=','Sonuç; bir daha basınca son işlemi tekrarlar','Enter')])+'''
<h2 id="bilgi">Bilmeniz gerekenler</h2>
<ul><li><b>Virgül, nokta değil.</b> Türkiye’de iki buçuk 2,5; bin ise 1.000 diye yazılır. Hesap makinesi de sonucu böyle gösterir.</li>
<li><b>Yüzde</b> “yüzde kaç” demektir. %15, 100’de 15 demektir; ondalık olarak 0,15.</li>
<li><b>İndirim ve KDV</b> en hızlı + veya −’den sonra % tuşuyla hesaplanır. Geriye doğru hesaplamada (KDV hariç fiyat) her zaman bölme kullanın: ÷ 1,2.</li>
<li><b>Yuvarlama.</b> Hesap makinesi 12 anlamlı basamağa kadar doğru hesaplar ve en fazla 10 ondalık gösterir. Para tutarlarını kuruşa siz yuvarlayın.</li>
<li><b>Çok büyük ya da çok küçük sayılar</b> (1 katrilyon üstü veya 0,0000001 altı) 10’un kuvveti olarak görünür, örneğin 1e+15.</li></ul>
<h2 id="sss" style="margin-top:22px">Sık sorulan sorular</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">KDV oranları kaynağı (kontrol: '''+CHK+'''): <a href="https://vergibilinci.gib.gov.tr/assets/pdfs/vergi_bilincini_gelistirme_rehberi.pdf" rel="nofollow">Gelir İdaresi Başkanlığı – Vergi Bilincini Geliştirme Rehberi (7346 sayılı Cumhurbaşkanı Kararı ile KDV oranları %1, %10 ve %20)</a>. Örnekler bu hesap makinesiyle tuşlandı.</p>'''
out=build(P,'Hesap Makinesi Online – Yüzde Tuşu, KDV ve İşlem Önceliği (2026)',
 'Ücretsiz online hesap makinesi: % tuşu ve geçmiş. KDV (%20, %10, %1) ekleme ve çıkarma, indirim ve yüzde hesaplama örnekleri, işlem önceliği.',
 art,FAQ)
add_top(out,[('Hazırlayan','Hong Life Hesaplayıcılar'),('Kontrol',CHK),('KDV kaynağı','Gelir İdaresi Başkanlığı')],
 [('form','Hesap makinesi'),('oncelik','İşlem önceliği'),('ornek','Örnekler'),('yuzde','Yüzde ve KDV'),('tuslar','Tuşlar'),('bilgi','Bilmeniz gerekenler'),('sss','Sık sorulan sorular')],'Bu sayfada')
print(out)
