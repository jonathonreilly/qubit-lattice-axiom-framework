# Exact rational re-check of row 2157 "Scalar verification of (3)" and prefactor,
# plus normalisation checks by an independent route (sympy integration), and
# Q5 threshold computations (mpmath, high precision; diagnostic, not a proof step).
from fractions import Fraction as Fr
import sympy as sp
import mpmath as mp

out = []
def rec(s): print(s); out.append(s)

# ---- normalisations: Haar moments of u = cos(theta) with density (2/pi) sin^2 ----
th = sp.symbols('theta')
def M(n):
    return sp.integrate(sp.cos(th)**n * sp.Rational(2) / sp.pi * sp.sin(th)**2, (th, 0, sp.pi))
rec(f"M2={sp.nsimplify(M(2))}, M4={sp.nsimplify(M(4))}, M10={sp.nsimplify(M(10))}")
assert sp.simplify(M(2) - sp.Rational(1, 4)) == 0
assert sp.simplify(M(10) - sp.Rational(21, 512)) == 0
# also as Haar on S^3: first coordinate x1 of uniform point on S^3 has same law as cos(theta)
# (trace/2 of SU(2) = x1). Check E x1^2 = 1/4 via symmetry: sum x_i^2 = 1 over 4 coords.
rec("S^3 coordinate second moment = 1/4 by symmetry (4 coords, sum of squares 1)")

# A_1(z) = int e^{z u} dg = 2 I_1(z)/z ; series from moments: sum M_n z^n / n!
z = sp.symbols('z')
ser_moments = sum(M(2*k) * z**(2*k) / sp.factorial(2*k) for k in range(0, 5))
ser_bessel = sp.series(2*sp.besseli(1, z)/z, z, 0, 9).removeO()
assert sp.simplify(sp.expand(ser_moments - ser_bessel)) == 0
rec(f"A_1 series (moments) == 2 I_1(z)/z through z^8; [z^2]A_1 = {sp.expand(ser_bessel).coeff(z,2)}")
assert sp.expand(ser_bessel).coeff(z, 2) == sp.Rational(1, 8)
# derivative of log A_1: beta/4 - beta^3/96
d = sp.series(sp.diff(sp.log(ser_bessel), z), z, 0, 5).removeO()
rec(f"d/dz log A_1 = {d}")

# GL3 / d_k identity: b_k k!/2^k = (z/4)^k A_{k+1}/A_1 with b_k = (k+1) I_{k+1}/I_1
for k in range(1, 4):
    bk = (k+1) * sp.besseli(k+1, z) / sp.besseli(1, z)
    def A(n):
        return sum(sp.factorial(n) / (sp.factorial(h) * sp.factorial(n+h)) * (z**2/4)**h for h in range(8))
    lhs = sp.series(bk * sp.factorial(k) / 2**k, z, 0, 10).removeO()
    rhs = sp.series((z/4)**k * A(k+1) / A(1), z, 0, 10).removeO()
    assert sp.simplify(sp.expand(lhs - rhs)) == 0
rec("d_k(z) = b_k k!/2^k = (z/4)^k A_{k+1}/A_1 checked as series through z^9, k=1..3")

# ---- (3) on the disc |z-71/100| <= 1/10000 ----
rho = Fr(1, 10000); beta = Fr(71, 100)
zmax = beta + rho; zre = beta - rho
assert zmax == Fr(7101, 10000) and zre == Fr(7099, 10000)
y = zmax / 4
assert y == Fr(7101, 40000) and y < Fr(9, 50)
t = zmax**2 / 4
assert t < Fr(19, 150)
# A_2 upper bound: successive term ratio t/((j+1)(j+3)) <= t/8 for j>=1; first correction t/3
tb = Fr(19, 150)
A2ub = 1 + (tb/3) / (1 - tb/8)
rec(f"A2 bound at t=19/150: {A2ub} = 1 + {A2ub-1}; claimed 1+152/3543 -> {A2ub-1 == Fr(152,3543)}")
assert A2ub < Fr(1043, 1000)
# A_1 lower bound: |A_1(z)| >= Re A_1(z) >= (1 - rho^2/2) A_1(Re z) >= (1-rho^2/2)(1 + w/8 + w^2/192)
w = zre**2
assert w > Fr(5039, 10000) and w**2 > Fr(1, 4)
A1lb = (1 - rho**2/2) * (1 + Fr(5039, 10000)/8 + Fr(1, 4)/192)
rec(f"A1 lower bound = {float(A1lb):.10f} vs 4257/4000 = {4257/4000}")
assert A1lb > Fr(4257, 4000)
r_ub = y * Fr(1043, 1000) / Fr(4257, 4000)
assert r_ub == Fr(7101*1043, 10000*4257)
assert r_ub < Fr(87, 500)
rec(f"20*87*4257 - 7101*1043 = {20*87*4257 - 7101*1043}")
s = Fr(3, 400); v = Fr(7, 500); a = Fr(3, 400); b = Fr(1, 2000); c = a + b; mu = Fr(25, 26)
assert c == Fr(1, 125)
expo = 2*c + s + v - c*mu/2
rec(f"exponent 2c+s+v-c*mu/2 = {expo} (claimed 7/208)")
assert expo == Fr(7, 208)
# log(30/29) >= 1/29 - 1/(2*29^2) = 57/1682
assert Fr(1, 29) - Fr(1, 2*29**2) == Fr(57, 1682)
assert Fr(57, 1682) > Fr(7, 208)
rec(f"57*208 - 7*1682 = {57*208 - 7*1682}")
assert Fr(87, 500) * Fr(30, 29) == Fr(9, 50)
rec("(3): y < x and r e^{7/208} < (87/500)(30/29) = 9/50: certified (strict since r < 87/500 strictly)")
# B < a, prefactor
B = Fr(73, 10000)
assert B < a
pref = B / rho**2
rec(f"prefactor B/rho^2 = {pref}")
assert pref == 730000
rec(f"b = {b} = 1/2000; mu = 1 - 1/26 = {1 - Fr(1,26)}")

# ---- side comparison (old uncut price fails) ----
lhs = Fr(71, 400) * Fr(25, 24) * Fr(881, 938) * Fr(83, 80)
rec(f"old-test product = 9/50 + {lhs - Fr(9,50)}; claimed 24841/144076800 -> {lhs - Fr(9,50) == Fr(24841,144076800)}")

# ---- high-precision numerics (diagnostic only) ----
mp.mp.dps = 40
def A1(zz): return 2*mp.besseli(1, zz)/zz
def A2(zz): return mp.mpf(2)*2*mp.besseli(2, zz)/(zz**2/ (mp.mpf(1)) ) / 4 * 2  # placeholder, replaced below
def An(n, zz):
    tt = zz**2/4
    return mp.nsum(lambda h: mp.factorial(n)/(mp.factorial(h)*mp.factorial(n+h))*tt**h, [0, mp.inf])
# sup over disc of A_2(|z|)/|A_1(z)| on a fine boundary+interior grid
best = 0
for kx in range(0, 41):
    for ky in range(0, 41):
        zz = mp.mpc(0.71 + (kx-20)*1e-4/20, (ky-20)*1e-4/20)
        if abs(zz - mp.mpf('0.71')) > mp.mpf('1e-4'): continue
        val = An(2, abs(zz))/abs(A1(zz))
        best = max(best, val)
r_num = mp.mpf('0.7101')/4 * best
rec(f"numeric sup r on disc ~ {mp.nstr(r_num, 12)}; r*e^(7/208) = {mp.nstr(r_num*mp.e**(mp.mpf(7)/208), 12)} vs 0.18")
r1 = lambda bb: mp.besseli(2, bb)/mp.besseli(1, bb)
rec(f"r_1(0.71) = I2/I1 = {mp.nstr(r1(mp.mpf('0.71')), 12)}")

# Q5 thresholds: largest beta with r_1(beta) * exp(E) <= 9/50 (real point only)
def beta_max(E):
    return mp.findroot(lambda bb: r1(bb)*mp.e**E - mp.mpf(9)/50, mp.mpf('0.7'))
sv = mp.mpf(3)/400 + mp.mpf(7)/500
aa = mp.mpf(3)/400
cases = {
  "no saving, b=1/1000 (row 2118 constants)": 2*(aa+mp.mpf(1)/1000) + sv,
  "no saving, b->0": 2*aa + sv,
  "row 2157 saving, b=1/2000, mu=25/26": 2*(aa+mp.mpf(1)/2000) + sv - (aa+mp.mpf(1)/2000)*mp.mpf(25)/26/2,
  "saving, b->0, mu->1 (limit of this lever, other constants fixed)": 2*aa + sv - aa/2,
  "saving, b=1/2000, mu=5/6 (periods>=6)": 2*(aa+mp.mpf(1)/2000) + sv - (aa+mp.mpf(1)/2000)*mp.mpf(5)/6/2,
}
for k, E in cases.items():
    rec(f"beta_max[{k}] = {mp.nstr(beta_max(E), 8)}  (exponent {mp.nstr(E, 8)})")

open(__file__.replace('.py', '.log'), 'w').write("\n".join(out) + "\n")
