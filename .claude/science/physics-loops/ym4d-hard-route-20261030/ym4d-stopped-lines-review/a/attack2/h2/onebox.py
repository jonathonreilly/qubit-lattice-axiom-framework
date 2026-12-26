# Own check (H2) of the one-box number of MT (2036)/(2044), transfer.md:35849-35986.
# Comparison used (re-derived by hand): if D_b(a;B) <= f_r(x), r = b/a, then
#   (i)  D_h(t;B) <= f_{h/t}(x^{t/a})           for a <= t <= b <= h          (2038)
#   (ii) changing one side b -> h: D_b(a;H) <= q f_{h/a}(x), q = h/b          (2040)
# Start: h_n = 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) <= A means D_{2n}(n) <= A/2 = f_2(x0).
# Schedule: a(b) = floor((8b+11)/14), sides b -> b+1, three turns, then a(b) -> a(b+1).
# The flow has one unstable fixed value near x = 0.0205: above it the cap grows, below it the cap goes to zero with a positive rate.
# "passes" = the cap drops below 0.01 (then it keeps falling); "fails" = the cap rises above 0.04. Double precision only.
from math import log, log1p
def f(r, x): return log1p(x) - log1p(x**r)/r
def inv(r, val):
    if val >= f(r, 1.0): return None
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = 0.5*(lo+hi)
        if f(r, m) < val: lo = m
        else: hi = m
    return hi
def a_of(b): return (8*b+11)//14
def run(n, A, cap=5000):
    b = 2*n; x = inv(2.0, A/2)
    if x is None: return (False, 0)
    a = a_of(b)
    if a < n: return (False, 0)
    x = x**(a/n)
    while b < cap*n:
        if x < 0.01: return (True, b/n)
        if x > 0.04: return (False, b/n)
        h = b+1; q = h/b; r = b/a
        for _ in range(3):
            y = inv(r, q*f(h/a, x))
            if y is None or y >= 1: return (False, b/n)
            x = y
        a2 = a_of(h); x = x**(a2/a); a, b = a2, h
    return (None, b/n)
def best(n):
    lo, hi = 0.05, 0.075
    for _ in range(12):
        m = 0.5*(lo+hi)
        if run(n, m, 400)[0]: lo = m
        else: hi = m
    return lo
if __name__ == "__main__":
    # fixed value of the continuous flow at r = 7/4, formula (2041)
    r = 1.75
    def g(x):
        G = log1p(x); w = x/(1+x); wr = x**r/(1+x**r); gam = -log(x)
        return -gam + 3*(G+gam*wr)/(w-wr)
    lo, hi = 0.01, 0.03
    for _ in range(60):
        m = 0.5*(lo+hi)
        if g(m) < 0: lo = m
        else: hi = m
    xc = lo; x0 = xc**(7/8)
    print("fixed value x_c = %.6f, MT uses 0.0204; limit of the allowance for large n: %.6f" % (xc, 2*f(2.0, x0)))
    print("n | 0.064 passes? | side/n when the cap is below 0.01 | best allowance of this schedule")
    for n in list(range(3, 25)) + [32, 48, 64, 100]:
        ok, s = run(n, 0.064)
        print(n, ok, round(s, 1), round(best(n), 5) if n <= 24 else "", flush=True)
