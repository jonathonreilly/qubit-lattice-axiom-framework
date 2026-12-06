"""Search (floating point, diagnostic) for the largest beta the price passes, then certify the
rational endpoint exactly with price.certify. usage: endpoint.py MARKEDFILE R HVECFILE"""
import sys
from fractions import Fraction as Q
import price
mf, R, hf = sys.argv[1], int(sys.argv[2]), sys.argv[3]
d = price.load(mf, hf); co = price.coefficients(d, R)
def fl_margin(beta, x):
    rho = float(price.rho_of(Q(beta).limit_denominator(10**6))); kappa = 2+0.7*(1+rho)
    S, DS, Z, DZ, HC, DH = co
    alpha = 1-3*(1-rho)/625; w = 25*x*x; den = 1-alpha*w**3
    if den <= 0: return None
    T = (1+w+w*w)/den
    s = sum(c*x**n for n, c in S.items())+DS*x**24*T
    z = sum(c*x**n for n, c in Z.items())+DZ*x**(2*R)*T
    h = max(sum(2*c*x**n for n, c in v.items()) for v in d['V'])+sum(c*x**n for n, c in HC.items())+DH*x**(2*R)*T
    u = s-48*x**6
    if 2*u >= 1: return None
    p = z+u*h/(1-2*u)
    import math
    return math.log(x)-kappa*p-math.log(float(price.r_upper(Q(beta).limit_denominator(10**6))))
def best_x(beta):
    best = (-1, None)
    for k in range(19400, 20001):
        x = k/100000; m = fl_margin(beta, x)
        if m is not None and m > best[0]: best = (m, k)
    return best
lo, hi = 0.8, 0.9
for _ in range(30):
    mid = (lo+hi)/2
    if best_x(mid)[0] > 0: lo = mid
    else: hi = mid
print("float endpoint ~", lo)
import math
bnum = math.floor(lo*10**5)           # five decimals, rounded down
for bn in (bnum, bnum-1):
    beta = Q(bn, 10**5); m, k = best_x(float(beta))
    ok, pr = price.certify(beta, Q(k, 100000), co, d, R)
    if ok: break
