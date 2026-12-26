# 새 디자인 최종 검토 — 브라질·미국·일본·독일 함께 배포 (2026-12-23)

## 결론
| 나라 | 판정 |
|---|---|
| 브라질 (/br/) | 배포 가능 |
| 미국 (/ , /us/) | 배포 가능 |
| 일본 (/jp/) | 배포 가능 |
| 독일 (/de/) | 배포 가능 |

보류할 나라 없음. 아래 "고친 것" 7가지를 고친 뒤 새로 만들고 다시 검사함. 모든 검사 통과.

## 1. 새로 만들기
- `/home/claude/_site` 를 `/home/claude/_site_final` 로 새로 복사한 뒤, 배포 설정(`.github/workflows/pages.yml`)에서 `patch_root_us.py` 다음 단계를 순서대로 실행:
  1. `build/redesign/patch_redesign.py` — br 374쪽·분야 18·회차 64·새 주소 64 / de 559·18·12·29 / jp 642·18·26·45 / us 637·18·34·52
  2. `build/patch_ads_noindex.py` — 검색 제외 쪽 광고 20곳 뺌
  3. `build/patch_sitemap_clean.py` — 사이트맵 정리 554줄(원래 하는 일, 네 나라 기존 주소는 하나도 안 빠짐)
- 세 단계 모두 오류 없이 끝남. 파일 열기 추적(strace)으로 확인: 저장소와 `_site_final` 밖의 `/home/claude`·`/tmp` 를 읽는 곳 없음.
- 실제 배포 서버와 똑같이 하려고, 앞 단계에서 들어가는 두 가지를 같이 넣고 검사함: `overlay/assets/cards/`(카드 그림, 새 그림 114장 포함), `build/ux/hl-rate.js`(별점 글 독일어·일본어).
- 화면 파일 버전 `ASSET_V` 가 지난 배포(b12a962)와 같은 `20261223c` 였음 → `20261223d` 로 한 번 올림. 새 페이지에 `?v=20261223d` 로 들어간 것 확인.

## 2. 정답 대조
- `python3 build/exams/check_solve.py /home/claude/_site_final` → 종료 코드 0.
- 자료 117개, 회차 268개, 문항 19,061개, 풀기 시험 1,021번(시간 끝 62번, 외국어 바꾸기 46번), 글쓰기 37번 — 모두 일치.

## 3. 화면 (휴대폰 390 · 컴퓨터 1280, 나라마다 14~15쪽, 모두 116장)
- 본 쪽: 나라 첫 화면(미국은 /), 분야 2개, 계산기 4개, 시험 첫 화면, 시험 목록, 회차 2개, 풀기 창, 글쓰기 창(브라질·미국만 있음), 공지, 질문.
- 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 칸 밖으로 넘친 글자 0(고친 뒤). 머리글은 위에 붙어 있고 내용을 가리지 않음. 계산기·목록 쪽 제목 하나씩(풀기·글쓰기 창은 검색 제외 창이라 제목 없음).
- 공유 단추: 계산기 쪽 14개, 그 밖의 쪽 2개 있음(풀기·글쓰기 창은 원래 없음).
- 사이드바 12칸: 흰 바탕 + 그림 12개(남색 아님). 색은 남보라·보라 계열.
- 언어: 실제 주소(honglifecalc.com)로 띄워 확인 — 미국·일본·독일에 한국어·포르투갈어 새로 섞인 것 없음. 별점 칸도 각 나라 말로 나옴.
- 계산 결과: 계산기 16개를 원본(`_site`)과 새 빌드에서 같은 입력으로 바꿔 비교 — 결과 숫자 모두 같음(13º 퇴직 정산 4110 입력, 대출 20550 입력 등 직접 확인).
- 사진: `/home/claude/redesign_shots/final/` (전체 사진), 윗부분 자른 사진은 `/home/claude/redesign_shots/final/view/`.
- 원래부터 있던 것(이번 디자인 때문 아님, 그대로 둠): 미국 쪽 꼬리말의 '홍라이프 (Korean)' 링크, 계산기 본문 안 별 그림의 금색·결과 강조 초록색 몇 곳, 방문자 위치에 따라 뜨는 나라 안내 띠.

## 4. 검색 노출
- 기존 쪽 2,219개(br 376, de 561, jp 644, us 638, 이동 안내 쪽 1,152개는 따로 확인): 제목·설명·대표 주소·다른 언어 연결·h1·검색 제외 표시·구조화 데이터 바뀐 것 0.
- 새 쪽 210개: 구조화 데이터 문법 오류 0, 검색에 내보낼 쪽 190개 모두 사이트맵에 있음, 대표 주소 맞음, 검색 제외 20개(풀기·글쓰기 창, 빈 분야)는 사이트맵에 없음.
- 네 나라 내부 링크 406,128개 확인 — 깨진 링크 0(나온 2개는 원래 있던 자바스크립트 글자 틀이라 실제 링크 아님).

## 5. 다른 나라
- 다른 나라 쪽 40개 무작위 비교(ar·au·ca·dk·en·es·fr·hi·id·in·it·ko·my·nl·no·ph·pl·ru·tr·tw·uk·vn·zh) → 40개 모두 똑같음.
- 네 나라 밖 전체 비교: 바뀐 파일은 사이트맵 3개, 첫 화면 `index.html`(미국 첫 화면, 의도함), `assets/hl-rate.js`, 네 나라 검색 목록 4개뿐. 새 폴더는 `assets/cards`, `assets/rd`, `app/m`(분야 앱)뿐.

## 6. 고친 것 (모두 최소 변경)
1. `build/redesign/rdlib.py` — `ASSET_V` `20261223c` → `20261223d`.
2. `build/pages/gen_exams.py` `fmt_date` — 일본 날짜를 연/월/일로(사이드바 '日付' 등 688쪽에 `02/07/2026` 미국식으로 나오던 것 → `2026/02/07`).
3. `build/pages/gen_exams.py` 정답표 — 독일 Heilpraktiker 정답 원문 `2of:ADE`, `B+1of:ACDE` 가 그대로 보이던 것 → `2 aus ADE`, `B + 1 aus ACDE` (나라 말: de aus / ja から…つ / pt de / en of, 데이터 `exam.k_nof` 로 바꿀 수 있음). `build/exams/check_solve.py` 도 이 표시를 맞는 것으로 보게 함.
4. `build/pages/gen_exams.py` — 정답이 없는 회차(미국 Regents Algebra I 2026 August)에 ▶ 풀기 단추가 있어 눌러도 채점이 안 되던 것 → ▶ 단추 빼고 ✎ 글쓰기만 남김.
5. `build/redesign/assets/rd.css` — 회차 정답표 칸 글자('Lsg. alle richtig' 등)가 칸 밖으로 나가던 것 → 줄바꿈; 시험 카드의 긴 독일어 낱말(Heilpraktikerprüfung)이 테두리에 닿던 것 → 낱말 나눔.
6. 시험 자료 글(화면·구조화 데이터 FAQ에 그대로 나가던 내부 메모):
   - `build/exams/br/cnu.json`, `build/exams/br/encceja.json` — 한국어 설명 → 포르투갈어; `br/oab-1-fase.json`, `br/cnu.json` 출처 줄의 한국어('라이선스 표기 없음…') → 포르투갈어.
   - `build/exams/us/ny-regents-algebra-1.json` — "In 'key', '*' marks … essay_parts" 문장 삭제.
   - `build/exams/us/texas-staar-algebra-1.json` — "'*' in the key … key_variants" → 일반 설명 문장.
   - `build/exams/jp/takken.json` — 출처 줄 '著作権の扱い未確認 —' 삭제.
7. (빌드 결과) `/home/claude/_site_final` — 위 고침으로 새로 만든 최종 빌드.

## 7. 확인 못 한 것
- 공식 시험지 사이트(inep.gov.br, cbp.gov, mhlw.go.jp, nysedregents.org)는 여기서 접속이 막혀 풀기 창 안의 시험지 표시는 못 봄(링크 주소만 확인).
- Regents 2026 August 시험지 주소가 실제로 열리는지는 확인 못 함.
- `hl-rate.js?v=1` 버전 글자는 그대로(바꾸면 다른 나라 쪽까지 모두 바뀜). GitHub Pages 캐시가 10분이라 문제 없음.

## 8. 올려야 할 파일 (저장소 /home/claude/honglifecalc)
수정:
- `build/pages/gen_exams.py`
- `build/redesign/rdlib.py`, `build/redesign/patch_redesign.py`, `build/redesign/card_images.json`, `build/redesign/DATA_SPEC.md`
- `build/redesign/assets/rd.css`, `build/redesign/assets/rd.js`, `build/redesign/assets/rd-exam.css`, `build/redesign/assets/rd-exam.js`
- `build/ux/hl-rate.js`
- `build/exams/ready.json`
- `build/exams/br/{cnu,encceja,enem,oab-1-fase,revalida}.json`
- `build/exams/de/{heilpraktiker-allgemein,heilpraktiker-psychotherapie}.json`
- `build/exams/jp/{ishi-kokushi,kangoshi-kokushi,kihon-joho,takken}.json`
- `build/exams/us/{ny-regents-algebra-1,ny-regents-english-language-arts,texas-staar-algebra-1}.json`
- `build/exams/{au/qce-general-mathematics,au/qce-specialist-mathematics,cl/paes,dk/advokateksamen,in/clat,in/neet-ug,nl/centraal-examen-vwo-nederlands,pl/egzamin-osmoklasisty,pl/makler-papierow-wartosciowych,pl/matura,tr/lgs,tr/yks-ayt,tr/yks-tyt}.json` (다른 나라 시험 자료 — 새 디자인이 없는 나라라 이번 빌드에는 안 쓰이지만 다른 작업자가 고친 것)
새 파일:
- `build/redesign/data/de.json`, `build/redesign/data/jp.json`, `build/redesign/data/us.json`, `build/redesign/data/_make_de.py`
- `build/redesign/REPORT_de.md`, `REPORT_jp.md`, `REPORT_us.md`, `REVIEW_FINAL.md`
- `build/exams/check_solve.py`, `build/exams/CHECK_SOLVE.md`, `build/exams/MERGE_A.md`, `build/exams/MERGE_B.md`
- `build/cards/scenes_de.py`, `scenes_jp.py`, `scenes_us.py`, `build/cards/src/*.svg`(114개)
- `overlay/assets/cards/*.webp`(114개) — 꼭 필요(없으면 카드 그림이 안 나옴)
빼야 할 것: `build/__pycache__/`(바뀐 .pyc), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`. 비밀 정보 든 파일 없음.
