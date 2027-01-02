# gen_pole.py -- writes lean/Pole2541.lean from lean/pole_template.lean and the literal integrands
# (Feynman gauge, full contraction, scale 256) produced by my Wick engine.
from fractions import Fraction as Fr
import json, tt2, ymwick as W
from ymwick import P, vneg
kind, pedges = tt2.PROJ['full']
inj2 = lambda n: [P, vneg(P)] + [W.ZERO] * (n - 2)
st = {}
acc0 = {}
tt2.process([W.OP_T(0, '1'), W.OP_T(0, '2')], inj2(2), 1, pedges, False, acc0, st)
acc = {}
tt2.process([W.OP_T(0, '1'), W.OP_T(0, '2'), W.V3(), W.V3()], inj2(4), Fr(1, 2), pedges, False, acc, st)
tt2.process([W.OP_T(0, '1'), W.OP_T(0, '2'), W.V4()], inj2(3), -1, pedges, False, acc, st)
tt2.process([W.OP_T(0, '1'), W.OP_T(0, '2'), W.VGH(), W.VGH()], inj2(4), Fr(1, 2), pedges, False, acc, st)
tt2.process([W.OP_T(1, '1'), W.OP_T(0, '2'), W.V3()], inj2(3), -1, pedges, False, acc, st)
tt2.process([W.OP_T(0, '1'), W.OP_T(1, '2'), W.V3()], inj2(3), -1, pedges, False, acc, st)
tt2.process([W.OP_T(1, '1'), W.OP_T(1, '2')], inj2(2), 1, pedges, False, acc, st)
def grouped(acc):
    out = {}
    for ex, cd in tt2.to_poly(acc).items():
        a = tuple(-e for e in ex)
        for (nD, nX), cf in cd.items():
            assert nX == 0 and 0 <= nD <= 3
            v = cf * 256
            assert v.denominator == 1
            out.setdefault(a, [0, 0, 0, 0])[nD] += int(v)
    return {k: v for k, v in out.items() if any(v)}
g0 = grouped(acc0); g2 = grouped(acc)
def lean_list(name, d):
    items = sorted(d.items())
    rows = ['(%d,%d,%d,%d,%d,%d,%d,%d,%d)' % (k + tuple(v)) for k, v in items]
    s = 'def %s : List Entry := [\n' % name
    s += ',\n'.join('  ' + ', '.join(rows[i:i + 4]) for i in range(0, len(rows), 4))
    return s + ']\n'
data = lean_list('lit1', g0) + '\n' + lean_list('lit2', g2)
tpl = open('lean/pole_template.lean').read()
assert '--DATA--' in tpl
open('lean/Pole2541.lean', 'w').write(tpl.replace('--DATA--', data))
json.dump({'lit1': [[list(k), v] for k, v in sorted(g0.items())], 'lit2': [[list(k), v] for k, v in sorted(g2.items())]}, open('lit_grouped.json', 'w'))
print('groups one-loop', len(g0), 'two-loop', len(g2), 'terms', st)
