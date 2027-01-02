# The short routes printed in Section 4.4 (found by Referee K), checked with my own certificate (decimal arithmetic, 40 digits, rounding up).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from growth_certificate import run
R = {
 '0.0081': '(2,3)(2,4)(3,5)(4,6)(5,8)(6,10)(8,12)(11,16)(14,21)(19,27)(26,36)(36,48)(52,66)(79,95)(130,146)',
 '0.00813': '(2,3)(2,4)(3,5)(4,6)(5,8)(6,10)(8,12)(10,16)(13,20)(17,25)(21,31)(25,37)(30,43)(35,50)(41,57)(48,65)(56,74)(64,84)(76,98)(90,114)',
 '0.0086': '(2,3)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(19,29)(27,40)(40,57)(64,87)(99,147)',
 '0.024': '(1,2)(2,3)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(20,30)(31,44)(52,70)(90,126)',
 '0.0275': '(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(19,29)(27,40)(41,58)(66,89)(104,150)',
 '0.092': '(1,3)(2,3)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(14,21)(20,29)(30,42)(49,65)(84,113)',
 '0.165': '(1,4)(2,4)(3,5)(4,6)(5,8)(7,11)(10,15)(13,20)(18,27)(26,38)(39,55)(63,83)(104,137)',
}
for y0, txt in R.items():
    pairs = [tuple(int(x) for x in p.split(',')) for p in txt.strip('()').split(')(')]
    y, ok, rate, rows = run(y0, pairs)
    print(y0, pairs[0], 'tail test', ok, 'last cap %.3E' % y, 'rate %.4f' % rate)
    print('   ', ' '.join('(%d,%d) %.3E' % (p[0], p[1], v) for p, v in rows))
for d, y0 in (('0.00813 on the short route', '0.00813'),):
    pairs = [tuple(int(x) for x in p.split(',')) for p in R['0.0081'].strip('()').split(')(')]
    y, ok, rate, rows = run(y0, pairs)
    print(d, 'tail test', ok, 'last cap %.3E' % y, 'rate %.4f' % rate)
