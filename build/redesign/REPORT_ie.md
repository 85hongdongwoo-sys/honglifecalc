# 아일랜드(/ie/) 새 디자인 적용 보고 (2026-12-23)

올리지 않았음(푸시·커밋 안 함). 확인용 빌드 `/home/claude/_site_ie` = 원본 `/home/claude/_site` 의 보통 복사본(링크 복사 아님) + 카드 그림(`overlay/assets/cards` 전부) + 별점 파일 + `app.js` 글 목록 한 줄 + 배포 설정과 같은 순서의 세 단계(새 디자인 → 검색 제외 쪽 광고 빼기 → 사이트맵 정리). 빌드는 `flock /tmp/rd_build.lock` 으로 한 번에 하나만 돌림. 스크립트 `/tmp/ie_work/build.sh`. 검사를 마친 뒤 지웠음. `_site`·`_site_final7`·`_site_g2` 는 읽기만 함.

## 1. 만든 것

### 나라 데이터 `build/redesign/data/ie.json`
- 만드는 스크립트 `build/redesign/data/_make_ie.py` — 뉴질랜드 파일을 틀로 읽어 아일랜드 영어로 바꿔 씀. 끝에서 멈추는 검사: 한글, 뉴질랜드 낱말(키위세이버·국세청 이름·부가세 약칭·자격청 등), 포르투갈어 틀 낱말, 달러 표시, 미국식 철자(색·좋아하는·가운데·조직·분석·상환표 등의 미국 철자, `math`, `license` 명사 등), 다른 나라 주소, 없는 페이지 주소.
- 언어 표시 `en-IE`, 숫자 `en-IE`(쉼표 천 단위, 첫 화면 예시 "€45,000"), 날짜 일/월("23/12").
- 화면 글자 모두 아일랜드 영어: 휴대폰 "mobile", 세무청 "Revenue", 사회보장 "social welfare", 출산 수당 "Maternity Benefit", 이자 원천세 "DIRT", 자동차세 "motor tax", 등기세 "stamp duty", 첫 주택 환급 "Help to Buy", 의사 "GP", 수학 "maths", 시험 채점 기준 "marking scheme", 철자 "centre" 등. 공유 문구도 미국식 "Check out" 대신 "Have a look at this calculator:".
- 주소: 분야 `/ie/category/<이름>.html`, 시험 `/ie/exams/…`, 풀기 창 `solve.html`, 글쓰기 창 `write.html`, 공지 `/ie/updates.html`, 질문 `/ie/faq.html`.
- `/ie/` 폴더의 22쪽(계산기·도구 21 + 정부 지원 안내 1)을 모두 직접 분야에 지정. 22쪽 모두 영어(`en-IE`, 안내 1쪽만 `en`)이고 내용도 아일랜드용(유로·아일랜드 기관)이라 **빼는 쪽 없음**(덴마크처럼 다른 언어 쪽이 섞여 있지 않음). 엔진이 `/ie/` 만 읽으므로 다른 나라 계산기 0개 — 기존 아일랜드 첫 화면에 있던 영어 모음(`/en/…`) 링크 수백 개도 새 분야에는 안 들어감.
- 나라 전용 분야(분야 줄 9개): 급여·근로(실수령·최저임금·법정 해고 수당 3), 세금·부가세(1), 사회보장·수당(출산 수당·지원 안내 2), 저축·연금(3), 집·부동산(등기세·첫 주택 환급·살까 빌릴까 3), 빚·가계부(4), 자동차·연료(자동차세·연료비 2), 생활 도구(환율·2027 공휴일·오로라 3), 시험. 계산기 없는 '사업' 분야는 줄에서 빼고 전체 메뉴에만(영어 모음 연결, 검색 제외).
- 공용 9개(사이드바 12칸): 투자(복리 1) + 계산기 없는 8개는 영어 모음 연결(지어낸 계산기 없음).
- 카드·목록 이름은 짧게, '계산기' 낱말 없이: "Take-home pay 2026 (tax, USC, PRSI)", "VAT: add or remove", "Stamp duty 2026", "Motor tax 2026", "Euro exchange rates", "Northern Lights tonight", "Loan repayment schedule" 등.
- 상환표 카드 설명은 원래 페이지 설명의 미국 철자를 그대로 쓰고 있어 그 1쪽만 데이터(`cards`)로 아일랜드 철자 설명을 줌. 원래 페이지의 제목·설명 자체는 건드리지 않음(검색 노출 값 유지).
- 숫자 옆 단수·복수: `cat_n_forms`·`cnt_calcs_forms` 로 "1 calculator / 3 calculators".
- 공유 단추 순서: 왓츠앱 → 페이스북 → X → 링크 복사(지시대로, 화면에서 확인).
- 안내 문구: 세무·법률·재무(급여·세금·수당·집·저축·투자·빚 분야 — 세무청·사회보장부·시민 정보 사이트에 확인), 의료(건강·임신 분야 — 의사·조산사·약사).
- 시즌 4개(12~2월 1월 1일 새 세금 연도 / 3~5월 집 사기 / 6~8월 여름휴가·여행 / 9~11월 가을 가계 점검), 주제 탭 5개, 다음 단계 묶음 8개. 이번 주 소개 띠는 공개 시험이 없어 뺌.
- 사이드바 공식 기관 바로가기: 지시대로 **첫 화면 주소만** — 세무청 `revenue.ie`, 정부 `gov.ie`, 시민 정보 `citizensinformation.ie`, 중앙은행 `centralbank.ie`, 통계청 `cso.ie`, 시험위원회 `examinations.ie`, 보건청 `hse.ie`(건강·임신 분야). 이 환경에서는 접속이 막혀 직접 열어 보지 못함.
- 방문자 수·뉴스·다가오는 시험 날짜: 자료가 없어 숨김(지어낸 숫자 없음).

### 시험 분야
- **공식 자료 확인 결과**: 이 작업 환경에서 `examinations.ie` 접속이 막혀 있음(대리 서버 403, 웹 가져오기도 허용 목록 밖으로 거절). 검색으로도 시험위원회 자료실·이용 조건 원문을 찾지 못함. 그래서 시험지·채점 기준을 한 장도 열어 대조하지 못했고 재게시 허락도 확인하지 못함.
- 게다가 졸업 시험·중등 시험은 거의 모두 서술형이고 공식 채점 기준은 부분 점수 기준이라, 정확히 채점할 수 있는 회차를 고르려면 원문 확인이 꼭 필요함 → **공개 회차 0**, `ready.json` 에 올리지 않음. 시험 첫 화면은 덴마크·벨기에처럼 '준비 중' 형태.
- `build/exams/ie/` 에 회차 없는 자료 2개를 새로 둠(공식 첫 화면 주소만, 연결만, 메모에 막힌 이유와 할 일): `leaving-certificate-sec.json`(졸업 시험), `junior-cycle-sec.json`(중등 시험). 기존 `leaving-cert-cao-points.json` 은 시험 이름 글자만 바꿈(점수표·대조 날짜 그대로).
- **추가 요청 반영(사람들이 실제로 찾는 짧은 이름·약칭)**: 시험 첫 화면 제목 "Leaving Cert (LC) & Junior Cert (JC) past papers, marking schemes | Hong Life Calculators", 큰 제목 "Leaving Cert (LC) & Junior Cert (JC) past papers and marking schemes", 첫 문단에 정식 이름과 약칭 모두("Leaving Certificate (Leaving Cert, LC) and Junior Cycle (Junior Cert, JC) … State Examinations Commission (SEC) — Higher Level (HL), Ordinary Level (OL) and Common Level papers — plus CAO points"). 목록·사이드바 이름: "Leaving Cert (LC)", "Junior Cycle (Junior Cert, JC)", "CAO points (Leaving Cert)", 기관 "State Examinations Commission (SEC)". 검색 칸 "Search: LC, JC, CAO…". 시험별 목록 설명 틀에도 상·하 수준 약칭을 넣음("Higher Level (HL) and Ordinary Level (OL) where the subject has them" — 중등 시험은 공통 수준 과목이 많아 '있는 과목만'으로 씀). 회차 쪽은 지금 없지만 틀이 시험 이름(약칭 포함)을 그대로 씀. 제목은 짧게 유지.
- 분류 줄 2개(국가 시험 / 대학 입학), 탭 3개. 시험 관련 아일랜드 계산기가 없어 바로가기·계산기 카드 없음, 풀기 창 '점수 계산' 단추 숨김.
- 풀기·글쓰기 창 글자 아일랜드 영어("marking scheme", 글쓰기 창 자기 채점 "Give yourself marks for each part…", 합계 "Estimated marks").
- 정답 대조: `python3 build/exams/check_solve.py /home/claude/_site_ie ie` → **끝 코드 0**, "자료 1개, 회차 3개, 문항 43개, 풀기 시험 48번(시간 끝 2·외국어 바꾸기 2), 글쓰기 0번 — 모두 일치"(공개 회차가 없어 합성 문항 자체 시험만). 끝난 뒤 브라우저 닫기 경고는 결과와 무관(다른 나라와 같음).

### 카드 그림
- `build/cards/scenes_ie.py` 새로 만듦(같은 생성기·규칙: 글자·숫자·얼굴 없음, 남보라·보라, 갈색·초록 없음, 장면마다 다름). 아일랜드 소품(이 파일 안에만, 라벤더·보라·남색으로만): 완만한 언덕 줄, 하프(국가 문장), 둥근 탑, 반원 채광창 조지 양식 문, 켈트 매듭, 바다 절벽, 오로라 띠, 둥근 자동차세 표지.
- 25장 = `/ie/` 22쪽 전부 + 시험 3개. 모두 6~24KB(40KB 미만). **30장 목표에는 못 미침** — 아일랜드 폴더 페이지가 22쪽뿐이라 그 이상은 지어낼 수밖에 없어서. 페이지가 늘면 같은 파일에 더하면 됨.
- 모음 사진 `/home/claude/redesign_shots/cards_sheet_ie.png` 직접 봄. 고친 것: 수당 그림의 하프가 서류와 겹쳐 안 보이던 것(옆으로 따로), 복리 그림의 매듭이 너무 작던 것(키움).
- `card_images.json`·`card_alt.json`: 쓰기 직전에 다시 읽어 아일랜드 열쇠 25개만 더함(다른 열쇠 바뀐 것 0 검사). 설명 글 25개 모두 아일랜드 영어(장바구니 수레 "shopping trolley", 유모차 "pram", 접이 의자 "deckchair", 계산대 "till", 학사모 "mortarboard", "centre"), 그림과 하나씩 대조함. 스크립트 `/tmp/ie_work/render_ie.py`, `/tmp/ie_work/alt_ie.py`.

## 2. 공용 엔진
- **고치지 않음**(`rdlib.py`, `patch_redesign.py`, `rd*.js|css`, `hl-rate.js`, `app.js`, `gen_exams.py`, `check_solve.py`). 영어 쪽 별점 칸·최근 쓴 계산기 띠는 원래 영어 문구("Was this tool helpful?", "Recently used")가 아일랜드 영어로도 맞아 손대지 않음. 다른 담당이 넣은 데이터 키(`cat_dir`, `exam_dir`, `notices_slug`, `faq_slug`, `cards`, `label_names`, `cat_n_forms`, `exam.names`·`orgs`·`tabs_all`·`result_link`·`t_*`)만 씀.

## 3. 확인 (`/home/claude/_site_ie`, 지우기 전)
- 빌드: 세 단계 오류 없음. 아일랜드 꾸민 쪽 22 + 첫 화면, 분야 18 + 시험 첫 화면, 풀기·글쓰기 창, 공지·질문.
- 휴대폰 390 · 컴퓨터 1280, 17쪽(첫 화면, 분야 4개(급여·집·생활 도구 + 빈 분야 건강), 계산기·도구 7개(실수령·부가세·등기세·자동차세·지원 안내·오로라·환율), 시험 첫 화면, 풀기 창, 글쓰기 창, 공지, 질문): 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 잘린 글 0, 제목 하나(풀기·글쓰기 창은 다른 나라처럼 제목 없음·검색 제외). 사진 `/home/claude/redesign_shots/ie/`, 직접 봄.
- 언어: 새 디자인 아일랜드 쪽 전체의 보이는 글·속성 글에서 원본에 없던 한글 0, 미국식 철자·뉴질랜드 낱말 0(위 상환표 카드 설명 고친 뒤).
- 계산: 12개(실수령·부가세·등기세·자동차세·해고 수당·최저임금·출산 수당·첫 주택 환급·저축 목표·빚 갚기·복리·연료비) — 기본값·바꾼 값 모두 원본 유로 금액이 새 쪽에 빠짐없이 있음.
- 검색 노출: 기존 아일랜드 23쪽(첫 화면 포함) — 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·공유 미리보기·구조화 데이터·h1·언어 표시 바뀐 것 0.
- 내부 링크: 아일랜드 새 디자인 쪽 링크 4,135개 — 깨진 것 0. 다른 나라 폴더로 가는 것은 원래 공용 스타일 파일(`/de/de.css`), 카테고리 앱 파일(`/app/…`), 나라 목록 단추뿐.
- 다른 나라: 아일랜드·동시 작업 중인 싱가포르·아랍·아르헨티나 폴더를 빼고 `_site_final7` 과 전체 파일 비교 → 다른 것은 바탕 차이뿐(미국·뉴질랜드·나이지리아·남아공 새 쪽 128쪽의 유사도 보류 한 줄과 루트 첫 화면 — 최종 검토 7의 고침이 `_site` 바탕에 아직 없어서, 지진 자료 시각 쪽, 다른 담당이 고친 공용 파일). 아일랜드 일로 바뀐 다른 나라 파일 0.

## 4. 남은 것
- **검색 제외 상태**: 아일랜드 첫 화면이 유사도 보류(검색 제외) 상태라 새 분야·공지·질문·시험 첫 화면 11쪽도 그 머리를 물려받아 검색 제외이고 사이트맵에 안 들어감. 유사도 5% 규칙에 맞춰 측정 전까지 그대로 둠(유사도 단계 손대지 않음). 기존 쪽 중 검색에 열린 5쪽(빚 갚기·저축 목표·지원 안내·환율·2027 공휴일)은 그대로 열림.
- 시험: `examinations.ie` 접속이 허용되면 과목·연도별(2017–2026) 공식 시험지·채점 기준 주소를 넣고, 정확히 채점할 수 있는 부분만 풀기 창(서술 부분은 글쓰기 창 + 공식 채점 기준)으로, 대조 날짜를 넣은 뒤 `ready.json` 에 올리고 `check_solve.py` 다시. 재게시 허락이 확인되기 전에는 연결만.
- 대학 입학 점수(CAO) 계산기를 만들면 `exam.links`·`exam.result_link` 에 넣으면 됨(점수표 자료는 이미 있음, '최고 6과목' 규칙 공식 출처는 미확인).
- 사이드바 공식 기관 주소는 열어 보지 못함 → 검토 때 한 번 눌러 확인.
- 카드 그림 25장(30장 미만) — 위 이유.
- 휴대폰 카드에서 그림 양옆이 조금 잘리는 것은 다른 나라와 같은 디자인 동작.

## 5. 올릴 파일
- 새 파일: `build/redesign/data/ie.json`, `build/redesign/data/_make_ie.py`, `build/cards/scenes_ie.py`, `build/cards/src/ie-*.svg`(25), `overlay/assets/cards/ie-*.webp`(25, **꼭 필요**), `build/exams/ie/leaving-certificate-sec.json`, `build/exams/ie/junior-cycle-sec.json`, 이 보고서.
- 바뀐 파일: `build/redesign/card_images.json`·`build/redesign/card_alt.json`(아일랜드 열쇠 25개 추가), `build/exams/ie/leaving-cert-cao-points.json`(시험 이름 글자만).
