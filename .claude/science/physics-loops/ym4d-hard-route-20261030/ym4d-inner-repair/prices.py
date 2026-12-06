#!/usr/bin/env python3
"""Row 2167. Exact rational price comparisons at beta = 4/5 (Fractions only)."""
from fractions import Fraction as Fr

def exp_up(L):   # upper bound for e^L, 0 < L < 1
    return 1 + L + L * L / (2 * (1 - L / 3))
def exp_lo(L, n=6):
    s, t = Fr(0), Fr(1)
    for k in range(n):
        s += t; t = t * L / (k + 1)
    return s

r_lo = Fr(15, 77)            # r(4/5) >= (1/5)/(1+(4/5)^2/24)
r_up = Fr(194872, 10**6)     # row 2165
assert r_lo < r_up < Fr(1, 5)

# 1. literal split of the FINISH row
remaining = Fr(139, 10000) - Fr(684171, 10**8) - Fr(704, 100000)
low = 510 * 16 * r_lo**12
print('literal remaining price          ', float(remaining))
print('two-cube lower bound (uncharged) ', float(low))
assert low > remaining
print('PASS: open-sector lower bound exceeds the literal remaining price, ratio', float(low / remaining))

# 2. largest link charge c allowed by row 2165's class-2 inequality (s fixed)
def class2_ok(c, s):
    L = Fr(17, 10) * (c + s)
    return r_up * Fr(9652, 10000) * exp_up(L) < Fr(39, 200)
for s in (Fr(704, 100000), Fr(7036, 10**6)):
    lo, hi = Fr(139, 10000), Fr(2, 100)
    assert class2_ok(lo, s) and not class2_ok(hi, s)
    for _ in range(60):
        mid = (lo + hi) / 2
        if class2_ok(mid, s): lo = mid
        else: hi = mid
    c = lo
    class1_ok = r_up / (1 - Fr(17, 10) * c) < Fr(1, 5)
    rem = c - Fr(684171, 10**8) - s
    charged_low = 510 * 16 * r_lo**12 * exp_lo(17 * c)
    print(f's={float(s):.6f}: c_max={float(c):.7f} class1_ok={class1_ok} remaining<={float(rem):.3e} '
          f'two-cube charged lower bound={float(charged_low):.3e} window ratio={float(rem/charged_low):.2f}')

# 3. row 1892's cycle sum at weight 1/5, rebuilt from its tables
N = {6: 4, 10: 60, 12: 256, 14: 4200, 16: 80000, 18: 2800000, 20: 84000000, 22: 2300000000,
     24: 58000000000, 26: 16 * 10**11, 28: 85 * 10**12, 30: 62 * 10**14}
fin = sum(Fr(n, 5**F) for F, n in N.items())
mid = 4 * Fr(1, 100000)                                   # areas 32..38: N_F <= 5^F/100000
tail = Fr(176, 625) * Fr(231, 1000) * Fr(200, 231)**40    # areas >= 40, row 1892 tail saving
G = fin + mid + tail
print('cycle sum at 1/5: finite', float(fin), 'mid', float(mid), 'tail', float(tail), 'total', float(G))
assert G < Fr(57, 100000)
print('cube part', float(Fr(4, 5**6)), ' share of non-cube part', float((G - Fr(4, 5**6)) / G))
G = Fr(57, 100000)

# 4. surface-tree tests: need r * exp(17/10 * (c + t)) <= 1/5, c = a + b
spin = Fr(4001, 4000)
a = 12 * G * spin
b = Fr(1, 100000)
for name, t in (('branch factor 2 (row 1892 Catalan)', 16 * G * spin),
                ('branch factor 5/3', Fr(5, 3) * 8 * G * spin),
                ('branch factor 1 (tree contacts exact)', 8 * G * spin)):
    L = Fr(17, 10) * (a + b + t)
    ok = r_up * exp_up(L) < Fr(1, 5)
    print(f'{name}: a={float(a):.6f} t={float(t):.6f} L={float(L):.6f} r*e^L<={float(r_up*exp_up(L)):.6f} pass={ok}')
# budget in G for factor 2:  17/10 * 28 * G * spin + ... <= ln(1/(5 r))
lo, hi = Fr(1, 10**4), Fr(1, 10**3)
for _ in range(50):
    m = (lo + hi) / 2
    L = Fr(17, 10) * (28 * m * spin + b)
    if r_up * exp_up(L) < Fr(1, 5): lo = m
    else: hi = m
print('largest cycle sum that passes with branch factor 2:', float(lo), ' needed/available', float(lo / G))
