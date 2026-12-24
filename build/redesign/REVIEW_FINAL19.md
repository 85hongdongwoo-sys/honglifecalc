# 최종 검토 19 — 화산 지도 9쪽 (3D 지구본 묶음 함께 씀) (2026-12-25)

판정: **배포해도 됨** (아래 작은 고침 포함). 커밋·푸시는 하지 않았습니다.
배포 뒤 `volcano-data.yml` 이 한 번 성공해야 화산 쪽이 생깁니다(올리면 자동으로 돎, 손으로 돌리는 명령은 맨 아래).

시험 방법: `flock /tmp/rd_build.lock` 안에서 일반 복사로 정식 배포 흐름 103단계를 그대로 세 번 만듦(한 번에 한 벌만, 끝나면 바로 지움).
- 가: 시험 자료 있음(파이썬 꾸러미 `pyvolcans` 안의 GVP 4.6.7판 1,439곳 — `fetch_volcano.py --from` 으로 다시 만들어 기존 시험 파일과 같음을 확인)
- 나: 자료 없음 — 진짜 `git fetch origin data-volcano` 가 실패하는 그대로
- 가2: 고친 뒤 다시 만듦(아래 고친 것 확인·유사도 다시 재기·화면 사진)
세 번 모두 실패 0 (`DONE FAIL=0 STEPS=103`).

## 1. 사용 허락·인용 (공식 쪽을 직접 열어 봄)

- `volcano.si.edu/gvp_termsofuse.cfm`: 「따로 표시가 없는 한 GVP 누리집 내용은 CC0(권리 포기)」. 출처 표기는 의무 아님, 「Global Volcanism Program, Smithsonian Institution」 + `https://volcano.si.edu/` 연결을 부탁함. 사진은 저작권 보장 없음(우리는 사진 안 씀). 쓰임새를 전자우편으로 알려 주면 고맙겠다고 함(의무 아님 — 사용자 판단).
- `volcano.si.edu/gvp_cite.cfm`: 「Global Volcanism Program, 2026. [Database] Volcanoes of the World (v. 5.4.1; 15 Nov 2026). Distributed by Smithsonian Institution, compiled by Venzke, E. https://doi.org/10.5479/si.GVP.VOTW5-2026.5.4」 — 대괄호·판·날짜·엮은이·DOI 모두 우리 문구와 같음.
- 9쪽 모두: 화면 맨 아래 인용 문구가 글자 하나까지 같음, GVP 연결 있음, 쪽 언어로 CC0 안내. 구조화 자료 Dataset: `citation` 같음, `license` = CC0 1.0 주소, `isBasedOn` = DOI, 만든 곳 = GVP. 9쪽 × 구조화 자료 4개(앱·Dataset·질문·이동 경로) 모두 읽기 오류 0.

## 2. 자동 작업

`volcano-data.yml`
- 권한: `contents: write`(가지 올리기), `actions: write`(배포 다시 돌리기)만 — 지진 자료 작업(`geo-data.yml`)과 같은 최소 권한. 비밀 값 없음(작업 기본 표만 씀).
- 받는 곳: GVP 공식 지도 자료 창구 `webservices.volcano.si.edu/geoserver/GVP-VOTW/ows` 와 인용 쪽 `volcano.si.edu/gvp_cite.cfm` 뿐.
- 결과는 `data-volcano` 가지에 `geo/volcanoes.json` 하나. 1,000곳 미만이면 파일을 쓰기 전에 멈춤(999곳으로 시험: 끝 코드 1, 파일 안 생김) → 가지·사이트는 이전 자료 그대로.
- **고침**: 지도 자료 창구 기본 개수 제한에 잘려 일부만 오는 것 막으려고 주소에 `maxFeatures=10000`/`count=10000` 를 붙임. 첫 주소가 빈 응답(0곳)이면 바로 멈추던 것을 두 번째 주소도 해 보게 함.

`pages.yml` (2줄)
- 나(자료 없음): `fatal: couldn't find remote ref data-volcano` → 「no data-volcano branch yet」 찍고 계속, 화산 생성기는 「no data file — no pages made」. 화산 쪽 0, 사이트 어디에도 화산 쪽 링크 0(사이트맵 포함), 지진·오로라 쪽 변화 없음.
- 가(자료 있음): 화산 9쪽 생김, 깨진 링크 0.
- **고침**: 자료 파일이 있지만 깨졌거나 1,000곳 미만이면 지진·오로라 쪽 링크가 깨진 주소로 붙을 수 있었음 → `gen_quake.py`·`gen_aurora.py`·`gen_volcano.py` 가 같은 조건(읽히고 1,000곳 이상)일 때만 링크·쪽을 만듦.

## 3. 지구본 묶음

- 깨끗한 곳에서 `npm ci && node build.mjs` → `quake3d.js`·`quake3d-btn.js`·`THIRD-PARTY-NOTICES.txt` 셋 다 저장된 것과 바이트까지 같음(판 `2eaf1f778d`). 장소 이름 시험 22개 실패 0.
- `main.jsx` → `globe.jsx` 는 코드를 그대로 옮긴 것(지구 사진·경위선·돌리기·카메라·오류 막이 글자 그대로). `three-r3f.js` 는 원뿔·재질 2개만 더함.
- 알림 파일: 새 꾸러미가 없어 내용 그대로(16개 모두 MIT) — 묶음 머리 주석만 「earthquake and volcano globe」 로 바뀜. 고칠 것 없음.
- 화산 쪽은 같은 판 번호 주소를 써서 지진 쪽에서 받은 묶음을 캐시로 그대로 씀.
- 지진 9쪽 × 390·1280 × (보통·웹지엘 끔): 처음 열 때 묶음 요청 0, 누른 뒤 묶음 + 사진(1024/2048), 그림판 생김, 「평면 지도」로 돌아오고 초점 단추로 감, 단추 겹침 0, 가로 넘침 0, 우리 오류 0. 웹지엘 끔: 묶음 안 받고 쪽 언어 안내. 전과 같음.
- 화산 9쪽 × 390·1280: 처음 요청 0 / 점 1,439 / 칼데라만 88 / 높은 화산 단추 → 풍선 / 3D → 묶음·사진, 거르면 범례 그 묶음만, 단추 → 카드(상자 안) / 평면으로 1,439 다시 / 오류 0. 웹지엘 끔·동작 줄이기(처음부터 「Döndür/Rotate」) 정상.
- 지진·오로라 쪽 검색 항목(제목·설명·정규 주소·로봇·h1·h2·구조화 자료 종류)을 나(자료 없음)와 가 사이에서 비교: 차이는 화산 링크(본문 1줄 + 새 디자인 카드·다음 단계 줄)뿐. 예외 하나: 캐나다 지진 쪽에 자기 자신 정규 주소 줄이 가에서만 생김(검색 제외 쪽이라 해 없음, 원인은 뒤 단계 — 이번에는 그대로 둠).

## 4. 언어

- 화면 글자: 지도·3D 의 모든 글자가 쪽 언어 표에서 나옴(스크립트 안 영어 박힌 글자 0). 버튼·범례·카드·안내·표 머리·질문 모두 확인.
- 나라 이름 95개(시험 자료 전부, 표본 40개보다 많이) × 일·중·튀르키예어, 종류 20개 전부 확인 — 빠진 말 0, 틀린 옮김 없음(대만 「中国台湾」, 북방 영토 「北方領土・ロシアが実効支配」, 「Japonya (Rusya yönetiminde)」 등). 화산 이름은 GVP 원래 이름 그대로.
- **고침**(작은 것):
  - 일·중·튀르키예 쪽 출처 줄의 판 날짜가 영어(「15 Nov 2026」) → 「2026年11月15日」「15 Kasım 2026」 (인용 문구 안은 원문 그대로).
  - 일본: 본문 「富士山の最後の噴火は1707年」과 표 「1708年」이 엇갈림 → 「1707年12月〜1708年1月の宝永噴火（表では終わった年の1708年）」.
  - 튀르키예: 「Bir ada dokunun」(섬으로 읽힘) → 「Bir volkan adına dokunun」, 「nokta büyüdükçe volkan yükselir」 → 「nokta ne kadar büyükse volkan o kadar yüksek」, 「10 Türk volkanı」 → 「Türkiye’deki 10 volkan」, CC0 설명 「hak saklı değildir」 → 「haklardan feragat」.
  - 인도: 공통 제목 바꾸기 단계가 「…near india」 로 소문자를 만듦 → 이 쪽만 질문 제목을 「Volcanoes in and near India: questions people ask」 로 줌.
- 남은 것(이번 작업 밖, 지진 쪽에도 똑같이 있음): 새 디자인 공통 「3단계 사용법」이 지도 쪽에도 「数字を入力する/Enter your numbers」 로 나옴. 튀르키예 쪽 「Bunlar da ilginizi çekebilir」 안에 영어 짝 쪽 카드(「Türkiye net salary 2026」) 하나. 중국어 쪽 한 곳 「公元0年」(GVP 자료 값 그대로).

## 5. 검색

- 제목 길이: 미국 54, 캐나다 47, 필리핀 63, 뉴질랜드 48, 인도 59, 공용 57, 일본 32자, 중국 29자, 튀르키예 69 → **고침** 59(「Volkan Haritası – Türkiye’deki ve Dünyadaki Aktif Volkanlar」). 「계산기」 낱말 없음.
- 질문 구조화 자료: 9쪽 모두 바름(6–7개, 화면에 같은 질문 있음). 서버에서 그린 표: 쪽마다 2개(공용 3개), 화면 사진에서 휴대폰 카드식 표 확인.
- 유사도(사이트 검사와 같은 방법, 전체 빌드 13,584쪽 대상, 본문만): 가장 높은 값 필리핀↔뉴질랜드 4.69%(최소 해시 추정, 실제 겹침 3.19%), 미국↔공용 3.52%, 캐나다 3.45%, 인도 3.12%, 일본 3.40%(다른 일본 쪽과), 중국 1.95%, 튀르키예 0.39%. 모두 5% 밑. 가2(고친 뒤)도 같은 값.
  참고: 안내 이름표(인용·범례·출처 줄)까지 넣어 재면 영어 쪽끼리 7.4–8.9% — 같은 인용 문구 때문이며 사이트 검사 규칙상 안내로 빠지는 부분. 문턱은 건드리지 않음. 9쪽은 지금 「측정 전 보류(검색 제외)」 — 다음 정기 측정에서 풀리는 것이 정상.

## 6. 내부 링크

- 가: 지진 9쪽 → 화산 9쪽, 오로라 4쪽(us·ca·nz·en) → 화산, 화산 → 지진(·오로라) — 깨진 링크 0. 생활 도구 분야 쪽(us·ca·nz 등)에도 카드로 들어감.
- 영어 공용(/en/) 화산 쪽만 지진·오로라 쪽으로 가는 링크가 글자만 남음: 그 두 쪽이 지금 검색 제외(보류) 상태라 사이트 기존 단계(95, 숨긴 쪽 링크 끊기)가 끊은 것. 두 쪽이 풀리면 자동으로 살아남. 규칙대로라 그대로 둠.
- 나: 화산 쪽 링크 0.

## 7. 화면 (390·1280, 직접 봄)

- 화산 9쪽은 화면을 내려 가며 이어 찍어 봄(전체 한 장 찍기는 나타남 효과 때문에 빈 화면이라 다시 찍음): 거르기 단추·지도·범례·높은 화산 단추·표(휴대폰은 줄마다 카드)·본문·인용·꼬리말 잘림 없음, 가로 넘침 0. 3D 카드 상자 안.
- 지진 쪽(us·jp·tr·zh)·뉴질랜드 오로라 쪽도 같은 방식으로 봄 — 전과 같음, 겹침·잘림 없음.

## 8. 크기

- 자료 있음: 948,163,709 바이트(크기 한도 단계 뒤 948.2 MB), 자료 없음: 947,585,400 → 더해지는 양 약 0.58 MB. 1 GB(1,000 MB) 안, 사이트 자체 한도 950 MB 안(두 경우 모두 빠진 시험지 PDF 10개로 같음 — 화산 때문에 더 빠진 것 없음). 여유 약 1.8 MB 라 앞으로 큰 것을 더할 때는 주의.

## 9. build/new_pages.json

- 세 번 모두 만들기 전 상태로 되돌림, 지금 HEAD 와 같음(`git diff --quiet` 통과). 9쪽 등록은 배포 때 생성기가 함.

## 그 밖

- 첫 시험 때 내 작은 웹 서버가 잠금 파일을 물려받아 잠금을 약 10분 더 쥐고 있었음(다른 작업이 기다렸을 수 있음) → 찾아서 끔, 다음 시험에서는 고침.
- `build/__pycache__/*.pyc` 바뀜은 실행 부산물 — 커밋하지 말 것.

## 커밋할 파일

```
.github/workflows/volcano-data.yml
.github/workflows/pages.yml
build/geo/fetch_volcano.py
build/geo/gen_volcano.py
build/geo/volcano_lang.py
build/geo/volcano_pages.py
build/geo/gen_quake.py
build/geo/gen_aurora.py
build/quake3d/build.mjs
build/quake3d/src/main.jsx
build/quake3d/src/globe.jsx
build/quake3d/src/volcano.jsx
build/quake3d/src/three-r3f.js
overlay/assets/quake3d/quake3d.js
overlay/assets/quake3d/quake3d-btn.js
overlay/assets/volcano.js
build/cards/scenes_volcano.py
build/cards/src/{us,ca,ph,nz,in,en,jp,zh,tr}-volcano-map.svg
overlay/assets/cards/{us,ca,ph,nz,in,en,jp,zh,tr}-volcano-map.webp
build/redesign/card_images.json
build/redesign/card_alt.json
build/volcano/REPORT.md
build/redesign/REVIEW_FINAL19.md
```

손으로 자료 작업 돌리기(올린 뒤, 푸시로 자동으로도 돎):

```
gh workflow run volcano-data.yml --ref main -R 85hongdongwoo-sys/honglifecalc
```
