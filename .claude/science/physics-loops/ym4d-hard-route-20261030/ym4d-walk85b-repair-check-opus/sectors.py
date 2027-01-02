from fractions import Fraction as Fr
import math, sys
sys.path.insert(0, '.')
from price import o, d, f, W
t0 = 1 + Fr(17, 20)**2/24
rho = Fr(687, 1000)
print('2t0/3', float(Fr(2,3)*t0), Fr(2,3)*t0 <= rho)
# pairing bound: Cat_s / sqrt(min prod k_p!) <= 5^((s-1)/2), balanced 2s over 6 parts
def catalan(s): return math.comb(2*s, s)//(s+1)
worst = 0
for s in range(1, 400):
    q, r = divmod(2*s, 6)
    parts = [q+1]*r + [q]*(6-r)
    lp = sum(math.lgamma(k+1) for k in parts)
    lhs = math.log(catalan(s)) - lp/2
    rhs = (s-1)*math.log(5)/2
    worst = max(worst, lhs - rhs)
    if lhs > rhs + 1e-12: print('pairing FAIL at s', s)
print('pairing: max log(lhs/rhs) over s<400 =', worst)
# exhaustive minimum over all 6-part compositions for small s (min product is balanced)
import itertools
for s in range(1, 9):
    best = min(math.prod(math.factorial(k) for k in c) for c in itertools.product(range(2*s+1), repeat=6) if sum(c) == 2*s) if s <= 5 else None
    if best is not None:
        q, r = divmod(2*s, 6); parts = [q+1]*r + [q]*(6-r)
        assert best == math.prod(math.factorial(k) for k in parts)
# winding corner
zc = Fr(2366, 10000); v = Fr(2363, 10000)
print('corner', float(zc), float(Fr(6,25)*(Fr(5,6))**(Fr(1,13)) if False else 0.24*(5/6)**(1/13)))
print('v/(1-Bp)<=zc', v/(1 - Fr(1, 1000)) <= zc, 'root', float((6*zc + 6*zc**2)/2000))
# ordinary enlarged at u
u = Fr(19965, 100000); lam = Fr(15, 8)
Sv = 2*(sum(f(o, i)*u**(2*i) for i in range(2, 29)) + d(o, 29)*u**58/(1 - 25*u**2))
print('S', float(Sv), '2 lam S', float(2*lam*Sv), 'lamS/(1-2lamS)', float(lam*Sv/(1 - 2*lam*Sv)))
etap = Fr(999, 1000)
for x in (Fr(21, 100), Fr(209, 1000)):
    H = x/(u*etap)
    Dmin = math.log(float(H))/(-math.log(float(rho)))
    print('x', float(x), 'H', float(H), 'sector (1) pays D/K >=', Dmin, ' (H^7 rho, H^8 rho)', float(H**7*rho), float(H**8*rho))
    # few-piece threshold: need H^(89/40) * x * delta^(-h0/K) <= etap*v
    base = float(H)**(89/40)*float(x)/(float(etap)*float(v))
    # delta^(-h0/K) <= 1/base -> h0/K <= log(1/base)/log(2000)
    print('   few-piece h0/K allowed up to', math.log(1/base)/math.log(2000), '1/that =', math.log(2000)/math.log(1/base))
# multiwalk sector thresholds
z = Fr(421, 2000); B0 = Fr(1, 10000); delta = Fr(1, 250000000); eta = Fr(9999, 10000)
z1 = z*(1 - B0)**8
print('48 z 2100 delta', float(48*z*2100*delta), '< B0', 48*z*2100*delta < B0)
for x in (Fr(21, 100), Fr(209, 1000)):
    ratio = float(eta*z1/x)
    print('x', float(x), 'eta z1/x', ratio, 'm/K allowed up to', math.log(ratio)/math.log(1/float(delta)), '1/that', math.log(1/float(delta))/math.log(ratio))
print('B0 eta^15000', float(B0)*float(eta)**15000, '< 1/40000', float(B0)*float(eta)**15000 < 1/40000)
print('(60+Bp) etap^15000', (60.001)*float(etap)**15000, '1/45000', 1/45000)
rem = Fr(1, 5000) - (3 + 6*Fr(23, 100) + Fr(1, 1000))/2**15 - Fr(1, 40000) - Fr(1, 45000)
print('remaining allowance', float(rem))
# lambda^89 >= 4^40 and (sqrt5 t0)^40 rho^89 <= 1
print(lam**89 >= Fr(4)**40, Fr(5)**20*t0**40*rho**89 <= 1, float(Fr(5)**20*t0**40*rho**89))
