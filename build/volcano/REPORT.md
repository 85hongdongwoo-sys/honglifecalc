# 화산 지도 9쪽 — 3D 지구본 넣기 보고 (2026-12-25)

승인된 시안 1번(화산 지도: 종류별 색 원뿔, 높이 = 해발, 종류 거르기, 「가장 높은 화산」 단추, 누르면 카드)을
지진 지도와 같은 9곳에 새 쪽으로 만들었습니다. 커밋·푸시는 하지 않았습니다.

## 1. 자료와 사용 허락

- 자료: 스미스소니언 연구소 세계 화산 프로그램(GVP) 「Volcanoes of the World」 홀로세(최근 약 1만 1,700년) 화산 목록.
- 이용 조건(공식 쪽 `volcano.si.edu/gvp_termsofuse.cfm` 에서 확인): 따로 표시가 없는 내용은 CC0(권리 포기) — 허락 없이 상업 목적으로도 쓸 수 있음.
  출처 표기는 의무는 아니지만 「Global Volcanism Program, Smithsonian Institution」을 `https://volcano.si.edu/` 로 연결해 달라고 요청함. 사진은 따로 확인이 필요해 쓰지 않았습니다.
- 인용 방식(공식 쪽 `volcano.si.edu/gvp_cite.cfm` 에서 확인, 그대로 씀):
  `Global Volcanism Program, 2026. [Database] Volcanoes of the World (v. 5.4.1; 15 Nov 2026). Distributed by Smithsonian Institution, compiled by Venzke, E. https://doi.org/10.5479/si.GVP.VOTW5-2026.5.4`
  → 9쪽 모두 맨 아래에 이 인용 문구(원문 그대로) + 「Global Volcanism Program, Smithsonian Institution」 연결 + CC0 안내(쪽 언어). 구조화 자료(Dataset)에도 같은 인용·DOI·CC0 주소.
  판 번호·날짜·DOI 는 자동 작업이 인용 쪽에서 다시 읽어 넣고, 못 읽으면 위 확인 값을 씁니다.
  (덧붙임: GVP 는 쓰는 곳을 전자우편으로 알려 달라고 부탁합니다 — 사용자 판단 몫으로 남김.)
- 이 작업 환경에서는 GVP 누리집·자료 주소가 막혀(접속 거부) 받을 수 없었습니다. 그래서:
  - 새 자동 작업 `.github/workflows/volcano-data.yml`(매주 월요일, 손으로 실행, 이 파일·받기 파일이 바뀌어 올라갈 때) 이
    `build/geo/fetch_volcano.py` 로 GVP 공식 지도 자료 창구(GeoServer WFS, 층 `GVP-VOTW:Smithsonian_VOTW_Holocene_Volcanoes`)에서 받아
    작게 줄인 `geo/volcanoes.json` 하나를 `data-volcano` 가지에 올리고 배포를 다시 돌립니다(지진 자료 `data-geo` 와 같은 방식).
  - 화산이 1,000곳보다 적게 오면 올리지 않고 멈춥니다(잘못 받은 자료 막기).
  - `pages.yml` 은 그 가지가 없으면 「아직 없음」만 찍고 화산 쪽을 만들지 않습니다(지진 쪽 링크도 자료가 있을 때만 붙음). 첫 배포 때는 이 자동 작업이 먼저 한 번 돌아야 합니다(올리면 자동으로 돎).
  - globe.gl 예제 자료(시안에 쓴 425곳)는 출처·사용 허락이 분명하지 않고 값도 틀린 곳이 있어(예: Chikurachki 5,958 m) **쓰지 않았습니다**.
- 이 환경의 시험용 자료: 파이썬 꾸러미 저장소에서 받은 `pyvolcans`(GVP 4.6.7판, 2018년 홀로세 목록 1,439곳, 원래 GVP 자료)를 같은 칸 이름으로 바꿔 시험에만 썼습니다.
  저장소에는 넣지 않았습니다. 그래서 이 보고의 숫자(1,439곳, 「미국 168곳」 등)는 옛 판 숫자이고, 실제 배포에서는 최신 판 숫자로 자동으로 바뀝니다.
- 칸: 번호, 이름(원래 이름), 나라, 대표 종류, 위도·경도, 해발(미터), 마지막 분화 해(서기 전은 음수, 모르면 비움).
- 「이번 주 분화」는 넣지 않았습니다: 주간 보고는 영어 긴 글이라 쪽 언어로 옮길 수 없고, 이 환경에서 그 자료의 조건을 직접 확인할 수 없었습니다.

## 2. 만든 쪽 (9쪽, 쪽마다 그 나라 언어·그 나라 이야기)

| 쪽 | 언어 | 제목(검색어 꼴) |
|---|---|---|
| /us/volcano-map.html | 영어(미국) | US Volcano Map – Active Volcanoes in the United States |
| /ca/volcano-map.html | 영어(캐나다) | Volcanoes in Canada – Map of Canadian Volcanoes |
| /ph/volcano-map.html | 영어(필리핀) | Volcanoes in the Philippines – Map and List of Active Volcanoes |
| /nz/volcano-map.html | 영어(뉴질랜드) | NZ Volcano Map – Active Volcanoes in New Zealand |
| /in/volcano-map.html | 영어(인도) | Volcanoes in India – Barren Island and Volcanoes Near India |
| /en/volcano-map.html | 영어(공용) | Volcano Map – Active Volcanoes of the World on a 3D Globe |
| /jp/kazan-map.html | 일본어 | 火山マップ – 日本の活火山一覧と高さ・最後の噴火（3D地球儀） |
| /zh/huoshan-ditu.html | 중국어 간체 | 火山地图 – 中国及全球活火山分布与喷发记录（3D 地球） |
| /tr/volkan-haritasi.html | 튀르키예어 | Volkan Haritası – Türkiye’deki Volkanlar ve Dünyanın Aktif Volkanları |

(튀르키예어로는 「Volkan」이 맞는 말이라 그렇게 씀.) 「계산기」 낱말은 쓰지 않았습니다.

쪽 짜임(지진 지도 쪽과 같은 생성기 틀 → 새 디자인 단계가 머리글·사이드바·카드를 똑같이 입힘, 모두 「생활 도구」 분야):
1. 머리 카드(제목·짧은 설명) · 작성자/출처/자료 날짜 줄 · 접는 차례
2. 종류 거르기 단추(전체 + 6묶음) · 평면 지도(지진 지도와 같은 높이·테두리, 오른쪽 위 「3D 보기」 단추) · 범례 · 「가장 높은 화산」 단추 6개
3. 서버에서 그린 표 2개: 그 나라에서 가장 높은 화산(15곳), 마지막 분화가 최근인 화산(12곳) — 이름·종류·해발·마지막 분화. 영어 공용 쪽은 세계 표 + 「화산이 많은 나라」 표.
   휴대폰에서는 표가 줄마다 카드처럼 쌓여(칸 이름: 값) 오른쪽이 잘리지 않음.
4. 검색 의도별 본문(나라마다 따로 씀): 예) 미국 — 알래스카·하와이·캐스케이드 분포, 높은 화산, 관측소와 경보 4단계, 종류, 읽는 법 /
   일본 — 기상청 111 활화산과 GVP 수가 다른 까닭, 분화 경계 레벨, 종류, 최근 분화 / 중국 — 분포, 장백산 천지·오대련지, 종류 차이, 감시 기관 /
   튀르키예 — 분포, 아라라트·에르지예스, 카파도키아 요정 굴뚝, 종류 차이, 위험과 공식 기관 / 인도 — 배런섬, 데칸 트랩과 진흙 화산, 가까운 인도네시아 화산 등.
   숫자(화산 수, 1900년 뒤·2000년 뒤 분화 수, 가장 높은 화산과 높이, 많은 종류 3가지, 지역별 수)는 모두 자료에서 계산해 넣음.
5. 자주 묻는 질문 6–7개(쪽마다 다름) + 질문 구조화 자료
6. 자료 출처 줄 · GVP 인용 문구 · 지진 지도(·오로라) 연결
- 구조화 자료: WebApplication, Dataset(만든 곳 GVP, CC0, DOI, 판, 자료 날짜, 칸 목록), FAQPage, BreadcrumbList(나라 첫 화면 → 생활 도구 분야 → 이 쪽).
- 미국 쪽은 높이를 미터와 피트로 함께 보임. 숫자 형식은 쪽 언어대로(튀르키예 5.165 m, 일본·중국 「年」, 서기 전 표기 언어별, 서기 1000년 앞은 「CE / 公元 / MS」).
- 화산 이름은 원래 이름 그대로, 나라·종류·칸 이름은 쪽 언어(나라 이름 사전 약 130개 — 국경 화산 「Chile-Argentina」는 나눠 옮김. 대만은 중국어 쪽에서 지진 지구본과 같게 「中国台湾」).

## 3. 지구본 (지진 지구본과 같은 묶음 하나)

- 새 묶음을 따로 만들지 않고 `overlay/assets/quake3d/quake3d.js` 에 화산 모드를 더함(사이트에 한 벌만, 지진 쪽에서 받은 파일이 화산 쪽에서도 캐시로 쓰임).
  - `build/quake3d/src/globe.jsx`: 지구 사진·경위선·돌리기·카메라 맞추기·오류 막이를 `main.jsx` 에서 그대로 옮겨 둘이 함께 씀(지진 쪽 동작 그대로).
  - `build/quake3d/src/volcano.jsx`: 화산 원뿔(해발 0 → 0.012, 7,000 m → 약 0.11, 바다 밑은 작게), 색 = 종류 묶음, 누르기 쉬운 투명 공, 고른 화산으로 카메라가 부드럽게 날아감, 범례(거르면 그 묶음만), 카드.
  - `main.jsx` 끝에 `HLQ3D.mountVolcano` 한 개 추가, `three-r3f.js` 에 원뿔·조명 재질 두 개 추가.
  - 같은 원본에서 두 번 만들어도 글자 하나까지 같음, 사용 허락 검사(모두 MIT)도 그대로 통과. 장소 이름 시험 `test/place.test.mjs` 실패 0.
- `overlay/assets/volcano.js`(새, 9.1 KB): 평면 지도(리플렛, 화산 1,439개 점 — 색 = 종류, 크기 = 높이), 거르기, 「가장 높은 화산」 단추(평면에서는 그 화산으로 옮겨 풍선, 3D 에서는 날아가 카드),
  「3D 보기」 단추(지진 쪽과 같은 모양·자리). 누를 때만 지구본 파일·지구 사진(휴대폰 1024, 컴퓨터 2048)을 받음. 웹지엘이 없으면 받지 않고 쪽 언어 안내.
- 묶음 색: 성층화산 산호, 칼데라 남보라, 순상화산 청록, 화산 지대·작은 화구 분홍, 해저 하늘색, 그 밖 연보라(갈색·초록 없음).
  화산 지대는 처음에 노랑이었는데 사이트 공통 스크립트가 범례의 노랑만 파랑으로 바꿔 지도와 범례가 어긋나서 분홍으로 바꿈.

## 4. 연결·등록

- 지진 지도 9쪽 → 화산 지도(쪽 언어 링크 한 줄, `gen_quake.py`), 오로라 예보 4쪽(us·ca·nz·en) → 화산 지도(`gen_aurora.py`), 화산 지도 → 지진 지도(·오로라).
  모두 화산 자료가 있을 때만 붙음.
- 등록: 생성기가 배포 때 `build/new_pages.json` 에 넣고(지진 쪽과 같은 방식) 사이트맵은 기존 `patch_newpages.py` 가 붙임. 저장소의 `new_pages.json` 은 바꾸지 않음(시험 뒤 원래대로 확인).
  - 옛 나라 첫 화면의 지진 링크 뒤에 붙였더니 필리핀·뉴질랜드·인도에서 그 칸이 「저축」 칸이라 새 디자인이 화산 쪽을 저축 분야로 넣었음 → 옛 첫 화면에는 붙이지 않게 고쳐 9쪽 모두 「생활 도구」 분야에 들어감을 확인.
- 카드 그림 9장(`build/cards/scenes_volcano.py` → `overlay/assets/cards/<cc>-volcano-map.webp`, 장당 7–10 KB, 글자·얼굴 없음, 그림 크게):
  미국 하와이 순상화산+캐스케이드 원뿔, 캐나다 투야+빙하 봉우리+오로라, 필리핀 마욘 같은 원뿔+탈 호수, 뉴질랜드 분화구 호수+지열 김+코루,
  인도 바다 위 배런섬+배, 공용 원뿔 꽂힌 지구본, 일본 후지산+붉은 해, 중국 천지+다섯 호수, 튀르키예 아라라트+요정 굴뚝+열기구.
  설명 글(card_alt.json)은 쪽 언어. 그림 묶음을 직접 보고 연기가 위로 잘리던 필리핀 그림을 고침.
- 틀 고르기: 영어 공용 폴더에서 오로라 쪽이 틀이 되어 `aurora.js` 가 딸려 와 오류가 나던 것, 튀르키예에서 영어 틀 때문에 꼬리말이 영어로 남던 것 → 화산 생성기는 다른 생성 쪽을 틀로 쓰지 않고, 쪽 언어와 같은 틀을 먼저 고름(오류 0, 튀르키예 꼬리말 튀르키예어 확인).

## 5. 확인한 것 (시험 사본, `flock /tmp/rd_build.lock`, 일반 복사, pages.yml 103단계 그대로, 실패 0 — 고친 뒤 다시 만들어 세 번째 사본으로 확인. 단, 마지막 고침(유사도용 이름표·영어 표 머리 글자)은 온 사본을 다시 만들지 않고 작은 시험 폴더에서만 생성·측정함)

- 9쪽 × 390·1280: 처음 열 때 지구본 파일 요청 0 / 점 1,439개 / 칼데라만 거르면 88개 / 「가장 높은 화산」 단추 → 풍선 / 「3D 보기」 → 지구본·사진(1024/2048) 받음, 그림판 생김 /
  3D 거르기 → 범례가 그 묶음만 / 단추 → 카드(상자 안에 다 들어감) / 「평면 지도」 → 점 1,439개 다시 / 가로 넘침 0 / 우리 사이트 오류 0.
  카드 예: 일본 「Fujisan / 日本 / 成層火山 · 3,776 m / 最後の噴火：1708年」, 튀르키예 「Ararat / Türkiye / Stratovolkan · 5.165 m / Bilinen son püskürme: 1840」, 중국 「Kunlun Volcanic Group / 中国 / 火山碎屑锥 · 5,808 米 / 最近一次喷发：1951年」(옛 판 자료).
- 웹지엘 끔: 9쪽 × 2너비 모두 지구본 파일 안 받고 쪽 언어 안내, 평면 지도·표는 그대로.
- 동작 줄이기 설정: 처음부터 멈춤(튀르키예·미국 확인).
- 지진 지구본 다시 확인(묶음을 다시 만들었으므로): 9쪽 × 2너비 모두 단추·지구본·조작 단추·평면 지도로 돌아가기 정상, 겹침 0.
- 화면 사진을 직접 봄(휴대폰은 화면을 내려 가며 이어 찍음): 표 오른쪽이 잘리던 것을 카드식으로 고침, 그 밖에 글자·단추·그림 잘림 없음.
- 유사도(사이트 검사와 같은 방법, 본문 3낱말 묶음): 처음 측정에서 영어 쪽끼리 5–7%(같은 인용 문구·범례·표 머리 때문) →
  인용·범례·거르기 이름표를 다른 쪽 안내 문구처럼 검사에서 빼고(이름에 note), 영어 쪽 표 머리를 쪽마다 다르게 해 다시 재니 가장 높은 값 3.3%(us↔en), 일본 2.3%(지진 쪽과), 중국 0.7%, 튀르키예 0.2%. 모두 5% 밑.
  새 쪽은 지금 유사도 문턱에서 「측정 전 보류(검색 제외)」 상태 — 다음 정기 측정에서 풀리는 것이 정상(규칙대로, 문턱은 건드리지 않음).

## 6. 크기

| 파일 | 크기 | 압축 전송 |
|---|---|---|
| geo/volcanoes.json (시험 자료 1,439곳, 9쪽이 함께 씀) | 75 KB | 32 KB |
| assets/volcano.js (쪽 열 때) | 9.1 KB | 3.7 KB |
| quake3d.js 늘어난 양 (화산 모드) | +9 KB (946 → 955 KB) | 269 KB 전체 |
| 카드 그림 9장 | 모두 87 KB | — |
| 9쪽 HTML | 쪽당 약 48–58 KB | — |

사이트 전체에 더해지는 것은 약 0.6 MB(쪽 9개 + 자료 + 그림). 시험 사본 크기는 시험지 덜어내기 뒤 948 MB(기존과 같은 수준).

## 7. 남은 것·참고

- 실제 배포 전 `volcano-data.yml` 이 GitHub 에서 한 번 성공해야 화산 쪽이 생깁니다(올리면 자동 실행). 실패하면 화산 쪽만 안 생기고 다른 쪽은 그대로.
  받기 창구 칸 이름이 바뀌면 이름 맞추기(대소문자·띄어쓰기 무시, 여러 이름 후보)로 읽고, 그래도 1,000곳이 안 되면 멈춤.
- 최신 판에서 새로 생긴 나라 이름이 사전에 없으면 영어 원문으로 보이고 생성기가 목록을 찍어 알려 줍니다.
- 옛 판 시험 자료라 미국 마우나로아 2022년 분화 등 최근 분화는 이 사본에 안 보였습니다(최신 판에서 자동 반영, 본문의 「마지막 기록」 괄호는 자료가 2022년 이후일 때만 보이게 함).
- 영어 공용(/en/) 쪽은 지진 쪽처럼 새 디자인 대상이 아니라 옛 디자인 그대로입니다.

## 바뀐·새 파일

```
.github/workflows/volcano-data.yml        (새)
.github/workflows/pages.yml               (지진·오로라 단계에 화산 자료 받기·생성 2줄)
build/geo/fetch_volcano.py                (새)
build/geo/gen_volcano.py                  (새)
build/geo/volcano_lang.py                 (새)
build/geo/volcano_pages.py                (새)
build/geo/gen_quake.py                    (화산 링크)
build/geo/gen_aurora.py                   (화산 링크)
build/quake3d/build.mjs                   (머리 주석 한 줄)
build/quake3d/src/main.jsx                (공용 조각을 globe.jsx 로, mountVolcano 추가)
build/quake3d/src/globe.jsx               (새)
build/quake3d/src/volcano.jsx             (새)
build/quake3d/src/three-r3f.js            (원뿔·재질 2개)
overlay/assets/quake3d/quake3d.js         (다시 만듦)
overlay/assets/quake3d/quake3d-btn.js     (판 번호만 바뀜)
overlay/assets/volcano.js                 (새)
build/cards/scenes_volcano.py             (새)
build/cards/src/<cc>-volcano-map.svg      (새 9개)
overlay/assets/cards/<cc>-volcano-map.webp (새 9개)
build/redesign/card_images.json           (9줄 추가)
build/redesign/card_alt.json              (9줄 추가)
build/volcano/REPORT.md                   (이 문서)
```
