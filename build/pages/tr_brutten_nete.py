"""/tr/brutten-nete-maas-hesaplama.html (2026-12-14) — Türkçe.

Hesaplayıcı formülü (orijinal, doğru bulundu — değiştirilmedi):
  SGK + işsizlik = min(brüt, 297.270) × %15; aylık GV matrahı mt = brüt − SGK
  ay m için GV = tarife(kümülatif matrah + mt) − tarife(kümülatif matrah)   (ücret tarifesi 2026)
  asgari ücret GV istisnası = tarife(kümülatif AÜ matrahı + 28.075,50) − tarife(kümülatif AÜ matrahı)   (AÜ matrahı = 33.030 × 0,85)
  ödenecek GV = max(0, GV − istisna); damga = max(0, brüt − 33.030) × binde 7,59; net = brüt − SGK − GV − damga.
Kontrol: istisna Ocak–Haziran 4.211,33, Temmuz 4.537,75, Ağustos–Aralık 5.615,10 TL; asgari ücret neti 28.075,50 TL (ÇSGB ile aynı).
Hesaplayıcıda yapılan değişiklik (id b korunur): istisna, vergi, SGK ve damga her ay kuruşa yuvarlanıyor (bordro gibi; orijinal
yuvarlamıyordu, Ocak istisnası 4.211,325 → resmî 4.211,33; fark en fazla birkaç kuruş); aylık tabloya "Asgari ücret istisnası" sütunu, sonuç kutusuna yıllık gelir
vergisi, en yüksek dilim ve SGK tavanı satırları eklendi. Aynı kod /tr/net-salary-calculator.html sayfasında da var; kuruş yuvarlaması dışında fark yok (≤ 1 kuruş), yama gerekmedi.

Resmî kaynaklar (14 Aralık 2026'da kontrol edildi):
- Gelir Vergisi Genel Tebliği Seri No 332 (RG 31.12.2025, 33124 5. mük.) — TÜRMOB e-kütüphane özeti: ücret tarifesi 2026
  190.000 %15; 400.000 %20 (28.500); 1.500.000 %27 (70.500); 5.300.000 %35 (367.500); üzeri %40 (1.697.500).
  Ücret dışı tarifede 27 % dilimi 1.000.000'a kadar (karşılaştırma için).
- ÇSGB haberi 23.12.2025 (csgb.gov.tr/dhdb/haberler/23122025/): 2026 asgari ücret brüt 33.030 TL, net 28.075,50 TL, %27 artış.
- SGK Genelgesi 2026/2 (07.01.2026, İSMMMO kopyası): PEK alt sınır 33.030 TL (günlük 1.101), üst sınır 297.270 TL (günlük 9.909).
- 71 Seri No'lu Damga Vergisi Genel Tebliği (RG 31.12.2025) — TÜRMOB tablosu: maaş/ücret (IV-1-b) binde 7,59, 2025 ve 2026'da aynı.
- GİB özelgesi (gib.gov.tr/node/174556/pdf): GV istisnası = asgari ücretin SGK ve işsizlik primi düşülmüş tutarına isabet eden vergi;
  damga istisnası = aylık brüt asgari ücrete isabet eden kısım.
- GİB Ücret Geliri Rehberi 2026 (Yayın No 586, alomaliye kopyası): birden fazla işverende istisna en yüksek ücreti ödeyen işverende;
  ikinci ve sonraki işverenlerden alınan ücret toplamı 400.000 TL'yi aşarsa beyan; tek işverende 5.300.000 TL beyan sınırı;
  engellilik indirimi 12.000 / 7.000 / 3.000 TL; yemek 300 TL/gün; ulaşım 158 TL/gün.
- ISMMMO ve KPMG 2026 asgari ücret tablosu: SGK işçi %14 (4.624,20), işsizlik %1 (330,30), GV istisnası 4.211,33, damga istisnası 250,70.
- 2027 asgari ücreti: 14.12.2026 itibarıyla resmî olarak açıklanmadı (Asgari Ücret Tespit Komisyonu görüşmeleri sürüyor) — rakam verilmedi.
Sayfaya konmayanlar: işveren SGK payları ve teşvikler (2026 oranları resmî kaynakta doğrulanamadı), BES kesintisi, sendika aidatı,
2027 tarifesi ve asgari ücreti, engellilik indiriminin hesaplayıcıya eklenmesi.
"""
import sys
from decimal import Decimal, ROUND_HALF_UP
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/tr/brutten-nete-maas-hesaplama.html'
CHK = '14 Aralık 2026'
T = [(190000, .15), (400000, .20), (1500000, .27), (5300000, .35), (float('inf'), .40)]
MW = 33030
CAP = 297270
AY = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']


def prog(x):
    t = lo = 0
    for hi, r in T:
        if x > lo:
            t += (min(x, hi) - lo) * r
        lo = hi
    return max(0, t)


def net(b):
    sg = min(b, CAP) * .15
    mt = b - sg
    mmt = MW * .85
    cm = cw = 0
    rows = []
    tot = 0
    st = r2(max(0, (b - MW) * .00759))
    for m in range(12):
        t = r2(prog(cm + mt) - prog(cm))
        e = r2(prog(cw + mmt) - prog(cw))
        cm += mt
        cw += mmt
        it = max(0, t - e)
        n = b - sg - it - st
        tot += n
        rows.append(dict(ex=e, it=it, n=n, cm=cm))
    return dict(sg=sg, st=st, rows=rows, tot=tot, avg=tot / 12, git=sum(r['it'] for r in rows))


def r2(x):
    return float(Decimal(repr(round(x, 6))).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def tl(x, d=0):
    s = f'{r2(x) if d else round(x):,.{d}f}'
    s = s.replace(',', '#').replace('.', ',').replace('#', '.')
    return s + ' TL'


calc_js = r'''function calc(){const R=x=>Math.round(x*100+1e-6)/100,b=Math.max(0,num('b')),sg=R(Math.min(b,297270)*.15),mt=b-sg,mmt=MW*.85,st=R(Math.max(0,(b-MW)*.00759));let cm=0,cw=0,rows=[],tot=0,git=0;
 for(let m=1;m<=12;m++){const t=R(prog(cm+mt,T)-prog(cm,T)),ex=R(prog(cw+mmt,T)-prog(cw,T));cm+=mt;cw+=mmt;const it=Math.max(0,t-ex),n=b-sg-it-st;tot+=n;git+=it;rows.push([['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'][m-1],mf(ex),mf(it),mf(n)])}
 const top=cm>5300000?'%40':cm>1500000?'%35':cm>400000?'%27':cm>190000?'%20':'%15';
 return big('Aylık ortalama net maaş',mf(tot/12),'Ocak '+rows[0][3]+' · Aralık '+rows[11][3])+kv([['SGK + işsizlik (%14 + %1)'+(b>297270?' – tavan 297.270 TL':''),mf(sg),'neg'],['Damga vergisi (asgari ücretin üstü × binde 7,59)',mf(st),'neg'],['Yıllık gelir vergisi (istisna sonrası)',mf(git),'neg'],['Yıl sonu kümülatif matrah',mf(cm)+' · en yüksek dilim '+top],['Yıllık net',mf(tot),'pos']])+'<div class="scroll"><table class="tbl"><thead><tr><th>Ay</th><th>AÜ istisnası</th><th>Gelir vergisi</th><th>Net</th></tr></thead><tbody>'+rows.map(r=>'<tr><td>'+r.join('</td><td>')+'</td></tr>').join('')+'</tbody></table></div>'}
'''

# ---------- örnekler ----------
E = {b: net(b) for b in [33030, 40000, 50000, 60000, 80000, 100000, 150000, 200000, 297270, 350000]}
E80 = E[80000]
EMW = E[33030]

R1 = []
for b, e in E.items():
    R1.append([tl(b), tl(e['sg'], 2), tl(e['st'], 2), tl(e['rows'][0]['n'], 2), tl(e['rows'][11]['n'], 2), tl(e['avg'], 2)])
T1 = table(['Aylık brüt', 'SGK + işsizlik', 'Damga vergisi', 'Ocak neti', 'Aralık neti', 'Ortalama net'], R1)

# istisna tablosu (asgari ücret)
R2 = []
for i, r in enumerate(EMW['rows']):
    if i in (0, 5, 6, 7, 11):
        R2.append([AY[i], tl(r['ex'], 2), tl(MW * .00759, 2)])
T2 = table(['Ay', 'Gelir vergisi istisnası', 'Damga vergisi istisnası'], R2)

# 80.000 TL ay ay
R3 = []
for i, r in enumerate(E80['rows']):
    R3.append([AY[i], tl(r['cm']), tl(r['ex'], 2), tl(r['it'], 2), tl(r['n'], 2)])
T3 = table(['Ay', 'Kümülatif matrah', 'AÜ istisnası', 'Ödenen gelir vergisi', 'Net'], R3)

# dilim geçiş ayı (80.000)
mt80 = 80000 - 12000
e80 = E80['rows']
jan_tax80 = mt80 * .15
cross20 = next(i for i, r in enumerate(e80) if r['cm'] > 190000)
cross27 = next(i for i, r in enumerate(e80) if r['cm'] > 400000)

E50 = E[50000]
E150 = E[150000]
E350 = E[350000]
E297 = E[297270]

BOX = ('<p class="hl-ans" style="background:#F3F8FF;border:1px solid #D6E6FD;border-radius:12px;padding:12px 14px;margin:0 0 14px;line-height:1.6">'
       '<b>Kısaca:</b> 2026’da brüt maaştan önce %14 SGK ve %1 işsizlik primi düşülür, sonra kümülatif matraha göre %15–40 gelir vergisi ve '
       'binde 7,59 damga vergisi hesaplanır. Asgari ücrete (brüt <b>33.030 TL</b>) isabet eden vergi herkes için istisnadır; asgari ücretlinin neti 28.075,50 TL. '
       f'Brüt 80.000 TL maaş yıl ortalamasında ayda yaklaşık <b>{tl(E80["avg"])}</b> net eder: Ocak’ta {tl(e80[0]["n"])}, Aralık’ta {tl(e80[11]["n"])}.</p>')

ART = BOX + f'''<h2 id="ornek">Brüt 80.000 TL net kaç TL? Adım adım</h2>
<p>İş ilanında ya da sözleşmede yazan rakam çoğu zaman brüttür. Hesaba geçen para ise net. Aradaki farkı tek bir maaş üzerinden görelim: brüt 80.000 TL, Ocak ayı.</p>
<p><b>1. SGK ve işsizlik primi.</b> Brütün %14’ü SGK işçi payı, %1’i işsizlik sigortası. 80.000 × %15 = 12.000 TL. Kalan 68.000 TL gelir vergisi matrahıdır. Matrah, vergi hesaplanan tutar demek.</p>
<p><b>2. Gelir vergisi.</b> Ocak’ta yılın ilk 68.000 TL’si henüz ilk dilimde: 68.000 × %15 = {tl(jan_tax80)}.</p>
<p><b>3. Asgari ücret istisnası.</b> Asgari ücretlinin ödeyeceği vergi kadar tutar silinir. Ocak için bu {tl(e80[0]["ex"], 2)}. Kalan gelir vergisi {tl(e80[0]["it"], 2)}.</p>
<p><b>4. Damga vergisi.</b> Sadece asgari ücretin üstündeki kısımdan: (80.000 − 33.030) × binde 7,59 = {tl(E80["st"], 2)}.</p>
<p><b>Net:</b> 80.000 − 12.000 − {tl(e80[0]["it"], 2)} − {tl(E80["st"], 2)} = <b>{tl(e80[0]["n"], 2)}</b>.</p>
<p>Şubat da aynı. Ama Mart’ta yılın toplam matrahı 190.000 TL’yi geçer ve fazlası %20’den vergilenir. Haziran’da 400.000 TL aşılır, oran %27 olur. Bu yüzden aynı brüt maaş Aralık’ta {tl(e80[11]["n"])} net eder. Yıl ortalaması {tl(E80["avg"])}.</p>

<h2 id="tablo">2026 brütten nete tablo</h2>
<p>Tek işverenden ücret alan, engellilik indirimi olmayan bir çalışan için. Brüt her ay aynı. Rakamlar bu sayfadaki hesaplayıcının formülüyle bulundu.</p>
<div id="ex">{T1}</div>
<p>İlk satır asgari ücret: gelir vergisi de damga vergisi de sıfır, çünkü tamamı istisnada kalıyor. 28.075,50 TL ÇSGB’nin açıkladığı net asgari ücretle aynı.</p>
<p>297.270 TL satırı SGK tavanı. Bunun üstünde SGK kesintisi artmaz: 350.000 TL brütte de SGK + işsizlik {tl(E350["sg"], 2)} olarak kalır.</p>

<h2 id="dilimler">2026 gelir vergisi dilimleri (ücretliler)</h2>
{table(['Yıllık kümülatif matrah', 'Oran', 'Önceki dilimlerin vergisi'], [
    ['190.000 TL’ye kadar', '%15', '—'],
    ['190.000 – 400.000 TL', '%20', '28.500 TL'],
    ['400.000 – 1.500.000 TL', '%27', '70.500 TL'],
    ['1.500.000 – 5.300.000 TL', '%35', '367.500 TL'],
    ['5.300.000 TL üzeri', '%40', '1.697.500 TL'],
])}
<p>Dilimler 332 Seri No’lu Gelir Vergisi Genel Tebliği ile belirlendi (Resmî Gazete, 31 Aralık 2025). Ücretlilerde %27 dilimi 1.500.000 TL’ye kadar uzanıyor; kira veya serbest meslek gibi ücret dışı gelirlerde bu sınır 1.000.000 TL. Yani ücretli, aynı gelirde biraz daha az vergi öder.</p>
<p>“Kümülatif” kelimesi önemli. Vergi her ay sadece o ayın maaşına bakılarak değil, Ocak’tan beri biriken toplam matraha göre hesaplanır. Dilim değişince o aydan itibaren net düşer. Buna halk arasında “vergi dilimine girmek” denir; aslında yalnızca sınırı aşan kısım yüksek oranla vergilenir, maaşın tamamı değil.</p>

<h2 id="istisna">Asgari ücret istisnası nasıl çalışır?</h2>
<p>2022’den beri asgari ücrete isabet eden gelir vergisi ve damga vergisi kimseden alınmıyor. Maaşınız asgari ücretin üstündeyse de bu hakkı kaybetmezsiniz: her ay asgari ücretlinin ödeyeceği vergi kadar tutar sizin vergiden düşülür.</p>
<p>İstisna tutarı da kümülatif hesaplanır. Asgari ücretlinin aylık matrahı 28.075,50 TL; Ocak’tan beri biriken toplamı Temmuz’da 190.000 TL sınırını geçer. Bu yüzden istisna yılın ikinci yarısında büyür:</p>
{T2}
<p>Damga vergisi istisnası her ay aynıdır: 33.030 × binde 7,59 = 250,70 TL. Brüt maaşın asgari ücreti aşan kısmı damga vergisine girer.</p>
<p>Birden fazla işyerinde çalışıyorsanız istisna yalnızca en yüksek ücreti ödeyen işverende uygulanır. Diğer işyerinden gelen maaşta istisna yoktur, net ona göre daha düşük çıkar.</p>

<h2 id="aylik">80.000 TL brüt maaş ay ay</h2>
<p>Aşağıdaki tablo neden “Ocak’taki maaş” ile “Aralık’taki maaş”ın farklı olduğunu gösteriyor. Dilim değişen aylara dikkat: {AY[cross20]} ve {AY[cross27]}.</p>
{T3}
<p>Haziran’da matrahınız 400.000 TL’yi geçer; Temmuz’dan itibaren o ayın maaşının tamamı %27’den vergilenir. Asgari ücret istisnası ise Temmuz’da ancak kısmen %20’ye geçer, Ağustos’ta tamamen. Bu yüzden Temmuz bu maaşta yılın en düşük net ayıdır, Ağustos’ta net biraz toparlanır.</p>

<h2 id="durumlar">Farklı maaşlarda neler değişir?</h2>
<h3>Brüt 50.000 TL</h3>
<p>SGK + işsizlik 7.500 TL, damga vergisi {tl(E50["st"], 2)}. Ocak’ta net {tl(E50["rows"][0]["n"])}, Aralık’ta {tl(E50["rows"][11]["n"])}. Yıl boyunca matrah 510.000 TL’ye çıkar, son aylarda %27 dilimine girilir.</p>
<h3>Brüt 150.000 TL</h3>
<p>SGK 22.500 TL. Yıllık matrah {tl(E150["rows"][11]["cm"])} olduğu için Aralık’ta %35 dilimine geçilir. Ocak neti {tl(E150["rows"][0]["n"])}, Aralık neti {tl(E150["rows"][11]["n"])}; ortalama {tl(E150["avg"])}.</p>
<h3>Brüt 350.000 TL (SGK tavanının üstü)</h3>
<p>SGK yalnızca 297.270 TL üzerinden kesilir: {tl(E350["sg"], 2)}. Net Ocak’ta {tl(E350["rows"][0]["n"])}, Aralık’ta {tl(E350["rows"][11]["n"])}. Yıllık gelir vergisi {tl(E350["git"])}.</p>
<h3>İkramiye veya prim alırsanız</h3>
<p>İkramiye o ayın brütüne eklenir ve kümülatif matrahı birden büyütür. Sonraki ayların vergisi de daha erken yüksek dilime girer. Hesaplayıcı her ay aynı brütü varsayar; ikramiyeli bir yılı yaklaşık görmek için yıllık toplam brütü 12’ye bölüp girin.</p>

<h2 id="dikkat">Sık yapılan hatalar</h2>
<ul>
<li><b>Ocak netini yıl boyu beklemek.</b> Asgari ücretin üstündeki maaşlarda Ocak genellikle en yüksek net aydır. İş tekliflerini karşılaştırırken yıllık nete veya ortalama nete bakın.</li>
<li><b>“Net maaş” teklifini brüte çevirmeyi unutmak.</b> Türkiye’de birçok teklif net olarak konuşulur. Sözleşmede brüt mü net mi yazdığını mutlaka sorun.</li>
<li><b>SGK tavanını atlamak.</b> 297.270 TL üstünde kesinti %15 değil, sabit {tl(E297["sg"], 2)}.</li>
<li><b>Damga vergisini tüm brütten hesaplamak.</b> 2026’da sadece asgari ücreti aşan kısımdan alınır.</li>
</ul>
<p>Hesaplayıcı BES kesintisini, sendika aidatını, engellilik indirimini (aylık 12.000 / 7.000 / 3.000 TL) ve ikinci işverendeki ücreti hesaba katmaz. Bunlar varsa bordronuzdaki net farklı çıkar.</p>

<h2 id="beyan">Beyanname gerekir mi?</h2>
<p>Tek işverenden ücret alıyorsanız ve yıllık ücretiniz 5.300.000 TL’yi geçmiyorsa vergi her ay kesildiği için ayrıca beyanname vermezsiniz. İki veya daha fazla işverenden ücret alıyorsanız, ikinci ve sonraki işverenlerden gelen ücretlerin toplamı 400.000 TL’yi aşarsa beyan gerekir (GİB 2026 ücret geliri rehberi).</p>

<h2 id="2027">2027’de ne değişecek?</h2>
<p>Bu sayfadaki tüm rakamlar 2026 yılı için geçerli. 14 Aralık 2026 itibarıyla 2027 asgari ücreti ve 2027 gelir vergisi tarifesi resmî olarak açıklanmadı; açıklandığında tavan, taban ve istisna tutarları da değişecek. O zamana kadar Ocak 2027 netini bu hesaplayıcıyla tahmin etmeyin.</p>
'''

FAQ = [
    ('2026’da brüt 80.000 TL net kaç TL?',
     f'Yıl ortalamasında ayda yaklaşık {tl(E80["avg"])}. Ocak’ta {tl(e80[0]["n"])}, Aralık’ta {tl(e80[11]["n"])}. Her ay 12.000 TL SGK ve işsizlik primi kesilir.'),
    ('2026 net asgari ücret ne kadar?',
     'Brüt 33.030 TL, net 28.075,50 TL. Sadece %14 SGK ve %1 işsizlik primi (toplam 4.954,50 TL) kesilir; gelir ve damga vergisi istisnadır.'),
    ('2026 gelir vergisi dilimleri nedir?',
     'Ücretlilerde 190.000 TL’ye kadar %15, 400.000 TL’ye kadar %20, 1.500.000 TL’ye kadar %27, 5.300.000 TL’ye kadar %35, üzeri %40. Dilimler yıllık kümülatif matraha uygulanır.'),
    ('Maaşım neden yılın ikinci yarısında düşüyor?',
     'Gelir vergisi kümülatif hesaplanır. Ocak’tan beri biriken matrah 190.000 TL ve 400.000 TL gibi sınırları geçince fazlası daha yüksek oranla vergilenir, net azalır.'),
    ('Asgari ücret istisnası ne kadar?',
     'Gelir vergisinde Ocak–Haziran ayda 4.211,33 TL, Temmuz’da 4.537,75 TL, Ağustos–Aralık 5.615,10 TL. Damga vergisinde her ay 250,70 TL.'),
    ('2026 SGK tavanı ve tabanı ne kadar?',
     'Taban 33.030 TL, tavan 297.270 TL (SGK Genelgesi 2026/2). Tavanın üstündeki kazançtan SGK ve işsizlik primi kesilmez.'),
    ('Damga vergisi oranı kaç?',
     'Ücretlerde binde 7,59 (%0,759). 2026’da sadece brüt maaşın asgari ücreti aşan kısmına uygulanır.'),
    ('Brüt 50.000 TL net ne kadar?',
     f'Ocak’ta {tl(E50["rows"][0]["n"])}, Aralık’ta {tl(E50["rows"][11]["n"])}, yıl ortalaması {tl(E50["avg"])}.'),
    ('İki işyerinde çalışırsam asgari ücret istisnası iki kez uygulanır mı?',
     'Hayır. İstisna yalnızca en yüksek ücreti ödeyen işverende uygulanır.'),
    ('2027 asgari ücreti ve dilimleri belli mi?',
     '14 Aralık 2026 itibarıyla resmî olarak açıklanmadı. Bu hesaplayıcı 2026 rakamlarıyla çalışır.'),
]

SRC = (f'<p class="note">Kaynaklar (kontrol: {CHK}): '
       '<a href="https://www.turmob.org.tr/ekutuphane/Read/c1bb99dd-0b47-4072-b2a3-f62c992cb53c" rel="nofollow">332 Seri No’lu Gelir Vergisi Genel Tebliği – 2026 tarifesi (TÜRMOB)</a>; '
       '<a href="https://csgb.gov.tr/dhdb/haberler/23122025/" rel="nofollow">ÇSGB – 2026 asgari ücret brüt 33.030 TL, net 28.075,50 TL</a>; '
       '<a href="https://www.ismmmo.org.tr/dosya/5846/Mevzuat-Dosya/09012026-2026-2-prime-esas-kazanclar.pdf" rel="nofollow">SGK Genelgesi 2026/2 – prime esas kazanç alt ve üst sınırları</a>; '
       '<a href="https://www.turmob.org.tr/ekutuphane/Read/2f3bf7b2-2f58-43ee-992b-cb8119fece30" rel="nofollow">71 Seri No’lu Damga Vergisi Genel Tebliği – ücretlerde binde 7,59 (TÜRMOB)</a>; '
       '<a href="https://www.gib.gov.tr/node/174556/pdf" rel="nofollow">GİB özelgesi – asgari ücret gelir ve damga vergisi istisnası</a>; '
       '<a href="https://www.alomaliye.com/wp-content/uploads/2026/02/ucret-gelir-rehb.pdf" rel="nofollow">GİB Ücret Geliri Rehberi 2026 (yayın no 586)</a>; '
       '<a href="https://ismmmo.org.tr/About/Practical-Information--16653" rel="nofollow">İSMMMO – 2026 asgari ücret kesintileri</a>. '
       'Örnekler bu hesaplayıcının formülüyle hesaplandı. Bilgi amaçlıdır, bordro yerine geçmez.</p>')

ART += '<h2 id="faq" style="margin-top:22px">Sıkça sorulan sorular</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + SRC

TITLE = 'Brütten Nete Maaş Hesaplama 2026 – Asgari Ücret İstisnalı'
DESC = (f'2026 brütten nete maaş: SGK %15 (tavan 297.270 TL), %15–40 kümülatif gelir vergisi, binde 7,59 damga, asgari ücret istisnası. '
        f'Brüt 80.000 TL ≈ {tl(E80["avg"])} net.')

if __name__ == '__main__':
    print([(AY[i], round(r['ex'], 3)) for i, r in enumerate(EMW['rows'])][:8], cross20, cross27, len(TITLE), len(DESC))
    print({b: (round(e['avg'], 2), round(e['rows'][0]['n'], 2), round(e['rows'][11]['n'], 2)) for b, e in E.items()})
    out = build(P, TITLE, DESC, ART, FAQ, calc=calc_js)
    add_top(out, [('Hazırlayan', 'Hong Life Calculator'), ('Kontrol', CHK), ('Kaynaklar', 'GİB, ÇSGB, SGK, Resmî Gazete')],
            [('form', 'Hesaplayıcı'), ('ornek', '80.000 TL adım adım'), ('tablo', 'Brütten nete tablo'), ('dilimler', 'Vergi dilimleri'),
             ('istisna', 'Asgari ücret istisnası'), ('aylik', 'Ay ay net'), ('durumlar', 'Farklı maaşlar'), ('dikkat', 'Sık hatalar'),
             ('beyan', 'Beyanname'), ('2027', '2027'), ('faq', 'SSS')],
            'Bu sayfada', views=('#ex', 'tr'))
    print(out)
