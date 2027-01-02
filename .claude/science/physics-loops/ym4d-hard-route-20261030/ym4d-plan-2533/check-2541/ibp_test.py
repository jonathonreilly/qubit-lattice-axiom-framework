# ibp_test.py -- guide: exact IBP identities as tests of twoloop_int.F across its three branches.
from twoloop_int import *
import itertools
def lin(c, t):   # c * (Sp,Sn)
    return (t[0] * c, t[1] * c)
def add(*ts):
    sp = ZERO_S; sn = ZERO_S
    for t in ts:
        sp = sp + t[0]; sn = sn + t[1]
    return (sp, sn)
def iszero(t, lo=-6, hi=4):
    return all(t[0].coef(k) == 0 and t[1].coef(k) == 0 for k in range(lo, hi + 1))
def sh(a, i, d):
    b = list(a); b[i] += d; return tuple(b)
bad = 0; n = 0
rng = [-2, -1, 0, 1, 2]
for a in itertools.product(rng, rng, rng, rng, [-2, -1, 0, 1, 2]):
    a1, a2, a3, a4, a5 = a
    # triangle rule (d/dK . (K-L))
    pre = DSER + S.const(-2 * a5 - a1 - a2)
    t = add(lin(pre, F(*a)),
            lin(-a1, F(*sh(sh(a, 0, 1), 4, -1))), lin(a1, F(*sh(sh(a, 0, 1), 2, -1))),
            lin(-a2, F(*sh(sh(a, 1, 1), 4, -1))), lin(a2, F(*sh(sh(a, 1, 1), 3, -1))))
    n += 1
    if not iszero(t): bad += 1; print('triangle fails', a)
    # d/dK . K :  (D-2a1-a2-a5) F = a2[1- 2+ - 2+] + a5[1- 5+ - 3- 5+]
    pre = DSER + S.const(-2 * a1 - a2 - a5)
    t = add(lin(pre, F(*a)),
            lin(-a2, F(*sh(sh(a, 0, -1), 1, 1))), lin(a2, F(*sh(a, 1, 1))),
            lin(-a5, F(*sh(sh(a, 0, -1), 4, 1))), lin(a5, F(*sh(sh(a, 2, -1), 4, 1))))
    n += 1
    if not iszero(t): bad += 1; print('dK.K fails', a)
print('identities tested', n, 'failures', bad)
