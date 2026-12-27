# 나라 데이터 파일 형식 — `build/redesign/data/<cc>.json`

새 디자인 엔진(`build/redesign/patch_redesign.py`)은 **이 파일이 있는 나라만** 바꾼다. 파일이 없으면 그 나라는 지금 모습 그대로다.
화면에 보이는 글자는 전부 이 파일에서 온다(엔진 코드 안에 나라 말 글자가 없음). 브라질 견본: `data/br.json` — 새 나라는 이 파일을 복사해 고치면 된다.
배포 순서: `patch_root_us.py` 다음에 `python3 build/redesign/patch_redesign.py _site` (시험 분야 `build/pages/gen_exams.py` 는 이 안에서 같이 돈다).

## 1. 맨 위 값

| 키 | 뜻 | 예(br) |
|---|---|---|
| `cc` | 나라 폴더 이름 | `"br"` |
| `lang` | 페이지 언어 코드(hreflang 와 같게) | `"pt-BR"` |
| `country`, `flag` | 머리글 나라 표시 | `"Brasil"`, `"🇧🇷"` |
| `site_name` | 로고 글자 | `"Hong Life Calculators"` |
| `year`, `next_year` | 지금 해 / "새 값 나오면 바뀜" 숫자 | `2026`, `2027` |
| `share` | 저장·공유 단추 순서. 고를 수 있는 값: `whatsapp facebook x telegram instagram fav copy` | 브라질은 `whatsapp` 먼저 |
| `visitors_api` | 방문자 수 주소. `null` 이면 방문자 칸을 숨김(지어낸 숫자 금지) | `null` |
| `news` | 사이드바 '뉴스' 탭: `[{"t":"제목","u":"/br/우리 페이지.html","d":"19/11"}]` — **우리 사이트 페이지만**, 없으면 `[]`(탭이 안 보임) | `[]` |
| `cards` | 카드 글자 직접 지정(선택): `{"/br/x.html": {"name","sub","desc","uses":[2개],"img"}}` | `{}` |

## 2. `s` — 화면 글자 묶음
브라질 파일의 `s` 키를 모두 그 나라 말로 옮긴다. `{n}`, `{cat}`, `{ex}`, `{y}`, `{fields}` 같은 중괄호는 그대로 둔다.
중요한 것만:
- `main_h1_html`(첫 화면 제목, `<em>` 한 군데 강조), `main_lead`, `search_main_ph`(휴대폰에서 잘리지 않게 짧게)
- `search_ph`(머리글 검색칸 — 휴대폰에서는 첫 낱말만 보임), `search_cat_ph`(`{ex}` = 분야의 `ex`)
- `chips_card`(카드 꼬리표 2개), `uses_default`(자주 묻는 질문이 없을 때 ✓ 2줄)
- `inst_android`, `inst_iphone`, `inst_pc`(앱 설치 3단계, `{cat}` = 분야 이름)
- `faq`(“Dúvidas” 페이지 문답), `req_url`(“계산기 요청” 칸 연결 주소)
- `share_names`(단추 이름), `insta_tip`, `copied`

## 3. `categories` — 분야 목록 (순서 = 모든 화면 순서)

```json
{"id": "gw", "slug": "trabalho-e-salario", "name": "Trabalho e salário", "icon": "ic-gw.svg",
 "scope": "local",            // local = 그 나라 전용(분야 줄), common = 공용 9개(사이드바 12칸)
 "exam": true,                // 시험 분야 한 곳에만. 이 분야 첫 화면은 시험 첫 화면이 된다
 "desc": "한 줄 설명", "about": "분야 소개 글", "ex": "검색칸 예시 낱말",
 "subcats":  [["13º salário", "13|decimo"]],      // 세부 분류 표 '종류' 줄: [이름, 주소·이름에 맞출 정규식]
 "examples": [["Por valor do salário", "-\\d{4}"]], // '예시' 줄
 "folds": [["Base legal", [["CLT", "https://www.planalto.gov.br/..."]]]]  // 사이드바 접는 바로가기 3개(공식 기관 주소만, 선택)
}
```
- `id` 는 지금 계산기 사이트 분야 이름(`gw tax benefits estate save stock money biz car tools health baby math sci tech conv games exam ai`)을 그대로 쓴다. `icon` 은 `/assets/art/` 그림.
- 분야 페이지 주소: `/<cc>/categoria/<slug>.html` (나라 말 낱말로 바꿔도 됨, 예: 일본 `/jp/category/...`는 엔진이 `categoria` 고정 — 바꾸려면 `rdlib.cat_url` 한 줄).
- `bar` = 머리글 분야 줄에 보일 나라 전용 분야 id 순서(+ 자동 'Mais ▾'), `g12` = 사이드바 12칸의 공용 9개 순서.
- `en_hubs` = 그 나라 말 계산기가 없는 분야에서 보여 줄 영어 모음 주소.
- `folds_default` = 분야에 `folds` 가 없을 때 쓰는 바로가기 3개.

## 4. 페이지를 분야에 넣는 규칙
1. `overrides`: `{"/br/x.html": "biz"}` — 가장 먼저 적용
2. 지금 나라 첫 화면(분야 탭)에 걸린 링크의 분야
3. `rules`: `[["/br/salario/", "gw"], …]` — 주소 앞부분으로
4. 그래도 없으면 `tools`
- 다른 나라 폴더(예: 포르투갈 `/pt/`) 계산기는 **절대 넣지 않는다**(엔진이 그 나라 폴더만 읽음).
- `example_prefixes`: 이 주소로 시작하면 '예시'(금액별 표 등)로 분류 → 분야 페이지 '예시' 탭, 카드 목록 뒤쪽.
- 검색 제외(noindex) 계산기도 분야 목록에는 나온다(사람이 쓸 수 있으므로). 첫 화면 인기·최근 목록에는 안 나온다.
- `medical_cats` + `medical_note`, `legal_cats` + `legal_note`: 그 분야 계산기 카드·페이지에 의료·법률 안내 문구.

## 5. 첫 화면 묶음
- `seasons`: `[{"months":[11,12,1], "title","sd","items":[주소 4개]}]` — 오늘 달에 맞는 것 하나가 '시즌 모음'
- `pick`: 큰 띠 하나(`title`,`text`,`href`,`sec`,`sd`,`omr_title`) — `href` 페이지가 있을 때만 보임
- `topics`: 주제 탭 `[{"name","icon","items":[주소…]}]`
- `flows`: 계산기 페이지 '다음 단계' 줄 `[{"title","items":[주소 순서]}]` — 현재 계산기가 든 묶음이 쓰인다. 없으면 같은 분야 인기 3개

## 6. `exam` — 시험 분야 글자 (자세한 값은 br.json 참고)
- `rows`: 시험 첫 화면 분류 줄 `[["Por ano","years"],["Vestibular","group:vestibular,outro"],["Por matéria","subjects"],["Atalhos","links"]]`
- `groups`: 시험 파일 `group` 값 → 탭 이름, `tabs`: 탭 순서(4번째는 전체 보기)
- `subjects`: `[이름, 영역 이름에 맞출 정규식]`, `links`: 점수 계산기 바로가기
- `upcoming`: 사이드바 '다가오는 시험'(D-day) `[{"name","what","date":"YYYY-MM-DD","src":"공식 주소"}]` — **공식 출처가 있는 날짜만**, 없으면 칸이 숨겨짐
- 회차·풀기·글쓰기 창 글자: `round_*`, `r_*`, `e_*`, `faq`, `votes` 등

## 7. 시험 공개 조건 (gen_exams.py)
- `build/exams/ready.json` 에 그 시험이 있어야 공개(`rehost` = 우리 서버 시험지 가능, `link` = 공식 주소 연결 + 채점만).
- 회차마다: 정답이 있고 `"?"` 가 없고 `key_checked`(공식 대조 날짜)가 있어야 공개. 글쓰기만 있는 회차는 정답 없이 공개.
- 정답 형식은 `build/exams/REVIEW_1223.md` 3-2 통일 형식으로 바꿔 쓴다(옛 형식도 읽음).
- **배포 전 정답 끝까지 대조 필수**: 나라마다 검토할 때(시험 정답을 넣거나 고친 뒤, 생성기·풀기 창을 고친 뒤) 그 나라를 빌드한 사이트 폴더에서 `python3 build/exams/check_solve.py <사이트 폴더> <나라>` 를 돌려 끝 코드 0(모두 일치)이 나와야 배포한다. 원본 정답 = 공개 자료 = 회차 페이지 정답표 = 풀기 창 채점(만점·전부 오답·섞기·외국어 바꾸기·시간 끝) = 글쓰기 합계를 확인한다. 설명: `build/exams/CHECK_SOLVE.md`.
- 회차 `options`(보기 글자), 문항별 `options_per_item`(`{"25":"ABCDE"}`, 시험 `format` 에도 둘 수 있음)을 읽어 풀기 창 보기 단추를 만든다. 정답 `"num:값"` = 숫자 입력 칸(쉼표 소수점·앞뒤 0 정리 후 같으면 정답), 정답표에는 값만 표시.
- 시험지 PDF 가 `overlay/provas-pdf/<cc>/<slug>/<원래 파일 이름>` 에 있으면(라이선스가 재게시 허락할 때만) 풀기 창이 우리 서버 PDF 를 쪽마다 그려 필기 도구를 쪽마다 저장한다. 없으면 공식 주소를 창 안에 띄우고 새 탭·옆에 띄우기 단추를 준다. 내려받기: `build/exams/fetch_pdfs.py`.
  - (2026-12-25) 재게시는 `build/exams/pdf_allow.json` 허용 목록에 있는 시험만(근거·제외 조건·출처 문구 — `build/exams/REPORT_pdf_hosting.md`). 파일은 자동 작업 `pdf-data.yml` 이 `data-pdf` 브랜치에 두고 `pages.yml` 이 `_site/provas-pdf` 로 푼다(`pdf_budget.py --gate/--trim`, 1 GB 한도 넘으면 순위 낮은 것부터 빼고 공식 주소로). 우리 서버 PDF 를 쓰는 회차 자료엔 `pdf_src` 가 붙어 풀기 창 아래 출처·이용 조건 줄이 보이고, 같은 영역의 별책은 문제지 뒤에 이어서 그린다.
- 카드 그림: `build/redesign/card_images.json` — 계산기는 주소, 시험은 `exam:<cc>/<slug>` 또는 `exam:<cc>/<slug>-<부 이름>`(예 `exam:br/enem-1-dia`).

## 8. 새 나라 체크리스트
1. `br.json` 복사 → 글자 번역, `categories` 의 `slug`·`name`·`desc`·`about`·`ex`·`subcats`
2. `rules`·`overrides`·`example_prefixes` 를 그 나라 폴더 구조에 맞게
3. `seasons`·`topics`·`flows`·`pick` 주소가 실제로 있는지 확인(없는 주소는 자동으로 빠짐)
4. `share` 순서를 그 나라에서 많이 쓰는 곳으로
5. 로컬 빌드 후 390px·1280px 에서 잘림 확인

## 9. 선택 키 (미국 작업 2026-12-23 추가 — 없으면 브라질과 똑같이 동작)
- `home`, `hub_file`: 나라 첫 화면 주소·파일. 미국은 `"/"`, `"index.html"` (patch_root_us.py 가 /us/ 를 / 로 옮기므로). 루트 첫 화면의 '나라별 계산기' 목록(`#countries`)은 그대로 남김.
- `cat_dir`(기본 `categoria`), `exam_dir`(기본 `provas`): 분야·시험 폴더 이름. 미국 `category`, `exams`.
- `notices_slug`(기본 `avisos.html`), `faq_slug`(기본 `duvidas.html`): 공지·질문 페이지 파일 이름.
- `date_order: "md"`: 날짜를 월/일로. `thousands_sep`: 첫 화면 예시 숫자 천 단위 기호(기본 `.`).
- `share` 에 `sms`(문자), `email` 추가 가능 — 이름은 `s.share_names` 에.
- `exam.solve_slug`, `exam.essay_slug`: 풀기·글쓰기 창 파일 이름(기본 `resolver.html`, `redacao.html`).
- `exam.part_from_label` (+`part_first`, `part_rx`): 회차 이름의 달 이름을 '부'로 → 한 해 여러 번 치는 시험을 회차마다 따로 페이지(`2024-october.html`), 제목은 'October 2024' 순서.
- `exam.t_*`: 회차·목록 페이지에 박혀 있던 포르투갈어 문장(제목·설명·문항 수·보기 수·문답 등)을 나라 말로. 키 목록은 `us.json` 의 `t_` 키, 기본값은 `gen_exams.py` 의 `L()` 호출.
- `exam.t_file_label_only`: 부 이름이 없을 때 파일 줄에 파일 이름만. `exam.r_whole`: 영역 3개 이상 전체 풀기 창 제목('Full exam').

## 10. 한국(ko) 작업에서 더한 선택 키 (2026-12-27 — 없으면 예전과 똑같이 동작)
- `prep`: 쪽 목록을 읽기 전에 부르는 모듈 이름(`prep_ko` = `build/redesign/prep_ko.py`, 틀이 다른 한국어 쪽을 엔진 모양으로 맞춤). 모듈이 `hub_map_extra`·`hub_lab_extra`·`hub_keep`·`hub_hash`·`news` 를 채운다.
- `no_exams`: 시험 생성기를 부르지 않음. `css_extra`, `asset_v`: 그 나라에만 붙는 모양 파일과 파일 버전.
- `plain_rx`: 글·안내·목록 쪽(원래 머리글·본문 그대로 + 새 머리글·사이드바). `nolist_rx`: 분야·인기·최근 목록에서 뺄 쪽.
- `rules_rx`: 주소 정규식 → 분야(`rules` 보다 먼저). `label_sub`: 이름 다듬기 `[[정규식, 바꿀 글]]`. `popular`: 인기 순서. `lastmod_index`: 사이트맵이 `/x/index.html` 로 적는 나라.
- `letters: "ko"`: 이름 찾기 단추를 첫소리(ㄱㄴㄷ)로. `lite_over`, `lite_per`: 계산기가 이 수보다 많은 분야는 작은 카드·쪽마다 개수.
- `pop_skip_season`, `pick.opts`, `search_fix`(검색 목록 이름·분야 바로잡기), `new_scripts`(새 쪽 스크립트), 공유 단추 `threads`.
- 카드 그림을 다른 나라 것과 같이 쓰는 나라는 `rdlib.LATE` 에 적는다(그림 설명 글이 서로 섞이지 않게).
