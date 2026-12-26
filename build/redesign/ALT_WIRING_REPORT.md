# 카드 그림 설명 글 연결 보고 — 2026-12-23

올리기·저장소 반영은 하지 않음. 확인용 빌드 폴더(`/home/claude/_site_alt`)는 확인 후 지움.

## 1. 중국어(간체) 설명 글 64줄

- 파일: `build/redesign/card_alt.json` — 기존 449줄은 그대로 두고 `/zh/…` 열쇠 64개만 더함(합계 513줄, `card_images.json` 열쇠 513개와 빠짐·남음 0).
- 방법: `overlay/assets/cards/zh-*.webp` 64장을 12장씩 모은 확인판 6장으로 **전부 직접 보고**, 그림에 실제로 보이는 물건만 적음(장면 코드 `build/cards/scenes_zh.py` 에 있어도 그림에 안 보이는 것은 뺌 — 예: 분수 계산기의 김 나는 접시).
- 이름: 각 페이지 큰 제목(`h1`)을 줄여 씀. 큰 제목의 한자 사이 띄어쓰기(「年龄 计算器」)는 붙여 씀. 예외 2줄: 큰 제목이 「计算器」 하나뿐인 `/zh/calculator.html` 은 페이지 제목의 「在线计算器」, 큰 제목이 질문형인 `/zh/christmas-countdown.html` 은 페이지 제목의 「圣诞节倒计时」를 씀.
- 형식: 「이름：물건」, 전각 쌍점 1개, 나열은 「、」와 「和」.
- 자동 검사(모두 통과): 한자 수 20자 이상(가장 짧은 줄 20자), 전체 60자 이하, 반각 쌍점 0, 한글·가나 0, 모든 글자가 간체 기본 글자표(GB2312) 안에 있음(번체 0), 같은 설명 중복 0.

### 최종 64줄

| 열쇠 | 설명 글 |
|---|---|
| `/zh/2027-holiday-planner.html` | 2027年放假安排：标出连休日期的日历、橘红色灯笼和紫色行李箱 |
| `/zh/2027-korean-horoscope.html` | 2027年运势：橘红色与紫色两盏灯笼、太阳、云朵和星星 |
| `/zh/2027-workday-calculator.html` | 工作日计算器：标出多个日期的日历和紫色公文包 |
| `/zh/50-30-20-budget-calculator.html` | 50/30/20预算分配：三色分区的环形图、紫色钱包和一枚金币 |
| `/zh/age-calculator.html` | 年龄计算器：系着丝带的礼物盒、两个气球和沙漏 |
| `/zh/benefits/` | 国家惠民政策汇总：礼物盒、带对勾的盾牌和一份文件 |
| `/zh/bmi-calculator.html` | BMI计算器：蓝紫色的人形剪影、一架天平和一颗粉色爱心 |
| `/zh/business-income-tax-calculator.html` | 经营所得个税计算器：带遮阳篷的小店、收据和一摞金币 |
| `/zh/calculator.html` | 在线计算器：一台蓝紫色计算器、一张长长的收据和一枚金币 |
| `/zh/childcare-subsidy-calculator.html` | 育儿补贴计算器：婴儿车、一个信封、金币和粉色爱心 |
| `/zh/christmas-countdown.html` | 圣诞节倒计时：挂着彩球的圣诞树、礼物盒、闹钟和星星 |
| `/zh/compound-interest-calculator.html` | 复利计算器：金币逐个变大的上升曲线和一个沙漏 |
| `/zh/daily-wage-calculator.html` | 日工资计算器：标出日期的日历、时钟和一摞金币 |
| `/zh/date-calculator.html` | 日期计算器：两张标出日期的日历和一个橘红色箭头 |
| `/zh/days-between-dates-calculator.html` | 日期间隔计算器：两张日历、连接两者的道路和定位图标 |
| `/zh/debt-payoff-calculator.html` | 还款计算器：正被剪刀剪开的信用卡和一段链条 |
| `/zh/deed-tax-calculator.html` | 契税计算器：一栋公寓楼、带印章的文件和一摞金币 |
| `/zh/electricity-cost-calculator.html` | 电费计算器：发光的灯泡、带电线的插头和仪表盘 |
| `/zh/emergency-fund-calculator.html` | 应急资金计算器：半满的玻璃罐、一把雨伞和救生圈 |
| `/zh/fraction-calculator.html` | 分数计算器：一个分成四等份、深浅颜色相间的圆环图 |
| `/zh/fuel-cost-calculator.html` | 油费计算器：加油机、公路上的紫色小汽车和路线地图 |
| `/zh/gaokao-rank-percentile-calculator.html` | 高考位次百分比：逐级升高的台阶、学士帽、星星和答题卡 |
| `/zh/gaokao-score-conversion-calculator.html` | 高考等级赋分：一张试卷、一架天平和一支黄色铅笔 |
| `/zh/home/square-footage-calculator.html` | 房屋面积计算器：紫色屋顶的房子、三角尺和铅笔 |
| `/zh/hours-calculator.html` | 工时计算器：打卡钟、写满记录的考勤卡和紫色闹钟 |
| `/zh/income-tax-calculator.html` | 个人所得税计算器：一台计算器和两边分别放着收据与文件的天平 |
| `/zh/inflation-calculator.html` | 通胀计算器：装着商品的购物车、气球和指向右上方的箭头 |
| `/zh/iq-test.html` | IQ测试：发光的灯泡、排满条形色块的卡片和一颗星星 |
| `/zh/korean-name-generator.html` | 我的韩文名字：系着丝带的卷轴、墨水瓶和一支钢笔 |
| `/zh/korean-saju-calculator.html` | 韩国四柱八字计算器：中间有太极图案的圆盘、紫色灯笼和弯月 |
| `/zh/kpop-mbti-zodiac-compatibility.html` | K-pop合拍度：一支麦克风、中间有太极图案的圆盘和音符 |
| `/zh/labor-remuneration-tax-calculator.html` | 劳务报酬个税计算器：笔记本电脑、信封、钢笔和一枚金币 |
| `/zh/life-expectancy-calculator.html` | 寿命预测与健康年龄：沙漏、橘红色爱心和心电图波形 |
| `/zh/loan-calculator.html` | 贷款还款计算器：带立柱的银行大楼、标出几个日期的日历和金币 |
| `/zh/mbti-compatibility.html` | MBTI配对计算器：两个人形剪影和上方的一颗粉色爱心 |
| `/zh/money/annual-income-calculator.html` | 年收入计算器：逐渐升高的柱状图和一张标出日期的日历 |
| `/zh/money/down-payment-calculator.html` | 首付计算器：蓝紫色的小猪存钱罐、金币和一栋房子 |
| `/zh/money/millionaire-calculator.html` | 百万存款计算器：金色皇冠、一大摞金币和插着小旗的山峰 |
| `/zh/money/price-per-square-foot-calculator.html` | 每平米单价计算器：画着路线的地图、三角尺和价签 |
| `/zh/money/prorated-rent-calculator.html` | 房租按天折算计算器：标出连续几天的日历和一栋公寓楼 |
| `/zh/money/rent-split-calculator.html` | 合租房租分摊计算器：一栋公寓楼、分成三块的环形图和一枚金币 |
| `/zh/money/roi-calculator.html` | 投资回报率计算器：一枚火箭和画着上升折线的图表 |
| `/zh/money/rule-of-72-calculator.html` | 72法则计算器：越来越高的三摞金币和两个上升箭头 |
| `/zh/money/salary-per-second-calculator.html` | 每秒工资计算器：秒表和正在落入玻璃罐的金币 |
| `/zh/mortgage-calculator.html` | 房贷计算器：一栋房子、逐级降低的台阶和两枚金币 |
| `/zh/ovulation-calculator.html` | 排卵期计算器：带点状刻度的圆环、粉色花朵和日历 |
| `/zh/percentage-calculator.html` | 百分比计算器：分成两色的环形图和一个橘红色价签 |
| `/zh/personality-test.html` | 16型人格测试：一叠卡片、一个放大镜和橘红色爱心 |
| `/zh/pregnancy-due-date-calculator.html` | 预产期计算器：顶部粉色的日历、婴儿车和一颗橘红色爱心 |
| `/zh/qiangji-plan-score-calculator.html` | 强基计划综合成绩：一摞书、学士帽和占比悬殊的两色环形图 |
| `/zh/retirement-age-calculator.html` | 退休年龄计算器：一个沙漏、标出日期的日历和沙滩躺椅 |
| `/zh/retirement-savings-calculator.html` | 养老储蓄计算器：沙滩躺椅、结满金币的摇钱树、太阳和云朵 |
| `/zh/root-exponent-calculator.html` | 平方根与乘方计算器：逐级升高的三根柱子和三角尺 |
| `/zh/salary-after-tax-calculator.html` | 税后工资计算器：一张工资条、紫色钱包、纸币和两枚金币 |
| `/zh/savings-goal-calculator.html` | 存钱目标计算器：插着飞镖的靶子、小猪存钱罐和金币 |
| `/zh/scientific-calculator.html` | 科学计算器：一台计算器、原子结构符号和一个圆规 |
| `/zh/severance-pay-calculator.html` | 经济补偿金计算器：打开的箱子、带印章的文件和一摞金币 |
| `/zh/stopwatch.html` | 在线秒表和计时器：一块指针秒表和一个小沙漏 |
| `/zh/travel-budget-calculator.html` | 旅游预算计算器：画着路线的地图、一架飞机和钱包 |
| `/zh/vat-calculator.html` | 增值税计算器：一台收银机、一张收据和一个价签 |
| `/zh/vehicle-purchase-tax-calculator.html` | 车辆购置税计算器：蓝紫色小汽车、收据和闪电符号 |
| `/zh/word-counter.html` | 在线字数统计：写满字的横格纸、钢笔和一组五道计数线 |
| `/zh/xingaokao-level-score-calculator.html` | 新高考等级赋分：中间高两边低的柱状图和答题卡 |
| `/zh/year-end-bonus-tax-calculator.html` | 年终奖个税计算器：红包、橘红色灯笼、金币和星星 |

### 두 번째 검토(원어민 교정 기준)에서 고친 것 — 14건

첫 작성 뒤 한자 20자 미만이던 24줄은 그림에 실제로 있는 세부(색·개수·모양)를 더해 늘렸고(첫 작성 단계), 그다음 64줄 전부를 한 줄씩 다시 읽어 아래를 고침.

| 열쇠 | 고치기 전 | 고친 뒤 | 이유 |
|---|---|---|---|
| `/zh/2027-korean-horoscope.html` | 2027年运势：橘红色和紫色的两盏灯笼、太阳、云朵和星星 | 2027年运势：橘红色与紫色两盏灯笼、太阳、云朵和星星 | 「橘红色和紫色的两盏灯笼」语序生硬，改为「橘红色与紫色两盏灯笼」 |
| `/zh/50-30-20-budget-calculator.html` | 50/30/20预算分配：分成三色的环形图、紫色钱包和一枚金币 | 50/30/20预算分配：三色分区的环形图、紫色钱包和一枚金币 | 「分成三色的环形图」搭配不当（「分成」后应接份数），改为「三色分区」 |
| `/zh/calculator.html` | 计算器：蓝紫色的计算器、一张长长的收据和一枚金币 | 在线计算器：一台蓝紫色计算器、一张长长的收据和一枚金币 | 「计算器：蓝紫色的计算器」前后重复，名称改用页面标题「在线计算器」 |
| `/zh/compound-interest-calculator.html` | 复利计算器：金币越来越大的上升曲线和一个沙漏 | 复利计算器：金币逐个变大的上升曲线和一个沙漏 | 「金币越来越大的」易误读为金币本身在变大，改为「金币逐个变大的」 |
| `/zh/days-between-dates-calculator.html` | 日期间隔计算器：两张日历、连接其间的道路和定位图标 | 日期间隔计算器：两张日历、连接两者的道路和定位图标 | 「连接其间」用法不当，改为「连接两者」 |
| `/zh/fraction-calculator.html` | 分数计算器：平均分成四等份、深浅相间的圆环图 | 分数计算器：一个分成四等份、深浅颜色相间的圆环图 | 「平均分成四等份」语义重复（平均＝等份），删去「平均」 |
| `/zh/income-tax-calculator.html` | 个人所得税计算器：两边放着收据和文件的天平、一台计算器 | 个人所得税计算器：一台计算器和两边分别放着收据与文件的天平 | 原句「……的天平、一台计算器」并列结构不顺，调整语序 |
| `/zh/inflation-calculator.html` | 通胀计算器：装着商品的购物车、气球和向右上方的箭头 | 通胀计算器：装着商品的购物车、气球和指向右上方的箭头 | 「向右上方的箭头」缺动词，改为「指向右上方的箭头」 |
| `/zh/loan-calculator.html` | 贷款还款计算器：带柱子的银行建筑、标出几个日期的日历和金币 | 贷款还款计算器：带立柱的银行大楼、标出几个日期的日历和金币 | 「带柱子的银行建筑」口语化，改为「带立柱的银行大楼」 |
| `/zh/money/millionaire-calculator.html` | 百万存款计算器：金色皇冠、一大摞金币和插着旗子的山峰 | 百万存款计算器：金色皇冠、一大摞金币和插着小旗的山峰 | 「旗子」改「小旗」，与图中小三角旗相符 |
| `/zh/money/prorated-rent-calculator.html` | 房租按天折算计算器：标出几天的日历和公寓楼 | 房租按天折算计算器：标出连续几天的日历和一栋公寓楼 | 「标出几天」意思含糊，图中为同一行连续几格，改为「标出连续几天」，补量词 |
| `/zh/money/rent-split-calculator.html` | 合租房租分摊计算器：公寓楼、分成三块的环形图和金币 | 合租房租分摊计算器：一栋公寓楼、分成三块的环形图和一枚金币 | 补量词「一栋」「一枚」，与其他条目统一 |
| `/zh/money/roi-calculator.html` | 投资回报率计算器：火箭和显示上升折线的图表 | 投资回报率计算器：一枚火箭和画着上升折线的图表 | 「显示」用于屏幕，纸质图表改为「画着」，补量词 |
| `/zh/savings-goal-calculator.html` | 存钱目标计算器：插着飞镖的箭靶、小猪存钱罐和金币 | 存钱目标计算器：插着飞镖的靶子、小猪存钱罐和金币 | 「箭靶」指射箭用靶，图中是飞镖，改为「靶子」 |

## 2. 엔진 연결 (가장 작은 변경)

- `build/redesign/rdlib.py`
  - `ASSET_V` 를 `20261223e` → `20261223f` 로 한 번 올림.
  - `load()`: `card_alt.json` 을 읽어 **그림 주소 → 설명 글** 표(`D['card_alt_img']`)를 만듦. 그림 주소는 열쇠마다 하나뿐이라(중복 0) 시험 페이지처럼 열쇠가 바뀌어 붙는 경우도 같은 글이 나옴. 파일이 없거나 열쇠가 없으면 `alt=""`.
  - `img_alt(D, img)` 함수 추가, 카드(`rd-kimg`) 그림에 사용.
  - `add_image_sitemap(root, D)` 추가: 자기 카드 그림을 보여 준 페이지마다 `sitemap-images.xml` 에 `<image:image><image:loc>` + `<image:caption>`·`<image:title>`(설명 글, 글자 처리함)을 넣음. 이미 있는 주소 항목에는 그림만 덧붙이고, 같은 그림이 이미 있으면 건너뜀, 없는 주소는 새 항목으로 추가. 기존 항목은 건드리지 않음.
- `build/redesign/patch_redesign.py`: 계산기 도구 카드 대표 그림(`rd-pv has-img`)에 설명 글, 보여 준 그림 기록, 나라마다 끝에 `add_image_sitemap` 호출.
- `build/pages/gen_exams.py`: 시험 회차 페이지·시험 목록 페이지 위쪽 카드 그림(`rd-phimg`), 시험 첫 화면 새 회차 띠 그림(`xban`, 아이콘으로 대체될 때는 빈 값)에 설명 글, 회차·목록 페이지는 그림 사이트맵 기록.
- 그림 사이트맵 정리는 기존 마지막 단계(`patch_sitemap_clean.py`)가 그대로 검색 제외·이동 페이지를 뺌.

## 3. 새 빌드 확인 (`/home/claude/_site_alt` = `_site` 복사 + `patch_redesign` → `patch_ads_noindex` → `patch_sitemap_clean`)

- 사이트 전체 카드 그림 태그 10,941개 — 설명 글이 `card_alt.json` 과 정확히 같고 비어 있지 않음 10,941 / 어긋남 0.
- 나라마다 5페이지씩(br us jp de in mx fr es id zh, 50페이지) 도구 카드 그림 설명 글 확인 — 50/50 일치, 언어·글자 체계 맞음(중국어 페이지 `lang="zh-Hans"` 에 간체 설명, 일본어 페이지에 일본어, 나머지는 라틴 문자).
- 글자 처리: 「&」 → `&amp;` 로 들어감(독일 상속세 페이지에서 확인).
- `sitemap-images.xml`: XML 문법 검사 통과. 주소 1,101 → 1,369. 기존 그림 항목 빠진 것 0. 새 카드 그림 384개(새 주소 268, 기존 주소에 덧붙임 116), 모두 설명·제목 있음. 나라별: jp 59 · de 52 · br 51 · es 51 · us 42 · fr 40 · id 37 · mx 24 · zh 14 · in 14. 카드 그림이 있는데 빠진 페이지는 모두 검색 제외 페이지(정리 단계가 뺀 것; 예: zh 50, in 57) — 검색에 열린 카드 페이지는 전부 들어감.
- `check_solve.py` (나라별 따로 실행, `ready.json` 의 10개 나라): 모두 끝 코드 0, 「모두 일치」. br(문항 5,093·풀기 597번), jp(2,217·201번), us(1,230·207번), de(603·84번), in(5,443·633번). au·cl·se·tr·pl 은 사이트에 생성되는 시험이 없어 원본 대조만 하고 일치 — 이 5개 나라는 끝날 때 브라우저 정리 단계에서 오류 문구가 찍히지만 검사 결과·끝 코드와는 무관(브라우저를 띄우지 않은 채 닫으려 해서 생기는 문구).
- 8개 공개 나라(br us jp de in mx fr es + 루트 첫 화면)와 `/home/claude/_site_final2` 비교(사이트맵 제외): 파일 5,888개 중 똑같음 2,205, **카드 그림 설명 글·`ASSET_V` 만 다름 3,683**(br 443 · de 593 · es 458 · fr 453 · in 184 · jp 691 · mx 162 · us 698 · 루트 1), 그 밖의 차이 0, 한쪽에만 있는 파일 0.
- 참고(이번 작업과 무관한 차이): `_site_final2` 에는 있는 `assets/cards/` 가 `_site` 에는 없음(카드 그림은 배포 첫 단계의 덮어쓰기 폴더 복사에서 들어감). `assets/rd/rd.css`·`rd.js`·`assets/hl-rate.js` 와 id·zh 폴더·검색 목록·`sitemap.xml`(id 20·zh 19 주소)의 차이는 다른 작업(인도네시아·중국 새 디자인)이 이미 고쳐 둔 파일에서 온 것.

## 4. 올릴 파일

- `build/redesign/card_alt.json` (아직 저장소에 없는 새 파일 — 기존 9개 언어 449줄 + 중국어 64줄)
- `build/redesign/rdlib.py`
- `build/redesign/patch_redesign.py`
- `build/pages/gen_exams.py`
- `build/redesign/ALT_WIRING_REPORT.md` (이 보고)

주의: `rdlib.py`·`patch_redesign.py` 에는 다른 작업(중국어 새 디자인)의 고친 줄이 함께 들어 있음(`label_cjk_join`·`label_names`·`wechat`·`date_fmt`·`step_label_fix`). 이번 작업 줄만 따로 올릴 수는 없으니 함께 올리거나 그 작업과 맞춰서 올릴 것.
