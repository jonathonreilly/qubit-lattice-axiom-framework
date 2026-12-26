# diag2.py -- guide: my own class totals (twice the full contraction, Feynman gauge) for comparison with INPUT's table
from fractions import Fraction as Fr
import tt2, ymwick as W, twoloop_int as TI
from ymwick import P, vneg
kind, pedges = tt2.PROJ['full']
inj2 = lambda n: [P, vneg(P)] + [W.ZERO] * (n - 2)
def val(acc):
    r = tt2.integrate2(tt2.to_poly(acc))
    if not r: return TI.ZERO_S
    sp, sn = r[0]; return (sp + sn) * 2
split = {}; st = {}
tt2.process([W.OP_T(0, '1'), W.OP_T(0, '2'), W.V3(), W.V3()], inj2(4), Fr(1, 2), pedges, False, {}, st, split=split)
for k in sorted(split): print('V3V3, %s : %s' % (k, val(split[k]).show(-2, -1)))
g = {}; tt2.process([W.OP_T(0, '1'), W.OP_T(0, '2'), W.VGH(), W.VGH()], inj2(4), Fr(1, 2), pedges, False, g, st)
print('ghost loop                 : %s' % val(g).show(-2, -1))
se = dict(split['bulk-bulk lines 2'])
for k, v in g.items(): se[k] = se.get(k, 0) + v
print('self-energy (gluon+ghost)  : %s   INPUT: e^-2: 10/3  e^-1: 34/3' % val(se).show(-2, -1))
