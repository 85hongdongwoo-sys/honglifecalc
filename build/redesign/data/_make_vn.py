"""베트남(/vn/) 나라 데이터 만들기 (2026-12-23) — 인도네시아 파일(id.json)의 키 구조를 틀로 쓰고 화면 글자는 모두 베트남어로 새로 씀.
고칠 때 이 파일을 고쳐 다시 돌리면 됨:  python3 build/redesign/data/_make_vn.py
끝에서 인도네시아어 글자가 그대로 남은 키, 한글이 들어간 글자가 없는지 검사함."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ID = json.load(open(os.path.join(HERE, 'id.json'), encoding='utf-8'))
V = lambda f: '/vn/%s.html' % f  # noqa

# ------------------------------------------------------------------ 공식 기관 바로가기 (홈 주소)
THUE = ['Cục Thuế', 'https://www.gdt.gov.vn/']
VBPL = ['Cơ sở dữ liệu quốc gia về văn bản pháp luật', 'https://vbpl.vn/']
CHINHPHU = ['Cổng Thông tin điện tử Chính phủ', 'https://chinhphu.vn/']
DVC = ['Cổng Dịch vụ công quốc gia', 'https://dichvucong.gov.vn/']
BHXH = ['Bảo hiểm xã hội Việt Nam', 'https://baohiemxahoi.gov.vn/']
NOIVU = ['Bộ Nội vụ', 'https://moha.gov.vn/']
SBV = ['Ngân hàng Nhà nước Việt Nam', 'https://www.sbv.gov.vn/']
DIV = ['Bảo hiểm tiền gửi Việt Nam', 'https://div.gov.vn/']
MOF = ['Bộ Tài chính', 'https://mof.gov.vn/']
SSC = ['Ủy ban Chứng khoán Nhà nước', 'https://ssc.gov.vn/']
HOSE = ['Sở Giao dịch Chứng khoán TP.HCM', 'https://www.hsx.vn/']
MOC = ['Bộ Xây dựng', 'https://moc.gov.vn/']
MOIT = ['Bộ Công Thương', 'https://moit.gov.vn/']
EVN = ['Tập đoàn Điện lực Việt Nam (EVN)', 'https://www.evn.com.vn/']
NSO = ['Cục Thống kê', 'https://www.nso.gov.vn/']
MOET = ['Bộ Giáo dục và Đào tạo', 'https://moet.gov.vn/']
THISINH = ['Cổng thông tin thi tốt nghiệp THPT', 'https://thisinh.thitotnghiepthpt.edu.vn/']
MOH = ['Bộ Y tế', 'https://moh.gov.vn/']

D = {
    'cc': 'vn', 'lang': 'vi', 'country': 'Việt Nam', 'flag': '🇻🇳', 'site_name': 'Hong Life Calculators',
    'year': 2026, 'next_year': 2027, 'num_locale': 'vi-VN',
    '_note': 'Tiếng Việt (/vn/). 만드는 스크립트: data/_make_vn.py',
    'cat_dir': 'danh-muc', 'exam_dir': 'thi', 'notices_slug': 'cap-nhat-moi.html', 'faq_slug': 'hoi-dap.html',
    'thousands_sep': '.', 'label_inline_fix': True,
    'bar': ['gw', 'tax', 'benefits', 'estate', 'save', 'money', 'biz', 'car', 'tools', 'exam'],
    'g12': ['stock', 'health', 'baby', 'math', 'sci', 'tech', 'conv', 'games', 'ai'],
    'en_hubs': {'ai': '/en/ai/', 'stock': '/en/money/', 'sci': '/en/science/', 'tech': '/en/tech/', 'conv': '/en/convert/', 'math': '/en/math/',
                'biz': '/en/biz/', 'car': '/en/', 'games': '/en/'},
    # 베트남에서 많이 쓰는 순서: 잘로 → 페이스북 → 메신저 → 링크 복사
    'share': ['zalo', 'facebook', 'messenger', 'copy'],
    'visitors_api': None,
    'news': [],
    # 다른 나라 기준 계산기 — 베트남 분야에 넣지 않음 (페이지 자체는 그대로):
    #  근무 시간(미국 연방법 FLSA·캘리포니아 초과근무·달러), 전기요금(한국 전기요금 누진 단계·원), 칠면조(미국 농무부 기준·파운드)
    'exclude': [V('tinh-gio-lam-viec'), V('tinh-tien-dien'), V('home/tinh-ga-tay-moi-nguoi'),
                V('tinh-lai-vay'), V('tinh-lai-kep-2')],  # 영어 화면·'undefined' 통화 기호로 깨진 숨긴 쪽 — 새 디자인에서 링크하지 않음 (최종 검토 4, 2026-12-23)
    'medical_cats': ['health', 'baby'],
    'medical_note': 'Kết quả chỉ mang tính tham khảo, không thay cho tư vấn y khoa. Hãy hỏi ý kiến bác sĩ hoặc nhân viên y tế.',
    'legal_cats': ['gw', 'tax', 'benefits', 'estate', 'save', 'stock', 'biz'],
    'legal_note': 'Kết quả là số ước tính để lập kế hoạch, không phải tư vấn thuế, pháp lý hay đầu tư. Quy định và mức thuế có thể thay đổi — hãy luôn kiểm tra nguồn chính thức hoặc hỏi chuyên gia.',
}

# ------------------------------------------------------------------ 분야 넣기
D['rules'] = [
    ['/vn/benefits/', 'benefits'],
    ['/vn/money/', 'money'], ['/vn/home/', 'tools'],
    ['/vn/health/', 'health'], ['/vn/iq/', 'games'], ['/vn/mbti/', 'games'], ['/vn/zodiac/', 'games'], ['/vn/saju/', 'games'],
    ['/vn/math/', 'math'], ['/vn/science/', 'sci'], ['/vn/tech/', 'tech'], ['/vn/convert/', 'conv'],
    ['/vn/thi/', 'exam'],
]
D['example_prefixes'] = ['/vn/iq/', '/vn/mbti/', '/vn/zodiac/', '/vn/saju/']
OV = {
    'gw': ['luong-gross-net', 'luong-toi-thieu-vung', 'tinh-luong-lam-them-gio', 'tinh-ngay-phep-nam', 'tro-cap-thoi-viec',
           'money/tinh-luong-moi-giay', 'money/tinh-thu-nhap-hang-nam', 'home/doi-gio-sang-thap-phan'],
    'tax': ['thue-thu-nhap-ca-nhan', 'thue-gtgt', 'thue-chuyen-nhuong-bat-dong-san', 'thue-chuyen-nhuong-chung-khoan', 'thue-thua-ke-qua-tang'],
    'benefits': ['tinh-luong-huu', 'tro-cap-thai-san', 'tro-cap-that-nghiep'],
    'estate': ['lai-vay-mua-nha', 'money/tinh-tien-tra-truoc-mua-nha', 'money/tinh-gia-moi-met-vuong', 'money/chia-tien-thue-nha',
               'money/tien-thue-nha-theo-ngay', 'home/tinh-dien-tich-san-nha', 'home/tinh-so-vien-gach'],
    'save': ['lai-tiet-kiem', 'tinh-lai-kep', 'tinh-lai-kep-2', 'tiet-kiem-muc-tieu', 'quy-du-phong', 'tinh-tien-nghi-huu', 'tinh-lam-phat',
             'money/quy-tac-72', 'money/chuyen-doi-apr-apy', 'money/tinh-lai-kep-theo-ngay', 'money/bao-lau-thanh-trieu-phu',
             'money/tien-can-de-nghi-huu', 'money/tinh-ty-le-tiet-kiem'],
    'money': ['tinh-tien-tra-gop', 'tinh-lai-vay', 'chia-thu-nhap-50-30-20', 'money/tinh-lai-don-khoan-vay', 'money/tinh-gop-no',
              'money/ty-le-su-dung-tin-dung', 'money/lap-ngan-sach-hang-thang', 'money/tinh-tai-san-rong', 'money/du-tru-chi-phi-dam-cuoi'],
    'biz': ['money/cach-tinh-roi'],
    'car': ['tinh-chi-phi-xang', 'home/tinh-chi-phi-xang', 'home/tinh-tieu-hao-nhien-lieu', 'convert/doi-mpg-sang-lit-100km'],
    'tools': ['doi-ngay-am-duong', 'tinh-so-ngay', 'tinh-so-ngay-giua-hai-ngay', 'tinh-tuoi', 'dem-nguoc-giang-sinh', 'dong-ho-bam-gio-online',
              'dem-so-tu', 'tinh-tien-dien-thiet-bi', 'tinh-chi-phi-du-lich', 'ten-tieng-han-cua-ban'],
    'exam': ['tinh-diem-xet-tot-nghiep-thpt', 'diem-can-de-do-tot-nghiep', 'tinh-diem-xet-tuyen-dai-hoc', 'diem-uu-tien-xet-tuyen',
             'home/tinh-diem-trung-binh', 'home/tinh-diem-thi-cuoi-ky', 'home/tinh-diem-bai-kiem-tra'],
    'stock': ['money/neu-dau-tu-tu-truoc', 'money/tinh-cagr', 'money/tinh-ty-suat-co-tuc', 'money/tinh-ty-suat-loi-nhuan'],
    'health': ['tinh-bmi', 'tinh-tuoi-tho', 'tinh-ngay-rung-trung'],
    'baby': ['tinh-ngay-du-sinh', 'health/chuan-tang-truong-tre-who', 'health/du-doan-chieu-cao-cua-con', 'health/luong-sua-cho-be-moi-ngay',
             'health/tang-can-khi-mang-thai', 'health/tinh-ngay-phoi-lam-to', 'health/tinh-ngay-thu-thai-du-sinh', 'health/tinh-ngay-thu-thai',
             'health/tinh-nhom-mau-cua-con', 'health/tuoi-hieu-chinh-tre-sinh-non'],
    'math': ['percentage-calculator', 'fraction-calculator', 'root-exponent-calculator', 'calculator', 'scientific-calculator'],
    'games': ['test-iq-mien-phi', 'trac-nghiem-mbti', 'do-hop-nhau-mbti', 'test-do-hop-kpop', 'tu-vi-2027', 'xem-la-so-tu-tru',
              'math/tinh-bach-phan-vi-iq'],
}
D['overrides'] = {V(f): cid for cid, fs in OV.items() for f in fs}
D['overrides']['/vn/benefits/'] = 'benefits'
# 카드 이름: 제목에서 잘리거나 서로 헷갈리는 것만
D['cards'] = {V('tinh-chi-phi-xang'): {'name': 'Tính chi phí xăng mỗi người'},
              V('home/tinh-chi-phi-xang'): {'name': 'Chi phí xăng và nhiên liệu chuyến đi'},
              V('home/luong-thuc-an-cho-meo'): {'name': 'Lượng thức ăn cho chó mèo'},
              V('tinh-so-ngay'): {'name': 'Cộng trừ ngày, đếm ngược'},
              V('math/tinh-dien-tich-hinh-tron'): {'name': 'Tính diện tích hình tròn'},
              V('tinh-lai-kep-2'): {'name': 'Lãi kép có gửi thêm hằng tháng'},
              V('calculator'): {'name': 'Máy tính bỏ túi online'},
              V('diem-uu-tien-xet-tuyen'): {'name': 'Điểm ưu tiên xét tuyển'},
              V('tinh-diem-xet-tot-nghiep-thpt'): {'name': 'Tính điểm xét tốt nghiệp THPT'},
              V('diem-can-de-do-tot-nghiep'): {'name': 'Cần bao nhiêu điểm để đỗ tốt nghiệp?'}}

D['folds_default'] = [['Nguồn chính thức', [CHINHPHU, VBPL]], ['Thuế & tài chính', [THUE, MOF]], ['Bảo hiểm xã hội', [BHXH]]]


def cat(cid, slug, name, icon, scope, desc, about, ex, subcats=(), examples=(), folds=None, exam=False):
    c = {'id': cid, 'slug': slug, 'name': name, 'icon': icon, 'scope': scope, 'desc': desc, 'about': about, 'ex': ex,
         'subcats': [list(x) for x in subcats], 'examples': [list(x) for x in examples]}
    if exam:
        c['exam'] = True
    if folds:
        c['folds'] = folds
    return c


D['categories'] = [
    cat('gw', 'luong-va-viec-lam', 'Lương & việc làm', 'ic-gw.svg', 'local',
        'Đổi lương Gross sang Net, lương tối thiểu vùng, lương làm thêm giờ, ngày phép năm và trợ cấp thôi việc.',
        'Công cụ cho người đi làm ở Việt Nam: đổi lương Gross sang Net sau bảo hiểm và thuế TNCN, tra lương tối thiểu vùng theo tháng và theo giờ, tính lương làm thêm giờ 150%, 200%, 300% và làm thêm ban đêm, ngày nghỉ phép năm theo thâm niên, trợ cấp thôi việc và mất việc làm.',
        'lương Net, làm thêm giờ',
        [['Lương Gross – Net', 'gross|net|thu-nhap|moi-giay'], ['Lương tối thiểu', 'toi-thieu'], ['Làm thêm giờ', 'lam-them|thap-phan'],
         ['Nghỉ phép', 'phep'], ['Thôi việc', 'thoi-viec']], [],
        [['Pháp luật lao động', [NOIVU, VBPL]], ['Thuế thu nhập', [THUE]], ['Bảo hiểm', [BHXH]]]),
    cat('tax', 'thue', 'Thuế', 'ic-tax.svg', 'local',
        'Thuế thu nhập cá nhân 2026, thuế GTGT (VAT), thuế chuyển nhượng nhà đất, chứng khoán, thừa kế và quà tặng.',
        'Công cụ tính thuế cho cá nhân: thuế thu nhập cá nhân từ tiền lương 2026 (so sánh biểu mới 5 bậc và biểu cũ 7 bậc), cộng hoặc tách thuế GTGT 8% và 10%, thuế TNCN 2% khi chuyển nhượng bất động sản, thuế 0,1% khi bán chứng khoán, cùng thuế TNCN với thu nhập từ thừa kế, quà tặng và trúng thưởng.',
        'thuế TNCN, VAT',
        [['Thuế TNCN', 'thu-nhap-ca-nhan|thua-ke'], ['Thuế GTGT (VAT)', 'gtgt'], ['Nhà đất', 'bat-dong-san'], ['Chứng khoán', 'chung-khoan']], [],
        [['Thuế', [THUE, MOF]], ['Văn bản pháp luật', [VBPL]], ['Thủ tục', [DVC]]]),
    cat('benefits', 'bao-hiem-va-tro-cap', 'Bảo hiểm & trợ cấp', 'ic-benefit.svg', 'local',
        'Lương hưu theo Luật BHXH 2024, tiền thai sản, trợ cấp thất nghiệp và các chế độ hỗ trợ của Nhà nước.',
        'Công cụ về bảo hiểm xã hội và trợ cấp: tỷ lệ hưởng lương hưu theo Luật Bảo hiểm xã hội 2024, tiền chế độ thai sản, trợ cấp thất nghiệp theo mức lương đóng bảo hiểm, cùng tổng hợp các chế độ hỗ trợ của Nhà nước. Điều kiện hưởng nên được kiểm tra lại với cơ quan bảo hiểm xã hội.',
        'lương hưu, thai sản',
        [['Lương hưu', 'huu'], ['Thai sản', 'thai-san'], ['Thất nghiệp', 'that-nghiep'], ['Chế độ hỗ trợ', 'benefits/']], [],
        [['Bảo hiểm xã hội', [BHXH]], ['Chính sách', [NOIVU, CHINHPHU]], ['Thủ tục', [DVC]]]),
    cat('estate', 'nha-dat-va-vay-mua-nha', 'Nhà đất & vay mua nhà', 'ic-estate.svg', 'local',
        'Lãi vay mua nhà trả góp, tiền trả trước, giá mỗi mét vuông, chia tiền thuê nhà và số viên gạch lát nền.',
        'Công cụ khi mua, thuê và sửa nhà: số tiền trả góp hằng tháng khi vay mua nhà, khoản trả trước và tỷ lệ cho vay trên giá trị nhà, giá mỗi mét vuông, chia tiền thuê nhà ở ghép, tiền thuê theo ngày khi dọn vào hay dọn ra, diện tích sàn và số viên gạch lát nền.',
        'vay mua nhà, trả trước',
        [['Vay mua nhà', 'vay-mua-nha|tra-truoc'], ['Thuê nhà', 'thue-nha'], ['Diện tích & giá', 'met-vuong|dien-tich|vien-gach']], [],
        [['Nhà ở & xây dựng', [MOC]], ['Tín dụng', [SBV]], ['Văn bản pháp luật', [VBPL]]]),
    cat('save', 'tiet-kiem-va-huu-tri', 'Tiết kiệm & hưu trí', 'ic-save.svg', 'local',
        'Lãi tiết kiệm ngân hàng, lãi kép, quỹ dự phòng, tiết kiệm theo mục tiêu, lạm phát và tiền cần để nghỉ hưu.',
        'Công cụ để dành tiền: lãi tiết kiệm ngân hàng gửi bao nhiêu được bao nhiêu, lãi kép có gửi thêm hằng tháng, quy tắc 72, đổi APR sang APY, quỹ dự phòng khẩn cấp, mỗi tháng cần để dành bao nhiêu cho một mục tiêu, ảnh hưởng của lạm phát và số tiền cần tích lũy để nghỉ hưu.',
        'lãi tiết kiệm, lãi kép',
        [['Lãi tiết kiệm', 'tiet-kiem.html|lai-kep|quy-tac-72|apr'], ['Mục tiêu & dự phòng', 'muc-tieu|du-phong|trieu-phu|ty-le-tiet-kiem'],
         ['Nghỉ hưu', 'huu'], ['Lạm phát', 'lam-phat']], [],
        [['Ngân hàng', [SBV]], ['Tiền gửi', [DIV]], ['Thống kê giá cả', [NSO]]]),
    cat('money', 'vay-va-chi-tieu', 'Vay & chi tiêu', 'ic-money.svg', 'local',
        'Tiền trả góp khoản vay, lãi đơn, gộp nợ, tỷ lệ sử dụng thẻ tín dụng, ngân sách 50/30/20 và chi phí đám cưới.',
        'Công cụ quản lý nợ và chi tiêu: số tiền trả góp mỗi tháng, lãi đơn khoản vay, vay hợp nhất có tiết kiệm không, tỷ lệ sử dụng tín dụng, chia thu nhập theo quy tắc 50/30/20, lập ngân sách hằng tháng, tài sản ròng và dự trù chi phí đám cưới.',
        'trả góp, ngân sách',
        [['Vay & trả góp', 'tra-gop|lai-vay|lai-don'], ['Nợ & tín dụng', 'gop-no|tin-dung'], ['Ngân sách', '50-30-20|ngan-sach|dam-cuoi'], ['Tài sản', 'tai-san']], [],
        [['Tín dụng', [SBV]], ['Tài chính', [MOF]], ['Văn bản pháp luật', [VBPL]]]),
    cat('biz', 'kinh-doanh', 'Kinh doanh', 'ic-biz.svg', 'local',
        'Tỷ suất hoàn vốn (ROI) và ROI hằng năm cho dự án kinh doanh.',
        'Công cụ cho người kinh doanh: tính tỷ suất hoàn vốn ROI và ROI quy ra hằng năm. Thuế GTGT nằm trong mục Thuế.',
        'ROI',
        [['ROI', 'roi']], [],
        [['Thuế', [THUE]], ['Thủ tục', [DVC]], ['Văn bản pháp luật', [VBPL]]]),
    cat('car', 'xe-va-xang', 'Xe & xăng', 'ic-car.svg', 'local',
        'Chi phí xăng cho chuyến đi và mỗi người, mức tiêu hao nhiên liệu L/100 km và đổi MPG.',
        'Công cụ cho người đi xe: chi phí xăng và lượng nhiên liệu cho một chuyến đi, chia tiền xăng mỗi người, mức tiêu hao nhiên liệu theo L/100 km và km/L, đổi MPG sang lít/100 km.',
        'tiền xăng, L/100 km',
        [['Chi phí xăng', 'chi-phi-xang'], ['Tiêu hao nhiên liệu', 'tieu-hao|mpg']], [],
        [['Xăng dầu', [MOIT]], ['Văn bản pháp luật', [VBPL]]]),
    cat('tools', 'tien-ich-hang-ngay', 'Tiện ích hằng ngày', 'ic-tools.svg', 'local',
        'Đổi ngày âm dương, đếm số ngày, tính tuổi, tiền điện thiết bị, đếm từ, bấm giờ và công cụ nhà bếp.',
        'Tiện ích dùng hằng ngày: đổi ngày âm lịch – dương lịch, đếm số ngày giữa hai ngày, tính tuổi chính xác, đếm ngược Giáng sinh, đồng hồ bấm giờ, đếm số từ, tiền điện của từng thiết bị, chi phí du lịch, so sánh giá theo đơn vị, công thức nấu ăn, tuổi chó mèo và tên tiếng Hàn của bạn.',
        'lịch âm, số ngày',
        [['Ngày & giờ', 'am-duong|so-ngay|tuoi.html|giang-sinh|bam-gio|gio-phut|chenh-lech|yeu-nhau'], ['Điện & nhà cửa', 'dien'],
         ['Mua sắm & du lịch', 'gia|dang-ky|du-lich'], ['Nhà bếp', 'cup|cong-thuc|khuon|trung|gao|ca-phe|pizza'],
         ['Thú cưng', 'cho|meo'], ['Chữ & đọc', 'tu.html|doc|go-phim|thuyet-trinh|tieng-han']], [],
        [['Điện', [EVN, MOIT]], ['Thủ tục', [DVC]]]),
    cat('exam', 'thi-cu-va-tuyen-sinh', 'Thi cử & tuyển sinh', 'ic-exam.svg', 'local',
        'Điểm xét tốt nghiệp THPT, điểm cần để đỗ, điểm xét tuyển đại học, điểm ưu tiên và điểm trung bình.',
        'Công cụ cho học sinh lớp 12 và thí sinh: tính điểm xét tốt nghiệp THPT, tính ngược điểm thi cần đạt để đỗ tốt nghiệp từ học bạ, điểm xét tuyển đại học gồm tổng 3 môn và điểm ưu tiên, điểm ưu tiên thực được cộng, cùng điểm trung bình có trọng số. Đáp án chính thức của Kỳ thi tốt nghiệp THPT đang được chúng tôi chuẩn bị.',
        'điểm tốt nghiệp, xét tuyển',
        [['Tốt nghiệp THPT', 'tot-nghiep'], ['Xét tuyển đại học', 'xet-tuyen'], ['Điểm trung bình', 'diem-trung-binh|diem-thi|diem-bai']], [],
        [['Thi & tuyển sinh', [MOET, THISINH]], ['Thủ tục', [DVC]]], exam=True),
    cat('stock', 'chung-khoan-va-dau-tu', 'Chứng khoán & đầu tư', 'ic-stock.svg', 'common',
        'Nếu đầu tư từ trước, CAGR, tỷ suất cổ tức và tỷ suất lợi nhuận đầu tư.',
        'Công cụ đầu tư: nếu đầu tư từ trước thì giờ được bao nhiêu, tốc độ tăng trưởng kép hằng năm (CAGR), tỷ suất cổ tức và tỷ lệ chi trả, tỷ suất lợi nhuận khi có nộp thêm và rút ra. Giá trị đầu tư có thể tăng hoặc giảm; kết quả trong quá khứ không bảo đảm kết quả tương lai.',
        'CAGR, cổ tức',
        [['Lợi nhuận', 'cagr|loi-nhuan|dau-tu'], ['Cổ tức', 'co-tuc']], [],
        [['Thị trường chứng khoán', [SSC, HOSE]], ['Thuế đầu tư', [THUE]]]),
    cat('health', 'suc-khoe', 'Sức khỏe', 'ic-health.svg', 'common',
        'BMI người châu Á, calo, tỷ lệ mỡ, chạy bộ, giấc ngủ và chu kỳ kinh nguyệt.',
        'Công cụ sức khỏe và thể dục: BMI và cân nặng lý tưởng, nhu cầu calo và protein, tỷ lệ mỡ cơ thể, pace chạy bộ, nhịp tim, giờ đi ngủ, chu kỳ kinh nguyệt và ngày rụng trứng, cai thuốc lá. Kết quả chỉ là ước tính và không thay cho lời khuyên của bác sĩ.',
        'BMI, calo',
        [['Cân nặng & dinh dưỡng', 'bmi|bmr|tdee|can-nang|calo|macro|protein|carb|mo|nac|nuoc|khung|dang-nguoi|vong-eo|giam-can'],
         ['Tập luyện', '1rm|rep|pace|chay|buoc|nhip-tim|leo-nui|phan-xa'], ['Giấc ngủ', 'ngu'],
         ['Kinh nguyệt', 'kinh-nguyet|rung-trung|hoang-the|tranh-thai'], ['Thuốc lá & rượu', 'thuoc-la|ruou|con|caffeine'],
         ['Khác', 'tuoi-tho|huyet-ap|chong-nang']], []),
    cat('baby', 'mang-thai-va-tre-em', 'Mang thai & trẻ em', 'ic-baby.svg', 'common',
        'Ngày dự sinh, ngày thử thai, tăng cân khi mang thai, lượng sữa cho bé và chuẩn tăng trưởng WHO.',
        'Công cụ cho mẹ bầu và em bé: ngày dự sinh và tuổi thai, ngày thụ thai và ngày phôi làm tổ, khi nào nên thử thai, tăng cân khi mang thai, lượng sữa cho bé mỗi ngày, chuẩn cân nặng chiều cao theo WHO, tuổi hiệu chỉnh trẻ sinh non, dự đoán chiều cao và nhóm máu của con. Kết quả chỉ là ước tính và không thay cho khám thai hay tư vấn của bác sĩ.',
        'ngày dự sinh, sữa cho bé',
        [['Mang thai', 'du-sinh|thu-thai|lam-to|mang-thai'], ['Em bé & trẻ nhỏ', 'sua|tre|chieu-cao|nhom-mau']], [],
        [['Y tế', [MOH]]]),
    cat('math', 'toan-hoc', 'Toán học', 'ic-math.svg', 'common',
        'Phần trăm, phân số, hình học, phương trình, thống kê và máy tính khoa học.',
        'Công cụ toán học và thống kê có lời giải từng bước: phần trăm và chênh lệch phần trăm, phân số, diện tích và thể tích, giải phương trình và ma trận, xác suất, trung bình, độ lệch chuẩn và máy tính khoa học.',
        'phần trăm, phân số',
        [['Phần trăm', 'percentage|phan-tram'], ['Hình học', 'dien-tich|the-tich|chu-vi|tam-giac|hinh|canh-huyen|he-so-goc|luong-giac|sin-cos|goc|cos'],
         ['Đại số', 'phuong-trinh|ma-tran|dinh-thuc|logarit|luy-thua|giai-thua|root|fraction|phan-so|modulo|ti-le|ti-so|nguyen-to|ucln|co-so|la-ma'],
         ['Thống kê & xác suất', 'trung-binh|lech-chuan|thong-ke|phan-vi|xac-suat|xuc-xac|dong-xu|ngau-nhien|hoi-quy|z-score|monty|xo-so']], []),
    cat('sci', 'khoa-hoc', 'Khoa học', 'ic-sci.svg', 'common',
        'Định luật Ohm, khí lý tưởng, lực F = ma, động năng, khối lượng riêng, nồng độ mol và nhiệt độ.',
        'Công cụ vật lý và hóa học có hiển thị công thức.',
        'định luật Ohm, nồng độ mol'),
    cat('tech', 'cong-nghe', 'Công nghệ', 'ic-tech.svg', 'common',
        'Đổi đơn vị byte và tạo mật khẩu ngẫu nhiên.',
        'Công cụ công nghệ: đổi KB, MB, GB, TB (cả KiB, MiB) và tạo mật khẩu mạnh, an toàn.',
        'byte, mật khẩu'),
    cat('conv', 'doi-don-vi', 'Đổi đơn vị', 'ic-conv.svg', 'common',
        'Độ dài, khối lượng, diện tích đất, triệu – tỷ – nghìn tỷ, size quần áo, giày và màn hình.',
        'Đổi đơn vị dùng hằng ngày: độ dài, khối lượng, thể tích, diện tích đất, triệu sang tỷ và nghìn tỷ, inch sang cm, size quần áo, giày, nhẫn, nệm, khổ giấy và kích thước tivi.',
        'inch sang cm, triệu sang tỷ',
        [['Đơn vị đo', 'don-vi|gallon|pound|feet|inch|radian|ma-luc|cup|mg|ap-suat|cong-suat'], ['Size & kích thước', 'size|nem|kho-giay|chieu-cao'],
         ['Màn hình & ảnh', 'man-hinh|tivi|phan-giai|anh'], ['Số lớn', 'trieu|ty'], ['Giờ & ngày', 'gio|mui-gio|nam-nhuan|thu-trong-tuan']], []),
    cat('games', 'trac-nghiem-va-giai-tri', 'Trắc nghiệm & giải trí', 'ic-games.svg', 'common',
        'Test IQ, trắc nghiệm MBTI, độ hợp nhau MBTI và K-pop, lá số Tứ Trụ và tử vi 2027.',
        'Trắc nghiệm và giải trí ngay trên trình duyệt: test IQ 120 câu, trắc nghiệm MBTI 16 nhóm tính cách, bảng độ hợp nhau MBTI, độ hợp K-pop, lá số Tứ Trụ kiểu Hàn Quốc và tử vi theo năm. Kết quả chỉ để giải trí.',
        'test IQ, MBTI, tử vi',
        [['IQ', 'iq'], ['MBTI', 'mbti'], ['Tứ Trụ & tử vi', 'saju|tu-tru|tu-vi|zodiac'], ['K-pop', 'kpop']],
        [['Ý nghĩa điểm IQ', 'iq/'], ['Độ hợp MBTI', 'mbti/'], ['Tuổi con gì', 'zodiac/'], ['Tứ Trụ', 'saju/']]),
    cat('ai', 'ai-va-kinh-doanh', 'AI & kinh doanh', 'ic-ai.svg', 'common',
        'Chi phí công cụ trí tuệ nhân tạo và các phép tính cho kinh doanh.',
        'Công cụ về chi phí trí tuệ nhân tạo (AI) và các phép tính cho kinh doanh.',
        'chi phí AI'),
]

# ------------------------------------------------------------------ 첫 화면 묶음
D['seasons'] = [
    {'months': [12, 1, 2], 'title': 'Tết Nguyên đán · lịch âm, chi tiêu và tiết kiệm', 'sd': 'Được xem nhiều nhất lúc này',
     'items': [V('doi-ngay-am-duong'), V('luong-gross-net'), V('chia-thu-nhap-50-30-20'), V('tinh-chi-phi-du-lich')]},
    {'months': [3, 4, 5], 'title': 'Quyết toán thuế TNCN và ôn thi tốt nghiệp', 'sd': 'Được xem nhiều nhất lúc này',
     'items': [V('thue-thu-nhap-ca-nhan'), V('luong-gross-net'), V('tinh-diem-xet-tot-nghiep-thpt'), V('diem-can-de-do-tot-nghiep')]},
    {'months': [6, 7, 8], 'title': 'Mùa thi tốt nghiệp THPT và xét tuyển đại học', 'sd': 'Được xem nhiều nhất lúc này',
     'items': [V('tinh-diem-xet-tot-nghiep-thpt'), V('tinh-diem-xet-tuyen-dai-hoc'), V('diem-uu-tien-xet-tuyen'), V('diem-can-de-do-tot-nghiep')]},
    {'months': [9, 10, 11], 'title': 'Cuối năm · tiết kiệm, vay mua nhà và nghỉ hưu', 'sd': 'Được xem nhiều nhất lúc này',
     'items': [V('lai-tiet-kiem'), V('lai-vay-mua-nha'), V('tinh-luong-huu'), V('tinh-tien-nghi-huu')]},
]
D['pick'] = {'title': 'Điểm xét tốt nghiệp THPT: 4 môn thi và học bạ 3 năm',
             'text': 'Nhập điểm 4 môn thi và điểm trung bình cả năm lớp 10, 11, 12 để xem ngay điểm xét tốt nghiệp, cộng điểm ưu tiên nếu có.',
             'href': V('tinh-diem-xet-tot-nghiep-thpt'), 'sec': 'Gợi ý tuần này', 'sd': 'Công cụ chúng tôi khuyên dùng trước', 'omr_title': 'Bài thi của bạn'}
D['topics'] = [
    {'name': 'Lương & thuế', 'icon': 'ic-gw.svg', 'items': [V('luong-gross-net'), V('thue-thu-nhap-ca-nhan'), V('tinh-luong-lam-them-gio'), V('luong-toi-thieu-vung')]},
    {'name': 'Bảo hiểm & nghỉ hưu', 'icon': 'ic-benefit.svg', 'items': [V('tinh-luong-huu'), V('tro-cap-thai-san'), V('tro-cap-that-nghiep'), V('tinh-tien-nghi-huu')]},
    {'name': 'Mua nhà', 'icon': 'ic-estate.svg', 'items': [V('lai-vay-mua-nha'), V('money/tinh-tien-tra-truoc-mua-nha'), V('thue-chuyen-nhuong-bat-dong-san'), V('money/tinh-gia-moi-met-vuong')]},
    {'name': 'Tiết kiệm', 'icon': 'ic-save.svg', 'items': [V('lai-tiet-kiem'), V('tinh-lai-kep'), V('tiet-kiem-muc-tieu'), V('quy-du-phong')]},
    {'name': 'Nghỉ việc', 'icon': 'ic-money.svg', 'items': [V('tro-cap-thoi-viec'), V('tro-cap-that-nghiep'), V('tinh-ngay-phep-nam'), V('quy-du-phong')]},
    {'name': 'Thi tốt nghiệp & đại học', 'icon': 'ic-exam.svg', 'items': [V('tinh-diem-xet-tot-nghiep-thpt'), V('diem-can-de-do-tot-nghiep'), V('tinh-diem-xet-tuyen-dai-hoc'), V('diem-uu-tien-xet-tuyen')]},
]
D['flows'] = [
    {'title': 'Hiểu bảng lương của bạn', 'items': [V('luong-gross-net'), V('thue-thu-nhap-ca-nhan'), V('tinh-luong-lam-them-gio'), V('luong-toi-thieu-vung')]},
    {'title': 'Nghỉ việc hoặc mất việc', 'items': [V('tro-cap-thoi-viec'), V('tro-cap-that-nghiep'), V('tinh-ngay-phep-nam'), V('quy-du-phong')]},
    {'title': 'Sinh con', 'items': [V('tinh-ngay-du-sinh'), V('tro-cap-thai-san'), V('health/tang-can-khi-mang-thai'), V('health/luong-sua-cho-be-moi-ngay')]},
    {'title': 'Mua nhà', 'items': [V('money/tinh-tien-tra-truoc-mua-nha'), V('lai-vay-mua-nha'), V('money/tinh-gia-moi-met-vuong'), V('thue-chuyen-nhuong-bat-dong-san')]},
    {'title': 'Tiết kiệm', 'items': [V('chia-thu-nhap-50-30-20'), V('quy-du-phong'), V('tiet-kiem-muc-tieu'), V('lai-tiet-kiem')]},
    {'title': 'Nghỉ hưu', 'items': [V('tinh-luong-huu'), V('tinh-tien-nghi-huu'), V('lai-tiet-kiem'), V('tinh-lam-phat')]},
    {'title': 'Đầu tư', 'items': [V('thue-chuyen-nhuong-chung-khoan'), V('money/tinh-ty-suat-co-tuc'), V('money/tinh-cagr'), V('money/neu-dau-tu-tu-truoc')]},
    {'title': 'Thi tốt nghiệp & đại học', 'items': [V('tinh-diem-xet-tot-nghiep-thpt'), V('diem-can-de-do-tot-nghiep'), V('tinh-diem-xet-tuyen-dai-hoc'), V('diem-uu-tien-xet-tuyen')]},
    {'title': 'Trả nợ', 'items': [V('tinh-tien-tra-gop'), V('money/tinh-lai-don-khoan-vay'), V('money/tinh-gop-no'), V('money/ty-le-su-dung-tin-dung')]},
]

# ------------------------------------------------------------------ 화면 글자
S = {
    'all': 'Tất cả', 'all_title': 'Tất cả danh mục', 'more': 'Thêm', 'close': 'Đóng', 'home': 'Trang chủ',
    'search_ph': 'Tìm công cụ', 'search_main_ph': 'Ví dụ: lương Net, thuế', 'search_cat_ph': 'Tìm: {ex}', 'search_btn': 'Tìm',
    'see_subcats': 'Mục con', 'no_result': 'Không có kết quả trong danh mục này.',
    'main_h1_html': 'Máy tính <em>trực tuyến miễn phí</em>',
    'main_lead': 'Lương Gross – Net, thuế TNCN, lương hưu, lãi tiết kiệm và vay mua nhà — miễn phí, không cần đăng ký, dùng tốt trên điện thoại.',
    'cnt_calcs': 'công cụ', 'cnt_exams': 'đề thi có đáp án', 'cnt_year': 'số mới ngay khi công bố',
    'mo_aria': 'Cách hoạt động', 'mo_steps': ['Bước 1', 'Bước 2', 'Bước 3'],
    'mo_t1': 'Nhập số liệu của bạn.', 'mo_f1a': 'Lương tháng (đồng)', 'mo_f1a_v': 20000000, 'mo_f1b': 'Năm tính thuế',
    'mo_t2': 'Xem kết quả ngay.', 'mo_f2': 'Hiện từng dòng tính toán',
    'mo_t3': 'Lưu, so sánh và cài như ứng dụng.',
    'mo_f3a': '⤓ Ứng dụng danh mục', 'mo_f3a_v': 'Dùng được khi không có mạng', 'mo_f3b': '☆ Đã lưu', 'mo_f3b_v': 'Giữ trên thiết bị này',
    'sec_new': 'Mới cập nhật', 'sec_new_sd': 'Công cụ chúng tôi vừa kiểm tra lại',
    'sec_top': 'Dùng nhiều nhất', 'sec_top_sd': 'Miễn phí, không cần đăng ký.',
    'sec_topic': 'Theo chủ đề', 'sec_topic_sd': 'Chọn việc bạn muốn tính ngay bây giờ',
    'sec_cat': 'Theo danh mục', 'sec_cat_sd': 'Tất cả danh mục cho Việt Nam',
    'sec_about': 'Về Hong Life Calculators',
    'about': 'Các công cụ được làm theo quy định và mức chính thức của Việt Nam — luật, nghị định, thông tư và thông tin từ cơ quan thuế, bảo hiểm xã hội. Phép tính chạy ngay trên thiết bị của bạn và không cần đăng ký.',
    'sec_share': 'Lưu & chia sẻ', 'share_lead': 'Lưu lại để dễ tìm, hoặc gửi cho người đang cần.',
    'pick_tag': 'Gợi ý', 'pick_btn': 'Tính ngay →', 'use_now': 'Mở →', 'use_now_btn': 'Dùng ngay',
    'app_btn': '⤓ Cài ứng dụng', 'fav_btn': '☆ Lưu', 'fav_on': '★ Đã lưu', 'share_btn': '↗ Chia sẻ',
    'copied': 'Đã sao chép liên kết', 'insta_tip': 'Đã sao chép liên kết — dán vào Instagram (story hoặc tiểu sử).',
    'share_names': {'zalo': 'Zalo', 'facebook': 'Facebook', 'messenger': 'Messenger', 'whatsapp': 'WhatsApp', 'x': 'X', 'telegram': 'Telegram',
                    'instagram': 'Instagram', 'email': 'Email', 'sms': 'Tin nhắn', 'fav': '☆ Lưu', 'copy': 'Sao chép liên kết'},
    'chips_card': ['Miễn phí', 'Không cần đăng ký'], 'chip_top': 'Phổ biến',
    'uses_default': ['Tính nhanh trên điện thoại', 'Lưu lại để so sánh sau'],
    'sub_default': 'Nhập số liệu và xem kết quả ngay.',
    'cat_n': 'công cụ', 'cat_year': 'số mới ngay khi công bố', 'cat_zero': 'đăng ký',
    'cat_steps': ['Nhập số liệu của bạn', 'Xem kết quả ngay', 'Cài ứng dụng danh mục và dùng khi không có mạng'],
    'sub_type': 'Loại', 'sub_ex': 'Ví dụ',
    'tab_all': 'Tất cả', 'tab_calc': 'Công cụ tính', 'tab_ex': 'Bảng & hướng dẫn',
    'sort_top': 'Phổ biến nhất', 'sort_new': 'Mới nhất', 'sort_az': 'A–Z',
    'saved_h': '⭐ Công cụ đã lưu', 'saved_empty': 'Bấm ☆ Lưu ở bất kỳ công cụ nào, công cụ đó sẽ hiện ở đây.',
    'saved_note': 'Chỉ lưu trên thiết bị này.',
    'other_cats': 'Danh mục khác', 'about_cat': 'Về danh mục này',
    'en_more': 'Thêm {n} công cụ về chủ đề này bằng tiếng Anh →',
    'en_only': 'Danh mục này chưa có công cụ bằng tiếng Việt. Bạn có thể dùng bản tiếng Anh:',
    'crumb_cat': 'Danh mục', 'meta_cat': 'Danh mục', 'meta_where': 'Dùng trên', 'meta_where_v': 'web · Android · iPhone · máy tính',
    'meta_price': 'Giá', 'meta_price_v': 'miễn phí · không cần đăng ký',
    'chip_updated': 'Cập nhật {y}', 'chip_offline': 'Dùng được khi không có mạng',
    'how_h': 'Cách dùng · 3 bước', 'step_lbl': 'BƯỚC {n}', 'step1': 'Nhập: {fields}', 'step1_default': 'Nhập số liệu của bạn',
    'step2': 'Xem kết quả ngay, từng dòng một', 'step3': 'Lưu hoặc chia sẻ',
    'flow_now': '(bạn đang ở đây)', 'flow_h': 'Bước tiếp theo',
    'inst_h': 'Cài như ứng dụng', 'inst_tabs': ['Android', 'iPhone', 'Máy tính'],
    'inst_android': ['Bấm ⤓ Cài ứng dụng (hoặc trong Chrome: menu ⋮ → Cài đặt ứng dụng)', 'Xác nhận “Cài đặt”', 'Biểu tượng “{cat}” hiện trên màn hình chính'],
    'inst_iphone': ['Mở trang này bằng Safari', 'Bấm nút Chia sẻ (□↑)', 'Chọn “Thêm vào MH chính”'],
    'inst_pc': ['Trong Chrome hoặc Edge, bấm biểu tượng cài đặt trên thanh địa chỉ', 'Hoặc menu → Cài đặt ứng dụng', 'Mở từ menu Start hoặc Dock'],
    'app_note': 'Ứng dụng này gom các công cụ “{cat}” và vẫn mở được khi không có mạng sau lần truy cập đầu tiên.',
    'similar_h': 'Công cụ tương tự',
    'vis': ['Đang xem', 'Hôm nay', 'Hôm qua'], 'pop_tab': 'Phổ biến', 'new_tab': 'Mới nhất',
    'news_tabs': {'news': 'Tin tức', 'dates': 'Lịch thi', 'notices': 'Thông báo'},
    'g12_notice': 'Cập nhật mới', 'g12_notice_s': 'những gì mới', 'g12_faq': 'Hỏi đáp', 'g12_faq_s': 'trả lời ngắn',
    'g12_req': 'Đề xuất công cụ', 'g12_req_s': 'gửi ý tưởng',
    'see_all': 'Xem tất cả →', 'en_lbl': 'tiếng Anh', 'page_n': 'Trang {n}',
    'notices_h1': 'Cập nhật mới', 'notices_lead': 'Những trang chúng tôi vừa kiểm tra lại, kèm ngày kiểm tra.',
    'faq_h1': 'Hỏi đáp', 'faq_lead': 'Trả lời ngắn về cách các công cụ hoạt động.',
    'faq': [
        ['Các công cụ có miễn phí không?', 'Có. Tất cả công cụ đều miễn phí và dùng được mà không cần đăng ký.'],
        ['Số liệu tôi nhập có bị gửi đi đâu không?', 'Không. Phép tính chạy ngay trong trình duyệt của bạn.'],
        ['Quy định và mức tính lấy từ đâu?', 'Từ nguồn chính thức ghi trên từng trang — ví dụ luật, nghị định, thông tư, cơ quan thuế và Bảo hiểm xã hội Việt Nam.'],
        ['Có thể dùng kết quả như số liệu chính thức không?', 'Không. Kết quả là số ước tính để lập kế hoạch, không phải tư vấn thuế, pháp lý hay đầu tư. Hãy luôn kiểm tra lại với cơ quan có thẩm quyền, bộ phận nhân sự hoặc chuyên gia thuế.'],
        ['Làm sao để lưu một công cụ?', 'Bấm ☆ Lưu. Công cụ đó sẽ hiện trong “Công cụ đã lưu” trên thiết bị này.'],
        ['Tôi thấy có lỗi. Báo lỗi thế nào?', 'Qua trang “Báo lỗi” ở cuối mỗi trang. Chúng tôi sẽ sửa sớm nhất có thể.'],
    ],
    'req_url': '/report-error.html',
    'share_text': 'Thử công cụ này:',
}
assert set(S) == set(ID['s']), (set(S) ^ set(ID['s']))
D['s'] = S

# ------------------------------------------------------------------ 시험 글자
E = {
    'home_h1_html': 'Thi cử & tuyển sinh: <b>thi tốt nghiệp THPT</b>',
    'home_lead': 'Chúng tôi đang chuẩn bị đáp án chính thức của Kỳ thi tốt nghiệp THPT (trung học phổ thông) để bạn dò bài trực tuyến. Trong lúc chờ, hãy tính điểm xét tốt nghiệp, điểm cần để đỗ, điểm xét tuyển đại học và điểm ưu tiên.',
    'search_ph': 'Tìm kỳ thi: tốt nghiệp THPT…',
    'rows': [['Thi tốt nghiệp THPT', 'group:vestibular,outro'], ['Lối tắt', 'links']],
    'subjects': [],
    'links': [['Điểm xét tốt nghiệp THPT', V('tinh-diem-xet-tot-nghiep-thpt')], ['Điểm cần để đỗ tốt nghiệp', V('diem-can-de-do-tot-nghiep')],
              ['Điểm xét tuyển đại học', V('tinh-diem-xet-tuyen-dai-hoc')], ['Điểm ưu tiên xét tuyển', V('diem-uu-tien-xet-tuyen')]],
    'result_link': '',
    'groups': {'vestibular': 'Thi tốt nghiệp THPT', 'outro': 'Thi tốt nghiệp THPT'},
    'tabs': ['Thi tốt nghiệp THPT', 'Tất cả'],
    'tabs_all': 'Tất cả',
    'names': {'thpt-tot-nghiep': 'Kỳ thi tốt nghiệp THPT'},
    'orgs': {'thpt-tot-nghiep': 'Bộ Giáo dục và Đào tạo'},
    'notes': {},
    'k_nof': '{n} trong {o}',
    'map_video_q': 'chữa đề {exam} {year} câu {q}',
    't_and': ' và ',
    't_title_n': 'Đáp án {ex} {y} mã đề {a} và {b}: dò bài của bạn',
    't_title_1': 'Đáp án {ex} {y} mã đề {a}: dò bài của bạn',
    't_title_0': 'Đáp án {ex} {y}{secs}: dò bài của bạn',
    't_desc': '{ex} {y} – {what}. Đáp án chính thức{cads}: tô đáp án trên phiếu trả lời trực tuyến và xem ngay số câu đúng.',
    't_desc_cads': ' mã đề {c}',
    't_nq': '{n} câu', 't_q': 'câu',
    't_cad_h': ': đáp án và chấm điểm',
    't_nopt': '{n} phương án ({a}–{b})',
    't_secs': '{s}: câu {a} đến {b}',
    't_faq_score_q': '{ex} được chấm điểm thế nào?',
    't_faq_tri_q': 'Cần bao nhiêu câu đúng ở {ex} {y}?',
    't_faq_tri_a': 'Tùy cách chấm điểm: {tri}',
    't_years_q': 'Ở đây có {ex} những năm nào?',
    't_years_a': 'Năm nào đã được chúng tôi đối chiếu đáp án chính thức thì có nút ▶. Các năm khác hiện là “{prep}” cho đến khi đối chiếu xong.',
    't_about_ex': 'Về {ex}',
    't_ncad': '{n} mã đề',
    't_home_title': 'Thi tốt nghiệp THPT: tính điểm và đáp án chính thức | {site}',
    't_cad_faq_q': 'Dò đáp án {ex} {y} {cad} thế nào?',
    't_cad_faq_a': 'Mở phần “{cad}” trên trang này rồi bấm ▶. Phiếu trả lời đã có sẵn đáp án chính thức của mã đề đó{ann}.',
    't_cad_faq_ann': '; câu bị hủy ({q}) được tính đúng cho mọi thí sinh',
    't_card_only': 'Phiếu trả lời có đáp án',
    't_card_only_note': 'Đề thi không được công bố. Tô các đáp án bạn đã chọn khi làm bài, kết quả hiện ngay.',
    'ban_new': 'Mới: đáp án {exam} {year}',
    'ban_sub': '{n} mã đề · đáp án chính thức · kết quả ngay',
    'solve_h': 'Kỳ thi để dò đáp án', 'solve_sd': 'Chọn theo loại hoặc tên kỳ thi',
    'latest_h': 'Mới thêm', 'most_h': 'Được dò nhiều nhất',
    'most_empty': 'Những kỳ thi được dò nhiều nhất sẽ hiện ở đây.',
    'about_h': 'Về mục này',
    'about': 'Chúng tôi thu thập đáp án chính thức do đơn vị tổ chức thi công bố và đối chiếu trước khi đăng. Bạn tô đáp án ngay trên trình duyệt, không cần đăng ký, và xem ngay số câu đúng. Điểm chính thức và kết quả đỗ hay trượt chỉ do cơ quan tổ chức thi công bố. Các kỳ thi trong danh sách hiện là “đang chuẩn bị” cho đến khi chúng tôi đối chiếu xong đáp án chính thức.',
    'prep': 'đang chuẩn bị',
    'resolve': '▶ Dò đáp án', 'write': '✎ Viết bài',
    'year_col': 'Năm', 'files_col': 'Đề thi & đáp án', 'tab_all': 'Tất cả', 'essay_tab': 'Tự luận',
    'list_h1': '{exam} <b>đáp án</b> {y0}–{y1}',
    'list_title': 'Đáp án {exam} {y0}–{y1}: dò bài trực tuyến',
    'list_desc': 'Đáp án chính thức {exam} ({org}): tô đáp án trên phiếu trả lời trực tuyến và xem ngay số câu đúng.',
    'chips_org': '{org} · chính thức', 'chips_q': '{n} câu', 'chips_opt': '{n} phương án', 'chips_days': '{n} phần', 'chips_essay': 'Tự luận',
    'saved_h': '⭐ Kỳ thi đã lưu', 'saved_empty': 'Bấm ☆ ở một kỳ thi để lưu vào đây. Chỉ lưu trên thiết bị này.',
    'save': '☆ Lưu kỳ thi', 'saved': '★ Đã lưu',
    'round_title': 'Đáp án chính thức {exam} {year}: dò bài của bạn',
    'round_desc': 'Đáp án chính thức {exam} {year} ({org}). Tô đáp án trên phiếu trả lời và xem ngay số câu đúng.',
    'round_h1': '{exam} {year} <b>đáp án theo mã đề</b>',
    'round_lead': 'Đáp án chính thức {exam} {year} ({org}). Chọn mã đề của bạn; ▶ Dò đáp án mở phiếu trả lời và kết quả hiện ngay.',
    'applied': 'Ngày thi {d}',
    'pick_part': 'Chọn mã đề của bạn (in trên đề thi). ▶ Dò đáp án mở phiếu trả lời; tô xong là thấy kết quả ngay.',
    'file_prova': 'Đề thi', 'file_gab': 'Đáp án chính thức', 'file_essay': 'Tự luận: đề bài và văn bản nằm trong đề thi', 'official': 'tệp chính thức',
    'whole': '▶ {part} đầy đủ · {n} câu{t}',
    'r_whole': 'Cả bài thi',
    'map_h': 'Đáp án nhanh', 'map_hint': 'Bấm số câu để xem đáp án',
    'map_info': 'Bấm số câu để xem đáp án chính thức và tìm video chữa đề.',
    'annulled': 'bị hủy', 'open_item': 'không chấm', 'gab': 'Đáp án',
    'vote_h': 'Bạn thấy đề thế nào?', 'vote_note': 'Lựa chọn của bạn chỉ lưu trên thiết bị này.',
    'votes': ['Rất khó', 'Khó', 'Vừa', 'Dễ', 'Rất dễ'],
    'how_h': 'Đề {exam} {year} gồm những gì',
    'how_resolver_h': 'Cách dùng “Dò đáp án”',
    'how_resolver': 'Bấm ▶ Dò đáp án bên cạnh mã đề của bạn. Cửa sổ mới mở ra với phiếu trả lời và đồng hồ. Tô các đáp án bạn đã chọn khi làm bài, bấm “Nộp bài” là thấy ngay số câu đúng.',
    'tri_h': 'Vì sao điểm không bằng số câu đúng',
    'tri': 'Nếu đề thi có điểm khác nhau cho từng câu hoặc cách tính riêng, điểm sẽ không bằng số câu đúng. Vì vậy chúng tôi hiển thị số câu đúng, sai và bỏ trống.',
    'faq': [
        ['Đáp án lấy từ đâu?', 'Từ đáp án chính thức do {org} công bố. Câu bị hủy được tính đúng.'],
        ['Tôi chỉ dò một phần được không?', 'Được. Bạn có thể bấm “Nộp bài” bất cứ lúc nào; câu chưa tô được tính là bỏ trống.'],
        ['Mã đề của tôi khác thì sao?', 'Chọn đúng mã đề của bạn trong danh sách: mỗi mã đề có đáp án riêng vì thứ tự câu khác nhau.'],
        ['Kết quả có cho biết tôi đỗ hay không?', 'Không. Bạn chỉ thấy số câu đúng. Điểm chính thức và kết quả xét tốt nghiệp do cơ quan tổ chức thi công bố.'],
    ],
    'other_years': '{exam}: các năm khác', 'see_also': 'Xem thêm',
    'src': 'Nguồn: {org} – đáp án chính thức ({lic}).',
    'lang_choice': 'Ngoại ngữ', 'lang_opts': {},
    'r_title': '{exam} {year} · {part}',
    'r_pause': 'Tạm dừng', 'r_resume': 'Làm tiếp', 'r_side': '⧉ Xem song song', 'r_newtab': 'Mở đề ở tab mới', 'r_close': '✕ Đóng', 'r_finish': 'Nộp bài',
    'r_card': 'Phiếu trả lời', 'r_card_hint': 'Tô đáp án của bạn. Bấm lại để xóa.',
    'r_done': 'Đã tô hết!', 'r_done_s': 'Nộp bài ngay hoặc xem lại một lần nữa.', 'r_done_go': 'Chấm ngay', 'r_done_no': 'Xem lại',
    'r_tools': {'view': 'Xem', 'tx': 'T Chữ', 'pen': '✎ Bút chì', 'pen2': 'Bút đỏ', 'ul': 'Gạch chân', 'hl': 'Bút dạ quang', 'er': 'Tẩy',
                'undo': '↶', 'redo': '↷', 'clear': 'Xóa hết'},
    'r_page': 'tr.',
    'r_iframe_note': 'Đề thi được mở từ trang chính thức. Nếu không hiện ở đây, hãy dùng “Mở đề ở tab mới” hoặc “Xem song song”. Bút chì và bút dạ quang vẽ trên lớp ghi chú phía trên.',
    'r_nopdf': 'Đề của kỳ thi này không được công bố. Hãy tô ở bên phải các đáp án bạn đã chọn khi làm bài: phần chấm dùng đáp án chính thức.',
    'r_res_h': 'Kết quả', 'r_ok': 'Đúng', 'r_wrong': 'Sai', 'r_blank': 'Bỏ trống', 'r_by_area': 'Theo phần',
    'r_wrong_list': 'Sai hoặc bỏ trống', 'r_redo': 'Chỉ làm lại câu sai', 'r_again': 'Làm lại từ đầu',
    'r_video': '▶ Tìm video chữa đề', 'r_video_q': 'chữa đề {exam} {year} câu {q}', 'r_sisu': 'Tính điểm',
    'r_hist_h': 'Lịch sử', 'r_hist_empty': 'Kết quả dò đáp án của bạn sẽ hiện ở đây.',
    'r_autosave_h': 'Tự động lưu',
    'r_autosave': ['Đáp án đã tô và thời gian còn lại được lưu: lần sau sẽ có nút “Làm tiếp”.', 'Nét bút chì và bút dạ quang được lưu riêng cho từng đề.',
                   'Mỗi lần chấm được ghi vào lịch sử, kèm “Chỉ làm lại câu sai”.'],
    'r_continue': 'Bạn còn một bài dò chưa xong. Làm tiếp từ lần trước nhé?', 'r_continue_yes': 'Làm tiếp', 'r_continue_no': 'Làm lại từ đầu',
    'r_other_years': 'Cùng kỳ thi, năm khác',
    'r_timeup': 'Hết giờ. Bài đã được chấm.',
    'r_annulled_note': 'Câu bị hủy được tính đúng.',
    'e_title': '{exam} {year} · Tự luận', 'e_start': 'Bắt đầu', 'e_theme': 'Đề bài',
    'e_theme_note': 'Đề bài và văn bản nằm trong đề thi chính thức. Mở đề để đọc yêu cầu.',
    'e_open_pdf': 'Mở đề thi chính thức', 'e_open_rubric': 'Hướng dẫn chấm chính thức', 'e_sheet': 'Giấy làm bài', 'e_lines': '{n} dòng',
    'e_modes': ['Dòng kẻ', '✎ Bút chì', '⌨ Bàn phím'], 'e_ph': 'Viết ở đây như trên giấy thi…', 'e_count': '{l} dòng · {w} chữ', 'e_limit': '{lim}',
    'e_send': 'Nộp bài và tự chấm', 'e_self_h': 'Tự chấm theo hướng dẫn chấm chính thức',
    'e_self_note': 'Với mỗi tiêu chí, chọn mức bài viết của bạn đạt được theo hướng dẫn chấm chính thức.',
    'e_total': 'Điểm ước tính', 'e_tips_h': 'Trước khi nộp', 'e_video': '▶ Video về bài tự luận', 'e_video_q': '{exam} {year} tự luận',
    'e_clear': 'Xóa giấy', 'e_saved': 'Bản nháp được lưu trên thiết bị này',
    'side_upcoming': '📅 Kỳ thi sắp tới', 'side_upcoming_sm': '· ngày chính thức', 'side_solve': '⭐ Dò đáp án ngay', 'side_saved': '⭐ Kỳ thi đã lưu',
    'solve_slug': 'do-dap-an.html', 'essay_slug': 'tu-luan.html',
    'upcoming': [],
}
missing = set(ID['exam']) - set(E) - {'abbr', 'full', 'abbr_fmt', 'full_fmt', 'names', 'orgs', 'notes'}  # 줄임말·정식 이름·화면 이름은 나라마다 고르는 칸 (2026-12-23)
assert not missing, missing
D['exam'] = E

# ------------------------------------------------------------------ 검사: 인도네시아어 글자가 그대로 남은 곳·한글 없음
NEUTRAL = {'↶', '↷', 'A–Z', '{exam} {year} · {part}', '{lim}', 'WhatsApp', 'Facebook', 'X', 'Telegram', 'Instagram', 'Android', 'iPhone', 'Email',
           '/report-error.html', 'Zalo', 'Messenger'}


def walk(a, b, path=''):
    if isinstance(a, dict):
        for k in a:
            if isinstance(b, dict) and k in b:
                walk(a[k], b[k], path + '.' + k)
    elif isinstance(a, list):
        for i, x in enumerate(a):
            if isinstance(b, list) and i < len(b):
                walk(x, b[i], '%s[%d]' % (path, i))
    elif isinstance(a, str) and a == b and a not in NEUTRAL and re.search('[A-Za-z]{3}', a) and not re.match(r'^[a-z0-9:,/.\-_]+$', a):
        raise SystemExit('same as Indonesian: %s = %r' % (path, a))


walk(S, ID['s'], 's')
walk(E, ID['exam'], 'exam')
txt = json.dumps({k: v for k, v in D.items() if k != '_note'}, ensure_ascii=False)
assert not re.search('[\uac00-\ud7a3]', txt), re.findall('.{20}[\uac00-\ud7a3]+.{20}', txt)[:3]

out = os.path.join(HERE, 'vn.json')
json.dump(D, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, len(json.dumps(D)))
