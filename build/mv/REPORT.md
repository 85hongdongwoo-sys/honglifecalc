# 공식 설명 영상 8개 (2026-12-25)

| 이름 | 길이(초) | mp4 KB | webp KB | crf | 쪽 수 |
|---|---|---|---|---|---|
| compound | 21.0 | 311 | 14 | 20 | 13 |
| derivative | 22.4 | 475 | 13 | 23 | 2 |
| loan | 20.9 | 321 | 8 | 20 | 7 |
| matrix | 19.5 | 571 | 15 | 26 | 11 |
| normal | 22.7 | 477 | 10 | 20 | 10 |
| pythagoras | 19.87 | 448 | 16 | 20 | 8 |
| quadratic | 18.6 | 374 | 13 | 20 | 8 |
| unitcircle | 21.97 | 553 | 15 | 23 | 9 |

합계 3.64 MB, 붙는 쪽 68개.

## 배포할 때
- `.github/workflows/pages.yml` 에는 아직 넣지 않음. `patch_edu3d.py` 단계 바로 뒤(= `patch_minify.py` 앞)에 `python3 build/patch_mv.py _site` 를 넣으면 됨.
- 영상 다시 만들기: `python3 build/mv/render.py [이름]` (구성은 scenes.py 맨 위 주석).

## 확인
- 쪽 사본 68개를 폭 390·1280 에서 열어 봄(136번): 잘림·가로 넘침 0. 두 번 돌려도 같은 결과. 붙인 부분 말고는 원본과 글자 하나까지 같음.

## 붙는 쪽
- **compound**: en/money/daily-compound-interest-calculator, ko/money/daily-compound-interest-calculator, ru/money/daily-compound-interest-calculator, tw/money/daily-compound-interest-calculator, jp/money/daily-compound-interest-calculator, hi/money/daily-compound-interest-calculator, zh/money/daily-compound-interest-calculator, ar/money/daily-compound-interest-calculator, en/compound-interest-calculator, ko/compound-interest-calculator, sg/compound-interest-calculator, en/money/maturity-value-calculator, ko/money/maturity-value-calculator
- **derivative**: en/math/derivative-calculator-polynomial, ko/math/derivative-calculator-polynomial
- **loan**: en/money/loan-payoff-amount-calculator, en/loan-calculator, ko/loan-calculator, ru/loan-calculator, zh/loan-calculator, ar/loan-calculator, tw/mortgage-calculator
- **matrix**: en/math/matrix-multiplication-calculator, ko/math/matrix-multiplication-calculator, ru/math/matrix-multiplication-calculator, tw/math/matrix-multiplication-calculator, jp/math/matrix-multiplication-calculator, hi/math/matrix-multiplication-calculator, zh/math/matrix-multiplication-calculator, nl/math/matrix-multiplication-calculator, ar/math/matrix-multiplication-calculator, en/math/vector-calculator, ko/math/vector-calculator
- **normal**: en/math/normal-distribution-calculator, ko/math/normal-distribution-calculator, en/math/standard-deviation-calculator, ko/math/standard-deviation-calculator, ru/math/standard-deviation-calculator, tw/math/standard-deviation-calculator, jp/math/standard-deviation-calculator, hi/math/standard-deviation-calculator, zh/math/standard-deviation-calculator, ar/math/standard-deviation-calculator
- **pythagoras**: en/math/right-triangle-calculator, ko/math/right-triangle-calculator, ru/math/right-triangle-calculator, tw/math/right-triangle-calculator, jp/math/right-triangle-calculator, hi/math/right-triangle-calculator, zh/math/right-triangle-calculator, ar/math/right-triangle-calculator
- **quadratic**: en/math/quadratic-equation-solver, ko/math/quadratic-equation-solver, ru/math/quadratic-equation-solver, tw/math/quadratic-equation-solver, jp/math/quadratic-equation-solver, hi/math/quadratic-equation-solver, zh/math/quadratic-equation-solver, ar/math/quadratic-equation-solver
- **unitcircle**: en/math/unit-circle-calculator, ko/math/unit-circle-calculator, ru/math/unit-circle-calculator, tw/math/unit-circle-calculator, jp/math/unit-circle-calculator, hi/math/unit-circle-calculator, zh/math/unit-circle-calculator, nl/math/unit-circle-calculator, ar/math/unit-circle-calculator
