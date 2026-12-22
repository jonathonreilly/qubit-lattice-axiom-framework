# gen_lit.py -- produce the literal integrand data for the Lean file (Feynman gauge, full contraction).
# Entry (a1..a5, loops, c): 256 * integrand contains  c * D^loops * A^-a1 B^-a2 C^-a3 H^-a4 E^-a5  (two loops)
from fractions import Fraction as Fr
import tt2, ymwick as W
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
def flat(acc):
    out = {}
    for ex, cd in tt2.to_poly(acc).items():
        for (nD, nX), cf in cd.items():
            assert nX == 0
            v = cf * 256
            assert v.denominator == 1
            key = tuple(-e for e in ex) + (nD,)
            out[key] = out.get(key, 0) + int(v)
    return {k: v for k, v in out.items() if v != 0}
l0 = flat(acc0); l2 = flat(acc)
print('one-loop entries', len(l0), 'two-loop entries', len(l2))
print('index ranges two-loop', [(min(k[i] for k in l2), max(k[i] for k in l2)) for i in range(6)])
print('max |coeff|', max(abs(v) for v in l2.values()), max(abs(v) for v in l0.values()))
def lean_list(name, d):
    items = sorted(d.items())
    s = 'def %s : List (Int × Int × Int × Int × Int × Nat × Int) := [\n' % name
    s += ',\n'.join('  ' + ', '.join('(%d,%d,%d,%d,%d,%d,%d)' % (k + (v,)) for k, v in items[i:i + 6]) for i in range(0, len(items), 6))
    return s + ']\n'
open('lit_data.lean.inc', 'w').write(lean_list('lit1', l0) + '\n' + lean_list('lit2', l2))
print('terms', st)
# which all-positive index tuples occur
print('all-positive tuples:', sorted(set(k[:5] for k in l2 if all(x > 0 for x in k[:5]))))
