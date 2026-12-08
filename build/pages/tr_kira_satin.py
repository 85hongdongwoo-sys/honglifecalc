"""Türkiye: kira mı satın alma mı (2026-12-08). Formül = sayfanın kendi hesabı (kiracının yatırımı ↔ alıcının ev sermayesi,
aylık bileşik), şu değişikliklerle:
- yeni alanlar: 'term' (kredi vadesi, yıl; önceden sabit 25 yıl) ve 'rg' (yıllık kira artışı; önceden ev fiyatı artışıyla aynıydı);
- faiz alanı yıllık nominal = aylık oran × 12 olarak açıklandı (bankalar aylık oran ilan eder), hesap i = faiz/1200 aynı kaldı;
- taksit vade bitince durur (build/patch_rvb_term.py ile aynı), yıl/peşinat negatif olamaz;
- varsayılanlar enflasyonla tutarlı hale getirildi: peşinat %50 (BDDK 29.01.2026 tablosu: 10–20 milyon TL, A-B sınıfı en fazla %50 kredi),
  ev fiyatı, kira ve yatırım getirisi %30 (TÜİK Kasım 2026 yıllık TÜFE %30,08'e yakın, tek senaryo), vade 10 yıl.
Kontrol (8 Aralık 2026): TCMB PPK 2026-45 (politika faizi %36, 22.10.2026), SBB/TÜİK Kasım 2026 TÜFE (aylık %1,11, yıllık %30,08),
BDDK kararı 11364 (29.01.2026, KDO tablosu) ve 19.11.2026 tarihli 11604 sayılı karar (listeden), TBK 344 (ÇŞB yazısında alıntı)."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/tr/kira-mi-satin-alma-mi-hesaplama.html'
CHK = '8 Aralık 2026'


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


def taksit(L, aylik, yil):
    i = aylik / 100; n = yil * 12
    return L * i / (1 - (1 + i) ** -n)


def g(x): return f'{x:,.0f}'.replace(',', '.') + ' ₺'


B = dict(pr=17e6, dp=50, mr=40, rent=76000, yrs=10, app=30, own=1.5, inv=30, term=10, rg=30)


def run(**k):
    a = dict(B); a.update(k); return rvb(**a)


form = '''<form class="card" id="form" onsubmit="return false"><h2>Değerleriniz</h2><label class="f"><span>Ev fiyatı (₺)</span><input id="pr" inputmode="decimal" value="17.000.000"></label><label class="f"><span>Peşinat (%)</span><input id="dp" inputmode="decimal" value="50"></label><label class="f"><span>Konut kredisi faizi (yıllık %, aylık oran × 12)</span><input id="mr" inputmode="decimal" value="40"></label><label class="f"><span>Kredi vadesi (yıl)</span><input id="term" inputmode="decimal" value="10"></label><label class="f"><span>Benzer bir evin aylık kirası (₺)</span><input id="rent" inputmode="decimal" value="76.000"></label><label class="f"><span>Oturacağınız yıl</span><input id="yrs" inputmode="decimal" value="10"></label><label class="f"><span>Ev fiyatı artışı (%/yıl)</span><input id="app" inputmode="decimal" value="30"></label><label class="f"><span>Kira artışı (%/yıl)</span><input id="rg" inputmode="decimal" value="30"></label><label class="f"><span>Sahiplik giderleri (emlak vergisi, DASK, bakım, %/yıl)</span><input id="own" inputmode="decimal" value="1,5"></label><label class="f"><span>Kiracı olursanız yatırım getirisi (%/yıl)</span><input id="inv" inputmode="decimal" value="30"></label></form>'''

calc = '''function calc(){const pr=Math.max(0,num('pr')),dp=Math.min(100,Math.max(0,num('dp'))),L=pr*(1-dp/100),i=num('mr')/1200,T=Math.max(1,Math.round(num('term')||10)),n=T*12,pay=L<=0?0:(i?L*i/(1-Math.pow(1+i,-n)):L/n),Y=Math.max(0,num('yrs')),M=Math.round(Y*12);
 let bal=L,port=pr*dp/100,rent=Math.max(0,num('rent')),home=pr;const ri=Math.pow(1+num('inv')/100,1/12)-1,ag=Math.pow(1+num('app')/100,1/12),rg=num('rg')/100,r0=rent,own0=pr*num('own')/1200;
 for(let k=0;k<M;k++){const pk=k<n?pay:0;bal=k<n?bal*(1+i)-pay:0;const own=home*num('own')/1200;port=port*(1+ri)+(pk+own-rent);home*=ag;if(k%12===11)rent*=1+rg}
 const buy=home-Math.max(0,bal),w=buy>=port,inf=Math.pow(1+num('app')/100,Y);
 return big(w?'Satın almanın avantajı':'Kiralamanın avantajı',mf(Math.abs(buy-port)),nn(Y)+' yıl sonra')+kv([['Ev sermayesi (ev değeri − kalan kredi)',mf(buy),w?'pos':''],['Kiracının yatırımları',mf(port),w?'':'pos'],['Aylık taksit ('+T+' yıl, aylık %'+nn(num('mr')/12,2)+')',mf(pay)],['İlk ay ev sahibi olmanın maliyeti (taksit + giderler)',mf(pay+own0)],['İlk ay kira',mf(r0)],['Fark, bugünün fiyatlarıyla (ev fiyatı artışına bölünmüş)',mf(Math.abs(buy-port)/inf),'t']])+'<p class="note">Tapu harcı, döner sermaye, emlakçı komisyonu ve taşınma masrafları dâhil değildir.</p>'}'''

R = {}
cases = [('Varsayılan değerler (10 yıl)', {}), ('Sadece 3 yıl oturursanız', dict(yrs=3)), ('5 yıl oturursanız', dict(yrs=5)),
         ('15 yıl oturursanız', dict(yrs=15)), ('Faiz yıllık %30 (aylık %2,5)', dict(mr=30)), ('Yatırım getirisi %36', dict(inv=36)),
         ('Ev fiyatı yılda %20 artarsa', dict(app=20)), ('Kira 110.000 ₺', dict(rent=110000)), ('Peşinat %70', dict(dp=70)), ('Vade 5 yıl', dict(term=5))]
ex = []
for lab, k in cases:
    b, p, pay = run(**k); d = b - p; R[lab] = (b, p, pay, d)
    ex.append([lab, g(pay), g(b), g(p), ('Satın alma ' if d >= 0 else 'Kiralama ') + g(abs(d))])
EXT = table(['Durum', 'Aylık taksit', 'Ev sermayesi', 'Kiracının yatırımları', 'Önde olan'], ex)
D = {k: v[3] for k, v in R.items()}
pay0 = R['Varsayılan değerler (10 yıl)'][2]
real0 = D['Varsayılan değerler (10 yıl)'] / 1.3 ** 10

TK = []
for L in (1e6, 2.5e6, 5e6, 8.5e6):
    TK.append([g(L), g(taksit(L, 2.5, 5)), g(taksit(L, 2.5, 10)), g(taksit(L, 40 / 12, 5)), g(taksit(L, 40 / 12, 10))])
TKT = table(['Kredi tutarı', 'Aylık %2,5 – 5 yıl', 'Aylık %2,5 – 10 yıl', 'Aylık %3,33 – 5 yıl', 'Aylık %3,33 – 10 yıl'], TK)
tot10 = taksit(5e6, 2.5, 10) * 120

KDO = table(['Konutun değeri', 'Enerji sınıfı A-B', 'C', 'Diğer sınıflar'], [
    ['5 milyon TL’ye kadar', '%90', '%80', '%70'], ['5–7 milyon TL', '%80', '%70', '%60'], ['7–10 milyon TL', '%70', '%60', '%50'],
    ['10–20 milyon TL', '%50', '%40', '%30'], ['20 milyon TL üzeri', '%40', '%30', '%20']])

art = f'''<h2 id="kisa">Kısa cevap</h2>
<p>Bu hesaplayıcının varsayılan değerleriyle (17 milyon TL’lik ev, %50 peşinat, yıllık %40 faizle 10 yıllık kredi, 76.000 TL kira, her şey yılda %30 artıyor) 10 yıl sonunda satın alan taraf <b>{g(D['Varsayılan değerler (10 yıl)'])}</b> önde çıkıyor. Ama 3 ya da 5 yıl oturacaksanız kira biraz daha kârlı görünüyor; üstelik tapu masrafları hesaba girmeden.</p>
<p>Türkiye’de bu sorunun cevabı büyük ölçüde iki şeye bağlı: kredinin aylık faizi ve kenara koyduğunuz paranın enflasyona karşı ne kadar kazandırdığı. Rakamlar küçük oynadığında sonuç kolayca tersine dönüyor; aşağıdaki örneklerde bunu açıkça göreceksiniz.</p>

<h2 id="nasil">Hesap neyi karşılaştırıyor?</h2>
<p>Aynı evde aynı süre yaşayan iki kişi düşünün. Biri evi kredili alıyor, diğeri kirada oturuyor.</p>
<p>Ev alan kişi peşinatı ödüyor, her ay taksit yatırıyor, bir de evin bakımı, emlak vergisi ve DASK gibi sahiplik giderlerini karşılıyor. Bu giderleri formda evin değerinin yıllık yüzdesi olarak giriyorsunuz (varsayılan %1,5). Sürenin sonunda elinde evin o günkü değeri eksi kalan kredi borcu kalıyor.</p>
<p>Kiracı ise peşinatı harcamıyor, yatırıyor. Her ay da “ev sahibi olsaydım ödeyeceğim taksit ve giderler” ile ödediği kira arasındaki farkı yatırıma ekliyor. Kira daha pahalıysa yatırımından çekiyor. Sonunda iki servet karşılaştırılıyor.</p>
<p>Dürüst olalım: bu hesap ancak kiracı o farkı gerçekten her ay biriktirirse doğru çalışır. Para başka yerlere gidiyorsa, kiracının sonucu sadece kâğıt üzerinde kalır.</p>

<h2 id="faiz">Aylık faiz mi, yıllık faiz mi?</h2>
<p>Türkiye’de bankalar konut kredisi faizini genelde aylık oran olarak ilan eder: “aylık %2,79” gibi. Bu hesaplayıcı ise yıllık oran istiyor ve hesabı aylık oran = yıllık ÷ 12 diye yapıyor. Yani bankanın aylık oranını 12 ile çarpıp yazmanız yeterli: aylık %2,5 için 30, aylık %3 için 36 yazın. Varsayılan 40, aylık yaklaşık %3,33 demek.</p>
<p>Bir referans noktası: TCMB’nin politika faizi (bir hafta vadeli repo) 22 Ekim 2026’daki kararla <b>%36</b>’ya indi; Para Politikası Kurulu’nun yılın son toplantısı 10 Aralık’ta. Konut kredisi faizlerini bankalar belirler ve politika faiziyle bire bir hareket etmez. Bu yüzden elinizdeki gerçek teklifteki oranı kullanın.</p>

<h2 id="ornekler">Farklı varsayımlarla örnekler</h2>
<p>Hepsi yukarıdaki varsayılan değerlerden başlıyor ve tek bir şeyi değiştiriyor. Tutarlar bu sayfanın kendi formülüyle hesaplandı.</p>
<div id="examples">{EXT}</div>
<p>Tablodaki en önemli satır yatırım getirisi satırı. Kiracının parası yılda %30 yerine %36 kazandırırsa, aynı 10 yılda kiralama {g(abs(D['Yatırım getirisi %36']))} öne geçiyor. Ev fiyatları yılda %30 yerine %20 artarsa da sonuç kiralamadan yana dönüyor ({g(abs(D['Ev fiyatı yılda %20 artarsa']))}).</p>
<p>Öte yandan faiz yıllık %30’a (aylık %2,5) inerse satın almanın avantajı {g(D['Faiz yıllık %30 (aylık %2,5)'])} oluyor. Kiralar daha yüksekse, mesela 110.000 TL, ev almak daha da cazip hale geliyor.</p>

<h3 id="reel">Bu kadar büyük rakamlar neden çıkıyor?</h3>
<p>Çünkü hesap nominal, yani her şey her yıl %30 büyüyor. 17 milyon TL’lik ev 10 yılda yaklaşık {g(17e6 * 1.3 ** 10)} oluyor. Bu rakamlar korkutucu görünse de bugünün parasıyla düşünmek gerekir. Varsayılan örnekteki {g(D['Varsayılan değerler (10 yıl)'])} farkı yılda %30 artışa bölündüğünde bugünün fiyatlarıyla kabaca <b>{g(real0)}</b> ediyor. Hesaplayıcının sonucundaki son satır bu çevirmeyi sizin için yapıyor.</p>

<h2 id="taksit">Ne kadar taksit ödersiniz?</h2>
<p>Aşağıdaki tablo bu sayfanın kredi formülüyle hesaplandı. Sigorta, dosya masrafı ve ekspertiz ücreti dâhil değildir.</p>
{TKT}
<p>Vadeyi uzatmak taksiti düşürür ama toplam geri ödemeyi büyütür. Aylık %2,5 faizle 5 milyon TL’yi 10 yılda öderseniz toplamda {g(tot10)} ödersiniz; borcun yaklaşık {tot10 / 5e6:.1f} katı. Yüksek faiz döneminde kısa vade ve ara ödeme çoğu zaman en akıllıca yoldur.</p>
<p>Varsayılan senaryoda aylık taksit {g(pay0)}, kira ise 76.000 TL. Yani ilk aylarda ev sahibi olmak kiradan çok daha pahalı. Kiralar her yıl artarken taksit sabit kaldığı için bu fark zamanla kapanıyor; hesap da tam bunu takip ediyor.</p>

<h2 id="kurallar">Türkiye’de sonucu değiştiren kurallar</h2>
<h3>Banka evin ne kadarını kredilendirebilir?</h3>
<p>BDDK, konut kredisinde kredinin ev değerine oranını (KDO) evin değerine ve enerji kimlik belgesindeki sınıfa göre sınırlıyor. 29 Ocak 2026 tarihli 11364 sayılı kararın tablosu şöyle:</p>
{KDO}
<p>17 milyon TL’lik bir ev 10–20 milyon TL diliminde olduğundan, enerji sınıfı A veya B ise en fazla %50 kredi çekilebiliyor. Varsayılan peşinatın %50 olmasının sebebi bu. Aynı ev C sınıfıysa peşinat en az %60, daha düşük sınıftaysa %70 olmalı. 4 milyon TL’lik A sınıfı bir evde ise 3,6 milyon TL’ye kadar kredi mümkün.</p>
<p>BDDK 19 Kasım 2026’da 11604 sayılı yeni bir kararla, birden fazla konutu olanlara uygulanan kuralları yeniden düzenledi. Adınıza, eşinizin ya da 18 yaşından küçük çocuklarınızın adına başka evler varsa kullanabileceğiniz kredi çok daha düşük olabilir; bankanız size kesin oranı söyler.</p>
<h3>Kira ne kadar artabilir?</h3>
<p>Türk Borçlar Kanunu’nun 344. maddesine göre yenilenen kira dönemlerinde yapılacak artış, bir önceki kira yılında tüketici fiyat endeksindeki on iki aylık ortalamalara göre değişim oranını geçemez. Bu oranı TÜİK her ayın başında enflasyonla birlikte açıklar; kontratınızın yenilendiği aydan önceki ayın verisine bakılır.</p>
<p>Ev sahibi beş yıl dolduktan sonra kiranın hakkaniyete göre yeniden belirlenmesi için dava açabilir. Uzun süre oturmayı düşünüyorsanız kira artışı alanına TÜFE’den biraz yüksek bir oran yazmak daha temkinli olur.</p>
<h3>Enflasyon nerede?</h3>
<p>TÜİK verilerine göre Kasım 2026’da tüketici fiyatları aylık <b>%1,11</b>, yıllık <b>%30,08</b> arttı. Varsayılan %30’lar buradan geliyor. Ama bu tek bir senaryo; enflasyon düşerse hem ev fiyatı hem kira hem de getiri alanını birlikte düşürün, yoksa sonuç yanıltıcı olur.</p>

<h2 id="masraf">Hesaba girmeyen masraflar</h2>
<p>Ev alırken tapu harcı alıcıdan ve satıcıdan ayrı ayrı alınır; buna tapu döner sermaye ücreti, ekspertiz, kredi tahsis ücreti ve zorunlu DASK eklenir. Emlakçıyla çalışıyorsanız komisyon da var. Satarken de benzer masraflar çıkar. Hiçbiri hesaplayıcının sonucunda yok.</p>
<p>Pratik yol: bu tek seferlik masrafları toplayıp satın almanın avantajından düşün. Kısa süreli oturumlarda, 2–5 yıl gibi, çoğu zaman sonucu değiştiren tam da bu masraflardır.</p>
<p>Apartman aidatını kirada da ev sahibiyken de siz ödüyorsanız iki tarafta aynı kalır; o durumda onu sahiplik giderlerine eklemeyin.</p>

<h2 id="ne-zaman">Hangisi ne zaman mantıklı?</h2>
<p>Kirada kalmak genelde şu durumlarda öne çıkar: birkaç yıl içinde şehir değiştirebilirsiniz, kira evin fiyatına göre düşüktür (varsayılan örnekte 76.000 TL kira, 17 milyon TL’lik evin aylık yalnızca %0,45’i), kredi faizi yüksektir ve aradaki farkı gerçekten enflasyonun üstünde getiri sağlayacak bir yere koyabilirsiniz.</p>
<p>Satın almak ise uzun süre aynı yerde kalacaksanız, peşinatınız yüksekse, faiz düşükse ve kiraların hızla arttığı bir semtteyseniz daha mantıklı. Bir de hesaba girmeyen taraf var: her yıl kira pazarlığı yapmamak, tahliye kaygısı yaşamamak. Bunun değeri kişiden kişiye değişir.</p>
<p>Bir öneri: karar vermeden önce faizi bir puan yüksek, ev fiyatı artışını beş puan düşük yazıp hesaplayıcıyı bir kez daha çalıştırın. Satın alma hâlâ öndeyse kararınız kötü bir senaryoya da dayanıyor demektir.</p>
'''

FAQ = [
    ('Kirada oturmak mı ev almak mı daha mantıklı?', f'Oturacağınız süreye, kredi faizine ve paranızın getirisine bağlı. 17 milyon TL’lik ev, %50 peşinat, yıllık %40 faiz ve 76.000 TL kirayla, her şey yılda %30 artarsa 10 yılda satın alma {g(D["Varsayılan değerler (10 yıl)"])} önde; 3 yılda ise kiralama {g(abs(D["Sadece 3 yıl oturursanız"]))} önde.'),
    ('Bankanın aylık faizini nasıl yazmalıyım?', 'Aylık oranı 12 ile çarpın. Aylık %2,5 için 30, aylık %3 için 36 yazın. Hesaplayıcı aylık oranı yıllık ÷ 12 olarak kullanır.'),
    ('5 milyon TL konut kredisinin taksiti ne kadar?', f'Aylık %2,5 faizle 10 yıl vadede yaklaşık {g(taksit(5e6, 2.5, 10))}, 5 yıl vadede {g(taksit(5e6, 2.5, 5))}. Sigorta ve masraflar hariç.'),
    ('Konut kredisiyle evin yüzde kaçını alabilirim?', 'BDDK’nın 29.01.2026 tarihli tablosuna göre 5 milyon TL’ye kadar A-B enerji sınıfı evlerde %90’a kadar; 10–20 milyon TL arası A-B sınıfı evlerde %50’ye kadar. Birden fazla konutu olanlar için sınır çok daha düşük olabilir.'),
    ('Kira artış oranı nasıl belirleniyor?', 'TBK 344’e göre yenilenen dönemde artış, bir önceki kira yılındaki TÜFE’nin on iki aylık ortalamalara göre değişimini geçemez. Oranı TÜİK her ay enflasyonla birlikte açıklar.'),
    ('Ev fiyatları ve kira için hangi artış oranını yazmalıyım?', 'Varsayılan %30, Kasım 2026’da yıllık %30,08 olan enflasyona yakın bir senaryo. Enflasyonun düşmesini bekliyorsanız ev fiyatı, kira ve getiri alanlarını birlikte düşürün.'),
    ('Sonuçtaki rakamlar neden bu kadar büyük?', f'Hesap nominal; her şey her yıl %30 büyüyor. 17 milyon TL’lik ev 10 yılda yaklaşık {g(17e6 * 1.3 ** 10)} olur. Sonucun son satırı farkı bugünün fiyatlarına çevirir.'),
    ('Kredi bitince ne oluyor?', 'Taksit duruyor ve ev sahibi yalnızca sahiplik giderlerini ödüyor, kiracı ise kira ödemeye devam ediyor. Bu yüzden vadeden uzun süre oturduğunuzda satın alma genelde avantaj kazanır.'),
    ('Tapu harcı ve masraflar hesaba dâhil mi?', 'Hayır. Tapu harcı, döner sermaye ücreti, ekspertiz, kredi masrafları ve emlakçı komisyonu ayrıca ödenir. Bunları satın almanın avantajından düşün.'),
    ('Politika faizi düşerse konut kredisi faizi de düşer mi?', 'Genelde zamanla aynı yönde hareket eder ama bire bir değil. TCMB politika faizi 22 Ekim 2026’dan beri %36; bankaların konut kredisi faizleri ayrıca belirlenir.'),
]

art += '<h2 id="sss" style="margin-top:22px">Sıkça sorulan sorular</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Kaynaklar ({CHK} tarihinde kontrol edildi): <a href="https://www.tcmb.gov.tr/wps/wcm/connect/9813c150-5629-41ee-aab4-ed4e3ad2b740/DUY2026-45.pdf?MOD=AJPERES" rel="nofollow">TCMB – Faiz Oranlarına İlişkin Basın Duyurusu 2026-45</a>; <a href="https://www.sbb.gov.tr/?p=66006" rel="nofollow">Strateji ve Bütçe Başkanlığı – Kasım 2026 fiyat gelişmeleri (TÜİK verisi)</a>; <a href="https://www.bddk.org.tr/Mevzuat/DokumanGetir/1327" rel="nofollow">BDDK – 29.01.2026 tarihli ve 11364 sayılı karar</a>; <a href="https://www.bddk.org.tr/Mevzuat/Liste/56" rel="nofollow">BDDK – Kurul kararları (19.11.2026, 11604)</a>; <a href="https://webdosya.csb.gov.tr/db/yerelyonetimler/icerikler/k-ra-artis-orani-hk-20210922094332.pdf" rel="nofollow">Çevre, Şehircilik ve İklim Değişikliği Bakanlığı – TBK 344 hakkında yazı</a>. Örnekler bu hesaplayıcının formülüyle hesaplandı. Genel bilgidir, yatırım tavsiyesi değildir.</p>'''

TITLE = 'Kira mı Satın Alma mı Hesaplama 2026 – Faiz, Peşinat ve Kira Artışıyla'
DESC = 'Kirada kalıp yatırım yapmakla kredili ev almayı karşılaştırın: aylık faiz, vade, BDDK peşinat sınırları, TÜFE’ye göre kira artışı ve örnekler.'
SUM = f'<b>Kısa cevap:</b> 17 milyon TL’lik ev, %50 peşinat, yıllık %40 (aylık %3,33) faizle 10 yıllık kredi ve 76.000 TL kirayla, her şey yılda %30 artarsa 10 yılda satın alma yaklaşık <b>{g(D["Varsayılan değerler (10 yıl)"])}</b> önde; 3–5 yıl oturacaksanız kira biraz daha kârlı. Kiracının birikimi enflasyonu ne kadar geçerse kiralama o kadar avantajlı olur.'

if __name__ == '__main__':
    print({k: round(v) for k, v in D.items()})
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    s = open(out, encoding='utf-8').read()
    s = s.replace('<p>Ev fiyatını, peşinatı, konut kredisi faizini, benzer bir evin kirasını ve ne kadar oturacağınızı girin.</p>',
                  '<p>Ev fiyatını, peşinatı, kredi faizini ve vadesini, benzer bir evin kirasını ve ne kadar oturacağınızı girin.</p>')
    open(out, 'w', encoding='utf-8').write(s)
    add_top(out, [('Hazırlayan', 'Hong Life Hesaplayıcıları'), ('Kontrol', CHK), ('Kaynaklar', 'TCMB, TÜİK/SBB, BDDK, TBK')],
            [('form', 'Hesaplayıcı'), ('kisa', 'Kısa cevap'), ('nasil', 'Hesap neyi karşılaştırıyor'), ('faiz', 'Aylık ve yıllık faiz'),
             ('ornekler', 'Örnekler'), ('taksit', 'Taksit tablosu'), ('kurallar', 'Türkiye’deki kurallar'), ('masraf', 'Hesaba girmeyenler'),
             ('ne-zaman', 'Hangisi ne zaman'), ('sss', 'Sıkça sorulan sorular')], 'Bu sayfada', ('#examples', 'tr'))
    print(out)
