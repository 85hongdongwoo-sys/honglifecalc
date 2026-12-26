# 새 디자인 최종 검토 5 — 네덜란드(/nl/)·노르웨이(/no/)·뉴질랜드(/nz/)·대만(/tw/) (2026-12-23)

## 결론
| 나라 | 판정 |
|---|---|
| 네덜란드 (/nl/) | 배포 가능 |
| 노르웨이 (/no/) | 배포 가능 |
| 뉴질랜드 (/nz/) | 배포 가능 (아래 고친 것 1 반영 뒤) |
| 대만 (/tw/) | 배포 가능 (아래 고친 것 2·3 반영 뒤) |
| 이미 올라간 14개 나라·첫 화면 | 영향 없음 (버전 글자·사이트맵·공용 파일만, 화면은 고친 것 1의 그림 칸만 바뀜) |

검토용 빌드 `/home/claude/_site_final5` 는 **배포 전이라 지우지 않고 남겨 둠**. 올리기(푸시·커밋)는 하지 않음. `_site`·`_site_final4` 는 건드리지 않음(보통 복사만 씀).

## 고친 것 (가장 작은 변경)
1. **계산기 첫 카드 그림의 좌우가 잘림 — 모든 나라 공통** (`build/redesign/assets/rd.css` 한 줄)
   - 원인: 계산기 쪽 위 카드의 그림 칸(`.rd-pv.has-img`)이 높이 220px 고정(`min-height`) + 꽉 채우기라, 16:9 그림이 휴대폰 320×220 에서 좌우 18%, 컴퓨터 394×278 에서 20% 잘림(동전·영수증·해 같은 가장자리 물건이 반쯤 사라짐). 목록 카드 그림(`.rd-kc`)은 칸도 16:9 라 잘림 0.
   - 고침: 그림이 있을 때만 `min-height:0;aspect-ratio:16/9;align-self:center` — 칸이 그림 비율과 같아져 잘림 0(휴대폰 320×180, 컴퓨터 394×222). 그림 없는 칸(보라 바탕 미리보기)은 그대로.
   - 확인: 측정으로 뉴질랜드·네덜란드·대만·브라질·일본·독일 계산기에서 잘림 0%, 브라질·일본·독일은 고치기 전(`_site_final4`)·후 사진을 나란히 놓고 봄(`tcard_before_*`, `tcard_after_*`).
2. **대만 계산기의 별점 칸이 영어("Was this tool helpful?", "1 star")** — `build/ux/hl-rate.js` 에 대만 번체 글 한 줄(`/tw/` 주소이면서 페이지 언어가 `zh…` 일 때만). 확인: 「這個工具對你有幫助嗎？」, 별 단추 「1 星」. 번체 검사 통과. 중국(간체)·다른 나라는 그대로(코드로 확인, 이미 올라간 나라 화면 파일 비교).
3. **대만 기존 페이지 40쪽 꼬리말에 한국어 「홍라이프 (한국어)」·영어 「English calculators」** — 대만 담당이 넣은 데이터 키 `footer_sub` 가 새 페이지에만 쓰이고 새 디자인을 입힌 기존 계산기 쪽 꼬리말에는 안 쓰였음. `build/redesign/patch_redesign.py` 의 기존 페이지 꾸미기에서도 같은 키로 꼬리말 글자를 바꾸게 7줄 추가(키가 없는 나라는 그대로). 결과: 「韓文版」(`/ko/`)·「英文版計算機」. 대만 쪽 전체에서 「홍라이프」 0. (남은 한글은 원래 페이지의 언어 바꾸기 단추 「한국어」뿐 — 다른 언어 이름을 그 언어로 쓰는 표준 방식.)
- 화면 파일 버전 `ASSET_V`: `20261223g` → `20261223h` (한 번만, `build/redesign/rdlib.py`). 네덜란드 링크드인 공유(`rd.js`)·위 1 의 `rd.css` 가 새로 받아짐.

고친 뒤 처음부터 다시 만들고 2~7장을 다시 확인함.

## 1. 새로 만들기
- `rm -rf _site_final5; cp -a _site _site_final5`(보통 복사) → 풀기 단계·`patch_rate.py` 가 하는 일(카드 그림 `overlay/assets/cards/` 전부, `build/ux/hl-rate.js`, `overlay/assets/app.js` 의 글 목록 `RT` 한 줄 — 노르웨이어 `nb` 추가) → 새 디자인 앞 단계인 `patch_trust_links.py` 고침을 흉내(언어 표시가 3마디인 쪽은 사이트 전체에 `zh-Hant-TW` 뿐 → 대만 70쪽 꼬리말 「使用条款・联系我们」→「使用條款・聯絡我們」, 실제 함수의 결과와 같음) → 배포 설정의 `patch_root_us.py` 다음 3단계. 스크립트 `/home/claude/rv5/build.sh`.
  - `patch_redesign.py`: 끝 코드 0. nl 366쪽·분야 18·새 주소 20, no 262·17·18, nz 19·18·10, tw 306·17·18. 이미 올라간 14개 나라 수는 지난번과 같음.
  - `patch_ads_noindex.py`: 106곳(지난번 83 + nl 3·no 4·nz 12·tw 4). 끝 코드 0.
  - `patch_sitemap_clean.py`: 554줄(지난 배포와 같은 수). 끝 코드 0.
- 파일 열기 추적(strace, 두 번 모두): 저장소와 빌드 폴더 밖의 `/home/claude`·`/tmp` 를 읽은 곳 없음(실행 파일 찾기 경로 `~/.npm-global/bin/python3` 확인뿐).

## 2. 이미 올라간 14개 나라·첫 화면 (`_site_final4` 와 모든 파일 비교)
- 빠진 파일 0. 버전 글자만 다른 파일 5,022개(us 698·jp 691·de 593·es 458·fr 453·br 443·id 353·tr 313·zh 298·vn 296·in 184·mx 162·za 42·ng 37·첫 화면 1). **14개 나라 폴더에서 그 밖에 바뀐 파일 0.** 새 디자인 없는 나라 폴더도 바뀐 파일 0.
- 그 밖에 바뀐 것(모두 예상한 것):
  - `sitemap.xml`: 빠진 주소 0, 바뀐 항목 0, 새 주소 66(nl 20·no 18·tw 18·nz 10). `sitemap-naver.xml`: 똑같음.
  - `sitemap-images.xml`: 1,374 → 1,408주소, 1,493 → 1,548장. 바뀐 항목 21개는 모두 nl·tw 기존 쪽에 카드 그림이 더해진 것(기존 그림 빠진 것 0).
  - 공용 파일: `assets/rd/rd.js`(링크드인 한 줄), `assets/rd/rd.css`(위 고친 것 1), `assets/hl-rate.js`(네덜란드·노르웨이·대만 글 — 주소·언어 조건), `assets/app.js`(`nb` 한 줄), 검색 목록 `assets/search/{nl,no,nz,tw}.json`.
  - `patch_trust_links.py` 고침: 영향 받는 언어 표시는 `zh-Hant-TW`(대만 70쪽)뿐. `patch_redesign.py` 의 `footer_sub`: 데이터 파일 중 tw 에만 있음. `gen_exams.py` 의 참고 답안 보류 검사 넓힘(參考·参考·暫定·가답안·preliminar 등): 이미 올라간 나라 시험 쪽 결과 같음(위 비교).
- 새 파일 334개: 카드 그림 170장(nl 59·tw 46·no 44·nz 21), 분야 앱 74개(`app/m/{nl,no,nz,tw}-cat-*`), 나머지는 네 나라 폴더 안뿐(nl 23·nz 23·no 22·tw 22).

## 3. 정답 대조 (`check_solve.py`, 공개 목록의 나라 하나씩, 고친 뒤 빌드에서)
- au·br·jp·us·cl·de·se·tr·pl·in **10번 모두 끝 코드 0, 모두 "모두 일치"**. 일부 끝에 찍히는 브라우저 닫기 경고는 결과·끝 코드와 무관(지난번과 같음). 기록 `/home/claude/rv5/cs_*.txt`.
- 네 나라는 공개 목록에 없음(시험 '준비 중').

## 4. 화면 (휴대폰 390 · 컴퓨터 1280, 이 빌드를 honglifecalc.com 주소로 띄움)
- 확인한 쪽(나라마다 11쪽 × 2 크기):
  - nl: 첫 화면, 분야 Werk & salaris·Belastingen, 계산기 btw·hypotheek·box 3·transitievergoeding, 시험 첫 화면, 공지, 질문, 채점 창.
  - no: 첫 화면, 분야 Arbeid og lønn·Skatt og avgifter, 계산기 lønn etter skatt·feriepenger·mva·lån, 시험 첫 화면, 공지, 질문, 답안지 창.
  - nz: 첫 화면, 분야 Pay & work·Tax & GST, 계산기 take-home pay·GST·holiday pay·KiwiSaver, 시험 첫 화면, 공지, 질문, 풀기 창.
  - tw: 첫 화면, 분야 薪資・勞健保·綜所稅・稅務, 계산기 薪資實領·綜所稅·房貸·BMI, 시험 첫 화면, 공지, 질문, 對答案 창.
- 사진: `/home/claude/redesign_shots/final5/`(전체·윗부분 `_top`, 모음 `sheet_*`, 카드 그림 전후 `tcard_*`). 직접 봄.
- 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 쪽마다 제목 하나(풀기 창은 다른 나라와 같이 제목 없음·검색 제외).
- 잘린 글: 카드 설명 말줄임(디자인)뿐. nl 분야 표의 「Voorbeelden」 은 칸에 꼭 맞아 측정에만 걸리고 화면에서는 다 보임. 휴대폰 분야 검색 칸 안내 글 끝이 잘리는 곳(nl 7·nz 7·tw 10쪽, 예 "Search: take-home pay, holiday pay")은 이미 올라간 나라에도 같음(us·de·jp 분야 57쪽 중 31쪽) → 엔진 동작으로 보고 고치지 않음(참고 8장).
- 카드 그림: 목록 카드는 칸 비율 = 그림 비율이라 잘림 0. 계산기 위 카드는 위 고친 것 1.
- 언어: 네 나라 화면 틀 한글 0(대만은 고친 것 3 뒤). 대만 새 글자 간체 0(대만 쪽 전체에서 원본에 없던 글자를 간체→번체 변환표로 대조 — 걸린 것은 台·占·里·床·峰·群·吃 등 대만에서도 표준인 글자, 「夸脫」은 대만 표준 낱말). 노르웨이 보크몰(Fyll inn tallene, Kopier lenke, Lagre), 네덜란드어(Link kopiëren, Bewaren, Nu gebruiken). 별점 칸: nl "Had je hier iets aan?"(1 ster/2 sterren), no "Var dette verktøyet nyttig?"(1 stjerne), tw 「這個工具對你有幫助嗎？」(고친 것 2), nz 영어. 화면 틀 영어는 상표 "Hong Life Calculators" 뿐. 한국 시간대로 띄울 때 뜨는 영어 띠 "In South Korea? …"는 기존 기능(다른 나라 검토와 같음).
- 날짜·숫자: nl `10-12`·€1.493.826,07, no 37 985 kr·`1,5`, nz $1,419,752.05, tw 「12月3日」·NT$43,145. 공지 목록 `2026-12-10` 꼴은 이미 올라간 나라와 같은 형식.
- 공유 단추(순서와 실제 여는 주소 확인):
  - nl: WhatsApp → Facebook → X → LinkedIn → Link kopiëren. 왓츠앱 wa.me(네덜란드어 문구 "Kijk eens naar deze rekenhulp: …"), 링크드인 `linkedin.com/sharing/share-offsite/?url=…`.
  - no: Facebook → Messenger → WhatsApp → X → Kopier lenke. 페이스북 sharer 주소 확인.
  - nz: Facebook → WhatsApp → X → Copy link. 페이스북 sharer 주소 확인.
  - tw: LINE → Facebook → X → 複製連結. 라인 `social-plugins.line.me/lineit/share?url=…` 확인.
- 계산 결과: 16개 계산기(nl btw·hypotheek·box 3·transitievergoeding, no lønn etter skatt·feriepenger·mva·lån, nz take-home·GST·holiday pay·KiwiSaver, tw 薪資實領·綜所稅·房貸·BMI)를 원본(`_site`)과 새 빌드에서 첫 값·바꾼 값(1,234,567) 모두 비교 → 모두 같음.

## 5. 그림 설명 글
- `card_alt.json` 802개 = `card_images.json` 802개. 새 키 170개씩, 기존 키 바뀐 것 0.
- 나라마다 무작위 10쪽: 카드 그림 nl 21·no 22·nz 29·tw 33개 모두 설명 글 있음, 그 그림의 설명과 일치, 파일 있음, 그 나라 말, 한글 0, 대만 간체 0.
- 그림 12장(나라마다 3장)을 설명 글과 눈으로 대조 → 모두 맞음(`/home/claude/rv5/alt_sheet.png`).

## 6. 검색 노출 (네 나라)
- 기존 페이지 982개(nl 368·no 284·nz 20·tw 310, 이동 페이지 1,047개 별도): 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·h1·구조화 데이터 바뀐 것 0, 이동 페이지 바뀐 것 0.
- 새 페이지 90개: 검색에 내보낼 66개 모두 사이트맵에 있고 대표 주소 맞음, h1 하나, 구조화 데이터 문법 오류 0. 검색 제외 23개(풀기·글쓰기 창 8, 계산기 없는 분야 15)는 사이트맵에 없고 광고 코드 없음.
- 사이트맵·그림 사이트맵: XML 읽기 통과, 네 나라 주소 모두 파일 있음·검색 제외 아님, 그림 91장 모두 파일 있음·설명 있음.
- 내부 링크: 네 나라 2,119쪽 링크 168,963개(상대 주소 포함) — 깨진 링크 0.
- 참고(고치지 않음): `/nz/category/ncea-and-exams.html` 은 공개 시험·계산기가 없어 생성기 규칙대로 사이트맵에 없지만 검색 제외 표시도 없음(나이지리아·남아공과 같은 상황).

## 7. 다른 나라
- 무작위 40쪽(en·ko·it·dk·ar·hi·pl·se·ph·my·ru·uk·ca) → 40개 모두 원본 `_site` 와 같음. 전체로도 새 디자인 밖 나라 html 12,864개 중 바뀐 것 0.

## 8. 남은 것 (이번에 고치지 않음)
- 휴대폰 분야 검색 칸 안내 글 끝 잘림(위 4장) — 모든 나라 공통. 고치려면 나라 데이터의 분야 예시 낱말(`ex`)을 짧게(노르웨이처럼 "Søk: feriepenger") 하거나 엔진에서 접두어를 빼는 방법.
- 대만 시험 공개: `gen_exams.py` 의 참고 답안 검사는 이제 「參考」도 걸러냄. 학력고사 공개는 최종 답안 대조·라이선스 판단·`ready.json` 추가가 필요(대만 보고서 그대로).
- 세 나라 보고서에 적힌 사이드바 공식 기관 주소는 이 환경에서 열어 보지 못함.
- 네덜란드 기존 본문 일부 존댓말(u) / 새 글 반말(je), 노르웨이·대만 계산기 대부분 원래 검색 제외 — 보고서대로.
- 노르웨이 계산기 숫자 표시(예: 1543208,75 — 천 단위 없음)는 원본 계산기 그대로.

## 9. 올릴 파일 (저장소 /home/claude/honglifecalc)
수정:
- `build/redesign/rdlib.py`(ASSET_V), `build/redesign/patch_redesign.py`, `build/redesign/assets/rd.js`, `build/redesign/assets/rd.css`
- `build/redesign/card_images.json`, `build/redesign/card_alt.json`
- `build/ux/hl-rate.js`, `overlay/assets/app.js`
- `build/patch_trust_links.py`, `build/pages/gen_exams.py`
새 파일:
- `build/redesign/data/{nl,no,nz,tw}.json`, `build/redesign/data/_make_{nl,no,nz,tw}.py`
- `build/cards/scenes_{nl,no,nz,tw}.py`, `build/cards/src/{nl,no,nz,tw}-*.svg`(170개)
- `overlay/assets/cards/{nl,no,nz,tw}-*.webp`(170개) — **꼭 필요**(없으면 카드 그림이 안 나옴)
- 보고서: `build/redesign/REPORT_{nl,no,nz,tw}.md`, `build/redesign/REVIEW_FINAL5.md`
빼야 할 것: `build/__pycache__/`(바뀐 .pyc), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`, 작업 폴더(`/home/claude/rv5` 등). 비밀 정보 든 파일 없음.
