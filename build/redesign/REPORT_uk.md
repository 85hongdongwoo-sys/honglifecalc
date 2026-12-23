# 영국(/uk/) 새 디자인 적용 보고 (2026-12-23)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_uk` = 원본 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림 전부 + 별점 파일 + `app.js` 글 목록 한 줄 + 배포 설정과 같은 순서의 네 단계(새 디자인 → 새 디자인 쪽 유사도 검사 → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드·정답 대조·말 검사·비교 전체를 `flock /tmp/rd_build.lock` 안에서 돌렸고(`/tmp/uk_work/run_all.sh`, 빌드 `/tmp/uk_work/build.sh`), 검사가 끝난 뒤 지웠음. `_site`·`_site_final9`·`_site_g2` 는 읽기만 함.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/uk.json`
- 만드는 스크립트 `build/redesign/data/_make_uk.py` — 아일랜드 파일(영국식 철자 영어)을 틀로 읽어 영국 영어로 바꿔 씀. 끝에서 멈추는 검사: 한글, 아일랜드 낱말(세무청 이름·사회보장 분담금·소득 부담금·채점 기준의 아일랜드식 말 등, "Northern Ireland" 는 허용), 뉴질랜드·포르투갈어 틀 낱말, 유로·달러 표시, 미국식 철자·낱말(색·센터·조직·상환표·휘발유·유모차·수표 등), 미국 시험 이름, 다른 나라 주소, 없는 페이지 주소. 일부러 미국식 낱말과 한글을 넣어 보니 멈추는 것 확인.
- 언어 표시 `en-GB`, 숫자 `en-GB`(쉼표 천 단위, 첫 화면 예시 "£35,000"), 날짜 일/월(23/12, 시험 날짜 24/05/2023).
- 화면 글자 모두 영국 영어: 국세청 "HMRC", 국민보험 "National Insurance", 세금 연도 "2026/27", 휴대폰 "mobile", 수학 "maths", 시험 채점 기준 "mark scheme", 장바구니 "trolley", 공휴일 "bank holidays", 철자 "centre·formulae" 등.
- 주소: 분야 `/uk/category/<이름>.html`, 시험 `/uk/exams/…`, 풀기 창 `solve.html`, 글쓰기 창 `write.html`, 공지 `/uk/updates.html`, 질문 `/uk/faq.html`.
- **빼는 쪽**: 덴마크처럼 다른 나라·다른 언어 쪽이 섞였는지 `/uk/` 283쪽을 모두 훑음 — 언어 표시는 282쪽 `en-GB`, 1쪽(대학 입학 점수)만 `en` 이고 내용이 모두 영국용(파운드, 영국 기관, 잉글랜드·스코틀랜드·웨일스·북아일랜드). 다른 나라 금액(유로·달러)이 든 쪽, 깨진 쪽, 숨은 중복 쪽 없음 → **뺀 쪽 0**(`exclude: []`). 엔진이 `/uk/` 만 읽으므로 다른 나라 계산기 0.
- 분야 넣기: 주계산기 89쪽을 모두 직접 지정(`overrides`) + 하위 폴더 규칙 12줄(급여·시급 금액별, 상속세·중간 납부·신고 가산세 안내, 지원 안내, 주택 대출 금액별, 학자금 대출, 자동차세·회사차·주행 수당 안내, 시험).
- '예시'(금액별 표): 연봉별 71쪽, 시급별 38쪽, 주택 대출 금액별 29쪽, 학자금 대출 연봉별 쪽 → 분야 쪽 '예시' 탭·목록 뒤쪽.
- 나라 전용 분야(분야 줄 10개): 급여·근로(14), 세금(26 — 안내 12쪽 포함), 지원·수당(9), 집·주택 대출(인지세 3종 포함), 저축·개인저축계좌·연금(8), 대출·가계부(학자금 대출 포함), 자동차(안내 12쪽 포함), 자영업·사업(3), 생활 도구(8), 시험(대학 입학 점수 3 + 시험).
- 공용 9개(사이드바 12칸): 투자(복리 1), 건강(약 용량 1, 의료 안내 문구), 임신·아이·보육(무료 보육 시간·세금 없는 보육 2), 나머지는 영어 모음 연결(지어낸 계산기 없음).
- 카드·목록 이름은 짧게, '계산기' 낱말 없이 사람들이 실제로 치는 말로(`label_names` 94개): "Take-home pay 2026/27", "Stamp duty (SDLT)", "Car tax (VED) 2026/27", "Company car tax (BIK)", "How much can I borrow?", "Will my washing dry?", "Bank holidays 2027", "UCAS points (A-level, Highers)" 등.
- 숫자 옆 단수·복수: "1 calculator / 14 calculators". 시험 목록의 "1 papers" 가 보여 "Answer sheets: {n}" 꼴로 바꿈(단수·복수 문제 없음).
- 공유 단추 순서: 왓츠앱 → 페이스북 → X → 링크 복사(지시대로, 화면에서 확인).
- 안내 문구: 세무·법률·재무(급여·세금·지원·집·저축·투자·대출·자동차·사업 분야 — GOV.UK·HMRC·세무사·금융 조언가에게 확인), 의료(건강·임신 분야 — 일반의·조산사·약사·NHS 111).
- 공식 기관 바로가기: 지시대로 **첫 화면 주소만** — GOV.UK `www.gov.uk`, HMRC(GOV.UK 안 기관 첫 화면), 시험 감독청 Ofqual(GOV.UK 안 기관 첫 화면), NHS `www.nhs.uk`, 영란은행 `www.bankofengland.co.uk`, 통계청 `www.ons.gov.uk`, 시험 분야만 시험 기관 AQA `www.aqa.org.uk`. 이 환경에서는 gov.uk·nhs.uk 등이 막혀(대리 서버 403) 직접 열어 보지 못함.
- 시즌 4개(12~2월 자기 신고 철 / 3~5월 4월 6일 새 세금 연도 / 6~8월 성적 발표·휴가 / 9~11월 가을 가계 점검), 주제 탭 6개, 다음 단계 묶음 11개. 날짜는 기존 영국 쪽에 이미 적힌 것만(1월 31일 신고 기한, 4월 6일 세금 연도). 이번 주 소개 띠는 넣지 않음.
- 방문자 수·뉴스·다가오는 시험 날짜: 자료가 없어 숨김(지어낸 숫자 없음). 사이드바 날짜 탭은 공개 회차의 실제 시험 날짜(공식 문제지 표지)만 나와 이름을 "Paper dates" 로 함.
- 첫 화면 h1 은 기존 쪽 값 "UK Calculators 2026/27" 그대로(검색 노출 값 유지, 엔진 동작).

### 시험 분야 — AQA A-level 물리 객관식 4회차 공개
- **공식 자료 찾기**: aqa.org.uk·filestore.aqa.org.uk 는 웹 가져오기로 열림(검색 결과에 나온 주소만). 시험지는 대부분 서술형이라, 공식 채점 기준만으로 정확히 채점할 수 있는 부분을 찾음 → **A-level 물리(7408) Paper 1·Paper 2 의 Section B(객관식 25문항, 보기 A–D, 1점씩)**. 공식 문제지·채점 기준 주소를 검색으로 찾을 수 있었던 2022·2023년 6월 4회차만 넣음.
  - 정답: 공식 채점 기준 PDF 에서 **두 번 따로 읽어**(문항·정답 글자·보기 내용 / 정답 글자만) 4회차 100문항 모두 일치 확인. 2022 Paper 1·2 = 7~31번, 2023 Paper 1 = 7~31번, 2023 Paper 2 = 8~32번.
  - 시험 시간 2시간, 만점 85, 보기 A–D, 시험 날짜(2023년 5월 24일·6월 9일, 2022년은 표지에 없어 비움)는 공식 문제지 표지에서 확인. Section A(서술 60점 = 만점 85 − 객관식 25)는 글쓰기 창 + 공식 채점 기준 연결(자기 채점).
  - 이용 조건: 문제지·채점 기준에 "Copyright © AQA and its licensors. All rights reserved." → **재게시 불가, 공식 주소 연결 + 채점만**(`ready.json` 에 `"uk": {"a-level-physics-aqa-7408": "link"}` 추가 — 쓰기 직전에 다시 읽어 영국 열쇠만 더함).
  - 새 파일 `build/exams/uk/a-level-physics-aqa-7408.json`(만드는 스크립트 `/tmp/uk_work/mk_exam.py`). 2024년 이후 채점 기준, 2017~2019년 자료는 공식 주소를 검색으로 찾지 못해 넣지 않음.
- 준비 중으로 남긴 것: 기존 AQA 등급 경계표 2개(GCSE·A-level)와 GCSE 영어(8700, 전부 서술형) — `ready.json` 에 없어 '준비 중'. 11+ 시험은 공식 공개 기출·정답이 없어 넣지 않음.
- **약칭**: 시험 첫 화면 제목 "GCSE & A-level past papers and mark schemes (AQA) | Hong Life Calculators", h1 "GCSE & A-level past papers and mark schemes", 첫 문단에 정식 이름 "GCSE (General Certificate of Secondary Education) and A-level (GCE Advanced Level) … AQA". 시험 이름 "A-level Physics (AQA 7408)", 정식 이름 "GCE Advanced Level Physics" 는 목록 설명·회차 첫 줄에만(제목 길이 유지). 검색 칸 "Search: A-level, GCSE, AQA…".
- 회차 제목(사이트 이름 앞): "A-level Physics (AQA 7408) 2023 Paper 1 mark scheme & answers" 61자, 목록 "A-level Physics (AQA 7408) past papers & mark schemes 2022–2023" 65자. "Paper 1 paper" 같은 겹침을 없앰.
- 분류 줄: 연도 / GCSE·A-level / 대학 입학 점수 바로가기(UCAS 3개). 결과 화면 '점수 계산' 단추는 UCAS 점수 쪽으로.
- 풀기·글쓰기 창 글자 영국 영어("answer A" 지도, "sat on 24/05/2023", 자기 채점 "official mark scheme").
- **정답 대조**: `python3 build/exams/check_solve.py /home/claude/_site_uk uk` → **끝 코드 0**, "자료 5개, 회차 7개, 문항 143개, 풀기 시험 60번(시간 끝 6·외국어 바꾸기 2), 글쓰기 4번 — 모두 일치"(실제 4회차 + 합성 문항 자체 시험). 마지막 빌드에서 다시 돌려도 같음.
- 풀기 창을 실제 2023 Paper 1 로 띄워 5문항 답하고 끝냄 → 맞음 3·틀림 2·빈칸 20(공식 정답과 맞음), 화면 넘침 0, 오류 0. 사진 `/home/claude/redesign_shots/uk/solve-filled-*.png`, `solve-result-*.png`, `write-*.png`.

### 카드 그림
- `build/cards/scenes_uk.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음, 장면마다 다름). 영국 소품(이 파일 안에만, 보라·라벤더·남색으로만): 공중전화 부스, 2층 버스, 시계탑, 테라스 하우스 줄, 대관람차, 원통형 우체통, 찻주전자, 빨랫줄, 스코틀랜드 엉겅퀴·웨일스 수선화, 침대(공용 파일의 침대가 빈 그림이라 따로 그림).
- **93장**(`overlay/assets/cards/uk-*.webp`, 6~14KB) = 주계산기 89쪽 + 모음 쪽 4 + 시험 4(공개 1·준비 중 3). 금액별 예시 쪽·안내 쪽은 분야 아이콘.
- 모음 사진 `/home/claude/redesign_shots/cards_sheet_uk.png` 직접 봄. 고친 것: 오른쪽 끝에서 잘리던 테라스 하우스·버스·전화 부스·자동차·가족(6장, 크기·자리 조정), 아무것도 안 보이던 침대 2장(새로 그림), 겹치던 달력.
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 영국 열쇠 93개만 더함(1110 → 1203, 다른 열쇠 바뀐 것 0 검사). 설명 글 93개 모두 영국 영어(trolley·pram·pillar box·mortarboard·deckchair), 그림과 하나씩 맞춤. 스크립트 `/tmp/uk_work/render_uk.py`, `/tmp/uk_work/alt_uk.py`.

## 2. 공용 엔진
- **고치지 않음**(`rdlib.py`, `patch_redesign.py`, `rd*.js|css`, `hl-rate.js`, `app.js`, `gen_exams.py`, `check_solve.py`, 유사도 단계). 영어 별점 칸·최근 쓴 계산기 띠 글자("Was this tool helpful?", "Recently used")는 영국 영어로도 맞아 그대로. 기존 데이터 키(`exclude`, `label_names`, `example_prefixes`, `exam.names`·`orgs`·`full`·`t_*`·`tabs_all`·`result_link`)만 씀. 공용 파일 중 바뀐 것은 `card_images.json`·`card_alt.json`·`build/exams/ready.json`(모두 영국 열쇠만 더함)뿐이라 다른 나라 화면이 바뀔 길이 없음.

## 3. 확인 (`/home/claude/_site_uk`, 지우기 전)
- 빌드: 네 단계 오류 없음. "redesign uk: pages decorated 173, categories 18, exam rounds 4, new urls 20".
- **꾸미지 않은 쪽**: 연봉별(`/uk/salary/` 71쪽)·시급별(`/uk/hourly/` 38쪽) 금액 쪽은 원래 머리 띠 모양이 달라 엔진이 꾸미지 않음(사우디 크리스마스 쪽과 같은 동작) — 원래 모습 그대로이고 분야 '예시' 목록에는 나옴.
- 휴대폰 390 · 컴퓨터 1280, 24쪽(첫 화면, 분야 5개(급여·세금·집 + 생활 도구 + 공용 건강), 계산기 7개(실수령·소득세·인지세·학자금 대출·자동차세·빨래·약 용량), 지원 안내, 주택 대출 금액 모음, 연봉 예시 1쪽, 자동차세 안내 1쪽, 시험 첫 화면, 시험 목록, 회차 쪽, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 잘린 글 0, 제목 하나(풀기·글쓰기 창은 다른 나라처럼 제목 없음·검색 제외). 사진 `/home/claude/redesign_shots/uk/`, 직접 봄.
- 언어: 새 디자인 영국 쪽 202쪽의 보이는 글·속성 글에서 원본에 없던 한글 0, 미국식 철자·아일랜드 낱말 0. 새 쪽의 "euros" 는 환율 도구 설명(통화 이름)뿐.
- 계산: 15개(실수령·소득세·국민보험·인지세·학자금 대출·자동차세·아동 수당·병가 급여·개인저축계좌·주택 대출·부가세·해고 수당·연봉→시급·복리·연료비) — 기본값·바꾼 값 모두 원본 결과 금액이 새 쪽에 그대로. 새 쪽에 안 보이는 금액 몇 개는 원래 쪽 아래 '관련 계산기' 설명 글 속 금액(다른 쪽 설명)이라 계산 결과와 무관함을 직접 확인.
- 검색 노출: 기존 영국 283쪽 — 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·공유 미리보기·구조화 데이터·h1·언어 표시 바뀐 것 0. 사이트맵 영국 주소 53 → 53(같은 목록).
- 새 쪽 20개(분야 18·공지·질문 + 시험 목록·회차 5 + 풀기·글쓰기 창): 영국 첫 화면이 원래 검색 제외이고 새 쪽은 유사도를 잰 적이 없어 모두 보류(`noindex` + 유사도 보류 표시) — 규칙대로의 정상 동작.
- 내부 링크: 새 디자인 영국 쪽 링크 21,005개 — 깨진 것 0. 다른 나라 폴더로 가는 것은 원래 영국 쪽 꼬리말의 나라 목록(미국·캐나다·호주·인도·독일), 공용 스타일 파일 `/de/de.css`, 분야 앱 파일 `/app/…`, 나라 목록 단추뿐(다른 나라 계산기 링크 0).

## 4. 남은 것
- 배포 때 같이 올릴 것: `build/redesign/data/uk.json`, `build/redesign/data/_make_uk.py`, `build/cards/scenes_uk.py`, `build/cards/src/uk-*.svg`(93), `overlay/assets/cards/uk-*.webp`(93, **꼭 필요**), `build/exams/uk/a-level-physics-aqa-7408.json`, 바뀐 `build/redesign/card_images.json`·`card_alt.json`·`build/exams/ready.json`, 이 보고서.
- **결정 필요**: 새 쪽 20개는 유사도 측정 전까지 검색 보류. 다음 유사도 측정 뒤 판단.
- 시험: 2024년 이후 AQA 채점 기준 주소, GCSE 과학(물리 8463 등) 객관식 문항은 아직 못 넣음(GCSE 과학은 객관식이 문항 사이에 섞여 있어 문항 번호가 '01.2' 꼴 — 지금 풀기 창 번호 방식에 맞추려면 따로 정리 필요). 등급 경계표는 공식 표(엑셀) 숫자를 아직 옮기지 못해 '원점수 → 등급' 계산기를 만들지 않음(만들면 `exam.links` 에 넣으면 됨).
- 글쓰기 창 시계는 엔진이 정한 시간(1:30:00)으로 나옴 — 공식 시간은 시험 전체 2시간(목록·회차 쪽에 그렇게 적혀 있음).
- 사이드바 공식 기관 주소는 이 환경에서 열어 보지 못함 → 검토 때 한 번 눌러 확인.
- 연봉별·시급별 금액 쪽 109쪽은 새 디자인 머리 띠가 없음(원래 쪽 모양이 달라서) — 꾸미려면 엔진이 그 머리 모양도 읽게 해야 함.
- 만든 스크립트: `/tmp/uk_work/`(build.sh, run_all.sh, mk_exam.py, render_uk.py, alt_uk.py, lang.py, cmp.py, shots.py, calc.py, ctx.py, solveshot.py).
