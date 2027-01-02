# One more line for the table of Section 4.4: time 3d, side 4d.  Certificate as in growth_certificate.py (decimal arithmetic, 40 digits, rounding up),
# and an independent check of every enlargement in integers only: exp and log are avoided by the test
#   (1+X)^b >= (1+y)^h (1+X^{b/a})^a , with X^{1/a} replaced by a rational r, X = r^a, X^{b/a} = r^b.
import os, sys
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from growth_certificate import run
tail = [(5, 8), (7, 11), (10, 15), (14, 21), (19, 29), (27, 40), (41, 58), (66, 89), (104, 143), (170, 240)]
def show(y0, pairs):
    res = run(y0, pairs)
    if res is None: print(y0, pairs[0], 'FAILS'); return None
    y, ok, rate, rows = res
    print(y0, pairs[0], 'tail test', ok, 'last cap %.3E' % y, 'rate %.4f' % rate)
    print('   ', ', '.join('(%d,%d) %.2E' % (p[0], p[1], v) for p, v in rows))
    return rows
for y0 in ('0.0044', '0.0045'):
    rows = show(y0, [(3, 4), (4, 6)] + tail)

# exact check in integers: caps are kept as r = (cap)^(1/a) rounded up to a rational with denominator 10^14
Q = 10 ** 14
def up_root(num, den, a):                      # least integer m with (m/Q)^a >= num/den
    lo, hi = 0, Q
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m ** a * den >= num * Q ** a: hi = m
        else: lo = m
    return hi
def enlarge(m, a, b, h):                       # cap (m/Q)^a at (a; b, ..), one side b -> h
    # find least m' with (1+X')^b >= (1+y)^h (1+X'^{b/a})^a, y=(m/Q)^a, X'=(m'/Q)^a
    y = Fr(m ** a, Q ** a)
    # rational upper bound of (1+y)^h with 60 digits
    D = 10 ** 60
    base = -((-(1 + y).numerator * D) // (1 + y).denominator)
    p = D
    for _ in range(h): p = -((-p * base) // D)
    def good(mm):
        X = (mm ** a * D) // Q ** a                      # down
        Xb = -((-(mm ** b) * D) // Q ** b)               # up
        L = D
        for _ in range(b): L = L * (D + X) // D          # down
        R = p
        for _ in range(a): R = -((-R * (D + Xb)) // D)   # up
        return L >= R
    lo, hi = m, Q - 1
    # the function is increasing on [0,1]; start with a point that is certainly good if one exists
    step = max(1, m // 1000)
    t = m
    while t < Q and not good(t):
        t += step; step = step * 2
    if t >= Q: return None
    lo, hi = m, t
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if good(mid): hi = mid
        else: lo = mid
    return hi
def exact(y0, pairs):
    a, b = pairs[0]; n, d = Fr(y0).numerator, Fr(y0).denominator
    m = up_root(n, d, a); out = []
    for (t, h) in pairs[1:]:
        if h > b:
            for _ in range(3):
                m = enlarge(m, a, b, h)
                if m is None: return None
        # same m: cap at time t is (m/Q)^t
        a, b = t, h
        out.append(((a, b), float(Fr(m, Q)) ** a))
    y = Fr(m, Q) ** a; X = Fr(21, 10) ** 3 * y
    # X^{b/a-1} = (X^{1/a})^{b-a} <= up
    r = up_root(X.numerator, X.denominator, a)
    ok = Fr(21, 10) * (1 - X / 2 - Fr(r, Q) ** (b - a)) > 2 and (X ** 2 < y)
    return ok, out
ok, out = exact('0.0045', [(3, 4), (4, 6)] + tail)
print('integers only, 0.0045:', ok, ', '.join('(%d,%d) %.3e' % (p[0], p[1], v) for p, v in out))
