# 필리핀(/ph/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_ph` = 원본 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 전부 + 별점 파일 + `app.js` 글 목록 한 줄 + 배포 설정과 같은 순서의 네 단계(새 디자인 → 새 디자인 쪽 유사도 검사(`/home/claude/rv12/sim.json`) → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드와 정답 대조를 `flock /tmp/rd_build.lock` 안에서 돌렸고(`/tmp/ph_work/run_all.sh`, 빌드 `/tmp/ph_work/build.sh`), 검사를 모두 마친 뒤 지웠음. `_site`·`_site_final12`·`_site_g2` 는 읽기만 함. 빌드가 다시 쓴 `build/new_pages.json` 은 빌드 앞 상태로 되돌림(바이트 비교 확인).

## 1. 만든 것

### 나라 데이터 `build/redesign/data/ph.json`
- 만드는 스크립트 `build/redesign/data/_make_ph.py` — 미국 파일의 화면 글자(미국식 철자)와 싱가포르 파일의 키 구조를 읽어 필리핀 영어로 바꿔 씀. 끝에서 멈추는 검사: 한글, 영국식 철자(`colour`·`centre`·`programme`·`maths`·`licence`·`petrol`·`caesarean` 등), 다른 나라 낱말(미국 국세청·퇴직연금 계좌·싱가포르 기관·영국 국세청·뉴질랜드·호주·캐나다 낱말, 미국 시험 이름, 달러), 포르투갈어 틀 글자, 지정 목록 밖의 공식 기관 주소, 없는 쪽 주소, 없는 그림 파일, 미국 파일에 있는 화면 글자 키가 빠진 것. 일부러 영국식 철자·미국 국세청·한글·포르투갈어를 넣어 보니 모두 멈춤.
- 언어 표시 `en-PH`, 숫자 `en-PH`(쉼표 천 단위, 첫 화면 예시 "₱"·"25,000"), 날짜 월/일(필리핀식, 사이드바 12/24, 시험 날짜 09/08/2024).
- 필리핀 낱말: 13th month pay, take-home pay, withholding tax, SSS·PhilHealth·Pag-IBIG(Fund), BIR, TRAIN law, night diff, final pay·separation pay, senior citizen·PWD discount, kasambahay, GWA·SHS general average.
- **필리핀어(fil/tl) 쪽 확인**: 사이트 전체에 `lang="fil"`·`lang="tl"` 쪽 0, 필리핀어 다른 언어 연결 0. `/ph/` 89쪽 모두 영어(`en-PH` 88쪽, `en` 1쪽 = GWA 계산기). 섞을 다른 언어 쪽이 없어 **뺀 쪽 0**(`exclude: []`). GWA 쪽은 본문이 필리핀 내용이라 `lang_fix` 로 `en-PH`(호주·캐나다와 같은 처리). 본문에서 다른 나라 통화(달러·유로·파운드·루피) 금액·깨진 값 0(환율 쪽의 "USD" 낱말만 — 페소를 달러로 바꾸는 도구라 맞음). 엔진이 `/ph/` 만 읽으므로 다른 나라 계산기 0.
- 주소: 분야 `/ph/category/<이름>.html`, 시험 `/ph/exams/…`, 풀기 창 `solve.html`, 글쓰기 창 `write.html`, 공지 `/ph/updates.html`, 질문 `/ph/faq.html`.
- 나라 전용 분야(분야 줄 9개): 급여·근로(5 + 예시·안내 34), 세금·국세청(BIR)(4 + 안내 8), 사회보장(SSS)·정부 지원(4 + 안내 4), 주택기금(Pag-IBIG)·주택(1 + 안내 4), 저축(2), 대출·가계부(6), 자동차·연료(2), 생활 도구(3), 학교·시험(4 + 변호사 시험). '사업' 분야는 계산기가 없어 줄에서 빼고 전체 메뉴에만(영어 모음 연결). 원래 첫 화면 탭이 출산 수당을 '임신·아이', 프리랜서 세금을 '사업'에 두던 것을 각각 SSS 분야·세금 분야로 옮김(`overrides`).
- 공용 9개(사이드바 12칸): 투자(복리 1) + 계산기 없는 8개는 영어 모음 연결(지어낸 계산기 없음).
- '예시'(금액별 표·풀이 안내 → 'Tables & guides' 탭): 13th month pay·실수령·퇴직금·초과근무·부가세·프리랜서·출산 수당·주택기금 하위 폴더 8개.
- 카드·목록 이름(`label_names` 32개) 짧게, '계산기' 낱말 없이: "13th month pay (tax-free up to ₱90,000)", "Take-home pay & withholding tax", "Overtime, holiday & night diff pay", "Freelancer tax: 8% or graduated?", "Pag-IBIG housing loan", "GWA (general weighted average)" 등(숫자는 원래 쪽에 이미 적힌 것만).
- 옛 쪽 낱말 고침(`src_sub`, 보이는 글만): "call centre"·"shared-services centre" → "center", 고교 평균 쪽 "programme" → "program"(질문 구조화 데이터 글 1곳도 같이 바뀜), 출산 수당 5쪽 "caesarean" → "cesarean". 첫 화면 꼬리말의 상대 주소 `13th-month-pay/` → `/ph/13th-month-pay/`(같은 곳 — 새 분야 쪽에 같은 꼬리말이 붙으면 깨지던 것, 처음 빌드에서 깨진 링크 25개로 찾음).
- 공유 단추 순서(지시대로): 페이스북 → 메신저 → 바이버 → 왓츠앱 → X → 링크 복사(화면에서 확인).
- 안내 문구: 세무·법률·재무(급여·세금·지원·주택·저축·투자·대출·자동차·사업 — 국세청·사회보장·건강보험·주택기금 확인, 공인 회계사·변호사), 의료(건강·임신 — 의사).
- 공식 기관 바로가기: **지정된 9곳의 첫 화면 주소만** — `www.bir.gov.ph`, `www.sss.gov.ph`, `www.philhealth.gov.ph`, `www.pagibigfund.gov.ph`, `www.bsp.gov.ph`, `psa.gov.ph`, `csc.gov.ph`, `www.prc.gov.ph`, `sc.judiciary.gov.ph`(스크립트가 목록 밖 주소를 막음). 이 환경에서 curl 은 막혀(대리 서버 403) 직접 열어 보지 못함.
- 시즌 4개(11~1월 13th month pay·연말 / 2~4월 소득세 신고철 / 5~8월 새 학기 / 9~10월 12월 대비 저축), 주제 탭 6개, 다음 단계 묶음 10개. 이번 주 소개 띠는 넣지 않음(엔진 띠에 객관식 답안지 그림이 붙어 있어 13th month pay·서술형 시험에 맞지 않음). 방문자 수·뉴스·다가오는 시험 날짜: 자료가 없어 숨김(지어낸 숫자 없음).
- 첫 화면 h1 은 기존 쪽 값 "Philippines calculators & payroll guides" 그대로(검색 노출 값 유지, 엔진 동작).

### 시험 분야 — 변호사 시험(Bar) 문제 19과목 공개(글쓰기 창), CSE·LET 는 '준비 중'
- **변호사 시험**: 대법원 공식 사이트의 문제지 PDF 19개를 검색 결과 주소로 웹 읽기 도구로 하나씩 열어 머리글(연도·과목·날짜·시간대)·문항 수·배점 안내를 확인함(대조 날짜 `questions_checked: 2026-12-24`).
  - 2024(6과목, 각 20문항, 4시간, 배점 안내 없음): 정치·국제공법, 상법·세법, 민법, 노동법, 형법, 소송법·법조윤리. 민법 PDF 머리글의 날짜가 정치법과 같은 "September 8, 2024" 로 적혀 있어 날짜는 비워 둠.
  - 2023(5과목, 각 20문항 × 5점 = 100점, 4시간 — 문제지 안내 문장으로 확인): 정치·국제공법, 상법·세법, 민법, 노동법, 소송법. 2023 형법은 공식 주소를 찾지 못함.
  - 2022(8과목, 15문항 × 5점 4시간 / 12문항 × 5점 3시간 — 안내 문장으로 확인): 정치·국제법, 노동법, 형법, 상법, 민법 I·II, 소송법 I·II.
  - 공식 모범답안·채점표는 대법원이 공개하지 않음 → 정답 칸 없음(글쓰기만 있는 회차). 인터넷의 "suggested answers" 는 비공식이라 쓰지 않음, 화면에도 그렇게 적음.
  - 과목마다 한 회차로 나눔(글쓰기 창이 회차의 첫 서술 칸·첫 파일만 쓰므로). 글쓰기 시계 = 문제지 시간(4시간·3시간, 데이터 키 `e_part_time`), 칸 120줄(`lines`, 아래 2장).
  - 2025·2026 회차는 공식 문제지가 없어(2026 은 공고문만) `rounds_hold_local` 로 옮김 → 목록에 "in preparation". 2017~2021 도 공식 문제지를 찾지 못해 공개하지 않음.
  - 시험 파일 정리 스크립트 `/tmp/ph_work/fix_bar.py`, 원본 사본 `/tmp/ph_work/bak/`.
  - **주의(남은 것)**: 저장소에 커밋되지 않은 `build/exams/_add/ph/bar-exam.json` 의 같은 해 묶음 회차(과목 여러 개가 한 회차)를 생성기가 자동으로 합쳐 회차가 중복으로 생기던 것을 막으려고, 본 파일에 같은 이름의 빈 자리 표시 회차 3개(`superseded_local`, 정답·글쓰기 없음 → 공개 안 됨)를 넣음. `_add` 는 읽기만 함.
  - `ready.json` 에 `"ph": {"bar-exam": "link"}` 한 줄(쓰기 직전에 다시 읽어 필리핀 열쇠만 더함). 문제지는 공식 주소 연결만(재게시 안 함).
- **CSE(공무원 시험, CSC)·LET(교사 자격시험, PRC)**: 두 기관 모두 문제·정답을 공개하지 않음 → `ready.json` 에 없음, 시험 첫 화면에 회색 '준비 중'.
- **줄임말**: 시험 첫 화면 제목 "Bar exam questions 2022–2024, CSE & LET | Hong Life Calculators"(사이트 이름 앞 41자), h1 "Bar exam questions, CSE & LET", 첫 글에 정식 이름 "Philippine Bar Examinations", "Civil Service Exam (CSE, Civil Service Commission — CSC)", "LET (Licensure Examination for Teachers, the board exam for teachers … Professional Regulation Commission — PRC)". 화면 이름 "Bar exam", "Civil Service Exam (CSE)", "LET (board exam for teachers)", 정식 이름(`exam.full`)은 목록 h1·설명·회차 첫 줄에 "Bar exam (Philippine Bar Examinations) 2024: …". 회차 제목 "Bar exam 2024 questions: official papers"(40자), 목록 "Bar exam questions 2022–2024: official papers"(45자) — 모두 65자 이하.
- 분류 줄: 연도 / 변호사·자격시험 / 공무원 시험 / 성적 도구(GWA·고교 평균·장학금 점수). 결과 화면 '점수 계산' 단추는 GWA 쪽으로.
- 시험 파일의 채점 메모 대신 `exam.notes` 로 영어 문장: 서술형, 대법원은 문제만 공개·공식 답 없음, 2026 공고문(Bar Bulletin No. 1)의 0~100% 5% 단위 채점·평균 75% 합격(원래 시험 파일 메모에 공고문에서 옮겨 적힌 것), 비공식 모범답안 안내.
- 글쓰기 창 끝내기 상자: 채점 항목 없음(점수를 지어내지 않음, 합계 칸 없음), "공식 답·채점 기준이 없다 — 문제지를 다시 읽고 모든 부분에 답했는지 확인" 안내.
- **정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_ph ph` → **끝 코드 0**, "자료 4개, 회차 22개, 문항 43개, 풀기 시험 48번(시간 끝 2·외국어 바꾸기 2), 글쓰기 19번 — 모두 일치"(2022 8·2023 5·2024 6 글쓰기 + 합성 문항 자체 시험). 마지막 빌드에서 다시 돌려도 같음.
- 글쓰기 창을 2022 노동법으로 띄워 입력·끝내기: 시계 3:00:00, 문제지 단추 = 공식 PDF 주소, 화면 넘침 0, 오류 0. 사진 `/home/claude/redesign_shots/ph/write-done-m.png`·`-pc.png`.

### 카드 그림
- `build/cards/scenes_ph.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음, 장면마다 다름). 필리핀 소품(이 파일 안에만): 지프니, 파롤(별 모양 성탄 등), 바하이 쿠보(기둥 위 초가집, 지붕 라벤더), 삼파기타 꽃·꽃줄, 방카(양쪽 받침 달린 배), 마욘 화산 같은 원뿔 화산(연보라), 야자수(잎 보라), 망고(노랑), 판사봉·정의의 저울, 급여 명세서, 꼬치 접시.
- **41장**(`overlay/assets/cards/ph-*.webp`, 5~13KB) = 주계산기 32 + 안내 쪽 6(13th month 계산법·비과세·가사도우미, 퇴직금 지급 시기, 주택기금 대출 한도, 경로 할인) + 시험 3(Bar·CSE·LET).
- 모음 사진 `/home/claude/redesign_shots/cards_sheet_ph.png` 직접 봄. 고친 것: 퇴직금 그림의 지프니·프리랜서 그림의 야자수가 오른쪽 끝에서 잘리던 것, 의자처럼 보이던 배(방카를 다시 그림), 공용 함수가 빈 그림이라 비어 있던 경로 할인 접시(새로 그림), 할인 꼬리표가 음료 잔과 겹치던 것.
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 필리핀 열쇠 41개만 더함(1660 → 1701, 기존 값 바뀐 것 0 검사 — 그 사이 다른 담당이 더한 열쇠 그대로). 설명 글 41개 모두 필리핀 영어(미국식 철자: check mark, gas pump, cart, airplane, jeepney, kasambahay), 그림과 하나씩 맞춤. 스크립트 `/tmp/ph_work/render_ph.py`, `/tmp/ph_work/alt_ph.py`.

## 2. 공용 엔진에서 고친 것 (가장 작게, 덧붙이기만)
- `build/redesign/assets/rd.js` 1줄(+설명 1줄): 공유 단추 `viber` — 웹 공유 주소가 없어 앱 주소 `viber://forward?text=…`, 컴퓨터에서는 링크도 복사하고 알림. `data-sh="viber"` 단추가 있는 쪽(필리핀)에서만 동작(빌드에서 다른 나라 쪽 바이버 단추 0 확인).
- `build/redesign/assets/rd-exam.js` 1곳: 글쓰기 칸 줄 수에 시험 파일 서술 칸의 `lines`(필리핀 120줄)를 씀 — 없으면 전처럼 30줄(다른 나라 그대로).
- 다른 엔진 파일(`rdlib.py`, `patch_redesign.py`, `gen_exams.py`, `check_solve.py`, `rd.css`, `hl-rate.js`, `app.js`)은 고치지 않음. 영어 별점 칸·최근 쓴 계산기 띠 글자("Was this tool helpful?", "Recently used")는 필리핀 영어로도 맞아 그대로.
- **화면 파일 버전(`ASSET_V`)은 올리지 않음** — `rd.js`·`rd-exam.js` 가 바뀌었으므로 배포 때 메인 세션에서 한 번 올릴지 정해야 함(안 올리면 옛 파일을 기억한 브라우저에서 바이버 단추가 눌러도 반응 없음·필리핀 글쓰기 칸이 30줄).

## 3. 확인 (`/home/claude/_site_ph`, 지우기 전, 마지막 빌드 기준)
- 빌드: 네 단계 오류 없음. "redesign ph: pages decorated 88, categories 18, exam rounds 19, new urls 16".
- 휴대폰 390 · 컴퓨터 1280, 24쪽(첫 화면, 분야 6개(급여·세금·SSS·주택기금·생활 도구 + 빈 건강), 계산기 8개(실수령·13th month pay·부가세·출산 수당·주택기금 대출·GWA·퇴직금 + 13th month 금액별 예시), 정부 지원 안내, 시험 첫 화면, 시험 목록, 회차 2쪽(2024·2022), 글쓰기 창, 풀기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0(처음 빌드의 주제 탭 그림 이름 오류 1개 고침), 잘린 글 0, 제목 하나(풀기·글쓰기 창은 다른 나라처럼 제목 없음·검색 제외). 사진 `/home/claude/redesign_shots/ph/` 직접 봄.
- 언어: 새 디자인 필리핀 쪽 전체의 보이는 글·속성 글에서 원본에 없던 한글 0, 포르투갈어 틀 낱말 0, 영국식 철자 0, 다른 나라 낱말 0.
- 계산: 16개(실수령·13th month pay·퇴직금·초과근무·부가세·프리랜서 세금·상속세·증여세·SSS 연금·출산 수당·실업 수당·주택기금 대출·자동차 소비세·대출 상환표·GWA·장학금 점수) — 기본값·바꾼 값 모두 원본 결과 페소 금액이 새 쪽에 그대로. 새 쪽에 없는 금액은 원래 쪽 아래 '관련 계산기' 설명 속 금액(다른 쪽 설명)뿐. 계산 스크립트도 원본과 같음(바뀐 것은 새 첫 화면으로 바뀐 옛 첫 화면 탭 스크립트뿐).
- 검색 노출: 기존 필리핀 89쪽 — 제목·설명·대표 주소·다른 언어 연결·검색 제외·공유 미리보기·h1 바뀐 것 0. 바뀐 것은 의도한 2곳뿐: GWA 쪽 언어 표시 `en`→`en-PH`, 고교 평균 쪽 질문 구조화 데이터의 "programme"→"program". 사이트맵 필리핀 주소 16 → 16(같은 목록).
- 새 쪽 16개(분야 18 중 일부·공지·질문, 시험 목록·회차, 풀기·글쓰기 창 등): 유사도 측정 전이라 모두 검색 제외 + 보류 표시 — 규칙대로.
- 내부 링크: 새 디자인 필리핀 쪽 링크 19,291개 — 깨진 것 0. 다른 나라 폴더로 가는 것은 공용 스타일 파일 `/de/de.css` 뿐(다른 나라 계산기 링크 0). 바깥 주소는 지정 9개 기관 + 원래 쪽 본문에 있던 주소(상원·화산청·대학 등)뿐.
- 다른 나라: 내 변경은 필리핀 열쇠·필리핀 단추·필리핀 시험 파일 칸에서만 동작(위 2장). `_site_final12` 와 비교하면 다른 나라 파일이 많이 다르지만, 표본을 열어 보니 빌드 날짜에 따른 '최근 고친' 날짜(23.12→24.12)·바탕 폴더(`_site`)와 최종 빌드의 차이·동시에 작업 중인 오스트리아·아랍에미리트 담당 파일 차이뿐이었음(필리핀 변경과 무관).

## 4. 남은 것
- **결정 필요**: 새 쪽 16개는 다음 유사도 측정 전까지 검색 보류(다른 나라와 같음).
- `ASSET_V` 올리기(위 2장).
- `_add/ph/bar-exam.json` 은 커밋되지 않은 수집 자료 — 지우거나 정리하면 본 파일의 자리 표시 회차 3개(`superseded_local`)도 지워도 됨.
- 변호사 시험: 2023 형법·2025 전 과목·2017~2021 공식 문제지는 찾지 못함(검색에 언론·학원 사본만) — 공식 주소를 찾으면 같은 방식으로 회차를 더하면 됨. 2024 민법 날짜는 공식 PDF 머리글 날짜가 다른 과목과 같아 비워 둠.
- CSE·LET: 기관이 문제·정답을 공개하지 않아 '준비 중' 그대로. 합격선·영역 비중도 공식 문서로 확인하지 못함(시험 파일 메모 그대로).
- 사이드바 공식 기관 주소 9개는 이 환경에서 열어 보지 못함 → 검토 때 한 번 눌러 확인.
- 글쓰기 창 제목은 엔진 틀상 "Bar exam 2024 · Essay"(과목 이름 없음) — 과목은 회차 쪽에서 고르고 들어옴.
- 공지 쪽 날짜가 `2026-12-24` 꼴인 것은 다른 나라와 같은 엔진 형식.

## 5. 올릴 파일
- 새 파일: `build/redesign/data/ph.json`, `build/redesign/data/_make_ph.py`, `build/cards/scenes_ph.py`, `build/cards/src/ph-*.svg`(41), `overlay/assets/cards/ph-*.webp`(41, **꼭 필요**), 이 보고서.
- 바뀐 파일: `build/exams/ph/bar-exam.json`, `build/exams/ready.json`(필리핀 한 줄), `build/redesign/card_images.json`·`build/redesign/card_alt.json`(필리핀 열쇠만), `build/redesign/assets/rd.js`(바이버), `build/redesign/assets/rd-exam.js`(줄 수).
- 만든 스크립트: `/tmp/ph_work/`(build.sh, run_all.sh, fix_bar.py, render_ph.py, alt_ph.py, lang.py, cmp.py, links.py, calc.py, shots.py, essay_shot.py). 원래 파일 사본 `/tmp/ph_work/bak/`.
