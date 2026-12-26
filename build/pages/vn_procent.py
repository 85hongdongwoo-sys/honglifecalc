import sys,re; sys.path.insert(0,'/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P='/vn/percentage-calculator.html'
CHK='6/12/2026'
S='/tmp/hl_orig'+P
orig=open(S,encoding='utf-8').read()
form0=re.search(r'<form class="card" id="form".*?</form>',orig,re.S).group(0)
form=(form0.replace('value="59.90"','value="1.250.000"').replace('value="25" style','value="30" style')
      .replace('</form>','<div class="pr"><h3>Thuế GTGT (VAT): chưa thuế ↔ có thuế</h3><div class="row2"><span>Số tiền</span><input id="a5" inputmode="decimal" value="1.000.000"><span>VAT %</span><input id="b5" inputmode="decimal" value="8" style="max-width:90px"></div><small class="f">Thuế suất ở Việt Nam: 10%, 5% hoặc 0%. Nhiều hàng hóa, dịch vụ 10% được giảm còn 8% đến hết 31/12/2026.</small></div></form>'))
calc='''function calc(){const r=[],M=x=>F(Math.round(+(x*100).toPrecision(12))/100),Q=s=>{const t=String(s).trim().replace(/[\\s\\u00a0\\u202f]/g,'');return P(/^-?\\d{1,3}(\\.\\d{3})+(,\\d*)?$/.test(t)?t.replace(/\\./g,''):t)};
  const a1=Q($('a1').value),b1=Q($('b1').value);if(isFinite(a1)&&isFinite(b1))r.push([F(a1)+'% '+L.of+' '+F(b1),F(b1*a1/100),'t']);
  const a2=Q($('a2').value),b2=Q($('b2').value);if(isFinite(a2)&&isFinite(b2)&&b2)r.push([F(a2)+' / '+F(b2),F(a2/b2*100)+'%','t']);
  const a3=Q($('a3').value),b3=Q($('b3').value);if(isFinite(a3)&&isFinite(b3)&&a3){const c=(b3-a3)/Math.abs(a3)*100;r.push([F(a3)+' → '+F(b3),(c>0?'+':'')+F(c)+'% ('+(c>=0?L.up:L.down)+')','t'])}
  const a4=Q($('a4').value),b4=Q($('b4').value);if(isFinite(a4)&&isFinite(b4)){r.push([L.final,M(a4*(1-b4/100)),'t']);r.push([L.saved,M(a4*b4/100)])}
  const a5=Q(($('a5')||{}).value),b5=Q(($('b5')||{}).value);if(isFinite(a5)&&isFinite(b5)&&b5>-100){r.push(['Chưa thuế '+F(a5)+' + VAT '+F(b5)+'% = có thuế',M(a5*(1+b5/100)),'t']);r.push(['Tiền VAT cộng thêm',M(a5*b5/100)]);r.push(['Có thuế '+F(a5)+' → chưa thuế',M(a5/(1+b5/100))]);r.push(['VAT nằm trong giá có thuế',M(a5-a5/(1+b5/100))])}
  return big(L.res,r.length?r[0][1]:'—',r.length?r[0][0]:'')+kv(r)}'''
def f(x,d=2):
    x=round(x+1e-9,d); s=f"{x:,.{d}f}".replace(',','X').replace('.',',').replace('X','.')
    return s[:-3] if s.endswith(',00') else s
EX=[('15% của 200.000 đ là bao nhiêu?','200.000 × 15 : 100',f(200000*15/100)+' đ'),
('45 là bao nhiêu phần trăm của 180?','45 : 180 × 100',f(45/180*100)+'%'),
('Lương tăng từ 8.000.000 đ lên 9.200.000 đ – tăng bao nhiêu %?','(9.200.000 − 8.000.000) : 8.000.000 × 100','+'+f((9200000-8000000)/8000000*100)+'%'),
('Áo giá 1.250.000 đ giảm 30%','1.250.000 × (1 − 0,30)',f(1250000*0.7)+' đ'),
('1.000.000 đ chưa thuế + VAT 8%','1.000.000 × 1,08',f(1000000*1.08)+' đ'),
('1.100.000 đ đã có VAT 10% – giá chưa thuế?','1.100.000 : 1,10',f(1100000/1.1)+' đ'),
('540.000 đ đã có VAT 8% – trong đó VAT là bao nhiêu?','540.000 − 540.000 : 1,08',f(540000-540000/1.08)+' đ'),
('Giảm 20% rồi giảm thêm 10% – tổng giảm bao nhiêu?','1 − 0,8 × 0,9',f((1-0.8*0.9)*100)+'%')]
for e in EX: print(e)
FAQ=[
("Cách tính phần trăm của một số?","Lấy số đó nhân với số phần trăm rồi chia 100. Ví dụ: 15% của 200.000 đ = 200.000 × 15 : 100 = 30.000 đ. Cách nhanh: 15% = 0,15, nên 200.000 × 0,15 = 30.000."),
("Cách tính A chiếm bao nhiêu phần trăm của B?","Lấy A chia B rồi nhân 100. Ví dụ: 45 trên 180 = 45 : 180 × 100 = 25%."),
("Cách tính phần trăm tăng giảm?","Lấy số mới trừ số cũ, chia cho số cũ, rồi nhân 100. Lương từ 8.000.000 đ lên 9.200.000 đ: 1.200.000 : 8.000.000 × 100 = tăng 15%. Kết quả âm nghĩa là giảm."),
("Cách tính giá sau khi giảm giá?","Giá sau giảm = giá gốc × (1 − % giảm : 100). Áo 1.250.000 đ giảm 30%: 1.250.000 × 0,7 = 875.000 đ, bạn tiết kiệm 375.000 đ."),
("Thuế GTGT (VAT) hiện nay là bao nhiêu?","Luật Thuế GTGT số 48/2024/QH15 (hiệu lực từ 1/7/2025) có ba mức: 0% (chủ yếu hàng xuất khẩu), 5% (ví dụ nước sạch, phân bón) và 10% (mức chung). Theo Nghị quyết 204/2025/QH15, nhiều hàng hóa, dịch vụ đang chịu 10% được giảm 2%, tức còn 8%, từ 1/7/2025 đến hết 31/12/2026. Không được giảm: viễn thông, tài chính, ngân hàng, chứng khoán, bảo hiểm, bất động sản, sản phẩm kim loại, khai khoáng (trừ than) và hàng chịu thuế tiêu thụ đặc biệt (trừ xăng)."),
("Cách tính giá chưa thuế từ giá đã có VAT?","Chia giá đã có thuế cho 1,08 (VAT 8%) hoặc 1,1 (VAT 10%). 1.100.000 đ đã có VAT 10% → 1.000.000 đ chưa thuế, VAT là 100.000 đ. Đừng lấy 1.100.000 trừ 10% (ra 990.000 đ) – cách đó sai."),
("Tăng 20% rồi giảm 20% có về số cũ không?","Không: 100 → 120 → 96. Lần giảm tính trên số lớn hơn (120), nên còn thiếu 4%."),
("Phần trăm và điểm phần trăm khác nhau thế nào?","Lãi suất từ 5% lên 6% là tăng <b>1 điểm phần trăm</b>, nhưng so với mức cũ là tăng 20% (1 : 5 × 100).")]
art='''<h2 id="vidu">Ví dụ có kết quả</h2>
<div id="examples">'''+table(['Câu hỏi','Cách tính','Kết quả'],[list(e) for e in EX])+'''</div>
<p class="note">Tính bằng công thức của chính máy tính này, làm tròn 2 chữ số thập phân.</p>
<h2 id="vat">Thuế GTGT (VAT) ở Việt Nam</h2>
<p><b>Thuế GTGT</b> (thuế giá trị gia tăng, hay VAT) là thuế nằm trong giá bạn trả. <b>Giá chưa thuế</b> là giá trước khi cộng VAT; <b>giá có thuế</b> là số tiền ghi trên hóa đơn mà bạn thanh toán.</p>
'''+table(['Thuế suất','Áp dụng cho (ví dụ)','Chưa thuế → có thuế','Có thuế → chưa thuế'],[
['10%','Mức chung cho hàng hóa, dịch vụ không thuộc nhóm 0% hoặc 5%','× 1,1',': 1,1'],
['8%','Hàng hóa, dịch vụ 10% được giảm 2% theo Nghị quyết 204/2025/QH15, từ 1/7/2025 đến hết 31/12/2026 (trừ các nhóm bị loại trừ)','× 1,08',': 1,08'],
['5%','Ví dụ: nước sạch cho sản xuất và sinh hoạt (trừ nước đóng chai), phân bón','× 1,05',': 1,05'],
['0%','Chủ yếu hàng hóa, dịch vụ xuất khẩu','× 1',': 1']])+'''
<p class="note">Nhóm <b>không</b> được giảm xuống 8%: viễn thông, tài chính, ngân hàng, chứng khoán, bảo hiểm, kinh doanh bất động sản, sản phẩm kim loại, sản phẩm khai khoáng (trừ than) và hàng chịu thuế tiêu thụ đặc biệt (trừ xăng). Danh mục chi tiết nằm trong nghị định hướng dẫn của Chính phủ.</p>
<h2 id="cach">Cách tính phần trăm – từng bước</h2>
<p><b>Ví dụ trước:</b> 15% của 200.000 là bao nhiêu? 15% nghĩa là 15 phần trong 100 phần, tức 0,15. Vậy 200.000 × 0,15 = <b>30.000</b>.</p>
<ul><li><b>A% của B</b> = B × A : 100.</li>
<li><b>A chiếm bao nhiêu % của B</b> = A : B × 100.</li>
<li><b>Tìm số ban đầu</b> = phần : % × 100. Ví dụ: 30.000 là 15% của 30.000 : 15 × 100 = 200.000.</li>
<li><b>% tăng giảm</b> = (mới − cũ) : cũ × 100.</li>
<li><b>Giá sau giảm</b> = giá × (1 − % giảm : 100).</li>
<li><b>Giá có VAT</b> = giá chưa thuế × (1 + VAT : 100). <b>Giá chưa thuế</b> = giá có VAT : (1 + VAT : 100).</li></ul>
<h3>Lỗi hay gặp</h3>
<ul><li><b>Trừ thẳng % VAT từ giá đã có thuế.</b> VAT tính trên giá chưa thuế, nên phải <b>chia</b> cho 1,08 hoặc 1,1.</li>
<li><b>Cộng dồn các mức giảm.</b> Giảm 20% rồi thêm 10% không phải 30% mà là 28% (0,8 × 0,9 = 0,72).</li>
<li><b>Nhầm % và điểm %.</b> Từ 5% lên 6% là +1 điểm phần trăm, nhưng là tăng 20%.</li>
<li><b>Dấu chấm và dấu phẩy.</b> Bạn có thể gõ 1.250.000 (dấu chấm ngăn hàng nghìn). Số thập phân dùng dấu phẩy: 12,5.</li></ul>
<h2 id="faq" style="margin-top:22px">Câu hỏi thường gặp</h2>'''+''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in FAQ)+'''
<p class="note">Nguồn (kiểm tra ngày '''+CHK+'''): <a href="https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/02/12-vbhn-vpqh.pdf" rel="nofollow">Luật Thuế GTGT số 48/2024/QH15 – văn bản hợp nhất, Điều 9 (chinhphu.vn)</a>; <a href="https://hcc.nghean.gov.vn/tin-tong-hop/toan-van-nghi-quyet-so-204-2025-qh15-ve-giam-thue-gia-tri-gia-tang-2308.html" rel="nofollow">Toàn văn Nghị quyết 204/2025/QH15 về giảm thuế GTGT (hcc.nghean.gov.vn)</a>. Ví dụ tính bằng chính máy tính này.</p>'''
out=build(P,'Tính phần trăm online – % của số, % tăng giảm, giảm giá, VAT 8% và 10%',
 'Tính phần trăm nhanh: A% của B, A chiếm bao nhiêu %, % tăng giảm, giá sau giảm và thuế GTGT (VAT 10%, 8% đến hết 2026, 5%). Có ví dụ bằng đồng.',
 art,FAQ,form=form,calc=calc)
add_top(out,[('Thực hiện','Máy tính Hong Life'),('Kiểm tra',CHK),('Nguồn','Luật Thuế GTGT, NQ 204/2025/QH15')],
 [('form','Máy tính'),('vidu','Ví dụ'),('vat','Thuế GTGT (VAT)'),('cach','Từng bước'),('faq','Câu hỏi thường gặp')],'Trong trang này')
print(out)
