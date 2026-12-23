# 새 디자인 최종 검토 6 — 덴마크(/dk/)·러시아(/ru/)·말레이시아(/my/)·벨기에(/be/) (2026-12-23)

## 결론
| 나라 | 판정 |
|---|---|
| 덴마크 (/dk/) | 배포 가능 (아래 고친 것 3·5·6 반영 뒤) |
| 러시아 (/ru/) | 배포 가능 |
| 말레이시아 (/my/) | 배포 가능 (아래 고친 것 7·8 반영 뒤) |
| 벨기에 (/be/) | 배포 가능 (아래 고친 것 4 반영 뒤) |
| 이미 올라간 18개 나라·첫 화면 | 영향 없음 — 버전 글자·사이트맵·공용 파일, 그리고 지시한 고침 1(뉴질랜드·나이지리아·남아공 시험 첫 화면 3쪽 검색 제외)·고침 2(검색 칸 안내 글)뿐 |

**배포 전에 꼭 알아야 할 것 (이번 변경과 무관, 이미 실제 사이트에 있음)**: 지금 실제로 올라가 있는 사이트의 **첫 화면(`/`)이 검색 제외**(`noindex` + `hl-sim-hold`)이고 사이트맵에도 없음. 미국·뉴질랜드·나이지리아·남아공의 새 분야 쪽·공지·질문 쪽도 같은 이유로 검색 제외. 아래 8장 참고.

올리기(푸시·커밋)는 하지 않음. `/home/claude/_site_final5` 는 건드리지 않음.

## 고친 것 (가장 작은 변경)
1. **(지시 5a) 공개 회차도 점수 계산기도 없는 시험 첫 화면 → 검색 제외** — `build/pages/gen_exams.py` 의 `exam_home()` 한 줄: `noindex=not (pub or calcs)`. 사이트맵은 원래 `build()` 규칙(공개 회차나 계산기가 있을 때만)대로 빠져 있었음. 해당 쪽: 벨기에 `be/categorie/examens.html`, 뉴질랜드 `nz/category/ncea-and-exams.html`, 나이지리아 `ng/category/exams-and-results.html`, 남아공 `za/category/matric-and-exams.html` — 넷 다 `noindex,follow`, 사이트맵에 없음, 광고 코드 빠짐(검색 제외 쪽 광고 빼기 단계가 처리). 공개 회차나 계산기 칸이 있는 나머지 18개 나라 시험 첫 화면은 그대로(미국 시험 첫 화면은 원래부터 아래 8장의 이유로 검색 제외).
2. **(지시 5b) 휴대폰 분야 검색 칸 안내 글 잘림** — `build/redesign/assets/rd.css` 끝에 2줄: 분야·시험 검색 칸에 말줄임(`text-overflow:ellipsis`), 600px 이하에서 안내 글만 13px(입력 글씨는 16px 그대로). 확인(390px, 분야 쪽 19개씩): 칸보다 긴 안내 글이 미국 6→3, 독일 6→4, 일본 16→9, 네덜란드 7→6 으로 줄고, 남은 것도 모두 글자 중간에서 잘리지 않고 "…" 로 끝남. 전후 사진 `ph4_before_after.png`(왼쪽 전, 오른쪽 후) 직접 봄. 네 나라도 같음(`ph_after_sheet.png`).
3. **(지시 5c) 덴마크 전기 요금 싼 시간 쪽 `lang="en-DK"` → `lang="da"`** — 본문이 덴마크어임을 확인한 뒤, 데이터 키 `lang_fix`(`build/redesign/data/dk.json`, `_make_dk.py`) + `patch_redesign.py` 의 `decorate()` 3줄. 다른 언어 연결은 원래 없어서 그대로. 최근 쓴 계산기 띠: 이 쪽 제목이 덴마크어로 기록되고, 덴마크 첫 화면 띠는 "Senest brugt"(덴마크어). 별점 칸도 덴마크어.
4. **벨기에 "1 calculateurs"(프랑스어 복수 오류)** — 벨기에 분야 5곳(세금·지원·주거·투자·자동차)이 계산기 1개라 "1 calculateurs" 로 나옴. `patch_redesign.py` 의 `plural_n()` 에 두 가지 꼴(1개 / 그 밖) 3줄, `be.json`·`_make_be.py` 에 `cat_n_forms`·`cnt_calcs_forms`. 결과 "1 calculateur", "5 calculateurs", "20 calculateurs". 제목(검색 결과에 보이는 글)은 그대로.
5. **덴마크 전기 요금 쪽에 남은 영어 틀 글자** — 위 3 의 쪽은 앞 단계들이 영어 쪽으로 다뤄 "Next, work out", "All calculators →", "You may also like", 영어 꼬리말이 남아 있었음. 데이터 키 `page_sub`(그 쪽에만 글자 바꾸기) + `decorate()` 2줄. 결과 "Beregn også", "Alle beregnere →", "Måske også interessant", 다른 덴마크 쪽과 같은 덴마크어 꼬리말. 남은 영어 0(확인).
6. **덴마크 시험 첫 화면 분류 줄 이름 잘림(컴퓨터)** — 이름 칸이 118px 고정이라 "Advokatuddannelsen" 끝이 옆 칸에 가려짐. 데이터만 바꿈: 줄 이름에 보이지 않는 줄바꿈 표시(소프트 하이픈) → "Advokat-/uddannelsen" 두 줄. 다른 21개 나라 시험 첫 화면을 같은 방법으로 재니 잘림 0.
7. **말레이시아 최근 쓴 계산기 띠가 영어("Recently used")** — `overlay/assets/app.js` 글 목록(`RT`)에 `ms` 한 줄: "Baru digunakan". 확인: 말레이시아 첫 화면 띠 "Baru digunakan".
8. **말레이시아 환율 쪽(`/my/penukar-mata-wang.html`)이 덴마크 전기 요금 쪽과 같은 문제** — 본문은 말레이어인데 `lang="en-MY"`, "You may also like"·영어 꼬리말. 위 3·5 와 같은 데이터 키로 `lang="ms"`, "Anda mungkin juga suka", 말레이어 꼬리말. 별점 칸도 말레이어가 됨. 다른 언어 연결은 원래 없음.
- 화면 파일 버전 `ASSET_V`: `20261223h` → `20261223i` (한 번만, `build/redesign/rdlib.py`).
- 데이터 파일을 손으로 고친 것(dk·be·my)은 만드는 스크립트(`_make_*.py`)에도 똑같이 넣고, 스크립트를 따로 돌려 만든 결과가 고친 데이터 파일과 완전히 같음을 확인.

## 1. 처음부터 새로 만들기 (배포 설정 그대로)
- 오래된 `/home/claude/_site` 를 지우고 `.github/workflows/pages.yml` 을 읽어 단계를 그대로 다시 돌림(스크립트 생성기 `/home/claude/rv6/gen.py` → `base.sh` 97단계 + `rest.sh` 3단계).
  - 풀기: `pkg/site.tar.gz.part*` + `ogpkg/og.tar.gz.part*` + `overlay/` 복사(26,634 + 1,563개), 이어서 모든 `python3 build/*.py` 단계 순서대로.
  - 데이터 브랜치 단계(충전소·환율·아르헨티나·지진·유사도)는 같은 명령을 쓰되, 받는 것만 `git fetch` 후 `origin/data-*` 로(저장소 기록을 얕게 만들지 않으려고). 유사도 파일은 `/tmp` 대신 저장소 안 임시 파일(끝난 뒤 지움).
  - 97단계 모두 끝 코드 0(실패 허용 단계 포함, 실패 0). 이 상태를 **새 디자인 앞의 깨끗한 바탕**으로 `/home/claude/_site` 에 둠.
  - 새 디자인 3단계는 바탕의 보통 복사본 `/home/claude/_site_final6` 에서 돌림(링크 복사 안 씀). 고친 것 7 의 `app.js` 는 바탕을 만든 뒤 고쳐서, 풀기 단계가 하는 일(앞부분 = `overlay/assets/app.js`, 뒷부분 = 뒤 단계가 덧붙인 것 그대로)을 같은 방식으로 다시 넣음(앞부분이 고친 `overlay` 파일과 바이트까지 같음 확인).
  - 고친 뒤 이 3단계를 처음부터 다시 돌림(모두 끝 코드 0). `patch_redesign.py`: dk 꾸민 쪽 265·분야 17·새 주소 18, ru 297·18·19, my 261·17·19, be 20·18·11(시험 회차 0). `patch_ads_noindex.py` 9,554곳, `patch_sitemap_clean.py` 101줄.
- 파일 열기 추적(strace, 바탕 빌드·마지막 3단계 모두): 저장소·빌드 폴더 밖의 `/home/claude`·`/tmp` 를 읽은 곳 0(실행 파일 찾기 경로 `~/.npm-global/bin/*`, 현재 폴더 확인, 내 스크립트 파일뿐).
- **실제 배포 기록과 대조**: 지난 배포(커밋 8a36bdb, 실행 51271900525)의 기록을 받아 각 단계가 찍은 줄(쪽 수·유사도 보류 수·광고 뺀 수·사이트맵 정리 수 등)을 이번 빌드와 비교 → 모두 같음. 다른 줄은 덮어쓴 파일 수(새 카드 그림 166장), 지진 자료 시각, 새 네 나라, 광고 뺀 수(9,531 → 9,554, 네 나라 몫 23)뿐.
- 빌드 단계가 저장소 안 `build/new_pages.json` 을 다시 씀(배포 서버에서는 버려지는 파일) → 원래대로 되돌려 둠. 올리면 안 됨.

## 2. 이미 올라간 18개 나라·첫 화면
- **중요**: `/home/claude/_site_final5` 는 오래된 `_site` 에서 만든 검토용이라 실제 배포와 8,815개 파일이 다름(유사도 보류·인기 순서·환율·휴일·충전소·지진 자료 등 앞 단계·데이터 브랜치 차이). 실제 배포 기록이 이번 깨끗한 빌드와 같은 숫자를 찍었으므로 **실제 사이트는 `_site_final5` 가 아니라 깨끗한 빌드 쪽과 같음**.
- 그래서 비교 기준을 둘로 나눔:
  - 기준 A `/home/claude/_site_ctl` = 같은 깨끗한 바탕 + 지금 올라가 있는 커밋(8a36bdb)의 새 디자인 코드(작업 폴더 변경 전) = 지금 실제 사이트와 같은 것.
  - A ↔ `_site_final6` 전체 파일 비교: 빠진 파일 0. 버전 글자만 다른 파일 6,075개(18개 나라 + 첫 화면 1). **그 밖에 바뀐 것**: `sitemap.xml`(새 주소 67개만 더함: ru 19·my 19·dk 18·be 11, 빠지거나 바뀐 항목 0), `sitemap-images.xml`(441 → 490주소, 새 49 + 러시아 기존 2쪽에 카드 그림 덧붙임, 빠진 것 0), 공용 파일 `assets/app.js`(`da`·`ru`·`ms` 글 목록), `assets/hl-rate.js`(러시아·덴마크·말레이시아·벨기에 별점 글자, 주소·언어 조건), `assets/rd/rd.css`(고친 것 2), `assets/rd/rd.js`(VK·OK 공유 두 줄), 검색 목록 `assets/search/{dk,ru,my,be}.json`, 그리고 고친 것 1 의 3쪽(nz·ng·za 시험 첫 화면 — 검색 제외 한 줄만 더해짐). 이미 올라간 나라 폴더에서 그 밖에 바뀐 파일 0. 새 디자인 없는 나라 폴더 바뀐 파일 0.
  - `_site_final5` ↔ A 의 차이(8,815개)는 이번 변경과 무관(위 설명). 예: 아랍에미리트 첫 화면이 유사도 보류로 검색 제외, 인기 순서 숫자, 환율·휴일 새 페이지(충전소 557·휴일 72·아르헨티나 27 등 새 파일 868개).

## 3. 정답 대조 (`check_solve.py`, 공개 목록 나라 하나씩, 마지막 빌드에서)
- au·br·jp·us·cl·de·se·tr·pl·in **10번 모두 끝 코드 0, 어긋남 0**("일치"만). 일부 끝의 브라우저 닫기 경고는 결과·끝 코드와 무관(지난번과 같음). 기록 `/home/claude/rv6/cs_*.txt`.
- 네 나라는 공개 목록에 없음(시험 '준비 중').

## 4. 화면 (휴대폰 390 · 컴퓨터 1280, 이 빌드를 사이트 주소로 띄움)
- 나라마다 11~12쪽 × 2크기: 첫 화면, 분야 2개, 계산기 4개(dk 실수령·부가세·휴가 수당·대출 + 전기 요금 쪽, ru 소득세·부가세·주택담보·휴가비, my 소득세·연금 적립·판매세·대출, be 실수령·부가세·해고 예고·휴가 수당), 시험 첫 화면, 공지, 질문, 풀기 창.
- 사진 `/home/claude/redesign_shots/final6/`(전체·윗부분 `_top`, 모음 `sheet390_*`·`sheet1280_*`, 잘라 본 것 `crop_*`, 검색 칸 `ph*`). 직접 봄.
- 화면보다 넓은 요소 0, 가로 스크롤 0, 페이지 오류 0, 사이트 안 404 0, 쪽마다 제목 하나(풀기 창은 다른 나라와 같이 제목 없음·검색 제외).
- 잘린 글: 고친 것 6 뒤 0. 측정에 걸리는 것은 덴마크 시험 목록 "Advokateksamen" 낱말이 휴대폰에서 칸보다 8px 넓은 것 하나인데 화면에서는 다 보임(사진 확인).
- 언어: 화면 틀 한글 0. 러시아 키릴(영어는 상표·"English" 언어 단추·국가 목록 단추 이름 "Language"·그래프 종류 단추 이름뿐 — 아래 9장), 숫자 옆 복수형 맞음(1 калькулятор / 2·3·4·44 калькулятора / 0·5·12·298 калькуляторов, 별 단추 1 звезда / 2 звезды / 5 звёзд). 덴마크어(Søg, Kopiér link, Gem, Hent app — 노르웨이어 낱말 0, 데이터 스크립트의 노르웨이어 낱말 검사도 통과). 말레이어(Cari, Salin pautan, Simpan, Pasang aplikasi). 벨기에 프랑스어만(Rechercher, Copier le lien, Favori, GSM·TVAC — 네덜란드어 0).
- 날짜·숫자: dk 1.543.208,75 kr.·"23.12.", ru 22 000,00 ₽·"6 декабря 2026 г.", my RM 1,333,332.36, be 1 493 826,07 €·"16 décembre 2026". 공지 목록 `2026-12-23` 꼴은 다른 나라와 같은 형식.
- 공유 단추(순서와 여는 주소):
  - ru: ВКонтакте → Telegram → WhatsApp → Одноклассники → Копировать ссылку. `vk.com/share.php`, `t.me/share/url`, `connect.ok.ru/offer` 확인.
  - dk: Facebook → Messenger → WhatsApp → LinkedIn → Kopiér link. 페이스북 공유 주소 확인.
  - my: WhatsApp → Facebook → Telegram → X → Salin pautan. 왓츠앱 말레이어 문구("Cuba kalkulator ini: …").
  - be: WhatsApp → Facebook → Messenger → LinkedIn → Copier le lien. 왓츠앱 프랑스어 문구("Regarde ce calculateur : …").
- 별점 칸: ru «Калькулятор был полезен?», dk "Var dette værktøj nyttigt?", my "Adakah kalkulator ini membantu?", be "Ce calculateur vous a-t-il aidé ?".
- 계산 결과: 16개 계산기를 바탕(`_site`)과 새 빌드에서 첫 값·바꾼 값(1234567) 모두 비교 → 모두 같음.

## 5. 그림 설명 글
- 네 나라 카드 그림 166장(dk 45·ru 65·my 37·be 18 + 벨기에 시험 1) 모두 설명 글 있음, 그림 파일 있음.
- 나라마다 무작위 10쪽: 카드 그림 dk 24·ru 38·my 29·be 25개 — 모두 설명 글 있음, 그 그림의 설명과 일치, 그 나라 말, 한글 0, 러시아는 키릴, 다른 셋에 키릴 0.
- 그림 12장(나라마다 3장)을 설명 글과 눈으로 대조 → 모두 맞음(`alt_sheet.png`).

## 6. 검색 노출 (네 나라)
- 기존 쪽 891개(dk 286·ru 299·my 285·be 21, 이동 쪽 1,047개 별도): 제목·설명·대표 주소·다른 언어 연결·검색 제외 표시·h1·구조화 데이터 바뀐 것 0(고친 것 3·8 은 `html lang` 만 바꿈), 이동 쪽 바뀐 것 0.
- 새 쪽 90개: 사이트맵에 넣은 67개 모두 파일 있음·검색 제외 아님·대표 주소 맞음·h1 하나·구조화 데이터 문법 오류 0. 검색 제외 23개(풀기·글쓰기 창, 계산기 없는 분야, 벨기에 시험 첫 화면)는 사이트맵에 없음.
- 사이트맵 3개 XML 읽기 통과. 그림 사이트맵의 네 나라 카드 그림 51장 모두 파일 있음·설명 있음.
- 내부 링크: 네 나라 2,028쪽 링크 151,870개 — 깨진 링크 0.

## 7. 다른 나라 (새 디자인 없는 나라)
- 무작위 40쪽(ar·au·ca·en·ko·pl·se·uk) → 35쪽 바탕과 완전히 같음, 5쪽은 광고 코드만 빠짐(검색 제외 쪽 광고 빼기 단계 — 실제 배포에서도 같은 단계).
- 전체로도 새 디자인 없는 나라 html 10,999개: 같음 7,610 · 광고 코드만 빠짐 3,389 · 그 밖 0. 기준 A 와는 10,999개 모두 같음.

## 8. 이미 실제 사이트에 있는 문제 (이번에 고치지 않음 — 결정 필요)
- **첫 화면(`/`) 검색 제외**: 유사도 단계(`patch_simgate.py`)가 `/us/` 첫 화면을 보류(검색 제외)로 표시하고, 그 뒤 `patch_root_us.py` 가 그 쪽을 `/` 로 복사하면서 표시까지 따라옴. 유사도 목록에는 `/` 가 "남김"으로 들어 있음. 지난 배포 기록 숫자와 이번 빌드가 같으므로 지금 실제 사이트도 같은 상태로 보임(사이트 직접 열기는 이 환경에서 막혀 있음). 가장 작은 고침 제안: `patch_root_us.py` 에서 `/` 가 유사도 남김 목록에 있으면 복사한 머리의 `noindex`·`hl-sim-hold` 두 표시를 빼고 사이트맵에 `/` 넣기.
- **미국·뉴질랜드·나이지리아·남아공 새 분야 쪽·공지·질문 쪽 검색 제외**: 새 쪽 머리를 나라 첫 화면에서 복사하는데(인도는 `tpl_from` 로 피함) 그 첫 화면들이 유사도 보류 상태라 표시가 같이 복사됨(나라마다 19~21쪽). 사이트맵 정리 단계가 사이트맵에서도 뺌. 고치려면 인도처럼 데이터 파일에 `tpl_from` 을 넣거나, 머리 복사 때 `noindex`·`hl-sim-hold` 를 빼기.
- 숫자 옆 단수 오류 "1 calculators"(미국·인도·멕시코 "1 calculadoras"·나이지리아·뉴질랜드·남아공·일본 등 계산기 1개인 분야): 고친 것 4 의 데이터 키 `cat_n_forms` 를 그 나라 데이터에 넣으면 바로 고쳐짐(엔진은 이미 됨). 이미 올라간 나라라 이번에는 건드리지 않음.
- 그래프 종류 단추 이름(`hl-viz.js` 의 "Rings·Bars·Columns", 단추 위에 마우스를 올릴 때만 보임)이 모든 언어에서 영어.
- 노르웨이(환율·휴일·북극광 3쪽)·터키(환율·지진·휴일 3쪽)도 고친 것 3·8 과 같은 언어 표시 문제(`en-NO`·`en-TR`). 같은 데이터 키(`lang_fix`·`page_sub`)로 고칠 수 있음.
- 휴대폰 국가 목록 단추 이름 "Language", 언어 단추 "Русский|English" 는 모든 나라 공통 기존 동작.
- 말레이시아 계산기의 "Kira juga" 줄·관련 목록에 영어 쌍둥이 쪽 이름이 섞이는 것, 벨기에 사이드바 공식 기관 주소 미확인은 나라 보고서 그대로.

## 9. 올릴 파일 (저장소 /home/claude/honglifecalc)
수정:
- `build/redesign/rdlib.py`(ASSET_V), `build/redesign/patch_redesign.py`(복수형·`lang_fix`·`page_sub`), `build/redesign/assets/rd.js`(VK·OK), `build/redesign/assets/rd.css`(고친 것 2)
- `build/pages/gen_exams.py`(고친 것 1)
- `build/redesign/card_images.json`, `build/redesign/card_alt.json`
- `build/ux/hl-rate.js`, `overlay/assets/app.js`
새 파일:
- `build/redesign/data/{dk,ru,my,be}.json`, `build/redesign/data/_make_{dk,ru,my,be}.py`
- `build/cards/scenes_{dk,ru,my,be}.py`, `build/cards/src/{dk,ru,my,be}-*.svg`(166개)
- `overlay/assets/cards/{dk,ru,my,be}-*.webp`(166개) — **꼭 필요**(없으면 카드 그림이 안 나옴)
- 보고서: `build/redesign/REPORT_{dk,ru,my,be}.md`, `build/redesign/REVIEW_FINAL6.md`
빼야 할 것: `build/__pycache__/`(바뀐 .pyc), `build/exams/_backup/`, `build/exams/_add/`, `build/exams/_add2/`, 빌드가 다시 쓴 `build/new_pages.json`(되돌려 둠), 작업 폴더(`/home/claude/rv6`, `_site_ctl` 등 저장소 밖). 비밀 정보 든 파일 없음.

## 남겨 둔 폴더
- `/home/claude/_site` = 깨끗한 바탕(새 디자인 앞), `/home/claude/_site_final6` = 검토한 최종 빌드, `/home/claude/_site_ctl` = 기준 A(지금 실제 사이트와 같은 것). 스크립트·기록 `/home/claude/rv6/`.
