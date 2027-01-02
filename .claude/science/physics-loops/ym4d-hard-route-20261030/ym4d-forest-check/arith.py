"""Exact arithmetic for gap-forest-astra62.md (2)-(5) and the beta_* bracket. Own code."""
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

x = Fr(24, 125)
d = 1 - 25 * x**2
S = 2 * (4*x**4 + 168*x**6 + 1428*x**8 + 67524*x**10 + 1636214*x**12 / d)
Z = 2 * (24*x**6 + 4*x**8 + 360*x**10 + 5114*x**12 + 804974*x**14 / d)
H = 4*x**4 + 712*x**8 + 27010*x**10 + 515800*x**12 + 4*804974*x**14 / d
f = 48 * x**6
Us, Uu = S - f, 2*S - f
Ps = Z + Us*H/(1 - Uu)
Pu = Z + Uu*H/(1 - Uu)
print("d =", d, " S =", float(S), " Z =", float(Z), " H* =", float(H))
print("Us =", float(Us), " Uu =", float(Uu))
print("Ps =", float(Ps), " < 719/100000:", Ps < Fr(719, 100000), " margin", float(Fr(719, 100000) - Ps))
print("Pu =", float(Pu), " < 1003/100000:", Pu < Fr(1003, 100000), " < v*=251/25000:", Pu < Fr(251, 25000))
sub = Fr(720) * x**12
print("720 x^12 =", float(sub), " Ps-720x^12 =", float(Ps - sub), " < 7189e-6:", Ps - sub < Fr(7189, 10**6))
print("Ps < 7189e-6 without subtraction?", Ps < Fr(7189, 10**6))
# table entries in units 1e-8
for name, terms in (("S", [2*4*x**4, 2*168*x**6, 2*1428*x**8, 2*67524*x**10, 2*1636214*x**12/d]),
                    ("Z", [2*24*x**6, 2*4*x**8, 2*360*x**10, 2*5114*x**12, 2*804974*x**14/d]),
                    ("H", [4*x**4, 712*x**8, 27010*x**10, 515800*x**12, 4*804974*x**14/d])):
    print(name, [float(t * 10**8) for t in terms])
# constants of the split bounds
def six(r, C):
    return 6 * 5**r + 16 * sum((r - i) * 5**(r - i - 1) * C[2*i] for i in range(2, r))
Cord = {4: 4, 6: 168, 8: 1428, 10: 67524}
C0 = {4: 0, 6: 24, 8: 4, 10: 360, 12: 5114}
print("ordinary r=6:", six(6, Cord), " marked r=6:", six(6, C0), " marked r=7:", six(7, C0))
print("ordinary r=5 (formula):", six(5, Cord))
def per_arc(r, C):
    return 5**r + 4 * sum((r - i) * 5**(r - i - 1) * C[2*i] for i in range(2, r))
print("D6* per arc:", per_arc(6, C0), " D7* per arc:", per_arc(7, C0))
# spectral bound C10
v = sp.symbols('v')
poly = sp.expand((36 - v) * (v**2 - 18*v + 42)**2)
mom = {0: 1, 1: 6, 2: 70, 3: 1164, 4: 23734}
coeffs = sp.Poly(poly, v).all_coeffs()[::-1]  # increasing
# poly >= 0 on [0,36]: sum c_j <v^j> >= 0, solve for <v^5> (coefficient of v^5 is -1)
c5 = coeffs[5]
rest = sum(coeffs[j] * mom[j] for j in range(5))
v5max = Fr(int(rest), int(-c5)) if c5 < 0 else None
print("poly coeffs", coeffs, " <v^5> <=", v5max)
# p_n recurrence in lambda, expressed in v = lambda^2
lam = sp.symbols('lam')
p = [sp.Integer(2), lam]
for n in range(2, 11):
    p.append(sp.expand(lam * p[-1] - 5 * p[-2]))
p10 = sp.Poly(sp.expand(p[10]).subs(lam**2, v), v) if False else None
p10v = sp.Poly(sp.expand(p[10]), lam)
cv = [p10v.coeff_monomial(lam**(2*k)) for k in range(6)]
print("p10 coeffs in v:", cv)
p2k = {}
for k in (2, 3, 4):
    pk = sp.Poly(sp.expand(p[2*k]), lam)
    p2k[2*k] = 4 + sum(pk.coeff_monomial(lam**(2*j)) * mom[j] for j in range(k + 1))
print("C_4,C_6,C_8 from moments:", p2k)
C10b = 4 + sum(cv[j] * mom[j] for j in range(5)) + cv[5] * v5max
print("C10 bound:", C10b)
# moments of A^2 from walk counts: check <v^j> as closed walk numbers is done in walks2.py
# --- L and the bracket ---
a = Fr(719, 100000); b = Fr(1, 100000); c = a + b; s = Fr(9, 1250); vs = Fr(251, 25000)
L = 2*c + s + vs - 3*(c + s)/10
print("c =", c, " s =", s, " L =", L, " == 683/25000:", L == Fr(683, 25000))
def A_bounds(j, t, N=40):
    # A_j = sum_b t^b j!/(b!(j+b)!) ; lower = partial sum to N, upper adds geometric tail
    import math
    term = Fr(1)  # b=0 term: j!/(0! j!) = 1
    tot = Fr(0)
    for bb in range(N):
        tot += term
        term = term * t / ((bb + 1) * (j + bb + 1))
    ratio = t / ((N + 1) * (j + N + 1))
    return tot, tot + term / (1 - ratio)
def r1_bounds(beta):
    t = beta**2 / 4
    A2l, A2u = A_bounds(2, t); A1l, A1u = A_bounds(1, t)
    return beta/4 * A2l / A1u, beta/4 * A2u / A1l
def exp_bounds(z, N=30):
    # e^{-z} for small z>0: alternating series bounds
    tot = Fr(0); term = Fr(1); lo = hi = None
    for k in range(N):
        tot += term
        term = -term * z / (k + 1)
    # error < |term|
    return tot - abs(term), tot + abs(term)
el, eu = exp_bounds(L)
tgt_lo, tgt_hi = x * el, x * eu
b1, b2 = Fr(76532, 100000), Fr(76533, 100000)
r_lo1, r_hi1 = r1_bounds(b1)
r_lo2, r_hi2 = r1_bounds(b2)
print("r1(76532e-5) <=", float(r_hi1), " x e^-L in [", float(tgt_lo), ",", float(tgt_hi), "]  r1(76533e-5) >=", float(r_lo2))
print("bracket: r1(b1) < x e^-L:", r_hi1 < tgt_lo, " r1(b2) > x e^-L:", r_lo2 > tgt_hi)
print("y = beta/4 at 76533e-5 < x:", b2 / 4 < x)
# note's own hand bounds
print("note: r1 < 1868253e-7 at b1:", r_hi1 < Fr(1868253, 10**7), "; r1 > 1868257e-7 at b2:", r_lo2 > Fr(1868257, 10**7))
print("note: 1868253e-7 < x(1-L+L^2/2-L^3/6):", Fr(1868253, 10**7) < x*(1 - L + L**2/2 - L**3/6),
      "; x(1-L+L^2/2-L^3/6+L^4/24) < 1868257e-7:", x*(1 - L + L**2/2 - L**3/6 + L**4/24) < Fr(1868257, 10**7))
# mpmath diagnostic for beta_*
mp.mp.dps = 40
tgt = mp.mpf(24)/125 * mp.e**(-mp.mpf(683)/25000)
bs = mp.findroot(lambda B: mp.besseli(2, B)/mp.besseli(1, B) - tgt, 0.765)
print("beta_* (mpmath) =", bs)
# Haar moments, A_1 normalisation
th = sp.symbols('th')
dens = 2/sp.pi * sp.sin(th)**2
M = {m: sp.integrate(dens * sp.cos(th)**m, (th, 0, sp.pi)) for m in (2, 4, 10)}
print("Haar moments of u=tr g/2:", M)
z = sp.symbols('z')
A1ser = sp.series(sp.integrate(dens * sp.exp(z*sp.cos(th)).series(z, 0, 9).removeO(), (th, 0, sp.pi)), z, 0, 9)
print("A_1 series:", A1ser, "  2 I_1(z)/z series:", sp.series(2*sp.besseli(1, z)/z, z, 0, 9))
# x^2 > 1/28 and 28^6
print("x^2 > 1/28:", x**2 > Fr(1, 28), " 28^6 =", 28**6)
# falsifier subtraction claim e^{-23 v*} >= 1-23 v* > 3/4
print("1-23 v* =", float(1 - 23*vs), "> 3/4:", 1 - 23*vs > Fr(3, 4))
