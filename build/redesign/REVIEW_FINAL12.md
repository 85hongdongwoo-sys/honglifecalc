# 최종 검토 12 — 호주(/au/)·스웨덴(/se/)·스위스(/ch/) (2026-12-24)

올리기(커밋·푸시)는 하지 않음. 검토 대상: `REPORT_au.md`·`REPORT_se.md`·`REPORT_ch.md`. 홍콩(/hk/)은 이번 묶음이 아니라 손대지 않음(작업본에 홍콩 파일 없음, 빌드에도 홍콩 데이터 없음).

## 결론
**세 나라 모두 배포 가능.** 101단계 빌드 끝 코드 모두 0, 정답 대조 16개 나라 모두 끝 코드 0, 공식 정답 다시 대조 모두 일치, 사이트맵에 검색 제외·보류 쪽 0, 첫 화면 `/` 열림. 이번 검토에서 고친 것 2개(2장).

## 1. 빌드
- 배포 설정(`.github/workflows/pages.yml`)의 실행 단계 101개를 다시 뽑음(`/home/claude/rv12/gen.py` → `wf.sh`, 두 번째 유사도 단계 포함). 유사도 자료는 `origin/data-sim` 에서 새로 받음(`/home/claude/rv12/sim.json`) — **지난 검토 것과 다름**(측정 쪽 14,488 → 15,514, 지난 묶음 새 쪽이 측정됨). 보통 복사, `flock /tmp/rd_build.lock` 안에서.
- `/home/claude/_site_final12` — **101단계 모두 끝 코드 0**(`wf.log`). 비교를 마친 뒤 `_site_final11` 은 지웠음, `_site` 는 손대지 않음.
- 나라별: "au 117쪽 꾸밈·분야 18·시험 회차 39·새 주소 58", "se 268·17·1·20", "ch 21·17·0·11".
- **`ASSET_V` 한 번만 올림**: 배포본 `20261224a` → `20261224b`. 담당 셋은 올리지 않았음.

## 2. 이번에 고친 것 (가장 작게)
1. `build/redesign/rdlib.py` — `ASSET_V = '20261224b'`.
2. `overlay/assets/app.js` 스위스 한 줄: 아이폰 '홈 화면에 추가' 안내 글이 독일식 따옴표 „Zum Home-Bildschirm“ 로 나오던 것 → 스위스식 «Zum Home-Bildschirm» (`de-ch` 일 때만, 담당이 넣은 닫기 단추 줄에 더함). 문법 검사 통과, 빌드 결과 파일에도 같은 것을 넣어 확인. 다른 언어 영향 없음.

## 3. `build/new_pages.json`
- 빌드 앞 작업본 = 배포본(44줄)과 바이트까지 같음. 빌드가 134줄로 다시 썼고(환율·공휴일·지진·오로라 등 빌드가 스스로 넣는 90줄, 지난 검토와 주소 묶음 완전히 같음) → **배포본으로 되돌림**(바이트 비교 확인). 이번 묶음은 따로 등록할 새 도구가 없어 더할 줄 없음.

## 4. 시험 정답 (공식 자료를 이번에 따로 읽음)
- **호주 퀸즐랜드 교육과정 기관 채점 안내**(웹 읽기 도구로 공식 PDF 직접): 화학 2020·2021·2025, 물리 2020·2022·2024, 수학(Methods) 2020·2022·2024(각 1부·2부)·2025 2부 — **10회차 17묶음 모두 시험 파일과 하나도 빠짐없이 일치**. Methods 2022 2부 3번은 공식 안내에 "정답을 C 로 고침" 문구가 있고 저장 정답도 C.
- **정답 없는 회차 숨김 확인**: 2023년(6과목)·General Maths 2021 은 `essay_parts` 를 빈 목록으로, 원래 내용은 `essay_parts_hold_local`(엔진이 읽지 않는 열쇠)로 옮김 → `publishable()` 이 정답 없음으로 거름. 빌드에 2023 회차 쪽·자료 파일 0, 목록에 "in preparation" 으로 나옴(눈으로 확인). Specialist 2023 은 원래부터 서술 정보가 비어 같은 결과.
- **스웨덴 대학 입학 적성시험 2020 가을 공식 정답표**: provpass 2·3·4·5 **160문항 전부** 공식 PDF 를 다시 읽어 대조 → 모두 일치. provpass 1 은 공식 정답표에 "시험용, 채점 안 함" 표시 — 시험 파일과 같음.
- 재게시: 스웨덴 `link`(공식 주소 연결만, 빌드에 PDF 0), 호주 `rehost` 이지만 우리 서버에 PDF 없음(공식 주소 연결), 스위스는 공개 회차 없음(`ready.json` 에 없음, '준비 중'). 시험 쪽에 한글·내부 메모 0.
- `check_solve.py` 를 나라 하나씩 16번(au·se·ch + br·jp·us·cl·de·tr·pl·in·it·uk·ca·co·pt) — **모두 끝 코드 0, "모두 일치"**. 앞 13개 나라는 최종 검토 11 과 결과 글이 똑같음. 스위스 끝의 브라우저 정리 경고는 결과와 무관(다른 나라와 같음). 기록 `/home/claude/rv12/cs_*.txt`.

## 5. 다른 나라 영향 (`_site_final11` 과 모든 파일 비교, 지우기 전)
- 버전 글자만 바뀐 쪽 5,412. 그 밖에 바뀐 쪽은 모두 **새 유사도 측정 자료 때문**: 측정 결과가 바뀐 쪽(보류 새로 걸림 13·풀림 91 등)의 검색 제외 표시·광고 끄기·관련 목록·인기 순위 숫자·분야 칸 수, 그리고 실시간 자료(지진 지도 시각, 환율). 무작위로 연 쪽(아랍·오스트리아·아르헨티나·독일·스페인·일본·영국·캐나다)의 차이가 모두 이 종류였음.
- 새로 보류된 기존 쪽 13개(일본 4·포르투갈 3·아르헨티나·오스트리아·캐나다·멕시코·말레이시아·오류 신고 쪽)는 하나하나 새 측정 자료에서 '유지 → 제외'로 바뀐 쪽 — 이번 묶음 코드와 무관.
- 공용 엔진 변경 확인: `date_iso`·`cad_trim` 열쇠는 스웨덴 데이터에만, `notices_date_local`·날짜 틀 `{y}` 는 스위스 데이터에만 있음. 다른 나라 시험 회차 166쪽의 회차 묶음 제목 글자와 공지·사이드바 날짜 꼴 **바뀐 것 0**. 별점 파일의 스웨덴·스위스 조건은 주소가 `/se/`·`/ch/` 일 때만, `app.js` 는 `sv`·`de-ch` 일 때만.
- `card_images.json`·`card_alt.json`: 배포본보다 140열쇠(호주 67·스웨덴 51·스위스 22)만 더해짐, 기존 값 바뀐 것 0.

## 6. 유사도·사이트맵
- 첫 단계 보류 13,553 → 13,703, 두 번째 6,268 → 6,482. 세 나라 새 쪽(분야·시험·공지·질문·풀기 창 등, 호주 68·스웨덴 24·스위스 22 파일)은 모두 측정 전 보류 — 규칙대로.
- 기존 세 나라 쪽(호주 194·스웨덴 635·스위스 22): 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시 바뀐 것 0(스위스 빚 갚기 쪽 설명의 독일 낱말 고침 1개만 — 원래 검색 제외 쪽).
- 사이트맵 3개(3,122·664·2,320 주소)에 검색 제외·보류·없는 쪽 0. 나라별 주소 수 호주 44·스웨덴 12·스위스 12 — 전과 같음. 첫 화면 `/` 검색 제외 아님·보류 아님.

## 7. 말
새 디자인 쪽에서 원본에 없던 낱말을 모두 뽑아 금지 낱말로 거름(`/home/claude/rv12/tok_*.json`).
- **호주**(`en-AU` 262쪽): 미국식 철자·미국 낱말 0, 영국 전용·캐나다·뉴질랜드 낱말 0. 걸린 것은 모두 정상 — "Organization"(구조화 데이터 형식 이름), "Canada"(꼬리말 나라 목록), "euros"·"pounds"(환율·단위 설명), "ACT"(수도 준주), "percent"(주소 안). 별점 "Was this tool helpful?", 최근 띠 "Recently used", 공유 "Copy link", 꼬리말·안내 문구 호주 영어.
- **스웨덴**(`sv`·`sv-SE` 643쪽, 영어 16쪽은 원래대로 빠짐): 덴마크·노르웨이 글자·낱말 0, 영어 화면 낱말 0(걸린 "og" 는 공유 미리보기 그림 주소, "exam"·"about" 은 구조화 데이터). 별점 "Var verktyget till hjälp?", 최근 띠 "Senast använda", 공유 "Kopiera länk", 꼬리말 스웨덴어. 언어 표시를 `en-SE`→`sv` 로 바꾼 3쪽(환율·오로라·공휴일)은 원래부터 다른 언어 연결이 없고, 다른 쪽·사이트맵에서도 이 3쪽을 다른 언어 짝으로 가리키는 곳 0 → 짝이 깨질 것 없음(전후 연결 태그 같음).
- **스위스**(`de-CH` 44쪽): 화면 글·속성 글에서 `ß` 0, 독일식 따옴표 0(쪽 안), 독일 법 문장 0(세금 공제·월세 등 독일 낱말 검색 0). 남은 "Mehrwertsteuer·Rente·EUR" 은 스위스에서도 쓰는 말·환율 설명. 별점 "War dieser Rechner hilfreich?", 공유 "Link kopieren", 닫기 "Schliessen". 화면 위 앱 안내 글의 따옴표는 2장에서 고침.
- 한글: 세 나라 새 디자인 쪽과 시험 쪽에 0.

## 8. 화면
- 31쪽 × 390·1280 — 호주 12(첫 화면·세금 분야·실수령·인지세·퇴직연금·입학 점수 분야·화학 목록·Methods 2022 2부 회차·풀기 창 2개(물리 2024, Methods 2025 1부)·글쓰기 창), 스웨덴 10(첫 화면·세금 분야·실수령·환율·오로라·공휴일·시험 분야·시험 목록·2020 가을 회차·답안지 창), 스위스 8(첫 화면·일 분야·실수령·3a·출산 수당·저축 목표·시험 분야·공지), 영향 확인 독일·덴마크·일본 첫 화면: **화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0**, h1 하나(풀기·글쓰기 창은 원래 없음).
- 사진 직접 봄(`/home/claude/rv12/m_au.png`·`m_se.png`·`m_ch.png`, 원본 `/home/claude/redesign_shots/final12/`). 호주 풀기 창 "0 / 20", 스웨덴 답안지 "0 / 40 · 54:58", 스위스 시험 분야 '준비 중' 카드 정상.

## 9. 남은 것 (막지 않음)
- 호주 첫 화면 h1 "Australia Calculators 2026-27"·계산기 쪽 제목의 "Calculator" 는 원래 검색 노출 값을 유지한 것(엔진 동작, 다른 영어권과 같음).
- 호주 글쓰기 창 시계 1:30:00 은 엔진 기본값(공식 시간 미확인, 영국과 같음). 호주 2023 회차·General Maths 2021·HSC, 스웨덴 2020 가을 밖 회차, 스위스 의대 적성시험은 공식 정답 대조 전이라 '준비 중'.
- 스위스 카드 그림 22장(쪽이 22개뿐이라 30장 목표 못 채움).
- 옛 머리 띠 스크립트(`build/patch_topbar.py`)의 독일어 즐겨찾기 안내에 „“ 따옴표·`du` 말투가 있으나 새 디자인 쪽에서는 보이지 않음(화면 글에서 확인) — 손대지 않음.
- 별점 파일은 주소 뒤 버전이 `?v=1` 고정이라 배포 뒤 캐시가 풀릴 때까지 잠깐 옛 글이 보일 수 있음(지난 묶음들과 같음).
- 사이드바 공식 기관 주소는 이 환경에서 열리지 않아 눌러 보지 못함.
- 새 쪽은 다음 유사도 측정 뒤 열림. 공개 뒤 구글 서치 콘솔 사이트맵 제출·색인 요청.

## 10. 올릴 파일
바뀐 것: `build/redesign/rdlib.py`, `build/redesign/patch_redesign.py`, `build/pages/gen_exams.py`, `build/ux/hl-rate.js`, `overlay/assets/app.js`, `build/redesign/card_images.json`, `build/redesign/card_alt.json`, `build/exams/ready.json`, `build/exams/au/qce-biology.json`, `build/exams/au/qce-chemistry.json`, `build/exams/au/qce-general-mathematics.json`, `build/exams/au/qce-mathematical-methods.json`, `build/exams/au/qce-physics.json`, `build/exams/se/hogskoleprovet.json`, `build/exams/ch/ems.json`.
새 것: `build/redesign/data/{au,se,ch}.json`, `build/redesign/data/_make_{au,se,ch}.py`, `build/cards/scenes_{au,se,ch}.py`, `build/cards/src/{au,se,ch}-*.svg`(67·51·22), `overlay/assets/cards/{au,se,ch}-*.webp`(67·51·22, 꼭 필요), `build/redesign/REPORT_{au,se,ch}.md`, 이 파일.
빼는 것: `__pycache__`(바뀐 `.pyc` 2개 포함), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`. `build/new_pages.json` 은 배포본과 같아 올릴 것 없음. `build/sim/similarity.py` 는 손대지 않음.

검토 스크립트·기록: `/home/claude/rv12/`(gen.py, wf.sh, run.sh, wf.log, sim.json, np_head.json, np_after_build.json, cmp.py, cmp.json, held.py, held.json, cls2.py, resid.json, sm.py, lang.py, tok_*.json, shots.py, shots_*.json, cs.sh, cs_*.txt, m_*.png).
