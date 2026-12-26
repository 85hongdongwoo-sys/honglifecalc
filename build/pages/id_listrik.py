import sys; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, faq_html, add_top
P='/id/kalkulator-biaya-listrik.html'
CHK='3 Desember 2026'
T=1444.70

form='''<form class="card" id="form" onsubmit="return false"><h2>Data Anda</h2><label class="f"><span>Daya alat (watt)</span><input id="w" inputmode="decimal" value="1.000"><small>Lihat label di belakang alat, misalnya «220V 350W».</small></label><label class="f"><span>Jam pemakaian per hari</span><input id="h" inputmode="decimal" value="3"></label><label class="f"><span>Golongan listrik rumah</span><select id="gol"><option value="1352">R-1 900 VA (nonsubsidi) – Rp1.352</option><option value="1444.70" selected>R-1 1.300 VA / 2.200 VA – Rp1.444,70</option><option value="1699.53">R-2 3.500–5.500 VA / R-3 6.600 VA+ – Rp1.699,53</option><option value="605">R-1 900 VA subsidi (prabayar) – Rp605</option><option value="415">R-1 450 VA subsidi (prabayar) – Rp415</option><option value="c">Lainnya (isi tarif sendiri)</option></select></label><label class="f"><span>Tarif per kWh (Rp)</span><input id="kp" inputmode="decimal" value="1.444,70"><small>Terisi otomatis dari golongan. Tarif Oktober–Desember 2026.</small></label><label class="f"><span>Jumlah hari</span><input id="d" inputmode="decimal" value="30"></label><label class="f"><span>Pajak penerangan / PBJT daerah (%)</span><input id="pj" inputmode="decimal" value="0"><small>Opsional. Besarnya ditetapkan perda masing-masing, paling tinggi 10%.</small></label></form>'''

calc='''function calc(){const g=$('gol');if(g&&g.dataset.v!==g.value){if(g.dataset.v!==undefined&&g.value!=='c')$('kp').value=nn(+g.value,2);g.dataset.v=g.value}
 const w=Math.max(0,num('w')),h=Math.max(0,num('h')),d=Math.max(1,num('d')),tp=Math.max(0,num('kp')),tx=Math.max(0,num('pj'))/100;
 const k=w/1000*h*d,m=k*tp,mt=m*(1+tx);
 return big(O.m,mf2(mt),nn(k,1)+' kWh · '+nn(d,0)+' hari')+kv([['Energi per hari',nn(w/1000*h,2)+' kWh'],[O.day,mf2(mt/d)],['Biaya pemakaian (tanpa pajak)',mf2(m)],['Pajak daerah '+nn(tx*100,1)+'%',mf2(m*tx)],[O.y,mf(mt*365/d),'t']])+'<p class="note">Rumus: watt ÷ 1.000 × jam × hari × tarif. Tagihan pascabayar bisa terkena rekening minimum.</p>'}'''

rp=lambda x:'Rp'+f"{round(x):,}".replace(',','.')
def cost(w,h,d=30,t=T): return w/1000*h*d*t
ex=[('Kipas angin (contoh 50 W)',50,8),('Televisi (contoh 100 W)',100,5),('Setrika (contoh 350 W)',350,1),('AC ½ PK (contoh 400 W)',400,8),('Pompa air (contoh 250 W)',250,2),('Alat 1.000 W',1000,3)]
rows=[[a,f'{w:,} W'.replace(',','.'),f'{h} jam',f"{w/1000*h*30:.1f}".replace('.',','),rp(cost(w,h)),rp(cost(w,h,t=1699.53))] for a,w,h in ex]
print(rows)
dflt=cost(1000,3)
rm=lambda kva,t:40*kva*t

fig=[['R-1/TR 900 VA (rumah tangga mampu)','Rp1.352 per kWh','Ada rekening minimum.'],
     ['R-1/TR 1.300 VA dan 2.200 VA','Rp1.444,70 per kWh','Sama untuk pascabayar dan prabayar (token).'],
     ['R-2/TR 3.500–5.500 VA dan R-3/TR 6.600 VA ke atas','Rp1.699,53 per kWh','Sama untuk pascabayar dan prabayar.'],
     ['R-1 900 VA subsidi','Prabayar Rp605 per kWh','Pascabayar: biaya beban Rp20.000/kVA + Rp275–495 per kWh bertingkat.'],
     ['R-1 450 VA subsidi','Prabayar Rp415 per kWh','Pascabayar: biaya beban Rp11.000/kVA + Rp169–495 per kWh bertingkat.'],
     ['Rekening minimum (pascabayar)','40 jam nyala × kVA × tarif','Contoh 1.300 VA: '+rp(rm(1.3,T))+' per bulan, walau pemakaian lebih kecil.'],
     ['Pajak daerah (PBJT tenaga listrik)','paling tinggi 10%','Tarif pastinya diatur perda kabupaten/kota.']]

FAQ=[
("Berapa tarif listrik per kWh Desember 2026?","Pemerintah menetapkan tarif Triwulan IV 2026 (Oktober–Desember) tetap. Untuk rumah tangga: Rp1.352 (900 VA nonsubsidi), Rp1.444,70 (1.300 dan 2.200 VA), dan Rp1.699,53 (3.500 VA ke atas)."),
("Bagaimana cara menghitung biaya listrik alat elektronik?",f"Kalikan daya (watt) dengan jam pemakaian, bagi 1.000, lalu kalikan tarif. Contoh: alat 1.000 W dipakai 3 jam sehari = 3 kWh per hari. Sebulan 90 kWh × Rp1.444,70 = <b>{rp(dflt)}</b>."),
("Berapa biaya listrik AC per bulan?",f"Contoh AC 400 W dipakai 8 jam sehari: 3,2 kWh per hari, 96 kWh sebulan. Di golongan 1.300 VA biayanya sekitar {rp(cost(400,8))} sebulan. Daya AC sebenarnya bisa berbeda, lihat label pada unit luar atau buku petunjuk."),
("Apakah tarif token sama dengan pascabayar?","Untuk 900 VA nonsubsidi ke atas, tarif per kWh-nya sama. Bedanya ada pada golongan subsidi 450 VA dan 900 VA: prabayar memakai tarif rata Rp415 dan Rp605 per kWh, sedangkan pascabayar memakai biaya beban dan tarif bertingkat."),
("Apa itu rekening minimum?",f"Pelanggan pascabayar membayar paling sedikit 40 jam nyala × daya tersambung (kVA) × tarif. Untuk 1.300 VA itu {rp(rm(1.3,T))}, untuk 2.200 VA {rp(rm(2.2,T))} per bulan. Kalau pemakaian Anda lebih kecil, yang ditagih tetap rekening minimum."),
("1 kWh itu berapa watt?","1 kWh = 1.000 watt dipakai selama 1 jam. Lampu 10 W butuh 100 jam untuk memakai 1 kWh, sedangkan setrika 350 W hanya sekitar 3 jam."),
]

art=f'''<h2 id="figures">Tarif listrik PLN rumah tangga (Oktober–Desember 2026)</h2>
'''+table(['Golongan','Tarif','Keterangan'],fig)+f'''
<p class="note">Tarif Januari–Maret 2027 belum diumumkan saat halaman ini diperiksa ({CHK}).</p>
<h2 id="ex">Contoh biaya listrik per bulan (30 hari)</h2>
<div id="examples">'''+table(['Alat','Daya','Pemakaian per hari','kWh per bulan','Biaya (1.300/2.200 VA)','Biaya (3.500 VA ke atas)'],rows)+f'''</div>
<ul><li><b>Kipas 50 W, 8 jam sehari</b>: 12 kWh sebulan, hanya sekitar {rp(cost(50,8))}.</li>
<li><b>AC 400 W, 8 jam sehari</b>: 96 kWh sebulan, sekitar {rp(cost(400,8))}. AC biasanya alat paling boros di rumah.</li>
<li><b>Alat 1.000 W, 3 jam sehari</b>: 90 kWh sebulan, sekitar {rp(dflt)}.</li></ul>
<p class="note">Daya alat di tabel hanya contoh. Biaya belum termasuk pajak daerah. Dihitung dengan rumus kalkulator ini.</p>
<h2 id="how">Cara menghitung, mudah</h2>
<p>Contoh: setrika 350 W dipakai 1 jam setiap hari selama 30 hari, golongan 1.300 VA.</p>
<ul><li>Energi per hari: 350 ÷ 1.000 × 1 = <b>0,35 kWh</b>.</li>
<li>Energi sebulan: 0,35 × 30 = <b>10,5 kWh</b>.</li>
<li>Biaya: 10,5 × Rp1.444,70 = <b>{rp(cost(350,1))}</b>.</li></ul>
<p><b>Watt</b> adalah besar daya yang dipakai alat. <b>kWh</b> (kilowatt-jam) adalah satuan energi yang ditagih PLN. <b>VA</b> adalah batas daya yang tersambung ke rumah Anda, misalnya 1.300 VA.</p>
<h2 id="tips">Tips hemat dan kesalahan umum</h2>
<ul><li><b>Watt di label adalah daya maksimum.</b> Kulkas dan AC inverter tidak menyala penuh terus, jadi biaya nyatanya bisa lebih kecil.</li>
<li><b>Cabut alat yang standby</b> seperti TV dan dispenser bila tidak dipakai lama.</li>
<li><b>Pilih golongan yang benar</b> di kalkulator. Lihat di tagihan atau struk token Anda.</li>
<li><b>Ingat pajak daerah.</b> Kalau daerah Anda memungut PBJT tenaga listrik, isi persennya di kalkulator.</li></ul>
'''+faq_html(FAQ,'Pertanyaan yang sering ditanyakan').replace('<h2 style="margin-top:22px">','<h2 id="faq" style="margin-top:22px">',1)+f'''
<p class="note">Sumber (diperiksa {CHK}): <a href="https://www.pln.co.id/tarif-listrik-triwulan-iv-2026-tetap" rel="nofollow">PLN – Tarif listrik Triwulan IV 2026 tetap</a>; <a href="https://jdih.esdm.go.id/common/dokumen-external/Permen%20ESDM%20Nomor%207%20Tahun%202024.pdf" rel="nofollow">Peraturan Menteri ESDM Nomor 7 Tahun 2024 (tarif tenaga listrik, rekening minimum)</a>; <a href="https://djpk.kemenkeu.go.id/wp-content/uploads/2022/01/Salinan-UU-Nomor-1-Tahun-2022.pdf" rel="nofollow">UU Nomor 1 Tahun 2022, Pasal 58 (PBJT tenaga listrik)</a>. Hasil kalkulator adalah perkiraan.</p>'''

out=build(P,'Kalkulator Biaya Listrik 2026 – Tarif PLN per kWh & Biaya Alat',
 'Hitung biaya listrik alat elektronik per hari, bulan dan tahun dengan tarif PLN Oktober–Desember 2026: Rp1.352, Rp1.444,70, Rp1.699,53 per kWh. Contoh AC, kipas, setrika.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Oleh','Hong Life Calculators'),('Diperiksa',CHK),('Sumber','PLN, Kementerian ESDM')],
 [('form','Kalkulator'),('figures','Tarif PLN'),('ex','Contoh biaya'),('how','Cara menghitung'),('tips','Tips hemat'),('faq','Tanya jawab')],'Di halaman ini',('#examples','id'))
print(out)
