"""Türkiye – Yüzde hesaplama (/tr/yuzde-hesaplama.html), zenginleştirildi 12.12.2026.
Örnekler sayfanın kendi formülüyle hesaplandı (Python: run(); aynı formül sayfadaki JS motorunda, node ile karşılaştırıldı,
bir örnek Playwright ile canlı #out'tan okundu).

Hesaplayıcıda düzeltilenler (giriş id'leri f_mode, f_x, f_y korundu):
- Sayfa ortak /g.js motorunu kullanıyordu; bu motor yalnızca en/id/es etiketlerini biliyor. Türkçe sayfada form İngilizce
  görünüyordu ("What do you want to know?"), sonuçlar ABD biçimindeydi ("36.00", "15.00%").
- g.js girişi tr için yanlış okuyordu: virgüller silindiği için "12,5" -> 125 (yalnızca sayfadaki hl:dc yazım düzeltmesi
  sayesinde çoğu zaman kurtuluyordu), "1.250" (Türkçe bin) -> 1,25 oluyordu.
  -> Sayfaya yerel Türkçe motor kondu (data-calc-local, es_porcentaje.py ile aynı yöntem): Türkçe etiketler, tr-TR sayı
  biçimi (1.250,50 ve %15), Türkçe giriş okuma (virgül = ondalık, 1.250 = bin iki yüz elli). hl:dc betiği bu sayfadan
  çıkarıldı (yerel okuyucu virgülü kendisi işliyor; "1,250"yi "1.250"ye çevirip bine dönüştürmesin diye).
- Yeni modlar: % ekle (zam / KDV dahil), içindeki %'yi çıkar (KDV hariç), indirimden önceki fiyat. Adım adım satırlar eklendi.
- Aynı İngilizce etiket / en-US biçim sorunu g.js kullanan ve HLT tablosu olmayan ~30 sayfada daha var (tr, sv, nb, pl, nl,
  ru, vi, ms dillerinde kredi, bileşik faiz, yaşam süresi, MBTI sayfaları). Sayısal hata değil, çeviri eksiği ->
  koordinatöre bildirildi, yama yazılmadı.

Resmî kaynaklar, 12 Aralık 2026'da kontrol edildi:
- Gelir İdaresi Başkanlığı, Vergi Bilincini Geliştirme Rehberi: "7346 sayılı Cumhurbaşkanı Kararı ile; güncel uygulanmakta
  olan KDV oranları %1, %10 ve %20 şeklindedir." I sayılı liste %1, II sayılı liste %10.
  https://vergibilinci.gib.gov.tr/assets/pdfs/vergi_bilincini_gelistirme_rehberi.pdf
- Strateji ve Bütçe Başkanlığı (TÜİK verisi), 3 Aralık 2026: Kasım 2026 TÜFE aylık %1,11, yıllık %30,08 (önceki aya göre
  0,31 puan yukarı); Yİ-ÜFE aylık %1,31, yıllık %28,00.
  https://www.sbb.gov.tr/2026-yili-kasim-ayi-tuketici-ve-uretici-fiyat-gelismeleri-aciklandi/
- ÇSGB Asgari Ücret sayfası: 2026 brüt 33.030,00 TL, net 28.075,50 TL. https://csgb.gov.tr/poco-pages/asgari-ucret/
- ÇSGB tablo (asgari ücret net/brüt/işverene maliyet): 2025 brüt 26.005,50 TL, net 22.104,67 TL.
  https://csgb.gov.tr/Media/t2qlvwrg/asgari-ücret-net-brüt-işverene-maliyet.pdf
Dışarıda bırakılanlar: hangi ürünün hangi KDV oranında olduğu (liste ayrıntısı; ürün bazında doğrulanmadı), TCMB politika
faizi, 2027 asgari ücreti (12.12.2026 itibarıyla açıklanmadı), memur/emekli zam oranları (henüz kesinleşmedi),
Resmî Gazete 7346 sayılı Karar metni (sitesi aracımıza açılmadı; oranlar GİB rehberinden doğrulandı).
"""
import sys, os, re, json, subprocess
sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top

P = '/tr/yuzde-hesaplama.html'
CHK = '12 Aralık 2026'


# ---------- sayfa formülünün Python kopyası ----------
def run(mode, x, y):
    if mode == 'of':
        return x / 100 * y
    if mode == 'is':
        return x / y * 100 if y else 0
    if mode == 'chg':
        return (y - x) / x * 100 if x else 0
    if mode == 'disc':
        return y * (1 - x / 100)
    if mode == 'add':
        return y * (1 + x / 100)
    if mode == 'rem':
        return y / (1 + x / 100)
    if mode == 'orig':
        return y / (1 - x / 100) if x < 100 else 0
    raise ValueError(mode)


def n(v, d=None):
    """tr-TR: 1.250,5 -> '1.250,50'; tam sayıda ondalık yok."""
    v = round(v + 0.0, 2)
    if d is None:
        d = 0 if abs(v - round(v)) < 1e-9 else 2
    s = f"{abs(v):,.{d}f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    return ('−' if v < 0 else '') + s


def tl(v, d=None):
    return n(v, d) + ' TL'


def pc(v):
    return '%' + n(v)


def spc(v):
    return ('+' if v > 0 else '') + ('−%' + n(-v) if v < 0 else '%' + n(v))


# ---------- JS motoru (sayfaya gömülür) ----------
ENG = r'''(function(){
const LOC='tr-TR';
const fmt=(v,d=0)=>(isFinite(v)?v:0).toLocaleString(LOC,{minimumFractionDigits:d,maximumFractionDigits:d});
const f2=v=>{v=Math.round(v*100)/100;if(Object.is(v,-0))v=0;const s=fmt(Math.abs(v),Number.isInteger(v)?0:2);return (v<0?'−':'')+s};
const pc=v=>{v=Math.round(v*100)/100;return (v<0?'−%':'%')+f2(Math.abs(v))};
const $=id=>document.getElementById(id);
const T=o=>o;
function num(s){s=String(s).replace(/\s/g,'').replace(/[−–]/g,'-').replace(/^%|%$/g,'').replace(/TL$/i,'');
 if(s.indexOf(',')>=0)s=s.replace(/\./g,'').replace(',','.');
 else if(/^-?\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,'');
 const v=parseFloat(s);return isFinite(v)?v:0}
function run(v){const x=v.x,y=v.y;let k='Sonuç',big,sub='',rows=[],note='';
 if(v.mode==='of'){const r=x/100*y;big=f2(r);sub=f2(y)+' × '+pc(x);rows=[['1. adım',f2(x)+' ÷ 100',fmt(x/100,4).replace(/0+$/,'').replace(/,$/,'')],['2. adım','× '+f2(y),big]]}
 else if(v.mode==='is'){const p=y?x/y*100:0;big=pc(p);sub=f2(x)+' ÷ '+f2(y)+' × 100';if(!y)note='Y sıfır olamaz.';rows=[['Oran',f2(x)+' ÷ '+f2(y),fmt(y?x/y:0,4)],['Yüzde','× 100',big]]}
 else if(v.mode==='chg'){const c=x?(y-x)/x*100:0;big=(c>0?'+':'')+pc(c);sub=c>0?'Artış':c<0?'Azalış':'Değişim yok';if(!x)note='Eski değer (X) sıfır olamaz.';rows=[['Fark',f2(y)+' − '+f2(x),f2(y-x)],['Eski değere böl','÷ '+f2(x)+' × 100',big]]}
 else if(v.mode==='disc'){const p=y*(1-x/100);k='İndirimli fiyat';big=f2(p)+' TL';sub='Kazancınız '+f2(y-p)+' TL';rows=[['İndirim tutarı',f2(y)+' × '+pc(x),f2(y-p)+' TL'],['Ödenecek',f2(y)+' − '+f2(y-p),big]]}
 else if(v.mode==='add'){const p=y*(1+x/100);k='Yeni tutar';big=f2(p);sub=f2(y)+' + '+pc(x);rows=[['Eklenen kısım',f2(y)+' × '+pc(x),f2(p-y)],['Toplam',f2(y)+' × '+fmt(1+x/100,4).replace(/0+$/,'').replace(/,$/,''),big]]}
 else if(v.mode==='rem'){const b=y/(1+x/100);k='İçindeki % çıkınca';big=f2(b);sub=pc(x)+' çıkarıldı (KDV hariç tutar)';rows=[['Hariç tutar',f2(y)+' ÷ '+fmt(1+x/100,4).replace(/0+$/,'').replace(/,$/,''),big],['İçindeki '+pc(x),f2(y)+' − '+big,f2(y-b)]]}
 else {const o=x<100?y/(1-x/100):0;k='İndirimden önceki fiyat';big=f2(o)+' TL';sub=pc(x)+' indirimle '+f2(y)+' TL ödendi';if(x>=100)note='İndirim %100 veya üstü olamaz.';rows=[['Ödenen pay','100 − '+f2(x),pc(100-x)],['Eski fiyat',f2(y)+' ÷ '+fmt(1-x/100,4).replace(/0+$/,'').replace(/,$/,''),big]]}
 return {k,big,sub,rows,note}}
const spec={f:[['mode','Ne hesaplamak istiyorsunuz?','select',[['of',"Y sayısının %X'i kaç?"],['is',"X, Y'nin yüzde kaçı?"],['chg',"X'ten Y'ye yüzde değişim (artış / azalış)"],['disc','Y fiyatına %X indirim'],['add',"Y'ye %X ekle (zam, KDV dahil)"],['rem',"Y'nin içindeki %X'i çıkar (KDV hariç)"],['orig','%X indirimle Y ödendi: eski fiyat']]],
 ['x','X','num',15],['y','Y','num',240]],run};
if(typeof module!=='undefined')module.exports={run,num};
'''

RENDER = r'''function build(spec){
  const form=$('form'), out=$('out');
  form.innerHTML = spec.f.map(([key,label,type,a])=>{
    if(type==='select') return `<div class="field"><label for="f_${key}">${label}</label><select id="f_${key}">${a.map(([v,l])=>`<option value="${v}">${l}</option>`).join('')}</select></div>`;
    return `<div class="field"><label for="f_${key}">${label}</label><input id="f_${key}" inputmode="decimal" value="${a}"></div>`;
  }).join('')+'<p class="note" style="margin:6px 2px 0">Ondalık için virgül: 12,5. Binlik için nokta: 1.250.</p>';
  const read=()=>{ const v={}; spec.f.forEach(([key,,type])=>{ const el=$('f_'+key); v[key]= type==='select'? el.value : num(el.value); }); return v; };
  const render=()=>{ const r=spec.run(read());
    out.innerHTML=`<p class="kicker">${r.k||''}</p><p class="big">${r.big}</p><p class="bigsub">${r.sub||''}</p>`+
      (r.rows&&r.rows.length?`<table>${r.rows.map(x=>`<tr><td>${x[0]}${x[1]?`<span class="c">${x[1]}</span>`:''}</td><td class="n">${x[2]}</td></tr>`).join('')}</table>`:'')+
      (r.note?`<p class="note">${r.note}</p>`:''); };
  form.addEventListener('input',render); form.addEventListener('change',render);
  render();
}
'''


def js(mode, x, y):
    code = ("const m={exports:{}};const document={};new Function('module','document'," + json.dumps(ENG + '})();') + ")(m,document);"
            "process.stdout.write(JSON.stringify([m.exports.run(" + json.dumps({'mode': mode, 'x': x, 'y': y}) + "),"
            "m.exports.num('1.250'),m.exports.num('12,5'),m.exports.num('1.250,75'),m.exports.num('0.5')]))")
    return json.loads(subprocess.check_output(['node', '-e', code]))


# ---------- örnekler ----------
CASES = [
    ("240'ın %15'i kaç?", 'of', 15, 240, '240 × 15 ÷ 100'),
    ("1.250 TL'nin %20'si (KDV) kaç?", 'of', 20, 1250, '1.250 × 0,20'),
    ("450, 1.800'ün yüzde kaçı?", 'is', 450, 1800, '450 ÷ 1.800 × 100'),
    ("Kira 15.000 TL'den 18.000 TL'ye çıktı", 'chg', 15000, 18000, '(18.000 − 15.000) ÷ 15.000 × 100'),
    ("Fiyat 80 TL'den 60 TL'ye düştü", 'chg', 80, 60, '(60 − 80) ÷ 80 × 100'),
    ("2.499 TL'lik ürüne %30 indirim", 'disc', 30, 2499, '2.499 × 0,70'),
    ("KDV hariç 1.000 TL + %20 KDV", 'add', 20, 1000, '1.000 × 1,20'),
    ("KDV dahil 1.200 TL, %20 KDV hariç", 'rem', 20, 1200, '1.200 ÷ 1,20'),
    ("%30 indirimle 840 TL ödendi, eski fiyat", 'orig', 30, 840, '840 ÷ 0,70'),
]
RES = []
for q, m, x, y, cu in CASES:
    r = run(m, x, y)
    j = js(m, x, y)
    RES.append(r)
    big = j[0]['big']
    num_big = float(re.sub(r'[^0-9,−-]', '', big).replace('.', '').replace(',', '.').replace('−', '-'))
    assert abs(abs(num_big) - abs(round(r, 2))) < 0.006, (q, r, big)
    assert j[1] == 1250 and j[2] == 12.5 and j[3] == 1250.75 and j[4] == 0.5, j
    print(q, r, big)


def show(m, r):
    if m in ('is',):
        return pc(r)
    if m == 'chg':
        return spc(r)
    if m in ('disc', 'orig'):
        return tl(r)
    return n(r)


ex_rows = [[c[0], c[4], '<b>' + show(c[1], RES[i]) + '</b>'] for i, c in enumerate(CASES)]

# KDV tablosu (formül)
AMTS = [100, 250, 500, 1000, 2500, 10000]
kdv_rows = [[tl(a), tl(run('of', 20, a)), tl(run('add', 20, a)), tl(run('add', 10, a)), tl(run('add', 1, a))] for a in AMTS]
DAHIL = [120, 600, 1200, 3000, 12000]
rem_rows = [[tl(a), tl(run('rem', 20, a)), tl(a - run('rem', 20, a))] for a in DAHIL]
assert abs(run('rem', 20, 1200) - 1000) < 1e-9 and abs(run('rem', 10, 550) - 500) < 1e-9 and abs(run('rem', 1, 101) - 100) < 1e-9

# asgari ücret ve enflasyon
NET25, NET26, BR25, BR26 = 22104.67, 28075.50, 26005.50, 33030.00
ZNET = run('chg', NET25, NET26)
ZBR = run('chg', BR25, BR26)
TUFE, TUFE_PREV = 30.08, 30.08 - 0.31
REEL = (1 + ZNET / 100) / (1 + TUFE / 100) * 100 - 100
PP_REL = run('chg', TUFE_PREV, TUFE)
assert abs(ZNET - 27.01) < 0.01 and abs(ZBR - 27.01) < 0.01, (ZNET, ZBR)

# art arda
SEQ1 = 100 * 1.5 * 0.5          # 75
DD = 100 - run('disc', 10, run('disc', 20, 100))   # 28
ZZ = run('add', 10, run('add', 10, 1000))          # 1.210

summary = (f'<p><b>Kısaca:</b> Bir sayının yüzdesini bulmak için sayıyı yüzdeyle çarpıp 100’e bölersiniz: 240’ın %15’i '
           f'<b>36</b>’dır. Yüzde artış ya da azalış için fark eski değere bölünür: 15.000 TL’lik kira 18.000 TL olursa zam '
           f'<b>%20</b>’dir. 2026’da Türkiye’de KDV oranları %1, %10 ve %20; KDV dahil fiyattan KDV’yi çıkarmak için %20’de '
           f'1,20’ye bölünür, %20 çıkarılmaz.</p>')

art = summary + f'''
<h2 id="ornekler">Sık sorulan hesaplar, sonuçlarıyla</h2>
<p>Aşağıdaki sonuçların hepsi bu sayfadaki hesaplayıcıdan geldi. Kendi sayınızı denemek için üstteki listeden aynı hesap türünü seçip X ve Y’yi değiştirmeniz yeterli.</p>
<div id="ex-table">{table(['Soru', 'Hesap', 'Sonuç'], ex_rows)}</div>
<p>Son satır çoğu kişinin ters kurduğu bir hesap. %30 indirimle 840 TL ödediyseniz eski fiyat 840 + %30 = 1.092 TL değildir. Ödediğiniz para eski fiyatın %70’i olduğu için 840 ÷ 0,70 = <b>1.200 TL</b> olur. Sağlamasını yapın: 1.200 TL’nin %30’u 360 TL, 1.200 − 360 = 840.</p>

<h2 id="kafadan">Kafadan yüzde hesaplama</h2>
<p>Hesap makinesi yokken birkaç kısayol işinizi görür. Yüzde 10 için virgülü bir basamak sola kaydırın: 3.450 TL’nin %10’u 345 TL. Yüzde 5, bunun yarısıdır: 172,50 TL. Yüzde 1 için iki basamak kaydırırsınız: 34,50 TL. Gerisi bu parçaları toplamaktan ibaret. Mesela %15 = %10 + %5, yani 345 + 172,50 = 517,50 TL.</p>
{table(['Yüzde', 'Kolay yolu', '3.450 TL için'], [['%1', '100’e böl', tl(run('of', 1, 3450))], ['%5', '20’ye böl (ya da %10’un yarısı)', tl(run('of', 5, 3450))], ['%10', '10’a böl', tl(run('of', 10, 3450))], ['%20', '5’e böl', tl(run('of', 20, 3450))], ['%25', '4’e böl', tl(run('of', 25, 3450))], ['%50', '2’ye böl', tl(run('of', 50, 3450))]])}
<p>Bir ipucu daha: %X’in Y’si, %Y’nin X’ine eşittir. 50’nin %8’ini bulmak zor geliyorsa 8’in %50’sini düşünün: 4.</p>

<h2 id="kdv">KDV dahil ve KDV hariç hesaplama</h2>
<p>KDV, yani katma değer vergisi, satış fiyatının üstüne eklenen vergidir. Gelir İdaresi Başkanlığı’nın açıklamasına göre 7346 sayılı Cumhurbaşkanı Kararı’ndan bu yana uygulanan oranlar <b>%1, %10 ve %20</b>’dir. Kanuna ekli I sayılı listedeki mal ve hizmetlerde %1, II sayılı listedekilerde %10, diğerlerinde genel oran olan %20 uygulanır. Faturanızda hangi oranın yazdığına bakın; ürün bazında bir liste vermiyoruz.</p>
<p>KDV hariç tutardan KDV dahil fiyata gitmek kolaydır: tutarı 1,20 ile (ya da 1,10, 1,01 ile) çarparsınız. Hesaplayıcıda “Y’ye %X ekle” seçeneği bunu yapar.</p>
<div id="kdv-tbl">{table(['KDV hariç', '%20 KDV tutarı', '%20 ile dahil', '%10 ile dahil', '%1 ile dahil'], kdv_rows)}</div>
<p>Ters yön, yani KDV dahil fiyattan KDV hariç tutarı bulmak, en çok hata yapılan yer. 1.200 TL’den %20 düşerseniz 960 TL bulursunuz, oysa doğrusu 1.000 TL. Sebep basit: KDV, KDV hariç tutarın %20’sidir; dahil fiyatın %20’si değil. Bu yüzden bölme yapılır. Hesaplayıcıda “Y’nin içindeki %X’i çıkar” seçeneğini kullanın.</p>
{table(['KDV dahil (%20)', 'KDV hariç (÷ 1,20)', 'İçindeki KDV'], rem_rows)}
<p>Akılda tutmak için: KDV dahil fiyatın içindeki verginin payı %20’de yaklaşık {pc(20 / 120 * 100)}, %10’da {pc(10 / 110 * 100)}, %1’de {pc(1 / 101 * 100)} kadardır. Yani 550 TL’lik %10 KDV’li bir faturada vergi 50 TL, 101 TL’lik %1 KDV’li bir alışverişte 1 TL’dir.</p>

<h2 id="zam">Zam oranı ve yüzde artış hesaplama</h2>
<p>Formül hep aynı: (yeni − eski) ÷ eski × 100. Önemli olan neyi “eski” sayacağınız. Zam her zaman önceki tutara göre hesaplanır.</p>
<p>Gerçek bir örnek: Çalışma ve Sosyal Güvenlik Bakanlığı’nın tablolarına göre net asgari ücret 2025’te {tl(NET25)}, 2026’da {tl(NET26)}. Fark {tl(NET26 - NET25)}. Bunu eski tutara bölünce zam oranı <b>{pc(ZNET)}</b> çıkar. Brüt tarafta da tablo aynı: {tl(BR25)}’den {tl(BR26)}’ye, yine {pc(ZBR)}.</p>
<p>Maaş zammını enflasyonla karşılaştırmak isteyenler için bir uyarı. TÜİK verisine göre Kasım 2026’da yıllık tüketici enflasyonu (TÜFE) <b>%30,08</b>. Bu, ortalama sepette bir yıl önce 1.000 TL olan harcamanın bugün yaklaşık {tl(run('add', 30.08, 1000))} tuttuğu anlamına gelir. İki oranı birbirinden çıkarmak (27 − 30 = −3) kabaca doğru yönü gösterir ama tam sonuç bölmeyle bulunur: 1,2701 ÷ 1,3008 − 1 = {spc(REEL)}. Yani maaşınız bir yılda %27,01 arttı, fiyatlar da aynı dönemde %30,08 arttıysa alım gücünüz yaklaşık {pc(-REEL)} geriler. Asgari ücret ocakta, enflasyon rakamı kasımda ölçüldüğü için bu iki rakamı aynı dönem saymayın; örnek yalnızca hesabın nasıl yapıldığını gösteriyor.</p>
<h3>Art arda zam yüzdeleri toplanmaz</h3>
<p>1.000 TL’lik bir aidat önce %10, altı ay sonra yine %10 artarsa yıl sonunda 1.200 TL değil {tl(ZZ)} olur. İkinci zam, birinci zamlı tutar üzerinden hesaplanır. Toplam artış %21’dir. Kira, aidat ve abonelik ücretlerinde bu fark yıllar içinde büyür.</p>

<h2 id="indirim">İndirim hesaplama ve “kaç para kazandım?”</h2>
<p>İndirimli fiyat = fiyat × (1 − indirim ÷ 100). 2.499 TL’lik bir ayakkabıya %30 indirim gelirse 2.499 × 0,70 = {tl(run('disc', 30, 2499))} ödersiniz, cebinizde {tl(2499 - run('disc', 30, 2499))} kalır.</p>
<p>Kampanyalarda iki indirim üst üste binebilir: “%20 indirim, sepette ek %10”. Bu toplam %30 etmez. 100 TL önce 80 TL’ye, sonra 80’in %10’u düşülerek 72 TL’ye iner. Toplam indirim {pc(DD)}’dir. Mağaza ilanında “%30’a varan” yazıyorsa genelde bu farkı kendiniz hesaplamanız gerekir.</p>
<p>Bir fiyat önce %50 artıp sonra %50 düşerse de başa dönmez: 100 → 150 → {n(SEQ1)}. Aynı yüzde, farklı tabana uygulandığı için sonuç değişir. “Fiyatı önce şişirip sonra indirim yapmışlar” itirazının matematiği tam olarak budur: önce %25 zam yapılıp sonra %20 indirim uygulanırsa fiyat yerinde sayar (100 → 125 → 100).</p>

<h2 id="puan">Yüzde mi, yüzde puan mı?</h2>
<p>Haberlerde sık karışan bir ayrım. Yüzde puan, iki yüzde arasındaki düz farktır. TÜİK’in Kasım 2026 verisinde yıllık enflasyon %30,08’e çıktı ve bu, bir önceki aya göre <b>0,31 puanlık</b> artış demekti (%29,77’den %30,08’e). Aynı değişimi yüzde olarak ifade ederseniz {pc(PP_REL)}’lik bir artış elde edersiniz, çünkü 0,31 ÷ 29,77 × 100 = {n(PP_REL)}. İkisi de doğru, ama farklı şeyleri anlatır. Faiz, enflasyon ve işsizlik oranı gibi zaten yüzde olan rakamlarda değişimi “puan” ile söylemek daha az yanıltıcıdır.</p>

<h2 id="nasil">Formüller tek yerde</h2>
<ul>
<li>Y’nin %X’i = Y × X ÷ 100</li>
<li>X, Y’nin yüzde kaçı = X ÷ Y × 100</li>
<li>Yüzde değişim = (yeni − eski) ÷ eski × 100 (eksi çıkarsa azalış)</li>
<li>%X indirimli fiyat = Y × (1 − X ÷ 100)</li>
<li>%X eklenmiş tutar (zam, KDV dahil) = Y × (1 + X ÷ 100)</li>
<li>İçindeki %X çıkmış tutar (KDV hariç) = Y ÷ (1 + X ÷ 100)</li>
<li>%X indirimden önceki fiyat = Y ÷ (1 − X ÷ 100)</li>
</ul>
<p>Hesaplayıcıya sayıları Türkçe yazdığınız gibi girebilirsiniz: ondalık için virgül (12,5), binlik için nokta (1.250). “%” ve “TL” işaretlerini yazmanıza gerek yok. Sonuçlar iki ondalığa yuvarlanır; kuruş hesabında bu yeterlidir.</p>
<h3>En sık yapılan hatalar</h3>
<p>Birincisi, KDV dahil fiyattan %20 çıkarmak. İkincisi, değişimi yeni değere bölmek: 80’den 100’e çıkış %25’tir, 100’den 80’e iniş ise %20. Üçüncüsü, art arda gelen zam ya da indirimleri toplamak. Bu üçünden kaçınırsanız günlük hayattaki yüzde hesaplarının neredeyse hepsi doğru çıkar.</p>
'''

FAQ = [
    ("Bir sayının yüzdesi nasıl hesaplanır?",
     "Sayıyı yüzdeyle çarpıp 100’e bölün. 240’ın %15’i: 240 × 15 ÷ 100 = 36. 1.250 TL’nin %20’si: 250 TL."),
    ("Yüzde kaç olduğunu nasıl bulurum?",
     "Parçayı bütüne bölüp 100 ile çarpın. 450, 1.800’ün yüzde kaçı? 450 ÷ 1.800 × 100 = %25. Sınavda 50 sorudan 38 doğru yaptıysanız başarı oranınız %76’dır."),
    ("Yüzde artış nasıl hesaplanır?",
     "Yeni değerden eski değeri çıkarın, eski değere bölün ve 100 ile çarpın. Kira 15.000 TL’den 18.000 TL’ye çıktıysa (18.000 − 15.000) ÷ 15.000 × 100 = %20 zam yapılmıştır."),
    ("Yüzde azalış nasıl hesaplanır?",
     "Aynı formül, sonuç eksi çıkar. Fiyat 80 TL’den 60 TL’ye düştüyse (60 − 80) ÷ 80 × 100 = −%25, yani %25 azalış."),
    ("KDV dahil fiyattan KDV hariç tutar nasıl bulunur?",
     "%20 KDV’de fiyatı 1,20’ye, %10’da 1,10’a, %1’de 1,01’e bölün. 1.200 TL ÷ 1,20 = 1.000 TL; içindeki KDV 200 TL. 1.200’den %20 çıkarmak (960 TL) yanlış sonuç verir."),
    ("2026’da KDV oranları kaç?",
     "Gelir İdaresi Başkanlığı’na göre uygulanan oranlar %1, %10 ve %20’dir (7346 sayılı Cumhurbaşkanı Kararı). Genel oran %20’dir; %1 ve %10, KDV Kanunu’na ekli listelerdeki mal ve hizmetlere uygulanır."),
    ("İndirim nasıl hesaplanır?",
     "Fiyat × (1 − indirim ÷ 100). 2.499 TL’ye %30 indirim: 2.499 × 0,70 = 1.749,30 TL. İndirim tutarı 749,70 TL."),
    ("İndirimli fiyattan eski fiyat nasıl bulunur?",
     "İndirimli fiyatı (1 − indirim ÷ 100)’e bölün. %30 indirimle 840 TL ödediyseniz eski fiyat 840 ÷ 0,70 = 1.200 TL’dir, 1.092 TL değil."),
    ("%20 ve %10 indirim toplam yüzde kaç eder?",
     "%30 değil, %28 eder. 100 TL önce 80 TL’ye, sonra 72 TL’ye iner. İkinci indirim, indirimli fiyat üzerinden hesaplanır."),
    ("2026 asgari ücret zammı yüzde kaç oldu?",
     f"ÇSGB rakamlarına göre net asgari ücret 22.104,67 TL’den 28.075,50 TL’ye çıktı. (28.075,50 − 22.104,67) ÷ 22.104,67 × 100 = {pc(ZNET)}. Brüt ücret 26.005,50 TL’den 33.030 TL’ye çıktı; artış yine {pc(ZBR)}."),
    ("Yüzde ile yüzde puan arasındaki fark nedir?",
     "Yüzde puan iki oranın düz farkıdır. Yıllık enflasyon %29,77’den %30,08’e çıktığında artış 0,31 puandır; yüzde olarak ise yaklaşık %1,04’lük bir artıştır."),
]

src = (f'<p class="note">Kaynaklar ({CHK} tarihinde kontrol edildi): '
       '<a href="https://vergibilinci.gib.gov.tr/assets/pdfs/vergi_bilincini_gelistirme_rehberi.pdf" rel="nofollow">Gelir İdaresi Başkanlığı – Vergi Bilincini Geliştirme Rehberi (KDV oranları %1, %10, %20)</a>; '
       '<a href="https://www.sbb.gov.tr/2026-yili-kasim-ayi-tuketici-ve-uretici-fiyat-gelismeleri-aciklandi/" rel="nofollow">Strateji ve Bütçe Başkanlığı – 2026 Kasım ayı tüketici ve üretici fiyat gelişmeleri (TÜİK verisi)</a>; '
       '<a href="https://csgb.gov.tr/poco-pages/asgari-ucret/" rel="nofollow">ÇSGB – Asgari Ücret (2026)</a>; '
       '<a href="https://csgb.gov.tr/Media/t2qlvwrg/asgari-ücret-net-brüt-işverene-maliyet.pdf" rel="nofollow">ÇSGB – Asgari ücretin net, brüt ve işverene maliyet tablosu (2025)</a>. '
       'Diğer tüm sayılar bu sayfadaki hesaplayıcıyla hesaplandı.</p>')

art = art + '<h2 id="faq" style="margin-top:22px">Sıkça sorulan sorular</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + src

html_engine = '<script>\n' + ENG + RENDER + 'build(spec);\n})();\n</script>'
out = build(P, 'Yüzde Hesaplama 2026 – Yüzde Kaç, Zam Oranı, İndirim ve KDV Hesabı',
            'Yüzde hesaplama: bir sayının yüzdesi, yüzde kaç, yüzde artış ve azalış, zam oranı, indirimli fiyat, KDV dahil ve hariç (%1, %10, %20). Örneklerle.',
            art, FAQ)
s = open(out, encoding='utf-8').read()
s = re.sub(r'<section class="card help">.*?</section>\n', '', s, count=1, flags=re.S)
s = s.replace('<section class="panel" data-calc="percent">', '<section class="app"></section><section class="panel" data-calc-local="percent" id="form-wrap">', 1)
s = s.replace('<script src="/g.js"></script>', '<script src="/g.js"></script>' + html_engine, 1)
s = re.sub(r'<script>/\*hl:dc\*/.*?</script>', '', s, count=1, flags=re.S)
s = s.replace('<p class="sub">Ne hesaplamak istediğinizi seçin ve iki sayı girin.</p>',
              '<p class="sub">Yüzde kaç, zam oranı, indirim, KDV dahil ve hariç: hesap türünü seçin, iki sayı girin.</p>', 1)
assert 'data-calc-local' in s and s.count('card help') == 1 and 'hl:dc' not in s and 'build(spec)' in s
open(out, 'w', encoding='utf-8').write(s)
add_top(out, [('Hazırlayan', 'Hong Life Hesaplayıcılar'), ('Kontrol', CHK), ('Kaynaklar', 'GİB, TÜİK, ÇSGB')],
        [('form-wrap', 'Hesaplayıcı'), ('ornekler', 'Örnek hesaplar'), ('kafadan', 'Kafadan yüzde'), ('kdv', 'KDV dahil / hariç'),
         ('zam', 'Zam oranı'), ('indirim', 'İndirim'), ('puan', 'Yüzde ve yüzde puan'), ('nasil', 'Formüller'), ('faq', 'Sıkça sorulan sorular')],
        'Bu sayfada', views=('#kdv-tbl', 'tr'))
t = open(out, encoding='utf-8').read(); t = t.replace('<section class="app"></section>', '', 1); open(out, 'w', encoding='utf-8').write(t)
print(out)
