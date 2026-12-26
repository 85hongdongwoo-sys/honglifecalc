# 최종 검토 7 — 첫 화면(`/`) 검색 제외 고침 확인 (2026-12-23)

## 결론
| 항목 | 판정 |
|---|---|
| 첫 화면 `/` | **배포 가능** — 검색 제외 표시 없음, 사이트맵에 1번, 대표 주소 `/`, 다른 언어 연결 정상 |
| `/us/` | 그대로 `/` 로 넘기는 안내 쪽 |
| 유사도 보류 쪽(기존 계산기) | 그대로 보류 — 줄어든 것은 `/` 1쪽 + 새 쪽 128쪽뿐 |
| 그 밖의 쪽 | 나머지는 `_site_final6` 과 같음(지진 자료 시각 15쪽만 다름) |
| 정답 대조 | 10개 나라 모두 끝 코드 0, 결과가 지난번과 같음 |
| 휴대폰 화면(390px) | 22개 나라 × 2쪽, 화면보다 넓은 것 0, 페이지 오류 0 |
| **결정이 필요한 것** | 새로 검색에 열리는 미국·뉴질랜드·나이지리아·남아공 새 쪽 82개는 **유사도를 한 번도 재지 않은 쪽**. 대충 재 보면 겹침이 5%를 크게 넘는 쪽이 많음(아래 6장). 사용자 규칙(유사도 5% 미만)과 부딪힐 수 있음 |

올리기(푸시·커밋)는 하지 않음.

## 1. 처음부터 새로 만들기
- `/home/claude/rv6/base.sh`(배포 설정에서 만든 97단계) + `rest.sh`(새 디자인 3단계)를 그대로 복사해 `S=/home/claude/_site_final7` 하나에 차례로 돌림(보통 복사, 링크 복사 안 씀). 스크립트·기록 `/home/claude/rv7/`.
- 데이터 브랜치는 지난번과 같은 `origin/data-*`(다시 받지 않음 → 비교가 공정하게).
- 100단계 모두 끝 코드 0. 첫 화면 단계 기록: `root=us: held False | countries kept | pages relinked 1190 | sitemap /us/ removed 0`.
- 지난번과 숫자가 달라진 곳: 검색 제외 쪽 광고 빼기 9,554 → 9,471(검색에 열린 쪽 83개 몫), 사이트맵 정리 `sitemap.xml` 84 → 1, `sitemap-images.xml` 17 → 16. 새 디자인 단계 숫자(나라별 쪽 수)는 22개 나라 모두 같음.
- 빌드가 다시 쓴 `build/new_pages.json` 은 원래대로 되돌림, 저장소 안 임시 유사도 파일 `_work6_sim.json` 은 지움.

## 2. 첫 화면 `/`
- 머리에 `robots`·`googlebot`·`hl-sim-hold` 없음. 대표 주소 `https://honglifecalc.com/`, `og:url` 도 `/`.
- 다른 언어 연결 35개, `en-US` 와 `x-default` 가 `/`. 다른 나라 첫 화면(예: `uk`·`ca`)의 `en-US` 연결도 `/` 를 가리킴. `/us/` 로 가는 링크 0.
- `sitemap.xml` 에 `/` 1번(중복 0), `sitemap-images.xml` 에도 1번. 사이트맵 전체 3,564개 주소 중복 0.
- 지난번과의 차이는 두 가지뿐: 검색 제외 두 표시가 빠짐, 광고 스크립트가 남음(검색 제외 쪽에서만 광고를 빼는 단계 때문 — 원래 동작).
- 제목 하나, 나라 목록(`#countries`) 있음.
- 유사도 목록: `/` 는 남김 목록에 있고 빼기 목록에는 없음(그래서 열어도 규칙에 맞음).

## 3. `/us/`
- 그대로 안내 쪽: 대표 주소 `/`, 바로 넘기기(`refresh`)·스크립트 넘기기, 사이트맵 3개에 `/us/` 0.

## 4. 새 쪽 (22개 나라)
- 새 쪽(바탕 빌드에 없던 것) 나라별 [전체, 검색 제외, 검색에 열림 = 사이트맵에 있음]:
  be 23·12·11, br 68·4·64, de 33·4·29, dk 22·4·18, es 23·4·19, fr 23·4·19, id 23·3·20, in 31·8·23, jp 48·3·45, mx 23·10·13, my 22·3·19, ng 21·12·9, nl 23·3·20, no 22·4·18, nz 23·12·11, ru 23·4·19, tr 50·4·46, tw 22·4·18, us 61·9·52, vn 23·3·20, za 23·13·10, zh 23·4·19.
- 검색에 열린 새 쪽은 **모두** 사이트맵에 있음, 대표 주소 맞음. 검색 제외인데 사이트맵에 있는 것 0, `hl-sim-hold` 가 남은 새 쪽 0, `robots` 표시가 두 번 들어간 쪽 0.
- 검색 제외 새 쪽 131개는 모두 정해진 이유 때문:
  - 풀기 창·글쓰기 창(나라마다 2개): 예 `us/exams/solve.html`·`write.html`, `br/provas/resolver.html`·`redacao.html`, `be/examens/corriger.html`·`redaction.html`, `es/examenes/corregir.html`, `dk/eksamen/svarark.html` 등.
  - 검색에 열린 계산기가 0개인 분야(`n == 0`, 구조화 데이터 개수 0 확인): 예 미국 7개(ai-and-business, games-and-sports, health-and-fitness, it-and-development, math-and-statistics, science-and-engineering, unit-converters), 뉴질랜드 9개, 나이지리아 9개, 남아공 10개, 멕시코 8개, 벨기에 9개, 인도 6개, 그 밖 나라는 0~2개(AI·게임 분야 등). 이 분야의 계산기들이 유사도 보류라서 비어 보이는 것.
  - 공개 회차도 점수 계산기도 없는 시험 첫 화면 4쪽: `be/categorie/examens.html`, `nz/category/ncea-and-exams.html`, `ng/category/exams-and-results.html`, `za/category/matric-and-exams.html`.
- 미국 시험 첫 화면 `us/category/tests-and-exams.html` 과 미국 시험 회차 쪽들은 이제 검색에 열림(지난번에는 물려받은 보류 때문에 제외).

## 5. 유사도 보류 쪽 수
- `hl-sim-hold` 쪽: `_site_final6` 5,430 → `_site_final7` 5,301, **빠진 것 129 = `/` 1 + 미국·뉴질랜드·나이지리아·남아공 새 쪽 128**, 새로 생긴 것 0. 빠진 것 중 새 쪽도 `/` 도 아닌 것 0.
- 남은 보류 쪽 5,301개: 모두 `noindex` 있음, 사이트맵에 있는 것 0.
- 128쪽 중 46쪽은 자기 검색 제외 표시(계산기 없는 분야·풀기 창 등)가 그대로 남아 계속 검색 제외, 82쪽이 새로 검색에 열림.

## 6. 결정이 필요한 것 — 새로 열리는 82쪽은 유사도를 잰 적이 없음
- 유사도 단계(`patch_simgate.py`)는 새 디자인 단계보다 **먼저** 돌아서 새 디자인이 만드는 쪽에는 아예 닿지 않음. 82쪽(미국 52·뉴질랜드 11·나이지리아 9·남아공 10)은 유사도 자료(`data-sim` 의 `sim.json`, 14,488쪽 측정)에 남김에도 빼기에도 없음 — 한 번도 재지 않은 쪽. 빼기 목록에 든 쪽은 0(이 점은 규칙에 맞음).
- 같은 상황이 이미 올라가 있는 다른 18개 나라 새 쪽 440개에도 있음(지금도 검색에 열려 있음).
- 대충 재 보기(이 검토용, 사이트 측정 방법과 다름 — 본문 단어 3개 묶음 겹침, 이 무리 안에서 30% 넘게 나오는 묶음은 공통 문구로 뺌): 82쪽 중 76쪽이 다른 새 쪽과 5% 넘게 겹침.
  - 미국 시험 회차 34쪽: 같은 시험 다른 회차와 36~90% 겹침(예: NY Regents Algebra 1 2024·2026 8월 90%).
  - 미국 시험 첫 화면 4쪽 29~51%, 공지·질문 쪽은 네 나라끼리 32~61%(영어 같은 글).
  - 분야 쪽: 미국 3~18%, 뉴질랜드·남아공은 같은 이름 분야끼리 최대 75%(예: `debt-and-budget`).
  - 참고로 같은 방법으로 사이트가 이미 남김(5% 미만)으로 판정한 미국 쪽을 재면 가운데 값 4.5% — 이 방법이 엄하게 나오는 편이지만, 새 시험 회차 쪽(가운데 값 43%)은 그보다 열 배 가까이 높음. 이미 올라간 브라질 시험 회차 쪽도 가운데 값 26%로 비슷.
- 가능한 선택(메인 세션·사용자 결정):
  1. 그대로 올림 — `/` 는 확실히 맞고, 82쪽은 다른 18개 나라 새 쪽과 같은 대우. 다음 유사도 측정에서 걸려도 새 디자인 쪽은 지금 구조로는 자동 보류가 안 됨.
  2. `/` 만 열고 네 나라 새 쪽 82개는 다음 측정 전까지 보류 유지 — 사용자 규칙에 가장 가까움.
  3. 길게: 새 디자인 단계 뒤에도 유사도 빼기 목록을 다시 적용하도록 하고, 시험 회차 쪽은 회차마다 다른 글을 늘림.

## 7. 그 밖의 쪽 (`_site_final6` 과 비교)
- 전체 파일 비교: 다른 파일 146개, 한쪽에만 있는 파일 0.
  - 지진 지도 15쪽(ca·cl·co·en·es·id·in·it·jp·mx·nz·ph·tr·us·zh): "as of 2026-12-23 07:51 UTC" → "08:39 UTC" 시각 글자만(지진 자료를 만든 시각).
  - `index.html` 1쪽: 2장 그대로.
  - 미국·뉴질랜드·나이지리아·남아공 새 쪽 128쪽: 머리의 `<meta name="robots" content="noindex,follow"><meta name="hl-sim-hold" content="1">` 한 줄이 빠진 것뿐. 이 중 검색에 열린 82쪽은 광고 스크립트 한 줄이 남음(검색 제외 쪽 광고 빼기 단계가 이제 건드리지 않음). 그 밖의 글자 차이 0(글자 단위 비교로 확인).
  - `sitemap.xml`: 주소 83개 더함(`/` + 네 나라 새 쪽 82), 빠진 것 0. `sitemap-images.xml`: `/` 1개 더함, 빠진 것 0.
- 덴마크·러시아·말레이시아·벨기에를 포함한 나머지 18개 나라 폴더, 공용 파일(`assets/`), `sitemap-naver.xml`, `rss.xml` 바뀐 것 0.

## 8. 정답 대조 (`check_solve.py`, `ready.json` 의 나라 하나씩)
- au·br·jp·us·cl·de·se·tr·pl·in **10번 모두 끝 코드 0, 어긋남 0**. 결과 파일이 지난번(`/home/claude/rv6/cs_*.txt`)과 글자까지 같음(브라우저 닫기 경고 줄 제외 — 결과와 무관, 지난번과 같음). 기록 `/home/claude/rv7/cs_*.txt`.

## 9. 휴대폰 화면 (390px, 이 빌드를 사이트 주소로 띄움)
- 나라마다 2쪽: 나라 첫 화면(미국은 `/`) + 검색에 열린 분야 쪽 1개(미국은 `us/category/taxes.html`). 모두 44쪽.
- 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 제목 하나.
- 잘림 측정에 걸린 것 1개: 네덜란드 `nl/categorie/auto.html` 분류 줄 이름 "Voorbeelden" 가 칸보다 조금 넓음 — 사진으로 보면 글자는 다 보임, 이번에 바뀌지 않은 파일(지난번과 같음).
- `/`·미국 세금 분야·네덜란드 사진 직접 봄. 사진 `/home/claude/redesign_shots/final7/`.

## 10. 올릴 파일 (저장소 /home/claude/honglifecalc)
지난 검토 6의 목록 + 이번 두 파일:
수정:
- `build/patch_root_us.py`(이번), `build/redesign/patch_redesign.py`(이번 줄 + 지난번 복수형·`lang_fix`·`page_sub`)
- `build/redesign/rdlib.py`, `build/redesign/assets/rd.js`, `build/redesign/assets/rd.css`
- `build/pages/gen_exams.py`
- `build/redesign/card_images.json`, `build/redesign/card_alt.json`
- `build/ux/hl-rate.js`, `overlay/assets/app.js`
새 파일:
- `build/redesign/data/{dk,ru,my,be}.json`, `build/redesign/data/_make_{dk,ru,my,be}.py`
- `build/cards/scenes_{dk,ru,my,be}.py`, `build/cards/src/{dk,ru,my,be}-*.svg`(166개)
- `overlay/assets/cards/{dk,ru,my,be}-*.webp`(166개) — 꼭 필요
- 보고서: `build/redesign/REPORT_{dk,ru,my,be}.md`, `build/redesign/REVIEW_FINAL6.md`, `build/redesign/REVIEW_FINAL7.md`
빼야 할 것: `build/__pycache__/`(바뀐 `.pyc` 2개), `build/exams/_backup/`·`_add/`·`_add2/`, `build/new_pages.json`(되돌려 둠, 지금 바뀐 것 없음). 비밀 정보 든 파일 없음.

## 남겨 둔 폴더
- `/home/claude/_site_final7` = 이번 최종 빌드, `/home/claude/_site` = 깨끗한 바탕(지난번), `/home/claude/_site_ctl` = 기준 A. `_site_final6` 은 비교를 마친 뒤 지움(차이 목록 `/home/claude/rv7/difflist.txt`).
