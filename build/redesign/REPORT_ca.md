# 캐나다(/ca/) 새 디자인 적용 보고 (2026-12-24)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_ca` = 원본 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 전부 + 별점 파일 + `app.js` 글 목록 한 줄 + 배포 설정과 같은 순서의 네 단계(새 디자인 → 새 디자인 쪽 유사도 검사(`/home/claude/rv10/sim.json`) → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드와 정답 대조를 `flock /tmp/rd_build.lock` 안에서 돌렸고(`/tmp/ca_work/run_all.sh`, 빌드 `/tmp/ca_work/build.sh`), 검사를 마친 뒤 지웠음. `_site`·`_site_final10`·`_site_g2` 는 읽기만 함.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/ca.json`
- 만드는 스크립트 `build/redesign/data/_make_ca.py` — 영국 파일을 틀로 읽어 캐나다 영어로 바꿔 씀. 끝에서 멈추는 검사: 한글, 영국 낱말(`maths`·`mark scheme`·국세청 이름·국민보험·`trolley`·`pram`·`petrol`·`mobile`·파운드·유로 등), 미국식 철자(`color`·`center`·`favorite`·`labor`·`traveled`·`license` 명사 등), 미국 기관·시험 이름, 다른 나라 주소, 공식 기관 주소가 첫 화면이 아닌 것, 없는 쪽 주소, 바꿀 글이 원본에 없는 것, 그리고 **`/ca/` 안에 프랑스어 쪽이 생기면 멈춤**.
- 언어 표시 `en-CA`, 숫자 `en-CA`(쉼표 천 단위, 첫 화면 예시 "60,000", 달러). 짧은 날짜는 기존 캐나다 쪽처럼 "Dec 24" 꼴.
- 캐나다 영어: 영국식 철자(`centre`·`colour`·`favourite`·`labour`·`cheque`·`kilometres`) + `-ize`, 그리고 `math`·`phone`·`vacation`·`stroller`·`shopping cart`·`stat holidays`·`answer key`·"시험을 쓰다"(`written`). 공유 문구 "Take a look at this calculator:".
- **프랑스어 쪽 확인**: `/ca/` 249쪽을 모두 훑음 — 언어 표시 248쪽 `en-CA`, 1쪽(상위 6과목 평균)만 `en`, 프랑스어(`fr-CA`) 쪽 0, 본문 프랑스어 낱말 검색도 0(퀘벡 R 점수 쪽도 영어). → **뺀 쪽 0**(`exclude: []`). 언어가 섞일 일이 없음. 엔진이 `/ca/` 만 읽으므로 다른 나라 계산기 0.
- 주소: 분야 `/ca/category/<이름>.html`, 시험 `/ca/exams/…`, 풀기 창 `solve.html`, 글쓰기 창 `write.html`, 공지 `/ca/updates.html`, 질문 `/ca/faq.html`.
- 분야 넣기: 주계산기 70쪽 직접 지정 + 하위 폴더 규칙 14줄. '예시'(금액별 표): 연봉별·시급별·주택 가격별·고용보험 연봉별 쪽.
- 나라 전용 분야(분야 줄 9개): 급여·근로, 세금·국세청, 수당·고용보험, 은퇴저축·비과세 저축·은퇴(연금 포함), 집·주택 대출, 빚·가계부, 자동차, 생활 도구, 졸업 시험·대학 입학. 자영업 계산기는 1개뿐이라 세금 분야에 넣고 '사업' 분야는 줄에서 빼 전체 메뉴에만(영어 모음 연결).
- 공용 9개(사이드바 12칸): 투자(복리 1) + 계산기 없는 8개는 영어 모음 연결(지어낸 계산기 없음).
- 카드·목록 이름(`label_names` 75개) 짧게, '계산기' 낱말 없이: "Ontario take-home pay 2026", "RRSP or TFSA?", "TFSA contribution room", "How much mortgage can I get?", "GST/HST: add or remove", "Stat holidays 2027", "Northern Lights tonight" 등.
- 공유 단추 순서: 왓츠앱 → 페이스북 → X → 링크 복사(화면에서 확인).
- 안내 문구: 세무·법률·재무(급여·세금·수당·저축·집·투자·빚·자동차·사업 — 캐나다 정부 사이트·국세청·주 정부·회계사·금융 상담사 확인), 의료(건강·임신 — 가정의·약사·주 건강 상담 전화 811).
- 공식 기관 바로가기는 **첫 화면 주소만**: 캐나다 정부 `canada.ca`, 국세청(정부 사이트 안 첫 화면), 고용사회개발부(정부 사이트 안), 통계청 `statcan.gc.ca`, 중앙은행 `bankofcanada.ca`, 금융소비자청·보건부(정부 사이트 안), 교통부, 주 정부 `ontario.ca`·`alberta.ca`·`gov.bc.ca`. 이 환경에서 직접 열어 보지는 못함.
- 시즌 4개(12~2월 은퇴저축 철·새 세금 연도 / 3~5월 세금 신고 철 / 6~8월 휴가·여행 / 9~11월 가을 가계 점검), 주제 탭 6개, 다음 단계 묶음 11개. 이번 주 소개 띠 없음. 방문자 수·뉴스·다가오는 시험 날짜: 자료가 없어 숨김(지어낸 숫자 없음).
- 옛 쪽 낱말 고침(`src_sub`): 9쪽의 영국 낱말 "maths" → "math"(설명·관련 목록 글·안내 머리표). 이 가운데 2쪽은 설명 값이 바뀜(두 쪽 모두 원래 검색 제외).

### 시험 분야 — 앨버타 졸업 시험 수학 공개 문항 5회차 공개
- 공식 자료: 앨버타 정부 사이트의 공개 문항 문서(정답표 포함)를 웹 가져오기로 열어 회차마다 **두 번 따로 읽어**(번호순 목록 / 문서 순서 그대로의 표) 대조 — 모두 일치. 대조 날짜 `key_checked: 2026-12-24`.
  - Math 30-1: 2017년 4월(객관식 28 + 숫자 답 12), 2019년 1월(24 + 8). 2019년은 원래 파일이 프랑스어판이었는데 **영어판 주소로 바꿈**(정답 같음).
  - Math 30-2: 2021년 8월, 2019년 4월(이미 있던 정답 재확인), 2019년 1월(새로 추가) — 각 24 + 8.
  - 숫자 답 중 '답이 둘 이상'이거나 '순서 상관없음'인 문항(2017 30-1 NR3·NR4·NR10, 2019 30-1 NR8, 2021 30-2 NR4, 2019년 1월 30-2 NR6)은 정확히 채점할 수 없어 `-`(채점 안 함). 서술 문항은 답안지에서 뺌.
  - 답안지 번호: 객관식 1~28(또는 24) 다음에 숫자 답이 이어짐 — 영역 이름에 "Numerical response (NR1–NR12)" 처럼 문서 번호를 적음.
  - 시험 시간·날짜: 공개 문항은 실제 시험의 일부라 공식 시간을 그대로 쓸 수 없어 넣지 않음(시계 없음).
  - 이용 조건: "All rights reserved", 앨버타 교사에게만 비영리 복제 허락 → **재게시 안 함, 공식 주소 연결 + 채점만**(`ready.json` 에 `"ca": {"alberta-diploma-math-30-1": "link", "alberta-diploma-math-30-2": "link"}` — 쓰기 직전에 다시 읽어 캐나다 열쇠만 더함).
  - 다른 해(2018·2020·2022년 이후)의 영어 공개본 주소는 검색으로 찾지 못함.
- 준비 중으로 남긴 것: 영어 30-2(안내서만, 공개 정답 없음), 의사 국가시험 1부(실제 문항 비공개, 연습 문제는 실제 시험이 아님), 온타리오 문해력 시험(공식 표본 시험·채점 기준 주소 못 찾음).
- **약칭**: 시험 첫 화면 제목 "Alberta diploma exam answer keys: Math 30-1, Math 30-2 | Hong Life Calculators", 큰 제목 "Alberta diploma exams: Math 30-1 & Math 30-2 answer keys", 첫 문단에 Alberta diploma exam·Math 30-1·Math 30-2·OSSLT(EQAO)·ELA 30-2·MCCQE1(MCCQE Part I) 모두. 시험 이름 "Math 30-1 Alberta diploma exam", 정식 이름 "Mathematics 30–1 Diploma Examination" 은 목록 제목·회차 첫 줄에만. 검색 칸 "Search: Math 30-1, OSSLT, MCCQE1…".
- 회차 제목(사이트 이름 앞) 예 "Math 30-1 Alberta diploma exam April 2017 answer key & practice" 61자, 목록 64자 — 65자 이하. 한 해에 두 번 공개된 2019년은 달 이름으로 쪽을 나눔(`2019-january.html`·`2019-april.html`).
- 분류 줄: 연도 / 졸업 시험·문해력 시험 / 의사 국가시험 / 입학 계산기 바로가기 4개(졸업 시험 최종 점수·상위 6과목 평균·의대 학점·R 점수).
- 결과 화면 안내 "Withdrawn questions count as correct for everyone"(이 시험엔 틀린 말)을 "Questions shown as “not marked” don’t count toward your result." 로 바꿈.
- **정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_ca ca` → **끝 코드 0**, "자료 6개, 회차 8개, 문항 211개, 풀기 시험 93번(시간 끝 2·외국어 바꾸기 2), 글쓰기 0번 — 모두 일치". 마지막 빌드에서 다시 돌려도 같음.
- 풀기 창 실제 시험(2017 30-1)으로 5문항 답함(객관식 맞음 1·틀림 1, 숫자 답 "321"·"2.250" 맞음, "424" 틀림) → 맞음 3·틀림 2·빈칸 32, 숫자 영역 2/9(채점 안 하는 3문항 제외) — 공식 정답과 맞음. 화면 넘침 0, 오류 0.

### 카드 그림
- `build/cards/scenes_ca.py` 새로 만듦(같은 규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음). 캐나다 소품(이 파일 안에만): 단풍잎, 토론토 전망탑, 카누, 오두막(라벤더색), 로키산맥, 이눅슈크, 열한 모서리 동전, 눈송이, 의사당 탑.
- **68장**(`overlay/assets/cards/ca-*.webp`, 모두 40KB 미만) = 주계산기 58 + 모음 쪽 5 + 시험 5. 금액별·안내 쪽은 분야 아이콘.
- 모음 사진 `/home/claude/redesign_shots/cards_sheet_ca.png` 직접 봄. 고친 것: 납작해서 해먹처럼 보이던 카누(뱃머리를 올리고 가로대·노 추가), 오로라 그림에서 너무 작던 이눅슈크(키움).
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 캐나다 열쇠 68개만 더함(다른 열쇠 바뀐 것 0 검사, 그사이 다른 담당이 더한 콜롬비아 열쇠도 그대로). 설명 글 68개 모두 캐나다 영어. 스크립트 `/tmp/ca_work/render_ca.py`, `/tmp/ca_work/alt_ca.py`.

## 2. 공용 엔진 (덧붙이기만, 다른 나라에는 동작 변화 없음)
- `build/redesign/rdlib.py`: 짧은 날짜 틀에 달 이름 `{mon}`(데이터 `months` 가 있을 때만) 1곳. `months` 키는 캐나다 데이터에만 있음. `ASSET_V` `20261224a` → `20261224b`(아래 화면 파일이 바뀌어서).
- `build/redesign/assets/rd-exam.js`: 정답이 `-` 이고 그 문항 보기 값이 `num` 인 경우(시험 파일 `options_per_item`)에만 보기 단추 대신 숫자 입력 칸을 그림 — 채점 안 하는 숫자 답 문항에 A–D 단추가 나오던 것 고침. 이 조합은 캐나다 시험 파일에만 있음. 정답 대조 프로그램이 이 칸도 그대로 확인함(끝 코드 0).
- 바뀐 공용 자료: `card_images.json`·`card_alt.json`·`build/exams/ready.json`(모두 캐나다 열쇠만 더함).

## 3. 확인 (`/home/claude/_site_ca`, 지우기 전)
- 빌드: 네 단계 오류 없음. "redesign ca: pages decorated 167, categories 18, exam rounds 5, new urls 19".
- 휴대폰 390 · 컴퓨터 1280, 25쪽(첫 화면, 분야 6개(급여·세금·집·생활 도구·은퇴저축 + 빈 건강), 계산기 6개(온타리오 실수령·은퇴저축 환급·토지 이전세·아동 수당·공휴일·오로라), 수당 안내, 고용보험 모음, 연봉 예시 1쪽, 주택 대출 모음, 시험 첫 화면, 시험 목록, 회차 2쪽, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 잘린 글 0, 제목 하나(풀기·글쓰기 창은 다른 나라처럼 제목 없음). 사진 `/home/claude/redesign_shots/ca/`, 직접 봄.
- 언어: 새 디자인 캐나다 쪽 전체의 보이는 글·속성 글에서 원본에 없던 한글 0, 영국 낱말·미국식 철자 0(`maths` 고친 뒤).
- 계산: 주요 계산기 6쪽의 계산 스크립트가 원본과 같음(바뀐 것 0).
- 검색 노출: 기존 캐나다 249쪽 — 제목·설명·대표 주소·다른 언어 연결·검색 제외·공유 미리보기·구조화 데이터·h1·언어 표시 바뀐 것은 `maths` 고친 2쪽의 설명 글뿐. 사이트맵 캐나다 주소 45 → 45.
- 새 쪽 19개(분야 18·공지·질문, 시험 목록·회차, 풀기·글쓰기 창): 유사도 측정 전이라 모두 검색 제외 + 보류 표시 — 규칙대로.
- 내부 링크: 새 디자인 캐나다 쪽 링크 19,944개 — 깨진 것 0. 다른 나라 폴더로 가는 것은 원래 캐나다 쪽에 있던 나라 목록·꼬리말 링크, 공용 스타일 파일 `/de/de.css`, 분야 앱 파일뿐.
- 다른 나라: 내 공용 변경은 모두 캐나다 데이터에만 있는 키로 켜지므로 다른 나라 화면은 화면 파일 버전 글자 말고 바뀌지 않음. (`_site_final10` 과 파일 비교는 바탕 빌드가 달라 날짜·보류 차이가 많아 판정에 쓰지 않음.)

## 4. 남은 것
- 새 쪽 19개는 다음 유사도 측정 뒤 판단.
- 시험: 다른 해의 앨버타 공개본, 영어 30-1·30-2, 온타리오 문해력 시험 표본(공식 사이트), 의사 국가시험은 공식 자료 확인 뒤.
- 사이드바 공식 기관 주소는 열어 보지 못함 → 검토 때 한 번 눌러 확인.
- 연봉별·시급별 금액 쪽은 영국과 같이 원래 모양 그대로일 수 있음(엔진 동작).
- 빌드 뒤 `build/new_pages.json` 은 원래대로 되돌렸지만, 마지막에 다른 담당의 빌드가 돌고 있어 그 파일이 다시 바뀌어 있음(그 담당이 되돌릴 것).

## 5. 올릴 파일
- 새 파일: `build/redesign/data/ca.json`, `build/redesign/data/_make_ca.py`, `build/cards/scenes_ca.py`, `build/cards/src/ca-*.svg`(68), `overlay/assets/cards/ca-*.webp`(68, **꼭 필요**), 이 보고서.
- 바뀐 파일: `build/exams/ca/alberta-diploma-math-30-1.json`, `build/exams/ca/alberta-diploma-math-30-2.json`, `build/exams/ready.json`, `build/redesign/card_images.json`, `build/redesign/card_alt.json`, `build/redesign/rdlib.py`, `build/redesign/assets/rd-exam.js`.
- 만든 스크립트: `/tmp/ca_work/`(build.sh, run_all.sh, mk_exam.py, render_ca.py, alt_ca.py, lang.py, cmp.py, shots.py, solveshot.py). 원래 시험 파일 사본 `/tmp/ca_work/bak/`.
