"""팔레트·컨테이너 적재 계산기: 0 이나 '0.5' 처럼 아주 작은 값을 치면 반복이 끝나지 않아 창이 멈추던 것 막기 (2026-12-26)
50 mm 보다 작은 값은 '크기를 넣어 주세요'로. 사용: python3 build/patch_pallet_zero.py _site"""
import glob, os, sys
root = sys.argv[1] if len(sys.argv) > 1 else '_site'
A = "if(isNaN(a)||isNaN(b))return big('Enter pallet size'"
B = "if(!(a>=50&&b>=50))return big('Enter pallet size'"
n = 0
for p in glob.glob(os.path.join(root, '*', 'convert', 'pallet-container-loading-calculator.html')):
    s = open(p, encoding='utf-8').read()
    if A in s:
        open(p, 'w', encoding='utf-8').write(s.replace(A, B)); n += 1
    elif B in s:
        n += 1
print('pallet zero guard:', n)
