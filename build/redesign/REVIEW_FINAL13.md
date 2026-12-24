# 최종 검토 13 — 오스트리아(/at/)·아랍에미리트(/ae/)·필리핀(/ph/) + 홍콩 언어 연결 정리 (2026-12-24)

올리기(커밋·푸시)는 하지 않음. 검토 대상: `REPORT_at.md`·`REPORT_ae.md`·`REPORT_ph.md`·`build/REPORT_hk_hreflang.md`.

## 결론
**네 가지 모두 배포 가능.** 101단계 빌드 끝 코드 모두 0, 정답 대조 18개 나라 모두 끝 코드 0, 사이트맵에 검색 제외·보류·없는 쪽 0, 첫 화면 `/` 열림, 홍콩 언어 연결 0. 이번 검토에서 고친 것은 `ASSET_V` 한 줄뿐.

## 1. 빌드
- 배포 설정(`.github/workflows/pages.yml`)의 실행 단계 101개를 다시 뽑음(`/home/claude/rv13/gen.py` → `wf.sh`, 두 번째 유사도 단계 포함). 유사도 자료는 `origin/data-sim` 에서 새로 받음(`/home/claude/rv13/sim.json`) — 지난 검토 것과 바이트까지 같음(그래서 유사도 때문에 바뀐 쪽 없음). 보통 복사, `flock /tmp/rd_build.lock` 안에서.
- `/home/claude/_site_final13` — **101단계 모두 끝 코드 0**(`wf.log`). 나라별: "at 21쪽 꾸밈·분야 17·회차 0·새 주소 11", "ae 18·18·0·10", "ph 88·18·19·16". 홍콩 정리 단계: "hreflang hubs: 33", "hk hreflang cleanup: pages changed: 12".
- **`ASSET_V` 한 번만 올림**: 배포본 `20261224b` → `20261224c`(`build/redesign/rdlib.py`). `rd.js`(오스트리아 숫자·바이버 단추)·`rd-exam.js`(글쓰기 칸 줄 수)가 바뀌었기 때문.
- 비교를 마친 뒤 `_site_final12` 는 지웠음. `_site` 는 손대지 않음. 남은 복사본은 `_site_final13` 하나.

## 2. `build/new_pages.json`
- 빌드 앞 작업본 = 배포본과 바이트까지 같음. 빌드가 134묶음으로 다시 썼고(빌드가 스스로 넣는 90묶음, 지난 검토와 완전히 같음) → **배포본으로 되돌림**(바이트 비교 확인). 이번 묶음에 따로 더할 줄 없음.

## 3. 말 — 판정: 통과
새 디자인 쪽에서 원본(`_site`)에 없던 낱말을 모두 뽑아 금지 낱말로 거름(`/home/claude/rv13/tok_*.json`).
- **오스트리아**(`de-AT` 44쪽): 독일 본국 낱말·독일 법 문장·스위스 표기 0. 걸린 "Finanzamt" 는 "Finanzamt Österreich"(오스트리아 기관 이름)라 맞음. 별점 "War dieser Rechner hilfreich?", 최근 띠 "Zuletzt genutzt"(브라우저로 확인), 공유 왓츠앱·페이스북·X·"Link kopieren", 꼬리말 독일어, 숫자 "3.500"(새 `rd.js`), 날짜 "11. Dezember 2026"·"D-18". "das Pendlerpauschale"(중성)은 오스트리아 용법으로 맞음.
- **아랍에미리트**(`en-AE` 42쪽): 아랍 글자 0(쪽 전체 검사), 한글 0. 걸린 "Centre·Maths" 는 영국식 철자로 이 나라 영어에 맞음. 별점 "Was this tool helpful?", 최근 띠 "Recently used", 공유 왓츠앱·텔레그램·페이스북·X·"Copy link", 날짜 일/월(19/12).
- **필리핀**(`en-PH` 116쪽): 영국식 철자 0(colour·centre·programme·caesarean 등), 다른 나라 낱말 0. 걸린 "Social·Act" 는 "Social Security System"·"Republic Act" 라 맞음. 공유 페이스북·메신저·바이버·왓츠앱·X·링크 복사. **바이버 단추는 필리핀 114쪽에만**, 다른 나라 0.
- 세 나라 모두 그림 설명 글은 그 나라 말, `<html lang>` 은 각각 `de-AT`·`en-AE`·`en-PH` 만.

## 4. 시험 — 판정: 통과
- `check_solve.py` 를 나라 하나씩 18번(ph·at·ae + `ready.json` 의 au·br·jp·us·cl·de·se·tr·pl·in·it·uk·ca·co·pt) — **모두 끝 코드 0, "모두 일치"**. 앞 15개 나라는 최종 검토 12 와 결과 글이 똑같음. 필리핀 "자료 4개, 회차 22개, 글쓰기 19번 — 모두 일치". 끝의 브라우저 정리 경고는 결과와 무관(전과 같음). 기록 `/home/claude/rv13/cs_*.txt`.
- **필리핀 변호사 시험 — 대법원 공식 문제지를 이번에 따로 읽음(6개)**:
  - 2024 노동법: 머리글 "September 11, 2024 · 2:00–6:00 p.m.", 20문항 → 시험 파일(2024-09-11, 240분, 20) 일치.
  - 2023 민법: "September 20, 2023 (8:00 A.M.–12:00 P.M.)", 안내 문장 "4-hour … 20 essay-type questions worth five points each" → 일치.
  - 2023 소송법: "September 24, 2023 (2:00–6:00 P.M.)", 같은 안내, 20문항 → 일치.
  - 2022 노동법: "November 9, 2022 2:00–5:00 p.m.", "3-hour … 12 items, each worth 5 points" → 일치(180분).
  - 2022 민법 I: "November 16, 2022 8:00 a.m.–12:00 nn", "4-hour … 15 items" → 일치.
  - 2024 민법: 머리글 날짜가 정말 "September 8, 2024" 로 적혀 있어(정치법과 같은 날) 날짜를 비워 둔 처리가 맞음. 20문항.
  - 여섯 문제지 모두 답·모범답안 없음. 빌드 쪽의 바깥 링크는 대법원(`sc.judiciary.gov.ph`)과 글꼴뿐, 비공식 모범답안은 "unofficial, so we don't post them" 안내만 있고 링크·내용 0.
- **자리 표시 회차 3개**(`superseded_local`): `essay_parts` 빈 목록·정답 없음·파일 없음 → 생성기 `publishable()` 에서 거름. 빌드된 연도 자료(2024 6·2023 5·2022 8 과목)에 들어가지 않음. 배포 환경에는 `_add` 가 없어도 같은 결과(자리 표시는 그대로 비공개).
- **글쓰기 칸 줄 수 변경**: 다른 나라 시험 자료에 `lines` 열쇠 0(필리핀 3개 파일만). 미국 뉴욕 영어·호주 생물 글쓰기 창을 띄워 보니 "Answer sheet · 30 lines" 그대로. 브라질의 "linhas" 우선 규칙도 그대로.
- 오스트리아 시험 날짜: 법령 공보 BGBl. II Nr. 19/2025 원문을 다시 읽어 겨울 2027(11·12·13.01.2027)·본 회차 2027(05·10·11.05.2027) 모두 일치. 공개 회차 없음('준비 중'). 아랍에미리트 공개 회차 없음('준비 중').

## 5. 홍콩 언어 연결 — 판정: 통과(전부터 있던 문제는 9장)
- 사이트 전체 `hreflang="zh-HK"` **0**(전 34). `/hk/` 밖에서 `/hk/` 로 가는 링크·언어 연결·사이트맵 주소 **0**(전 41).
- `/hk/index.html`: 바뀐 것은 언어 연결 줄과 묶음 표시만. 검색 제외·대표 주소 `/tw/`·즉시 이동(새로고침·`location.replace("/tw/")`) 그대로.
- 나라 묶음: 첫 화면 + 33개 나라 첫 화면이 **똑같은 33줄**을 서로 가리킴(빠진 것은 홍콩 한 줄). x-default 는 전과 같음(대부분 `/`, dk·my·no·se·tr 은 원래대로 자기 주소).
- 언어 묶음(ar·hi·id·ko·ru·zh + `/en/iq/`): 7쪽 모두 같은 23줄, `zh-Hant` 만 `/hk/index.html` → `/tw/index.html`. x-default `/en/iq/index.html` 그대로. `/en/iq/` 의 「繁體中文」 단추도 `/tw/index.html`.
- 사이트 전체 언어 연결 점검(`/home/claude/rv13/hre.py`): 이동하는 쪽을 가리키는 연결 41 → **0**, 대표 주소가 다른 쪽을 가리키는 연결 71 → 30, 짝이 안 맞는 연결 483 → 473. 새로 생긴 문제 0.

## 6. 다른 나라 영향 (`_site_final12` 와 모든 파일 비교) — 판정: 통과
- 새 파일 216(at 22·ae 23·ph 30 쪽, 카드 그림 85, 앱 설치 파일 56). 지운 파일 0.
- 버전 글자만 바뀐 쪽 9,397.
- 그 밖에 바뀐 쪽: at 22·ae 19·ph 89(이번 묶음), 홍콩 정리 37쪽(나라 첫 화면 33 + 언어 첫 화면 + `/hk/`, 차이가 모두 `/hk/`·`/tw/` 언어 연결 줄뿐), 실시간 자료 32쪽(지진·오로라 쪽과 그 관련 목록, `ev/` 299, `geo/` 4), 공용 파일 6개(`rd.js`·`rd-exam.js`·`hl-rate.js`·검색 자료 at·ae·ph), 이미지 사이트맵. 설명 안 되는 차이 0.
- 기존 세 나라 쪽의 제목·설명·대표 주소·검색 제외·보류 표시: 바뀐 것은 보고서대로 오스트리아 노후 쪽 제목·설명("Rente"→"Pension")·빚 갚기 쪽 설명("Dispo"→"Kontoüberziehung")(둘 다 원래 검색 제외), 언어 표시 `en`→`en-AE`(정부 지원 안내)·`en`→`en-PH`(GWA), 세 나라 첫 화면의 홍콩 줄 빠짐뿐.
- `card_images.json`·`card_alt.json`: 배포본보다 85열쇠(at 25·ae 19·ph 41)만 더해짐, 기존 값 바뀐 것·지운 것 0.

## 7. 유사도·사이트맵 — 판정: 통과
- 첫 단계 보류 13,703(전과 같음), 두 번째 6,554. 세 나라 새 쪽(at 22·ae 23·ph 27 파일) **모두 검색 제외 + 보류 표시** — 측정 전이라 규칙대로.
- 사이트맵 3개(3,122·690·2,320 주소)에 검색 제외·보류·없는 쪽 0. 나라별 주소 목록 at·ae·ph 모두 전과 같음. 이미지 사이트맵 664 → 690(새 카드 그림). 첫 화면 `/` 검색 제외 아님·보류 아님.

## 8. 화면 — 판정: 통과
- 26쪽 × 390·1280 — 오스트리아 7(첫 화면·일 분야·실수령·공휴일·가족 보너스·시험 분야·공지), 아랍에미리트 7(첫 화면·급여 분야·퇴직금·부가세·지원 안내·시험 분야·질문), 필리핀 9(첫 화면·세금 분야·실수령·13th month 모음·학교 분야·변호사 시험 목록·2024 회차·**글쓰기 창 2022 노동법(3:00:00)·2024 정치법(4:00:00)**), 영향 확인 독일·싱가포르·미국 첫 화면: **화면보다 넓은 요소 0, 가로 스크롤 0, 잘린 글 0, 페이지 오류 0, 사이트 안 404 0**, h1 하나(글쓰기 창은 원래 없음).
- 사진 직접 봄(`/home/claude/rv13/m_at.png`·`m_ae.png`·`m_ph.png`, 원본 `/home/claude/redesign_shots/final13/`). 필리핀 글쓰기 창 "Answer sheet · 120 lines", "Open the official paper", 목록 2025·2026·2017~2021 "in preparation".

## 9. 남은 것 (막지 않음)
- 언어 묶음(7쪽)은 원래부터 나라 첫 화면(jp·at·be·arg 등)을 가리키는데 그 쪽들은 나라 묶음만 되가리켜 짝이 맞지 않고, 주소도 `…/index.html` 꼴이라 대표 주소(`…/`)와 다름. `zh-Hant → /tw/index.html` 도 같은 종류(전에는 이동하는 쪽을 가리켜 더 나빴음). 구글은 짝 없는 연결을 무시할 뿐이라 해는 없음 — 고치려면 언어 묶음 설계를 따로 정해야 함.
- 나라 묶음의 ae·au·in·ph 첫 화면은 원래부터 유사도 보류로 검색 제외(전과 같음). x-default 가 dk·my·no·se·tr 만 다른 것도 전부터.
- 최근 쓴 계산기 띠는 나라 구분 없이 기록을 보여 줌(여러 나라를 연 사람에게 다른 나라 이름이 섞임) — 엔진 원래 동작.
- 필리핀 2024 회차 소개의 "given 09/08/2024" 는 첫 과목 날짜(3일에 걸친 시험). 2024 민법 날짜 비움, 2023 형법·2025·2017~2021 공식 문제지 없음 → 공개 안 함.
- 오스트리아 중앙 졸업시험·아랍에미리트 EmSAT 은 공식 정답 대조 전이라 '준비 중'. 카드 그림 at 25·ae 19(쪽 수가 적어 30장 목표 못 채움).
- 사이드바 공식 기관 주소는 이 환경에서 열리지 않아 눌러 보지 못함. 별점 파일은 `?v=1` 고정이라 배포 뒤 잠깐 옛 글이 보일 수 있음.
- 한국에서 접속할 때만 뜨는 영어 띠 "In South Korea? …" 는 원래 동작.
- 새 쪽은 다음 유사도 측정 뒤 열림. 공개 뒤 구글 서치 콘솔 사이트맵 제출·색인 요청.

## 10. 올릴 파일
바뀐 것: `build/redesign/rdlib.py`, `build/redesign/assets/rd.js`, `build/redesign/assets/rd-exam.js`, `build/ux/hl-rate.js`, `build/patch_hreflang.py`, `build/redesign/card_images.json`, `build/redesign/card_alt.json`, `build/exams/ready.json`, `build/exams/ph/bar-exam.json`, `build/exams/ae/emsat.json`, `build/exams/at/medat.json`, `build/exams/at/zentralmatura-deutsch.json`, `build/exams/at/zentralmatura-englisch.json`, `build/exams/at/zentralmatura-mathematik-ahs.json`.
새 것: `build/redesign/data/{at,ae,ph}.json`, `build/redesign/data/_make_{at,ae,ph}.py`, `build/cards/scenes_{at,ae,ph}.py`, `build/cards/src/{at,ae,ph}-*.svg`(25·19·41), `overlay/assets/cards/{at,ae,ph}-*.webp`(25·19·41, 꼭 필요), `build/redesign/REPORT_{at,ae,ph}.md`, `build/REPORT_hk_hreflang.md`, 이 파일.
빼는 것: `__pycache__`(바뀐 `.pyc` 2개 포함), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`. `build/new_pages.json` 은 배포본과 같아 올릴 것 없음. `build/sim/similarity.py` 는 손대지 않음.

검토 스크립트·기록: `/home/claude/rv13/`(gen.py, wf.sh, run.sh, wf.log, sim.json, np_head.json, np_after_build.json, cmp.py, cmp.json, cls13.py, dif.py, hre.py, hre12.py, lang.py, tok_*.json, sm.py, shots13.py, shots_*.json, rec.py, ess.py, cs.sh, cs_*.txt, m_*.png).
