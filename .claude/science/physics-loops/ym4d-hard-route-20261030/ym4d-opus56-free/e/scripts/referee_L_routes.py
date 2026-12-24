"""Routes proposed by Referee L, checked with growth_certificate.py (decimal arithmetic, 40 digits, rounding up)."""
import os, sys, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decimal import Decimal as D
from growth_certificate import run
# cap that belongs to the fold 1/18
lo, hi = 0.02, 0.04
for _ in range(80):
    m = (lo + hi) / 2
    if 2 * math.log1p(m) - math.log1p(m * m) < 1 / 18: lo = m
    else: hi = m
print("fold 1/18 <-> S <= %.6f" % hi)
def pairs(t): return [tuple(int(x) for x in p.split(',')) for p in re.findall(r'\((\d+,\d+)\)', t.replace(' ', ''))]
if __name__ == "__main__":
    r = run('0.00813', pairs('(2,3)(2,4)(3,5)(4,6)(5,8)(6,10)(8,12)(10,16)(13,20)(16,25)(16,32)'))
    y = r[3][-1][1]
    print("S(16;32^3) <= %.4E, fold <= %.6f" % (y, 2 * math.log1p(float(y))))
    r = run('0.0082', pairs(open('work/referee/refL_seed0082.py').read()))
    print("0.0082:", "tail", r[1], "rate %.5f" % r[2], "last cap %.2E at" % r[0], r[3][-1][0]) if r else print('fails')
    # (E3) with 1/18, that is S <= 0.028588, at T = 3, 4, 5
    tail = '(5,8)(7,11)(10,15)(14,21)(19,29)(27,40)(41,58)(66,89)(104,150)(170,240)'
    for t in ('(3,6)(4,6)' + tail, '(4,8)' + tail,
              '(5,10)(6,10)(8,13)(11,17)(14,22)(18,28)(23,36)(29,46)(37,58)(47,72)(56,89)(58,89)(72,108)(78,130)(80,130)(85,130)(88,130)(106,154)(125,179)(134,205)(137,205)(140,205)(145,205)(166,232)(200,258)'):
        r = run('0.028588', pairs(t))
        print(pairs(t)[0], 'fails' if r is None else ("tail %s rate %.4f last cap %.2E" % (r[1], r[2], r[0]) + '  ' + ' '.join('(%d,%d) %.2E' % (p[0], p[1], v) for p, v in r[3][:14])))
