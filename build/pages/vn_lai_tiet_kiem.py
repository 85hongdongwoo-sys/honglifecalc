"""VN savings interest calculator (2026-12-08). Formula = page's own calc: each period's interest = round(balance x rate x months / 12),
rolled over c times (principal + interest). Calc fixes: term typed as "1.5"/"1,5" was read as 15 (num() strips separators) -> term now
parsed as a number and rounded to whole months; rollover count capped at 100; adds average interest per month, a per-period table when
rolled over, a 365-day estimate, and a note when a < 6-month rate is above the SBV cap (4.75 %/year).
Figures checked 8 Dec 2026: SBV Decision 2411/QĐ-NHNN (caps 0.5 % / 4.75 %), Circular 14/2017 (365-day basis), Circular 48/2018
(depositors, rollover), Circular 04/2022 (early withdrawal), DIV: 350 million VND limit from 13/7/2026 (Circular 05/2026/TT-NHNN),
PIT Law 109/2025/QH15 (effective 1/7/2026; deposit interest exempt). Bank posted rates were NOT verified on official bank pages -> not used."""
import sys, json; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/vn/lai-tiet-kiem.html'
CHK = '08/12/2026'

calc = r'''function calc(){
  const P=num('p'),r=rate('r')/100,t=Math.round(rate('t')),c=Math.min(100,Math.max(1,Math.floor(num('c'))));
  if(P<=0||t<=0)return big('Tiền lãi',d(0),'Nhập số tiền gửi và kỳ hạn');
  let b=P;const per=[];for(let i=0;i<c;i++){const L=Math.round(b*r*t/12);per.push([i+1,b,L,b+L]);b+=L}
  const notes=[];
  if(t<6&&r*100>4.75)notes.push('Kỳ hạn dưới 6 tháng: theo Quyết định 2411/QĐ-NHNN, ngân hàng thương mại chỉ được trả tối đa 4,75%/năm. Hãy kiểm tra lại lãi suất bạn nhập.');
  if(c>1)notes.push('Giả định lãi suất giữ nguyên ở mọi kỳ. Thực tế khi tái tục, ngân hàng áp lãi suất đang niêm yết tại ngày đáo hạn.');
  notes.push('Lãi tiền gửi tại tổ chức tín dụng của cá nhân được miễn thuế TNCN (Luật Thuế TNCN 2025).');
  let tb='';if(c>1)tb='<div class="tw" style="overflow-x:auto;margin-top:10px"><table class="tbl"><thead><tr><th>Kỳ</th><th>Gốc đầu kỳ</th><th>Lãi kỳ này</th><th>Cuối kỳ</th></tr></thead><tbody>'+per.slice(0,24).map(x=>'<tr><td>'+x[0]+'</td><td>'+d(x[1])+'</td><td>'+d(x[2])+'</td><td>'+d(x[3])+'</td></tr>').join('')+'</tbody></table></div>';
  return big('Tiền lãi',d(b-P),'Tổng nhận '+d(b))+kv([['Tiền gốc',d(P)],['Lãi một kỳ đầu ('+t+' tháng)',d(per[0][2])],['Lãi bình quân mỗi tháng',d((b-P)/(t*c))],['Ước tính kỳ đầu theo số ngày (≈ '+Math.round(t*365/12)+' ngày ÷ 365)',d(P*r*Math.round(t*365/12)/365)],['Tổng lãi sau '+c+' kỳ ('+(t*c)+' tháng)',d(b-P),'pos'],['Tổng nhận',d(b),'t']])+tb+notes.map(x=>'<p class="note">'+x+'</p>').join('')}'''


def run(P_, r, t, c=1):
    b = P_
    for _ in range(c):
        b += int(b * r / 100 * t / 12 + 0.5)
    return b - P_, b


def vnd(x):
    return f'{round(x):,}'.replace(',', '.') + ' ₫'


def pct(x):
    return (f'{x:g}').replace('.', ',') + '%'


EX = [('Gửi ngắn 1 tháng', 300e6, 4, 1, 1), ('Kỳ 3 tháng, lãi bằng trần', 200e6, 4.75, 3, 1), ('Kỳ 6 tháng', 50e6, 4.5, 6, 1),
      ('Kỳ 12 tháng', 100e6, 5.5, 12, 1), ('Khoản lớn 12 tháng', 500e6, 6, 12, 1), ('Kỳ 24 tháng, lãi cuối kỳ', 1e9, 6.2, 24, 1),
      ('Kỳ 3 tháng, tái tục 4 lần (1 năm)', 100e6, 4.75, 3, 4), ('Kỳ 12 tháng, tái tục 3 lần (3 năm)', 100e6, 5.5, 12, 3)]
rows = []
for lab, p, r, t, c in EX:
    i, b = run(p, r, t, c)
    rows.append([lab, vnd(p), pct(r), f'{t} tháng × {c}', vnd(i), vnd(b)])
EXT = table(['Tình huống', 'Tiền gửi', 'Lãi suất/năm', 'Kỳ hạn × số kỳ', 'Tiền lãi', 'Tổng nhận'], rows)

AMT = table(['Tiền gửi', 'Lãi kỳ 6 tháng (4,5%/năm)', 'Lãi kỳ 12 tháng (5,5%/năm)'],
            [[lab, vnd(run(a, 4.5, 6)[0]), vnd(run(a, 5.5, 12)[0])] for lab, a in
             (('50 triệu', 50e6), ('100 triệu', 100e6), ('200 triệu', 200e6), ('500 triệu', 500e6), ('1 tỷ', 1e9))])

i24, _ = run(100e6, 6, 24)
i12x2, _ = run(100e6, 5.5, 12, 2)
assert (i24, i12x2) == (12_000_000, 11_302_500)

CAP = table(['Loại tiền gửi bằng VND', 'Lãi suất tối đa', 'Căn cứ'], [
    ['Không kỳ hạn và kỳ hạn dưới 1 tháng', '0,5%/năm', 'Quyết định 2411/QĐ-NHNN'],
    ['Kỳ hạn từ 1 tháng đến dưới 6 tháng', '4,75%/năm', 'Quyết định 2411/QĐ-NHNN'],
    ['Như trên, tại quỹ tín dụng nhân dân, tổ chức tài chính vi mô', '5,25%/năm', 'Quyết định 2411/QĐ-NHNN'],
    ['Kỳ hạn từ 6 tháng trở lên', 'Ngân hàng tự quyết theo cung cầu vốn', 'Quyết định 2411/QĐ-NHNN'],
    ['Hạn mức bảo hiểm tiền gửi (gốc + lãi, 1 người, 1 ngân hàng)', '350.000.000 ₫ (từ 13/7/2026)', 'Thông tư 05/2026/TT-NHNN'],
    ['Thuế TNCN trên lãi tiền gửi của cá nhân', 'Miễn thuế', 'Luật Thuế TNCN số 109/2025/QH15'],
])

art = f'''<h2 id="cach-tinh">Gửi 100 triệu thì được bao nhiêu tiền lãi?</h2>
<p>Gửi 100 triệu đồng kỳ hạn 12 tháng với lãi suất 5,5%/năm, đến ngày đáo hạn bạn nhận <b>5.500.000 ₫</b> tiền lãi, tổng cộng 105.500.000 ₫. Cùng số tiền đó mà gửi kỳ 6 tháng lãi 4,5%/năm thì chỉ được 2.250.000 ₫, vì tiền chỉ nằm trong ngân hàng nửa năm và lãi suất cũng thấp hơn.</p>
<p>Cách tính ở máy tính trên rất gọn: lấy tiền gốc nhân lãi suất năm, nhân số tháng, rồi chia 12. Lãi suất ngân hàng niêm yết luôn là lãi suất <i>theo năm</i>, kể cả khi bạn chỉ gửi 1 tháng. Nhiều người nhìn thấy “4,75%” ở kỳ 3 tháng và nghĩ là được 4,75% sau 3 tháng. Không phải vậy: 3 tháng chỉ được một phần tư con số đó.</p>
<p><b>Tiền lãi = Tiền gốc × Lãi suất năm × Số tháng ÷ 12</b></p>
<p>Ví dụ 200 triệu, kỳ 3 tháng, 4,75%/năm: 200.000.000 × 4,75% × 3 ÷ 12 = 2.375.000 ₫.</p>

<h2 id="vi-du">Bảng ví dụ theo các số tiền hay gửi</h2>
<p>Các con số dưới đây tính bằng đúng công thức của máy tính. Lãi suất trong bảng là mức giả định để minh họa, không phải biểu lãi suất của một ngân hàng cụ thể. Biểu lãi suất thay đổi liên tục, nên trước khi gửi bạn nên xem bảng niêm yết tại quầy hoặc trên ứng dụng của ngân hàng rồi nhập con số đó vào ô “Lãi suất”.</p>
<div id="examples">{EXT}</div>
<p>Hai dòng cuối là gửi xong đến hạn thì để ngân hàng tự động tái tục cả gốc lẫn lãi. 100 triệu gửi kỳ 12 tháng lãi 5,5% và để tái tục ba năm liền thì cuối năm thứ ba bạn có 117.424.138 ₫, tức 17,4 triệu tiền lãi. Nếu mỗi năm đều rút lãi ra tiêu, ba năm chỉ được 16,5 triệu. Khoảng 924 nghìn chênh lệch chính là “lãi của lãi”.</p>
<p>Nếu bạn chỉ muốn so nhanh theo số tiền, bảng dưới đây giữ nguyên hai mức lãi suất giả định và chỉ đổi số tiền gửi. Tiền lãi tăng đúng theo tỷ lệ: gấp đôi tiền gửi thì gấp đôi tiền lãi.</p>
<div id="theo-so-tien">{AMT}</div>

<h2 id="nam-gioi-han">Trần lãi suất của Ngân hàng Nhà nước</h2>
<p>Ở Việt Nam, không phải ngân hàng muốn trả bao nhiêu cũng được. Ngân hàng Nhà nước đặt mức tối đa cho tiền gửi ngắn hạn bằng đồng Việt Nam. Theo Quyết định 2411/QĐ-NHNN (hiệu lực từ 20/11/2024, đến ngày kiểm tra {CHK} vẫn là mức đang áp dụng), tiền gửi không kỳ hạn và kỳ hạn dưới 1 tháng tối đa 0,5%/năm, còn kỳ hạn từ 1 đến dưới 6 tháng tối đa <b>4,75%/năm</b>. Từ 6 tháng trở lên thì ngân hàng tự đặt.</p>
{CAP}
<p>Hệ quả thực tế: nếu bạn thấy quảng cáo kỳ 3 tháng trả 6% tại một ngân hàng thương mại, nên hỏi lại cho kỹ. Thường đó là lãi suất của kỳ dài hơn, hoặc là chương trình cộng thêm quà tặng chứ không phải lãi suất. Máy tính ở trên sẽ nhắc bạn khi kỳ hạn dưới 6 tháng mà lãi suất nhập vào cao hơn 4,75%.</p>

<h2 id="theo-ngay">Vì sao ngân hàng trả lệch vài nghìn đồng?</h2>
<p>Máy tính chia đều theo tháng. Ngân hàng thì tính theo ngày. Từ 01/01/2018, Thông tư 14/2017/TT-NHNN bắt buộc mọi tổ chức tín dụng tính lãi theo số dư thực tế, số ngày tiền nằm trong tài khoản, và một năm là 365 ngày. Trước đó nhiều ngân hàng dùng năm 360 ngày.</p>
<p>Kỳ 3 tháng có thể dài 89, 90, 91 hoặc 92 ngày tùy tháng bạn gửi. Với 100 triệu ở mức 4,75%/năm, kỳ 92 ngày cho 1.197.260 ₫, kỳ 90 ngày cho 1.171.233 ₫, còn cách chia đều theo tháng cho 1.187.500 ₫. Lệch nhau chừng hai mươi nghìn đồng. Với kỳ 12 tháng tròn 365 ngày thì hai cách cho cùng một kết quả.</p>
<p>Vì vậy máy tính có thêm một dòng “ước tính theo số ngày” để bạn thấy khoảng chênh. Con số chính xác đến từng đồng chỉ có trên sổ tiết kiệm hoặc trong ứng dụng ngân hàng.</p>

<h2 id="dai-ngan">Gửi kỳ dài hay kỳ ngắn rồi tái tục?</h2>
<p>Câu hỏi này gặp hoài. Lấy ví dụ 100 triệu trong 2 năm. Gửi một kỳ 24 tháng lãi 6%/năm, lãi trả cuối kỳ: được 12.000.000 ₫. Gửi kỳ 12 tháng 5,5%/năm rồi tái tục thêm một năm với cùng lãi suất: được 11.302.500 ₫. Kỳ dài thắng khoảng 700 nghìn, dù năm thứ hai của cách tái tục có được tính lãi trên phần lãi năm đầu.</p>
<p>Nhưng kỳ dài cũng có cái giá. Tiền bị “khóa” lâu hơn, và nếu cần rút trước hạn thì gần như mất hết lãi (xem phần dưới). Nếu bạn không chắc hai năm tới sẽ không đụng đến khoản này, kỳ 6 hoặc 12 tháng an toàn hơn. Một cách nhiều người dùng là chia tiền thành vài sổ nhỏ với kỳ hạn khác nhau, cần tiền thì tất toán một sổ thay vì phá cả khoản lớn.</p>
<p>Còn chuyện lãi suất tái tục: Thông tư 48/2018/TT-NHNN cho phép ngân hàng tự gia hạn khi đến hạn mà bạn không đến rút, theo quy định của chính ngân hàng đó. Lãi suất kỳ mới là mức niêm yết tại ngày tái tục, có thể cao hơn hoặc thấp hơn lúc bạn gửi lần đầu. Máy tính giả định lãi suất không đổi, nên phần “tái tục nhiều kỳ” chỉ là ước tính.</p>

<h2 id="rut-truoc-han">Rút trước hạn thì mất bao nhiêu?</h2>
<p>Theo Thông tư 04/2022/TT-NHNN (hiệu lực 01/8/2022), phần tiền rút trước hạn chỉ được hưởng tối đa lãi suất không kỳ hạn thấp nhất của ngân hàng tại ngày rút. Mức này lại bị trần 0,5%/năm, nên trên thực tế gần như bằng không.</p>
<p>Ví dụ: gửi 100 triệu kỳ 12 tháng, 5,5%/năm, đến tháng thứ 8 cần tiền và rút hết. Nếu giữ đủ 8 tháng ở lãi kỳ hạn thì phần lãi đó là khoảng 3.666.667 ₫. Rút trước hạn thì phần lãi tối đa chỉ còn khoảng 333.333 ₫ (0,5%/năm × 8 tháng), có ngân hàng trả còn thấp hơn.</p>
<p>Tin tốt là bạn được rút một phần. Phần rút ra chịu lãi không kỳ hạn, phần còn lại giữ nguyên lãi suất đã thỏa thuận. Cũng sổ 100 triệu đó, nếu chỉ rút 30 triệu ở tháng thứ 8: 30 triệu được tối đa khoảng 100.000 ₫ tiền lãi, còn 70 triệu vẫn gửi đủ 12 tháng và nhận 3.850.000 ₫. Trước khi phá sổ, hãy hỏi ngân hàng có cho rút một phần không, và cũng nên so với việc vay cầm cố chính sổ tiết kiệm nếu chỉ cần tiền trong vài tuần.</p>

<h2 id="bao-hiem">Bảo hiểm tiền gửi: 350 triệu, không phải 125 triệu nữa</h2>
<p>Từ ngày 13/7/2026, theo Thông tư 05/2026/TT-NHNN hướng dẫn Luật Bảo hiểm tiền gửi 2025, hạn mức chi trả của Bảo hiểm tiền gửi Việt Nam (DIV) là <b>350 triệu đồng</b>. Mức cũ 125 triệu theo Quyết định 32/2021/QĐ-TTg không còn áp dụng. Nhiều bài viết cũ trên mạng vẫn ghi 125 triệu.</p>
<p>Hạn mức này tính cho tất cả các khoản tiền gửi được bảo hiểm của một người tại một ngân hàng, cộng cả gốc lẫn lãi. Ví dụ bạn có 340 triệu gốc ở một ngân hàng, lãi đã phát sinh 12 triệu: tổng 352 triệu, vượt hạn mức 2 triệu. Gửi ở hai ngân hàng khác nhau thì mỗi nơi được tính hạn mức riêng. Sự cố khiến ngân hàng không trả được tiền là cực kỳ hiếm, nhưng với khoản tiền lớn, chia ra vài nơi không tốn gì cả.</p>

<h2 id="thue">Lãi tiết kiệm có phải đóng thuế không?</h2>
<p>Không. Lãi tiền gửi tại tổ chức tín dụng của cá nhân được miễn thuế thu nhập cá nhân. Luật Thuế thu nhập cá nhân số 109/2025/QH15, Quốc hội thông qua ngày 10/12/2025 và có hiệu lực từ 01/7/2026, vẫn giữ khoản miễn thuế này cùng với lãi trái phiếu Chính phủ và lãi từ hợp đồng bảo hiểm nhân thọ. Số tiền lãi ngân hàng báo cho bạn cũng là số bạn thực nhận, không bị khấu trừ gì thêm.</p>

<h2 id="ai-duoc-gui">Ai được mở sổ tiết kiệm?</h2>
<p>Thông tư 48/2018/TT-NHNN quy định: công dân Việt Nam từ đủ 18 tuổi, có năng lực hành vi dân sự đầy đủ, tự gửi được. Người từ đủ 15 đến dưới 18 tuổi cũng được tự gửi nếu không bị mất hoặc hạn chế năng lực hành vi. Dưới 15 tuổi thì gửi thông qua người đại diện theo pháp luật, thường là bố mẹ. Bố mẹ muốn để dành cho con có thể mở sổ đứng tên con theo cách này.</p>

<h2 id="meo">Vài điều nên để ý trước khi gửi</h2>
<p>Lãi trả cuối kỳ và lãi trả hàng tháng là hai sản phẩm khác nhau. Cùng một kỳ hạn, lãi trả hàng tháng thường niêm yết thấp hơn một chút vì bạn nhận tiền sớm hơn. Máy tính này tính kiểu trả lãi cuối kỳ.</p>
<p>Gửi online qua ứng dụng nhiều khi được lãi cao hơn gửi tại quầy ở cùng ngân hàng. Khi so sánh, hãy so cùng hình thức.</p>
<p>Giữ kỹ sổ hoặc giấy xác nhận tiền gửi. Nếu mất sổ, ngân hàng sẽ làm thủ tục theo hướng dẫn in trên chính thẻ tiết kiệm; đừng đợi đến ngày đáo hạn mới báo.</p>
<p>Và một lời thật lòng: chênh 0,2%/năm trên 100 triệu chỉ là 200 nghìn đồng mỗi năm. Đừng vì vậy mà chạy sang nơi mình không yên tâm. Sự tiện lợi và an toàn cũng đáng giá.</p>
'''

FAQ = [
    ('Gửi 100 triệu 12 tháng lãi 5,5% được bao nhiêu?', '5.500.000 ₫ tiền lãi, tổng nhận 105.500.000 ₫ khi đáo hạn (100.000.000 × 5,5% × 12 ÷ 12).'),
    ('Gửi 500 triệu một năm được bao nhiêu tiền lãi?', 'Ở mức 6%/năm là 30.000.000 ₫, ở 5,5%/năm là 27.500.000 ₫. Nhập lãi suất ngân hàng bạn chọn vào máy tính để có con số đúng.'),
    ('Gửi 1 tỷ thì mỗi tháng được bao nhiêu tiền lãi?', 'Ở mức 6%/năm, khoảng 5.000.000 ₫ mỗi tháng (1.000.000.000 × 6% ÷ 12). Nếu chọn sản phẩm lãi trả hàng tháng thì lãi suất niêm yết thường thấp hơn một chút.'),
    ('Lãi suất tiết kiệm tối đa cho kỳ hạn 3 tháng là bao nhiêu?', '4,75%/năm cho kỳ hạn từ 1 đến dưới 6 tháng tại ngân hàng thương mại, theo Quyết định 2411/QĐ-NHNN. Gửi 100 triệu kỳ 3 tháng ở mức trần được 1.187.500 ₫.'),
    ('Rút tiết kiệm trước hạn có được lãi không?', 'Có, nhưng chỉ ở mức lãi không kỳ hạn thấp nhất của ngân hàng (tối đa 0,5%/năm) cho phần rút ra. Phần còn lại vẫn giữ lãi suất ban đầu nếu ngân hàng cho rút một phần.'),
    ('Bảo hiểm tiền gửi bảo vệ tối đa bao nhiêu?', '350 triệu đồng cho một người tại một ngân hàng, gồm cả gốc và lãi, từ ngày 13/7/2026 (trước đó là 125 triệu).'),
    ('Lãi tiền gửi tiết kiệm có bị tính thuế TNCN không?', 'Không. Luật Thuế TNCN số 109/2025/QH15 (hiệu lực 01/7/2026) tiếp tục miễn thuế cho lãi tiền gửi tại tổ chức tín dụng.'),
    ('Vì sao tiền lãi ngân hàng trả khác máy tính vài nghìn đồng?', 'Ngân hàng tính theo số ngày thực tế với năm 365 ngày (Thông tư 14/2017/TT-NHNN), còn máy tính chia đều theo tháng. Kỳ 3 tháng có thể dài 89 đến 92 ngày.'),
    ('Nên gửi kỳ 24 tháng hay 12 tháng rồi tái tục?', 'Với 100 triệu: kỳ 24 tháng 6% cho 12.000.000 ₫; kỳ 12 tháng 5,5% tái tục hai năm cho 11.302.500 ₫. Kỳ dài lãi hơn nhưng rút trước hạn sẽ mất gần hết lãi.'),
    ('Dưới 18 tuổi có được gửi tiết kiệm không?', 'Từ đủ 15 tuổi được tự gửi; dưới 15 tuổi gửi qua người đại diện theo pháp luật như bố mẹ (Thông tư 48/2018/TT-NHNN).'),
]

art += '<h2 id="faq" style="margin-top:22px">Câu hỏi thường gặp</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p class="note">Nguồn (tra cứu ngày {CHK}): <a href="https://vnba.org.vn/vi/ngan-hang-nha-nuoc-ban-hanh-cac-quyet-dinh-ve-lai-suat-tien-gui-15970.htm" rel="nofollow">Hiệp hội Ngân hàng – Quyết định 2410, 2411/QĐ-NHNN về lãi suất tiền gửi</a>; <a href="https://div.gov.vn/thong-nhat-cach-tinh-lai-huy-dong-va-cho-vay-tao-su-cong-bang-trung-thuc-hon-" rel="nofollow">DIV – Thông tư 14/2017/TT-NHNN về phương pháp tính lãi</a>; <a href="https://div.gov.vn/tu-ngay-1-8-2022-ap-dung-quy-dinh-moi-ve-lai-suat-rut-truoc-han-tien-gui" rel="nofollow">DIV – Thông tư 04/2022/TT-NHNN về lãi rút trước hạn</a>; <a href="https://div.gov.vn/tu-ngay-13-7-2026-han-muc-chi-tra-tien-bao-hiem-cua-bao-hiem-tien-gui-viet-nam-la-350-trieu-dong" rel="nofollow">DIV – Hạn mức chi trả 350 triệu đồng từ 13/7/2026</a>; <a href="https://english.luatvietnam.vn/circular-no-48-2018-tt-nhnn-dated-december-31-2018-of-the-state-bank-of-vietnam-on-savings-deposits-170166-doc1.html" rel="nofollow">Thông tư 48/2018/TT-NHNN về tiền gửi tiết kiệm</a>; <a href="https://congbao.chinhphu.vn/van-ban/luat-so-109-2025-qh15-468671.htm" rel="nofollow">Công báo – Luật Thuế TNCN số 109/2025/QH15</a>; <a href="https://hatinh.gov.vn/vi/bai-viet/21-loai-thu-nhap-duoc-mien-thue-thu-nhap-ca-nhan-tu-17" rel="nofollow">Cổng TTĐT Hà Tĩnh – 21 loại thu nhập được miễn thuế TNCN từ 1/7</a>. Ví dụ tính bằng công thức của máy tính này; lãi suất trong ví dụ là giả định. Thông tin tham khảo, không phải tư vấn tài chính.</p>'''

TITLE = 'Tính lãi tiết kiệm ngân hàng 2026 – Gửi 100 triệu được bao nhiêu?'
DESC = 'Tính tiền lãi gửi tiết kiệm có kỳ hạn, tái tục gốc và lãi. Trần 4,75% kỳ dưới 6 tháng, rút trước hạn, bảo hiểm tiền gửi 350 triệu, miễn thuế TNCN.'
SUM = '<b>Trả lời nhanh:</b> Tiền lãi = gốc × lãi suất năm × số tháng ÷ 12. Gửi 100 triệu kỳ 12 tháng lãi 5,5% được <b>5.500.000 ₫</b>. Kỳ hạn dưới 6 tháng bị trần <b>4,75%/năm</b>, rút trước hạn chỉ được lãi không kỳ hạn (tối đa 0,5%/năm), bảo hiểm tiền gửi chi trả tối đa <b>350 triệu đồng</b> từ 13/7/2026, và lãi tiền gửi được miễn thuế TNCN.'

if __name__ == '__main__':
    sp = '/home/claude/honglifecalc/build/summaries.json'
    sm = json.load(open(sp, encoding='utf-8')); sm[P] = SUM
    json.dump(sm, open(sp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    out = build(P, TITLE, DESC, art, FAQ, calc=calc)
    add_top(out, [('Biên soạn', 'Hong Life Calculators'), ('Kiểm tra', CHK), ('Nguồn', 'NHNN, DIV, Luật Thuế TNCN 2025')],
            [('form', 'Máy tính'), ('cach-tinh', 'Cách tính tiền lãi'), ('vi-du', 'Bảng ví dụ'), ('nam-gioi-han', 'Trần lãi suất NHNN'),
             ('theo-ngay', 'Tính theo ngày'), ('dai-ngan', 'Kỳ dài hay tái tục'), ('rut-truoc-han', 'Rút trước hạn'),
             ('bao-hiem', 'Bảo hiểm tiền gửi'), ('thue', 'Thuế TNCN'), ('ai-duoc-gui', 'Ai được gửi'), ('meo', 'Lưu ý'),
             ('faq', 'Câu hỏi thường gặp')],
            'Nội dung', ('#theo-so-tien', 'vi'))
    print(out)
