# 호주(/au/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_au` = 원본 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 전부 + 별점 파일 + `app.js` 글 목록 한 줄 + 배포 설정과 같은 순서의 네 단계(새 디자인 → 새 디자인 쪽 유사도 검사(`/home/claude/rv11/sim.json`) → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드와 정답 대조를 `flock /tmp/rd_build.lock` 안에서 돌렸고(`/tmp/au_work/run_all.sh`, 빌드 `/tmp/au_work/build.sh`), 검사를 모두 마친 뒤 지웠음. `_site`·`_site_final11`·`_site_g2` 는 읽기만 함.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/au.json`
- 만드는 스크립트 `build/redesign/data/_make_au.py` — 영국 파일을 틀로 읽어 호주 영어로 바꿔 씀. 끝에서 멈추는 검사: 한글, 영국·아일랜드 낱말(국세청 이름·국민보험·영국 시험 이름·채점 기준의 영국식 말·파운드·유로 등), 캐나다 낱말(세무청·은퇴저축·비과세 저축·고용보험·`province`·`answer key`), 뉴질랜드 낱말(연금 저축 이름·세무청·졸업 시험 이름), 미국식 철자·낱말(`color`·`center`·`favorite`·`math`·`vacation`·`apartment`·`stroller`·`-ize` 꼴·`advisor` 등)과 미국 약자, 다른 나라 주소, 공식 기관 주소가 첫 화면이 아닌 것, 없는 쪽 주소, `/au/` 안에 다른 언어 쪽·다른 나라 금액(파운드·유로·루피)·깨진 쪽이 생기는 것, 분야 지정이 없는 주계산기. 일부러 미국식 철자·한글·캐나다 낱말·`answer key` 를 넣어 보니 모두 멈춤.
- 언어 표시 `en-AU`, 숫자 `en-AU`(쉼표 천 단위, 첫 화면 예시 "90,000", 달러 `$`), 날짜 일/월(사이드바 24/12, 시험 날짜 칸은 일/월/연).
- 호주 영어: 영국식 철자(`colour`·`centre`·`licence`·`kilometres`) + `-ise`, `maths`, `program`, `super`(퇴직연금), `payslip`, `fortnightly`, `petrol`, `ute`, `GP`, `trolley`, `pram`, `light globe`, `Centrelink`, `uni`, `adviser`.
- **빼는 쪽 확인**: 덴마크처럼 `/au/` 194쪽을 모두 훑음 — 언어 표시 193쪽 `en-AU`, 1쪽(ATAR 선발 순위)만 `en`. 본문에서 파운드·유로·루피 금액, 다른 나라 기관 이름, 깨진 값(`undefined`) 0(입력 칸 정리 스크립트 속 기호와 꼬리말 나라 목록 링크만 있음). 숨은 중복 쪽 없음 → **뺀 쪽 0**(`exclude: []`). 엔진이 `/au/` 만 읽으므로 다른 나라 계산기 0. 언어 표시가 `en` 인 1쪽은 본문이 호주 내용이라 `lang_fix` 로 `en-AU`(캐나다와 같은 처리).
- 주소: 분야 `/au/category/<이름>.html`, 시험 `/au/exams/…`, 풀기 창 `solve.html`, 글쓰기 창 `write.html`, 공지 `/au/updates.html`, 질문 `/au/faq.html`.
- 분야 넣기: 주계산기 56쪽을 모두 직접 지정 + 하위 폴더 규칙 12줄(연봉별·시급별·해고 수당 안내, 부가세·환급 안내, 정부 지원·육아휴직 급여 안내, 주택 대출·인지세 안내, 학자금 대출 안내, 업무용 차량 안내, 시험). '예시'(금액별 표): 연봉별 47쪽, 시급별 33쪽, 주택 대출 금액별 25쪽.
- 나라 전용 분야(분야 줄 9개): 급여·근로(10), 세금·국세청(8 + 안내 8), 퇴직연금·저축(11), 주택 대출·부동산(7 + 안내), 빚·학자금 대출·가계부(4 + 안내 4), 정부 지원·육아휴직 급여(1 + 안내 5), 자동차(5 + 안내 4), 생활 도구(4), 대학 입학 점수·시험(5 + 시험). 자영업 계산기는 1개뿐이라 세금 분야에 넣고 '사업' 분야는 줄에서 빼 전체 메뉴에만(영어 모음 연결, 캐나다와 같음).
- 공용 9개(사이드바 12칸): 투자(복리 1) + 계산기 없는 8개는 영어 모음 연결(지어낸 계산기 없음).
- 카드·목록 이름(`label_names` 60개) 짧게, '계산기' 낱말 없이: "Take-home pay 2026-27", "How much can I borrow?", "Stamp duty by state", "HECS-HELP repayments", "Salary sacrifice into super", "Cents per km car claim", "Southern Lights tonight", "IB score to ATAR" 등.
- 옛 쪽 낱말 고침(`src_sub`): 실수령 쪽 입력 칸 제목의 소문자 "Your australian pay inputs" → "Your pay inputs"(보이는 글만, 검색 노출 값 변화 없음).
- 공유 단추 순서: 왓츠앱 → 페이스북 → 메신저 → X → 링크 복사(지시대로, 화면에서 확인). 메신저는 덴마크·베트남이 쓰는 공용 동작 그대로.
- 안내 문구: 세무·법률·재무(급여·세금·지원·주택·저축·투자·빚·자동차·사업 — 국세청·정부 지원 기관·소비자 금융 안내 사이트 확인, 등록 세무 대리인·면허 있는 재무 상담사), 의료(건강·임신 — 일반의·약사·조산사, 보건 상담 전화 healthdirect. 전화번호는 넣지 않음).
- 공식 기관 바로가기: 지시대로 **첫 화면 주소만** — 국세청 `www.ato.gov.au`, 정부 지원 기관 `www.servicesaustralia.gov.au`, 중앙은행 `www.rba.gov.au`, 통계청 `www.abs.gov.au`, 소비자 금융 안내 `moneysmart.gov.au`, 뉴사우스웨일스 교육과정 기관 `www.nesa.nsw.edu.au`, 퀸즐랜드 교육과정 기관 `www.qcaa.qld.edu.au`. 이 환경에서 curl 은 막혀(대리 서버 403) 직접 열어 보지 못함.
- 시즌 4개(12~2월 대학 입학 점수 발표·여름 / 3~5월 6월 30일 전 퇴직연금·세금 준비 / 6~8월 세금 신고 철 / 9~11월 봄 가계 점검), 주제 탭 6개, 다음 단계 묶음 11개. 날짜는 호주 세금 연도(7월 1일 시작)만 씀. 이번 주 소개 띠 없음. 방문자 수·뉴스·다가오는 시험 날짜: 자료가 없어 숨김(지어낸 숫자 없음).
- 첫 화면 h1 은 기존 쪽 값 "Australia Calculators 2026-27" 그대로(검색 노출 값 유지, 엔진 동작).

### 시험 분야 — 퀸즐랜드 졸업 외부 평가(QCE) 객관식 6과목 39회차 공개
- 공개 목록에 원래 있던 3과목(Biology·General Maths·Specialist Maths)에 더해, **Chemistry·Physics·Maths Methods 를 새로 공개**.
  - 정답 대조: 퀸즐랜드 교육과정 기관 공식 채점 안내(marking guide) PDF 를 검색 결과 주소로 웹 가져오기해 회차마다 다시 읽음(번호순 목록 + 보기 글자별 묶음) → 수집 때 저장된 정답과 **20회차 모두 일치**(Chemistry 2020·2021·2022·2024·2025, Physics 같은 5개 해, Maths Methods 2020·2021·2022·2024·2025 의 1부·2부). 대조 날짜 `key_checked: 2026-12-24`. Maths Methods 2022 2부 3번은 공식 안내에 "정답을 C 로 고침"이라 적혀 있고 저장된 정답도 C.
  - 이미 공개 목록에 있던 3과목도 13회차(Biology 5, Specialist 2022·2024·2025 의 1·2부, General 2024·2025)를 다시 읽어 모두 일치 확인.
  - 이용 조건: 공식 문서에 "© State of Queensland (QCAA)", 자유 이용 허락(CC BY 4.0, 출처 표시) → 기존 3과목과 같게 `ready.json` 에 `rehost`(쓰기 직전에 다시 읽어 호주 열쇠 3개만 더함). 다만 우리 서버에 PDF 는 올리지 않았음(내려받기가 막힘) → 풀기 창은 공식 주소 연결로 동작.
  - **2023년 회차와 General Maths 2021** 은 공식 안내 PDF 에서 정답표가 읽히지 않아(앞장만 읽힘, 2021 은 14·15번이 비어 있음) 정답 없음 → 공개하지 않음. 엔진 규칙상 '글쓰기만 있는 회차'로 정답 없이 공개되던 것을 막으려고, 이 6회차의 서술 부분 정보는 `essay_parts_hold_local` 로 옮겨 둠(시험 파일 안 메모 `todo_local` 에 적음, 정답 대조 후 되돌리면 공개됨). 그래서 목록에 "in preparation" 으로 나옴.
- **뉴사우스웨일스 HSC Maths Advanced(NESA)**: 연도 쪽은 열리지만 채점 지침 PDF 는 로봇 차단으로 읽을 수 없어 정답 대조 불가 → 공개 목록에 넣지 않음, '준비 중'. 이용 조건도 재게시 불가(공식 주소 연결만 가능).
- **약칭**: 시험 첫 화면 제목 "QCE past papers & marking guides: Maths Methods, Specialist | Hong Life Calculators"(사이트 이름 앞 59자), h1 "QCE past papers & HSC ATAR: Maths Methods, Specialist, sciences", 첫 문단에 정식 이름 "QCE (Queensland Certificate of Education)", "QCAA (Queensland Curriculum and Assessment Authority)", "Maths Methods (Mathematical Methods)", "Specialist Maths (Specialist Mathematics)", "HSC Maths Advanced (HSC Mathematics Advanced, NESA)", ATAR 까지 모두. 시험 이름 "QCE Maths Methods" 등, 정식 과목 이름은 목록 h1·설명·회차 첫 줄에만("QCE Maths Methods — Mathematical Methods past papers & marking guides 2020–2025"). 검색 칸 "Search: Methods, Specialist, ATAR…".
- 회차 제목(사이트 이름 앞): "QCE Biology 2025 Paper 1 marking guide & answers" 48자 ~ "QCE Specialist Maths 2021 Paper 1 marking guide & answers" 57자, 목록 54~63자 — 모두 65자 이하. 영국 틀의 "(paper 1)" 꼴(소문자 괄호)은 `t_title_1`·`cad_lower` 로 고침.
- 분류 줄: 연도 / 졸업 시험(QCE·HSC) / 대학 입학 점수 바로가기 4개(선발 순위·HSC 합산·VCE·IB). 결과 화면 '점수 계산' 단추는 선발 순위 쪽으로.
- 시험 파일의 '채점 방식' 메모가 한국어였음 → 화면에 한국어가 나오지 않도록 데이터의 `exam.notes`(엔진 기존 기능)로 영어 문장을 넣음(시험 파일은 그대로). 시험 시간 자료가 없어 시계 이야기("real time limit")가 든 문장은 모두 시계 없는 문장으로, 'essay' 는 서술형 이름 "short response" 로 바꿈.
- **정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_au au` → **끝 코드 0**, "자료 40개, 회차 42개, 문항 603개, 풀기 시험 165번(시간 끝 2·외국어 바꾸기 2), 글쓰기 36번 — 모두 일치". 마지막 빌드에서 다시 돌려도 같음.
- 풀기 창을 실제 2025 Maths Methods 1부로 띄워 5문항 답하고 끝냄 → 맞음 2·틀림 3·빈칸 5(공식 정답 BADBD… 와 맞음), 화면 넘침 0, 오류 0, 한글 0. 사진 `/home/claude/redesign_shots/au/solve-filled-*.png`, `solve-result-*.png`, `write-*.png`.

### 카드 그림
- `build/cards/scenes_au.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음, 장면마다 다름). 호주 소품(이 파일 안에만): 시드니 오페라 하우스 지붕, 하버 브리지 아치, 캥거루 실루엣, 울루루(라벤더·산호색 바위), 서프보드와 파도, 남십자성, 돌아가는 빨래 건조대, 유칼립투스 잎(보라), 인명 구조 깃발, 짐칸 달린 차.
- **67장**(`overlay/assets/cards/au-*.webp`, 모두 40KB 미만) = 주계산기 56 + 모음 쪽 3(연봉별·시급별·주택 대출 금액별) + 정부 지원 안내 1 + 시험 7(공개 6·준비 중 1). 금액별 예시 쪽·안내 쪽은 분야 아이콘.
- 모음 사진 `/home/claude/redesign_shots/cards_sheet_au.png` 직접 봄. 고친 것: 목록 쪽이 없는 인지세 안내 모음용 1장은 지움(쓰이지 않음), 오른쪽 끝에서 잘리던 오페라 하우스·하버 브리지·울루루·빨래 건조대·지도·깃발·학위증(12장, 크기·자리 조정), 고양이처럼 보이던 캥거루(다시 그림), 남반구 오로라 그림에서 바위가 너무 크던 것.
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 호주 열쇠 67개만 더함(1549 → 1616, 다른 열쇠 바뀐 것 0 검사). 설명 글 67개 모두 호주 영어(payslip·pram·trolley·light globe·petrol bowser·ute), 그림과 하나씩 맞춤. 스크립트 `/tmp/au_work/render_au.py`, `/tmp/au_work/alt_au.py`.

## 2. 공용 엔진
- **고치지 않음**(`rdlib.py`, `patch_redesign.py`, `rd*.js|css`, `hl-rate.js`, `app.js`, `gen_exams.py`, `check_solve.py`, 유사도 단계). 영어 별점 칸·최근 쓴 계산기 띠 글자("Was this tool helpful?", "Recently used")는 호주 영어로도 맞아 그대로. 기존 데이터 키(`exclude`, `label_names`, `example_prefixes`, `src_sub`, `lang_fix`, `exam.names`·`orgs`·`full`·`full_fmt`·`notes`·`t_*`·`cad_lower`·`tabs_all`·`result_link`, 공유 `messenger`)만 씀.
- 바뀐 공용 자료: `card_images.json`·`card_alt.json`·`build/exams/ready.json`(모두 호주 열쇠만 더함)과 호주 시험 파일 5개. 그래서 다른 나라 화면이 바뀔 길이 없음.

## 3. 확인 (`/home/claude/_site_au`, 지우기 전)
- 빌드: 네 단계 오류 없음. "redesign au: pages decorated 117, categories 18, exam rounds 39, new urls 58".
- **꾸미지 않은 쪽**: 연봉별(`/au/salary/` 44쪽)·시급별(`/au/hourly/` 32쪽) 금액 쪽은 원래 머리 띠 모양이 달라 엔진이 꾸미지 않음(영국과 같은 동작) — 원래 모습 그대로이고 분야 '예시' 목록에는 나옴.
- 휴대폰 390 · 컴퓨터 1280, 27쪽(첫 화면, 분야 6개(급여·세금·퇴직연금·주택·생활 도구 + 빈 건강), 계산기 8개(실수령·소득세·인지세·학자금 대출·퇴직연금·업무용 차량·공휴일·선발 순위), 정부 지원 안내, 주택 대출 모음, 연봉 예시 1쪽, 부가세 안내 1쪽, 시험 첫 화면, 시험 목록, 회차 2쪽, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 잘린 글 0, 제목 하나(풀기·글쓰기 창은 다른 나라처럼 제목 없음·검색 제외). 사진 `/home/claude/redesign_shots/au/`, 직접 봄(첫 화면 카드 하나가 처음 사진에서 비어 보였으나 늦게 불러오는 그림 때문이었고, 다시 띄워 그림이 나오는 것 확인).
- 언어: 새 디자인 호주 쪽 186쪽의 보이는 글·속성 글에서 원본에 없던 한글 0, 미국식 철자·영국·캐나다·뉴질랜드 낱말 0, 포르투갈어 틀 낱말 0(처음 빌드에서 시험 쪽 45쪽에 한국어 채점 메모가 보여 위 1장처럼 고침). 남은 한글은 원래 공휴일 쪽 스크립트 주석(안 보임)뿐.
- 계산: 14개(실수령·소득세·인지세·학자금 대출·퇴직연금·부가세·주택 대출·대출 가능액·육아휴직 급여·양도세·업무용 차량·해고 수당·급여 공제 적립·정기예금) — 기본값·바꾼 값 모두 원본 결과 금액이 새 쪽에 그대로. 새 쪽에 없는 금액 1개는 정기예금 쪽 아래 '관련 계산기' 설명 속 금액(다른 쪽 설명)이라 계산과 무관. 계산 스크립트도 원본과 같음(바뀐 것은 새 첫 화면으로 바뀐 옛 첫 화면의 탭 스크립트뿐).
- 검색 노출: 기존 호주 194쪽 — 제목·설명·대표 주소·다른 언어 연결·검색 제외·공유 미리보기·구조화 데이터·h1 바뀐 것 0, 언어 표시는 `lang_fix` 1쪽만. 사이트맵 호주 주소 44 → 44(같은 목록).
- 새 쪽 68개(분야 18·공지·질문, 시험 목록 6·회차 39, 풀기·글쓰기 창 등): 유사도 측정 전이라 모두 검색 제외 + 보류 표시 — 규칙대로.
- 내부 링크: 새 디자인 호주 쪽 링크 30,213개 — 깨진 것 0(걸린 1개는 원래 연봉 모음 쪽 스크립트 안 글자 조각). 다른 나라 폴더로 가는 것은 나라 목록 단추·꼬리말(미국·영국·캐나다·인도·독일 첫 화면), 공용 스타일 파일 `/de/de.css` 뿐(다른 나라 계산기 링크 0).

## 4. 남은 것
- **결정 필요**: 새 쪽 68개는 다음 유사도 측정 전까지 검색 보류.
- 시험: 2023년 회차(6과목)와 General Maths 2021 은 공식 안내의 정답표를 읽지 못해 보류 — 원본 PDF 로 대조하면 `essay_parts_hold_local` 를 `essay_parts` 로 되돌리고 정답·대조 날짜를 넣으면 공개됨. HSC Maths Advanced 는 공식 채점 지침 PDF 가 로봇 차단이라 사람이 직접 열어 대조해야 함. 빅토리아 졸업 시험·다른 HSC 과목은 이번 범위 밖.
- 퀸즐랜드 자료는 재게시가 허락되지만 PDF 를 우리 서버에 올리지는 않았음(내려받기 막힘). 올리려면 `build/exams/fetch_pdfs.py` 로 받아 `overlay/provas-pdf/au/` 에 두면 됨(남의 그림·지문은 제외 조건).
- 글쓰기 창 시계는 엔진이 정한 시간(1:30:00)으로 나옴 — 공식 시간은 확인하지 않음(영국과 같은 상황).
- 사이드바 공식 기관 주소는 이 환경에서 열어 보지 못함 → 검토 때 한 번 눌러 확인.
- 연봉별·시급별 금액 쪽 76쪽은 새 디자인 머리 띠가 없음(원래 쪽 모양이 달라서).
- 빌드가 다시 쓴 `build/new_pages.json` 은 빌드 스크립트에서 원래대로 되돌림.

## 5. 올릴 파일
- 새 파일: `build/redesign/data/au.json`, `build/redesign/data/_make_au.py`, `build/cards/scenes_au.py`, `build/cards/src/au-*.svg`(67), `overlay/assets/cards/au-*.webp`(67, **꼭 필요**), 이 보고서.
- 바뀐 파일: `build/exams/au/qce-biology.json`·`qce-chemistry.json`·`qce-physics.json`·`qce-general-mathematics.json`·`qce-mathematical-methods.json`(대조 날짜·메모·미공개 회차 보류), `build/exams/ready.json`, `build/redesign/card_images.json`, `build/redesign/card_alt.json`.
- 만든 스크립트: `/tmp/au_work/`(build.sh, run_all.sh, render_au.py, alt_au.py, lang.py, cmp.py, links.py, shots.py, solveshot.py, calc.py, lazy.py). 원래 시험 파일·공개 목록 사본 `/tmp/au_work/bak/`.
