"""VN: tính tiền cần cho nghỉ hưu (2026-12-09).
Checked 09/12/2026 (official sources):
- Luật BHXH số 41/2024/QH15, full text on xaydungchinhsach.chinhphu.vn: Điều 64 (đủ 15 năm đóng + đủ tuổi), Điều 66 (nữ 45 % ở 15 năm,
  nam 45 % ở 20 năm, +2 %/năm, tối đa 75 %; nam 15–<20 năm: 40 % + 1 %/năm; nghỉ sớm: giảm 2 %/năm, <6 tháng không giảm, 6–<12 tháng 1 %),
  Điều 68 (trợ cấp một lần: nữ > 30 năm, nam > 35 năm, 0,5 tháng bình quân/năm vượt), Điều 72 (tham gia 2020–2024: 20 năm cuối;
  từ 2025: toàn bộ thời gian), Điều 141 k.11, k.13 (lương hưu thấp nhất = mức tham chiếu cho người tham gia trước 1/7/2025 đủ 20 năm;
  mức tham chiếu = lương cơ sở), Điều 21 (trợ cấp hưu trí xã hội: đủ 75 tuổi; 70–<75 nếu hộ nghèo/cận nghèo).
- xaydungchinhsach.chinhphu.vn "Thay đổi cách tính lương hưu từ 1/7/2025" (20/07/2025): same rates.
- xaydungchinhsach.chinhphu.vn "Tra cứu tuổi nghỉ hưu" (BLLĐ 2019 Điều 169, NĐ 135/2020): 2026 nam 61 tuổi 6 tháng, nữ 57 tuổi;
  nam 62 từ 2028, nữ 60 từ 2035; nghỉ sớm không quá 5 tuổi.
- Hà Tĩnh portal (hatinh.gov.vn): Nghị định 161/2026/NĐ-CP ngày 15/5/2026 – lương cơ sở 2.530.000 đ/tháng từ 01/7/2026.
- NSO (nso.gov.vn): CPI bình quân 2025 +3,31 %, lạm phát cơ bản 2025 +3,21 %; CPI bình quân 11 tháng 2026 +4,44 % (đăng 03/12/2026).
Calc fixes: (1) when the target was never reached the page said "khoản nợ không bao giờ trả hết" (loan text) -> proper message;
(2) no inflation: savings grew at the nominal return while the target stayed in today's money -> new input "inf" (default 3,31 = CPI 2025),
calc uses the real return (1+r)/(1+inf)-1 and also shows the target in money of the year it is reached; (3) new input "pen" (expected
BHXH pension per month) subtracted from spending; E is now total spending; (4) w <= 0 guarded; (5) defaults set to Vietnamese-scale
amounts (20 tr/tháng chi tiêu). Input ids E, w, S, m, r kept.
Not used (not verifiable on an official page today): bank deposit rates and the SBV deposit-rate cap (sbv/vnba pages not reachable),
the trợ cấp hưu trí xã hội amount, pension indexation from 1/7/2026."""
import sys; sys.path.insert(0, '/home/claude/honglifecalc/build')
from enrich_lib import build, table, add_top
P = '/vn/tinh-tien-nghi-huu.html'
CHK = '09/12/2026'
CPI25 = 3.31


def plan(E, pen, w, S, m, r, inf):
    gap = max(0, E - 12 * pen)
    tgt = gap / (w / 100)
    rr = (1 + r / 100) / (1 + inf / 100) - 1
    i = rr / 12
    b, k = S, 0
    while b < tgt and k < 1200:
        b = b * (1 + i) + m
        k += 1
    return tgt, k, rr, tgt * (1 + inf / 100) ** (k / 12)


def d(x):
    return f'{round(x):,}'.replace(',', '.') + ' ₫'


def ty(x):
    v = x / 1e9
    s = f'{v:.2f}'.rstrip('0').rstrip('.').replace('.', ',')
    return s + ' tỷ đồng'


def tr(x):
    v = x / 1e6
    s = f'{v:.2f}'.rstrip('0').rstrip('.').replace('.', ',')
    return s + ' triệu'


def yrs(k):
    return f'{k / 12:.1f}'.replace('.', ',') + ' năm'


form = '''<form class="card" id="form" onsubmit="return false"><h2>Thông tin của bạn</h2><label class="f"><span>Chi tiêu mỗi năm khi nghỉ hưu, theo giá hôm nay (₫)</span><input id="E" inputmode="decimal" value="240.000.000"><small>20 triệu/tháng × 12 = 240 triệu/năm.</small></label><label class="f"><span>Lương hưu BHXH dự kiến mỗi tháng (₫)</span><input id="pen" inputmode="decimal" value="6.000.000"><small>Không có lương hưu thì nhập 0. Ước tính ở mục "Lương hưu bù được bao nhiêu" bên dưới.</small></label><label class="f"><span>Tỷ lệ rút mỗi năm (%)</span><input id="w" inputmode="decimal" value="4"></label><label class="f"><span>Tài sản tích lũy hiện có (₫)</span><input id="S" inputmode="decimal" value="500.000.000"><small>Tiền gửi, chứng chỉ quỹ, cổ phiếu… không tính nhà đang ở.</small></label><label class="f"><span>Tiết kiệm mỗi tháng (₫)</span><input id="m" inputmode="decimal" value="10.000.000"></label><label class="f"><span>Lợi suất kỳ vọng (%/năm)</span><input id="r" inputmode="decimal" value="6"></label><label class="f"><span>Lạm phát giả định (%/năm)</span><input id="inf" inputmode="decimal" value="3,31"><small>CPI bình quân năm 2025 tăng 3,31% (Cục Thống kê). Nhập 0 để bỏ qua lạm phát.</small></label></form>'''

calc = r'''function calc(){const E=Math.max(0,num('E')),pen=Math.max(0,num('pen')),w=num('w'),S=Math.max(0,num('S')),m=Math.max(0,num('m')),r=num('r'),inf=num('inf');
 if(w<=0)return big(O.tgt,'—','Nhập tỷ lệ rút lớn hơn 0%');
 const gap=Math.max(0,E-12*pen),tgt=gap/(w/100),rr=(1+r/100)/(1+inf/100)-1,i=rr/12;let b=S,k=0;while(b<tgt&&k<1200){b=b*(1+i)+m;k++}
 const rows=[['Chi tiêu mỗi tháng',mf(E/12)],['Lương hưu BHXH mỗi tháng',mf(pen)],['Phần còn thiếu mỗi tháng (rút từ tài sản)',mf(gap/12)],[O.rule,pc(w/100,2)],['Lợi suất thực sau lạm phát',pc(rr,2)]];
 if(gap===0)return big(O.tgt,mf(0),'Lương hưu đã đủ cho mức chi tiêu này')+kv(rows);
 if(k>=1200)return big(O.tgt,mf(tgt),'Với số tiết kiệm này không đạt được trong 100 năm. Hãy tăng tiết kiệm hoặc giảm chi tiêu.')+kv(rows);
 rows.push([O.yrs,k===0?'Đã đủ':nn(k/12,1)+' năm','pos']);if(inf>0&&k>0)rows.push(['Mục tiêu tính theo giá năm đạt được (lạm phát '+nn(inf,2)+'%)',mf(tgt*Math.pow(1+inf/100,k/12))]);
 rows.push(['Tổng tiền bạn tự góp thêm',mf(m*k),'t']);
 return big(O.tgt,mf(tgt),(k===0?'Tài sản hiện có đã đủ':O.yrs+': '+nn(k/12,1)+' năm')+' · theo giá hôm nay')+kv(rows)}'''

# Defaults
D_T, D_K, D_RR, D_NOM = plan(240e6, 6e6, 4, 500e6, 10e6, 6, CPI25)
D0_T, D0_K, _, _ = plan(240e6, 6e6, 4, 500e6, 10e6, 6, 0)
OLD_T, OLD_K, _, _ = plan(1e9, 0, 4, 1.2e9, 25e6, 6, 0)

# Table: monthly spending x pension -> target (4 %)
SP = [(8e6, 0), (10e6, 5e6), (15e6, 0), (15e6, 6e6), (20e6, 6e6), (25e6, 8e6), (30e6, 10e6), (50e6, 0)]
TB1 = table(['Chi tiêu mỗi tháng', 'Lương hưu mỗi tháng', 'Phần thiếu mỗi tháng', 'Cần tích lũy (rút 4%)'],
            [[d(a), d(p), d(a - p), d((a - p) * 12 / 0.04)] for a, p in SP])

# Savings speed table (default target)
SV = []
for mm in [5e6, 10e6, 15e6, 20e6, 30e6]:
    t, k, _, nom = plan(240e6, 6e6, 4, 500e6, mm, 6, CPI25)
    SV.append([d(mm), yrs(k), d(mm * k), d(nom)])
TB2 = table(['Tiết kiệm mỗi tháng', 'Số năm để đạt 4,2 tỷ', 'Tổng tự góp', 'Mục tiêu theo giá năm đạt được'], SV)

# Inflation comparison
IF = []
for inf in [0, CPI25, 4.44]:
    t, k, rr, nom = plan(240e6, 6e6, 4, 500e6, 10e6, 6, inf)
    IF.append([f'{inf:.2f}%'.replace('.', ',') if inf else '0% (bỏ qua)', f'{rr * 100:.2f}%'.replace('.', ','), yrs(k), d(nom)])
TB3 = table(['Lạm phát giả định', 'Lợi suất thực (6% danh nghĩa)', 'Số năm để đạt', 'Mục tiêu theo giá năm đạt được'], IF)

# Withdrawal rate comparison for gap 12 tr/month
WR = []
for w in [3, 3.5, 4, 5]:
    t, k, _, _ = plan(240e6, 6e6, w, 500e6, 10e6, 6, CPI25)
    WR.append([f'{w}%'.replace('.', ','), d(t), f'{100 / w:.1f}'.replace('.', ',').replace(',0', '') + ' lần', yrs(k)])
TB4 = table(['Tỷ lệ rút', 'Cần tích lũy', 'Bằng mấy lần chi tiêu năm', 'Số năm để đạt'], WR)

# Worked stories
A_T, A_K, _, A_N = plan(180e6, 0, 4, 200e6, 8e6, 6, CPI25)          # freelancer, no BHXH
B_T, B_K, _, B_N = plan(120e6, 5e6, 4, 300e6, 5e6, 6, CPI25)        # 10tr spend, 5tr pension
C_T, C_K, _, C_N = plan(360e6, 10e6, 4, 1.5e9, 20e6, 7, CPI25)     # couple 30tr, pension 10tr
F_T, F_K, _, F_N = plan(240e6, 6e6, 4, 500e6, 10e6, 4.75, CPI25)  # only savings ~4.75 %

# Pension examples (Luật BHXH 2024 Điều 66), bình quân 10 triệu
def rate(sex, y):
    if sex == 'nu':
        return min(75, 45 + 2 * max(0, y - 15))
    if y < 20:
        return 40 + (y - 15)
    return min(75, 45 + 2 * (y - 20))


PR = []
for sex, lab, y in [('nu', 'Nữ', 15), ('nu', 'Nữ', 20), ('nu', 'Nữ', 25), ('nu', 'Nữ', 30), ('nam', 'Nam', 15), ('nam', 'Nam', 18),
                    ('nam', 'Nam', 20), ('nam', 'Nam', 30), ('nam', 'Nam', 35)]:
    rt = rate(sex, y)
    PR.append([lab, f'{y} năm', f'{rt}%', d(10e6 * rt / 100), d(15e6 * rt / 100)])
TB5 = table(['Giới tính', 'Số năm đóng', 'Tỷ lệ hưởng', 'Bình quân lương 10 triệu', 'Bình quân lương 15 triệu'], PR)

AGE = table(['Năm nghỉ hưu', 'Lao động nam', 'Lao động nữ'], [
    ['2026', '61 tuổi 6 tháng', '57 tuổi'], ['2027', '61 tuổi 9 tháng', '57 tuổi 4 tháng'], ['2028', '62 tuổi', '57 tuổi 8 tháng'],
    ['2029', '62 tuổi', '58 tuổi'], ['2030', '62 tuổi', '58 tuổi 4 tháng'], ['2032', '62 tuổi', '59 tuổi'],
    ['2035 trở đi', '62 tuổi', '60 tuổi']])

FIG = table(['Con số', 'Giá trị', 'Nguồn'], [
    ['Số năm đóng BHXH tối thiểu để có lương hưu', '15 năm (cả nam và nữ)', 'Luật BHXH 2024, Điều 64'],
    ['Tỷ lệ hưởng lao động nữ', '45% ở 15 năm, mỗi năm thêm 2%, tối đa 75%', 'Điều 66'],
    ['Tỷ lệ hưởng lao động nam', '40% ở 15 năm (+1%/năm), 45% ở 20 năm, mỗi năm thêm 2%, tối đa 75%', 'Điều 66'],
    ['Nghỉ hưu trước tuổi', 'giảm 2% cho mỗi năm nghỉ sớm', 'Điều 66'],
    ['Tuổi nghỉ hưu năm 2026', 'nam 61 tuổi 6 tháng, nữ 57 tuổi', 'BLLĐ 2019, NĐ 135/2020'],
    ['Lương cơ sở (= mức tham chiếu) từ 01/7/2026', '2.530.000 ₫/tháng', 'Nghị định 161/2026/NĐ-CP'],
    ['CPI bình quân năm 2025', '+3,31%', 'Cục Thống kê'],
    ['CPI bình quân 11 tháng năm 2026', '+4,44%', 'Cục Thống kê'],
])

art = f'''<h2 id="tra-loi">Cần bao nhiêu tiền để nghỉ hưu?</h2>
<p>Cách nhẩm nhanh: lấy phần chi tiêu mỗi năm mà lương hưu không trả được, nhân 25. Con số 25 đến từ quy tắc 4%: mỗi năm chỉ rút 4% số tiền đã tích lũy. Ví dụ bạn muốn tiêu 20 triệu mỗi tháng, lương hưu BHXH dự kiến 6 triệu, thì còn thiếu 14 triệu/tháng, tức 168 triệu/năm. 168 triệu × 25 = <b>4,2 tỷ đồng</b>.</p>
<p>Với 500 triệu sẵn có, tiết kiệm 10 triệu mỗi tháng và lợi suất 6%/năm, máy tính cho thấy cần khoảng {yrs(D_K)} nếu tính cả lạm phát 3,31% (mức CPI bình quân năm 2025). Bỏ qua lạm phát thì chỉ còn {yrs(D0_K)} – nhưng đó là con số quá lạc quan.</p>

<h2 id="cach-tinh">Máy tính làm gì với các con số bạn nhập</h2>
<p>Có ba bước, và bước nào cũng đơn giản.</p>
<p>Bước một là tìm phần thiếu. Chi tiêu mỗi năm trừ đi lương hưu cả năm. 240 triệu − 6 triệu × 12 = 168 triệu. Đây là số tiền mỗi năm bạn phải tự lo từ khoản tích lũy.</p>
<p>Bước hai là chia cho tỷ lệ rút. 168 triệu ÷ 4% = 4,2 tỷ. Tỷ lệ rút là phần trăm tài sản bạn lấy ra tiêu mỗi năm. Rút ít thì tiền để lại tiếp tục sinh lời, nên quỹ dùng được lâu hơn.</p>
<p>Bước ba là đếm số tháng để đi từ tài sản hiện có tới mục tiêu. Mỗi tháng, tài sản sinh lời theo lợi suất thực rồi cộng thêm khoản tiết kiệm. Lợi suất thực là lợi suất sau khi trừ lạm phát: (1 + 6%) ÷ (1 + 3,31%) − 1 = {f'{D_RR * 100:.2f}'.replace('.', ',')}%/năm. Nói nôm na, mỗi năm tiền của bạn chỉ thật sự “to ra” khoảng {f'{D_RR * 100:.1f}'.replace('.', ',')}%, phần còn lại chỉ đủ bù cho việc giá cả tăng.</p>
<p>Vì vậy mục tiêu 4,2 tỷ trên màn hình là tiền theo giá hôm nay. Máy tính cũng ghi thêm con số theo giá của năm bạn đạt mục tiêu: với các số mặc định là khoảng {ty(D_NOM)}. Hai con số này mua được lượng hàng hóa như nhau, chỉ khác thời điểm.</p>
<p class="note">Phiên bản cũ của máy tính không tính lạm phát: mục tiêu đứng yên, nhưng tiền tiết kiệm lại lớn lên theo lợi suất 6% đầy đủ. Kết quả vì thế ngắn hơn thực tế vài năm. Khi không đạt được mục tiêu, máy tính cũ còn hiện nhầm câu “khoản nợ không bao giờ trả hết”. Chúng tôi đã sửa cả hai lỗi và thêm ô lương hưu BHXH.</p>

<h2 id="bang">Chi tiêu bao nhiêu thì cần tích lũy bao nhiêu</h2>
<p>Bảng dưới dùng quy tắc 4%, tiền theo giá hôm nay. Cột lương hưu là ví dụ, bạn thay bằng con số của mình.</p>
<div id="can-bao-nhieu">{TB1}</div>
<p>Thấy rõ một điều: mỗi 1 triệu lương hưu hằng tháng “đỡ” cho bạn 300 triệu tích lũy (1 triệu × 12 × 25). Người có 6 triệu lương hưu đã có sẵn một khoản tương đương 1,8 tỷ đồng. Đó là lý do đóng BHXH đủ năm đáng giá hơn nhiều người nghĩ.</p>

<h2 id="vi-du">Bốn trường hợp cụ thể</h2>
<h3>Anh làm tự do, không có lương hưu</h3>
<p>Anh Tuấn chạy xe công nghệ và nhận việc thiết kế tự do, không đóng BHXH. Anh muốn tiêu 15 triệu mỗi tháng khi già, đã có 200 triệu, mỗi tháng để dành 8 triệu, lợi suất 6%, lạm phát 3,31%. Mục tiêu: 180 triệu × 25 = <b>{ty(A_T)}</b>. Máy tính cho ra {yrs(A_K)}. Không có lương hưu nên toàn bộ chi tiêu phải lấy từ tài sản – số năm dài là vì vậy.</p>
<h3>Chị công nhân có 5 triệu lương hưu</h3>
<p>Chị Hoa làm ở khu công nghiệp, đóng BHXH đều. Chị ước lương hưu 5 triệu, muốn tiêu 10 triệu/tháng. Phần thiếu chỉ 5 triệu/tháng = 60 triệu/năm, nên mục tiêu là <b>{ty(B_T)}</b>. Có 300 triệu, để dành 5 triệu/tháng: {yrs(B_K)}. Chị để dành ít hơn anh Tuấn nhưng về đích sớm hơn nhiều, vì lương hưu gánh một nửa chi tiêu.</p>
<h3>Hai vợ chồng ở thành phố</h3>
<p>Một gia đình ở TP.HCM muốn chi 30 triệu/tháng khi về hưu, hai người cộng lại có 10 triệu lương hưu. Thiếu 20 triệu/tháng, mục tiêu <b>{ty(C_T)}</b>. Đã có 1,5 tỷ (tiền gửi và chứng chỉ quỹ), mỗi tháng để dành 20 triệu, lợi suất kỳ vọng 7%: cần {yrs(C_K)}.</p>
<h3>Chỉ gửi tiết kiệm ngân hàng</h3>
<p>Trở lại ví dụ mặc định, nhưng giả sử toàn bộ tiền chỉ gửi tiết kiệm ngân hàng với lãi khoảng 4,75%/năm (con số giả định để so sánh). Lợi suất thực chỉ còn khoảng {f'{(1.0475 / 1.0331 - 1) * 100:.1f}'.replace('.', ',')}%/năm. Thời gian tăng từ {yrs(D_K)} lên {yrs(F_K)}. Gửi tiết kiệm an toàn, nhưng gần như chỉ giữ được giá trị tiền; phần lớn mục tiêu sẽ đến từ chính khoản bạn bỏ vào mỗi tháng.</p>

<h2 id="tiet-kiem">Tiết kiệm nhiều hơn rút ngắn bao nhiêu năm</h2>
<p>Cùng mục tiêu 4,2 tỷ (chi 20 triệu, lương hưu 6 triệu), tài sản ban đầu 500 triệu, lợi suất 6%, lạm phát 3,31%:</p>
{TB2}
<p>Từ 5 lên 10 triệu mỗi tháng, bạn bớt được hơn 11 năm. Từ 20 lên 30 triệu thì chỉ bớt vài năm. Khoản tiết kiệm đầu tiên có tác dụng lớn nhất, nên nếu đang để dành ít, hãy tăng từng chút một thay vì chờ “khi nào thu nhập cao hơn”.</p>

<h2 id="lam-phat">Lạm phát ở Việt Nam ảnh hưởng thế nào</h2>
<p>Lạm phát là việc giá cả tăng dần, nên cùng một số tiền mua được ít hơn. Ở Việt Nam, Cục Thống kê đo bằng chỉ số giá tiêu dùng (CPI). CPI bình quân năm 2025 tăng <b>3,31%</b> so với năm 2024. Mười một tháng đầu năm 2026, CPI bình quân tăng 4,44% so với cùng kỳ.</p>
<p>Nghe thì nhỏ, nhưng kéo dài 20 năm thì khác hẳn. Với lạm phát 3,31%/năm, giá cả sau 20 năm cao gần gấp {f'{1.0331 ** 20:.1f}'.replace('.', ',')} lần. Bát phở 50.000 ₫ hôm nay sẽ thành khoảng {d(50000 * 1.0331 ** 20)}.</p>
{TB3}
<p>Cùng lợi suất 6%, lạm phát 4,44% làm thời gian tăng thêm vài năm so với 3,31%. Nếu không chắc, nhập 3,5–4% là cách giữ an toàn. Đừng nhập 0 rồi yên tâm với con số đẹp.</p>

<h2 id="ty-le-rut">Nên chọn tỷ lệ rút 4% hay thấp hơn?</h2>
<p>Quy tắc 4% ra đời từ các nghiên cứu ở Mỹ, cho thời gian nghỉ hưu khoảng 30 năm. Ở Việt Nam, lạm phát thường cao hơn ở Mỹ và người nghỉ hưu sớm cần quỹ dùng lâu hơn 30 năm. Nói thẳng: nếu bạn về hưu sớm hoặc phần lớn tiền chỉ gửi ngân hàng, 3–3,5% an toàn hơn 4%.</p>
{TB4}
<p>Rút 3% thay vì 4% nghĩa là cần thêm khoảng một phần ba tài sản. Đổi lại, quỹ ít có nguy cơ cạn khi thị trường xấu đúng vào những năm đầu nghỉ hưu.</p>

<h2 id="luong-huu">Lương hưu BHXH bù được bao nhiêu</h2>
<p>Từ ngày 01/7/2025, Luật Bảo hiểm xã hội 2024 áp dụng. Chỉ cần đóng BHXH đủ <b>15 năm</b> và đủ tuổi nghỉ hưu là có lương hưu hằng tháng – trước đây nam phải đủ 20 năm.</p>
<p>Lương hưu = tỷ lệ hưởng × bình quân tiền lương làm căn cứ đóng BHXH. Tỷ lệ hưởng phụ thuộc số năm đóng:</p>
<ul><li>Lao động nữ: 45% khi đủ 15 năm, sau đó mỗi năm thêm 2%, tối đa 75% (đủ 30 năm).</li>
<li>Lao động nam đóng 20 năm trở lên: 45% ở 20 năm, mỗi năm thêm 2%, tối đa 75% (đủ 35 năm).</li>
<li>Lao động nam đóng từ 15 đến dưới 20 năm: 40% ở 15 năm, mỗi năm thêm 1%.</li></ul>
{TB5}
<p>Bình quân tiền lương lấy theo thời gian đóng: người bắt đầu tham gia từ 01/01/2020 đến hết 2024 tính 20 năm cuối, người tham gia từ 2025 tính toàn bộ thời gian đóng. Lưu ý đây là lương ghi trên hợp đồng để đóng BHXH, nhiều nơi thấp hơn thu nhập thực nhận. Nếu công ty chỉ đóng trên mức lương thấp, lương hưu của bạn cũng thấp theo – nên kiểm tra quá trình đóng trên ứng dụng VssID.</p>
<p>Với người tham gia BHXH trước ngày 01/7/2025 và đóng đủ 20 năm, lương hưu thấp nhất bằng mức tham chiếu. Khi chưa bỏ lương cơ sở, mức tham chiếu bằng lương cơ sở: <b>2.530.000 ₫</b>/tháng từ 01/7/2026 (Nghị định 161/2026/NĐ-CP).</p>
<p>Nghỉ hưu trước tuổi bị giảm 2% tỷ lệ hưởng cho mỗi năm nghỉ sớm. Nghỉ sớm dưới 6 tháng thì không bị giảm, từ 6 đến dưới 12 tháng giảm 1%. Ví dụ chị đóng 25 năm, tỷ lệ 65%, nghỉ sớm 2 năm thì còn 61%: với bình quân 10 triệu là 6,1 triệu thay vì 6,5 triệu mỗi tháng.</p>
<p>Đóng vượt 30 năm (nữ) hoặc 35 năm (nam) thì khi nghỉ hưu nhận thêm trợ cấp một lần: mỗi năm vượt được 0,5 tháng bình quân tiền lương. Nữ đóng 32 năm, bình quân 10 triệu, nhận thêm 2 × 0,5 × 10 triệu = 10 triệu đồng.</p>
<p>Còn ai không có lương hưu? Luật cũng có trợ cấp hưu trí xã hội cho người từ đủ 75 tuổi không có lương hưu, hoặc từ đủ 70 tuổi nếu thuộc hộ nghèo, cận nghèo. Mức trợ cấp do Chính phủ quy định và khá nhỏ, không nên coi là nguồn sống chính.</p>

<h2 id="tuoi">Khi nào được nghỉ hưu</h2>
<p>Tuổi nghỉ hưu đang tăng dần theo Bộ luật Lao động 2019: mỗi năm nam tăng 3 tháng, nữ tăng 4 tháng, cho đến khi nam đủ 62 tuổi (năm 2028) và nữ đủ 60 tuổi (năm 2035). Năm 2026, nam nghỉ hưu ở <b>61 tuổi 6 tháng</b>, nữ ở 57 tuổi.</p>
{AGE}
<p>Người làm nghề nặng nhọc, độc hại hoặc ở vùng đặc biệt khó khăn đủ 15 năm, hoặc suy giảm khả năng lao động từ 61%, có thể nghỉ sớm hơn nhưng không quá 5 tuổi. Nếu bạn là nam sinh từ tháng 4/1966 hoặc nữ sinh từ tháng 5/1975 trở đi, hãy lập kế hoạch với tuổi 60 và 62.</p>
<p>Muốn nghỉ sớm hơn tuổi đó, ví dụ ở 50 tuổi, thì những năm từ 50 đến tuổi nghỉ hưu bạn chưa có lương hưu. Khi đó hãy nhập 0 vào ô lương hưu cho giai đoạn này, hoặc cộng thêm phần chi tiêu của những năm “chờ” vào tài sản cần có.</p>

<h2 id="so-sanh">Nếu thay đổi một điều thì sao</h2>
<p>Nếu bạn nhận BHXH một lần (khi đủ điều kiện) thay vì chờ lương hưu: ô lương hưu thành 0, và mục tiêu tăng 300 triệu cho mỗi triệu lương hưu mất đi. Người có 6 triệu lương hưu bỏ đi sẽ phải tự lo thêm 1,8 tỷ đồng.</p>
<p>Nếu bạn trả hết nợ nhà trước khi nghỉ: chi tiêu khi về hưu giảm đúng bằng khoản trả góp. Giảm 5 triệu/tháng là bớt 1,5 tỷ cần tích lũy.</p>
<p>Nếu con cái phụng dưỡng một phần: đó là khoản bất định. Hãy coi là phần thưởng, đừng đưa vào ô lương hưu.</p>
<p>Nếu lợi suất cao hơn nhờ đầu tư cổ phiếu, quỹ: thời gian ngắn lại, nhưng giá trị có thể giảm mạnh trong vài năm xấu. Càng gần tuổi nghỉ hưu, càng nên chuyển dần sang tài sản ít biến động.</p>

<h2 id="loi">Những sai lầm hay gặp</h2>
<p>Tính chi tiêu theo hiện tại nhưng quên tiền thuốc men. Tuổi già thường tốn cho y tế nhiều hơn, và không phải khoản nào bảo hiểm y tế cũng chi trả.</p>
<p>Đếm cả căn nhà đang ở vào tài sản. Nhà để ở không sinh ra tiền chi tiêu hằng tháng, trừ khi bạn bán hoặc cho thuê. Chỉ nhập những gì có thể rút ra dùng.</p>
<p>Nhập lợi suất quá cao. 10–12%/năm đều đặn trong 20 năm là giả định rất lạc quan. Thử máy tính với 5–6% và xem kết quả còn chấp nhận được không.</p>
<p>Ước lương hưu theo lương thực nhận. Lương hưu tính trên lương đóng BHXH, không phải tổng thu nhập.</p>
'''

FAQ = [
    ('Cần bao nhiêu tiền để nghỉ hưu ở Việt Nam?', 'Theo quy tắc 4%, cần khoảng 25 lần phần chi tiêu mỗi năm mà lương hưu không trả được. Chi 20 triệu/tháng, lương hưu 6 triệu thì thiếu 168 triệu/năm và cần khoảng 4,2 tỷ đồng (giá hôm nay).'),
    ('Quy tắc 4% là gì?', 'Mỗi năm chỉ rút 4% khoản tích lũy để tiêu, năm sau điều chỉnh theo lạm phát. Khi đó tài sản cần có bằng chi tiêu năm × 25. Nếu nghỉ hưu sớm hoặc chỉ gửi ngân hàng, nên dùng 3–3,5%.'),
    ('Đóng BHXH bao nhiêu năm thì được lương hưu?', 'Từ 01/7/2025, đủ 15 năm đóng BHXH và đủ tuổi nghỉ hưu là được lương hưu hằng tháng, áp dụng cho cả nam và nữ (Luật BHXH 2024).'),
    ('Đóng BHXH 20 năm lương hưu được bao nhiêu?', 'Nam: 45% bình quân tiền lương đóng BHXH. Nữ: 55% (45% cho 15 năm + 5 năm × 2%). Bình quân 10 triệu thì nam khoảng 4,5 triệu, nữ 5,5 triệu mỗi tháng.'),
    ('Đóng BHXH 15 năm nam được hưởng bao nhiêu phần trăm?', '40% bình quân tiền lương đóng BHXH, mỗi năm thêm 1% cho đến dưới 20 năm. Lao động nữ đóng 15 năm được 45%.'),
    ('Tuổi nghỉ hưu năm 2026 là bao nhiêu?', 'Nam 61 tuổi 6 tháng, nữ 57 tuổi trong điều kiện lao động bình thường. Năm 2027 là 61 tuổi 9 tháng và 57 tuổi 4 tháng.'),
    ('Mỗi tháng phải tiết kiệm bao nhiêu để nghỉ hưu?', f'Với mục tiêu 4,2 tỷ, có sẵn 500 triệu, lợi suất 6% và lạm phát 3,31%: tiết kiệm 10 triệu/tháng cần {yrs(D_K)}, 20 triệu/tháng cần {SV[3][1]}.'),
    ('Lương hưu thấp nhất là bao nhiêu?', 'Người tham gia BHXH trước 01/7/2025 và đóng đủ 20 năm có lương hưu thấp nhất bằng mức tham chiếu, hiện bằng lương cơ sở 2.530.000 ₫/tháng (từ 01/7/2026).'),
    ('Lạm phát Việt Nam bao nhiêu để tính kế hoạch nghỉ hưu?', 'CPI bình quân năm 2025 tăng 3,31%, 11 tháng năm 2026 tăng 4,44% (Cục Thống kê). Nhập 3,5–4% vào máy tính là giả định thận trọng.'),
    ('Nghỉ hưu sớm bị trừ bao nhiêu lương hưu?', 'Mỗi năm nghỉ trước tuổi giảm 2% tỷ lệ hưởng. Nghỉ sớm dưới 6 tháng không bị giảm, từ 6 đến dưới 12 tháng giảm 1%.'),
]

art += '<h2 id="faq" style="margin-top:22px">Câu hỏi thường gặp</h2>' + ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in FAQ) + f'''
<p>Muốn ước tính lương hưu chi tiết hơn, dùng <a href="/vn/tinh-luong-huu.html">máy tính lương hưu</a>; muốn xem giá trị đồng tiền giảm thế nào, thử <a href="/vn/tinh-lam-phat.html">máy tính lạm phát</a>.</p>
<h3 id="so-lieu">Số liệu chính thức dùng trên trang</h3>
{FIG}
<p class="note">Nguồn (tra cứu ngày {CHK}): <a href="https://xaydungchinhsach.chinhphu.vn/toan-van-luat-so-41-2024-qh15-bao-hiem-xa-hoi-119240723163650489.htm" rel="nofollow">Toàn văn Luật Bảo hiểm xã hội số 41/2024/QH15 (Điều 21, 64, 66, 68, 72, 141)</a>; <a href="https://xaydungchinhsach.chinhphu.vn/thay-doi-cach-tinh-luong-huu-tu-1-7-2025-119250324111600722.htm" rel="nofollow">Cổng TTĐT Chính phủ – Thay đổi cách tính lương hưu từ 1/7/2025</a>; <a href="https://xaydungchinhsach.chinhphu.vn/tra-cuu-tuoi-nghi-huu-thoi-diem-nghi-huu-cua-nguoi-lao-dong-theo-nam-sinh-119241029170451525.htm" rel="nofollow">Cổng TTĐT Chính phủ – Tra cứu tuổi nghỉ hưu theo năm sinh (BLLĐ 2019, Nghị định 135/2020/NĐ-CP)</a>; <a href="https://hatinh.gov.vn/vi/bai-viet/chinh-thuc-tang-luong-co-so-len-2530000-dongthang-tu-0172026" rel="nofollow">Cổng TTĐT Hà Tĩnh – Nghị định 161/2026/NĐ-CP, lương cơ sở 2.530.000 đồng</a>; <a href="https://www.nso.gov.vn/wp-content/uploads/2026/01/Thong-cao-bao-chi-gia-2025.pdf" rel="nofollow">Cục Thống kê – Thông cáo báo chí giá năm 2025</a>; <a href="https://www.nso.gov.vn/tin-tuc-thong-ke/2026/12/chi-so-gia-tieu-dung-chi-so-gia-vang-va-chi-so-gia-do-la-my-thang-muoi-mot-va-muoi-mot-thang-nam-2026/" rel="nofollow">Cục Thống kê – CPI tháng 11 và 11 tháng năm 2026</a>. Ví dụ tính bằng công thức của máy tính này; lợi suất trong ví dụ là giả định. Thông tin tham khảo, không phải tư vấn tài chính.</p>'''

TITLE = 'Tính tiền cần để nghỉ hưu 2026 – Cần tích lũy bao nhiêu?'
DESC = 'Cần bao nhiêu tiền để nghỉ hưu? Quy tắc 4%, trừ lương hưu BHXH (Luật 2024: 15 năm, 45%), lạm phát 3,31%, tuổi nghỉ hưu 2026 và ví dụ theo mức chi tiêu.'

if __name__ == '__main__':
    print(D_T, D_K, D_RR, D_NOM, D0_K, A_K, B_K, C_K, F_K)
    out = build(P, TITLE, DESC, art, FAQ, form=form, calc=calc)
    add_top(out, [('Biên soạn', 'Hong Life Calculators'), ('Kiểm tra', CHK), ('Nguồn', 'Luật BHXH 2024, Chính phủ, Cục Thống kê')],
            [('form', 'Máy tính'), ('tra-loi', 'Cần bao nhiêu tiền'), ('cach-tinh', 'Cách tính'), ('bang', 'Bảng theo chi tiêu'),
             ('vi-du', 'Bốn trường hợp'), ('tiet-kiem', 'Tiết kiệm mỗi tháng'), ('lam-phat', 'Lạm phát'), ('ty-le-rut', 'Tỷ lệ rút'),
             ('luong-huu', 'Lương hưu BHXH'), ('tuoi', 'Tuổi nghỉ hưu'), ('so-sanh', 'Nếu thay đổi'), ('loi', 'Sai lầm hay gặp'),
             ('faq', 'Câu hỏi thường gặp')],
            'Nội dung', ('#can-bao-nhieu', 'vi'))
    print(out)
