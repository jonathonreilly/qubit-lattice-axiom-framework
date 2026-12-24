"""Independent check of (2036)-(2049) of run 2456 (transfer.md, Experiments CCCI and CCCII).
Claim: 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) <= 0.064 with n >= 12 starts the growth.
Everything is recomputed from the definitions with 40-digit decimals; nothing of the run's scripts is used."""
from decimal import Decimal as D, getcontext
import math, random
getcontext().prec = 40
def L(x): return (1 + x).ln()
def f(r, x):                       # f_r(x) = log(1+x) - log(1+x^r)/r
    return L(x) - L(x ** r) / r
def inv(r, v):                     # least y in [0,1] with f_r(y) >= v (upper end of a bisection)
    if v >= f(r, D(1)): return None
    lo, hi = D(0), D(1)
    for _ in range(110):
        m = (lo + hi) / 2
        if f(r, m) < v: lo = m
        else: hi = m
    return hi
# 1. the two-entry comparison (2038)-(2039) on random spectra
random.seed(5)
worst1 = worst2 = -1.0
def ff(r, x): return math.log1p(x) - math.log1p(x ** r) / r
def finv(r, v):
    lo, hi = 0.0, 1.0
    for _ in range(80):
        m = (lo + hi) / 2
        if ff(r, m) < v: lo = m
        else: hi = m
    return hi
cases = 0
for _ in range(200000):
    k = random.choice([1, 2, 3, 5, 20])
    s = 10 ** random.uniform(-5, 0.3)
    w = [random.random() ** random.choice([1, 4, 12]) for _ in range(k)]
    t = sum(w); mu = [s * x / t for x in w]            # excited ratios at time a
    if max(mu) > 1: continue
    r = 1 + 10 ** random.uniform(-1.5, 0.7)
    Dv = math.log1p(sum(mu)) - math.log1p(sum(x ** r for x in mu)) / r
    if Dv >= ff(r, 1.0) * (1 - 1e-9): continue
    u = finv(r, Dv); cases += 1
    worst1 = max(worst1, sum(mu) - u)
    p = random.uniform(1, r); h = r * 10 ** random.uniform(0, 0.6)
    if h <= p: continue
    lhs = math.log1p(sum(x ** p for x in mu)) - p / h * math.log1p(sum(x ** h for x in mu))
    worst2 = max(worst2, lhs - ff(h / p, u ** p))
print("two-entry comparison: %d random spectra, largest violation of the first line %.1e, of the second %.1e" % (cases, worst1, worst2))
# 2. start of the comparison
x0 = D("0.0331")
print("f_2(0.0331) = %.8f (needed: > 0.032)" % f(D(2), x0), " z at the start: %.5f" % (-2 * x0.ln()))
# 3. the growth b -> b+1 with a(b) = floor((8b+11)/14), all caps written as exp(-z a/b)
def a_of(b): return (8 * b + 11) // 14
def step(b, z):
    """cap exp(-z a/b) at (a(b); b^3), later period b -> z' at (a(b+1); (b+1)^3)"""
    a = a_of(b); h = b + 1; x = (-z * a / b).exp()
    r, R = D(b) / a, D(h) / a
    for _ in range(3):
        x = inv(r, D(h) / b * f(R, x))
        if x is None: return None
    a2 = a_of(h); assert a <= a2 <= b
    return -x.ln() / a * h            # rate mu = -log(x)/a kept, z' = mu*h
zstart = -2 * x0.ln()
z = zstart; low = z
for b in range(24, 96):
    if b % 2 == 0: z = min(z, zstart)
    z = step(b, z); low = min(low, z)
z = min(z, zstart)
print("table 24..96: value of z at b = 96: %.6f (needed: >= 6.815); smallest value on the way %.6f" % (z, low))
# the smallest n for which the same schedule still works
for n in range(3, 13):
    z = zstart; ok = True
    for b in range(2 * n, 400):
        z = step(b, z)
        if z is None: ok = False; break
    print("n = %d: z at b = 400 %s" % (n, "undefined" if not ok else "%.5f" % z))
