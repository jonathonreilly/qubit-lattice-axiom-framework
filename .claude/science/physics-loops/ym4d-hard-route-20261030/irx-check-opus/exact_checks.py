"""Exact rational recheck of row 1912 (gap-irx-dobrushin-astra62.md).

Own encoding by the checker (Opus 5.5). Every comparison uses fractions.Fraction.
Exponentials and sqrt(3) enter only through proved rational enclosures:
  e^y <= 1/(1-y) for 0 <= y < 1 (geometric series), and
  sqrt(3) >= 1732/1000 because 1732^2 = 2999824 < 3*10^6.
Run: python3 -I exact_checks.py   (no imports beyond fractions)
"""
from fractions import Fraction as F

fails = []


def ok(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" : " + detail) if detail else ""))
    if not cond:
        fails.append(name)


SQRT3_LO = F(1732, 1000)
assert 1732 ** 2 < 3 * 1000 ** 2


def exp_hi(y):
    """Proved upper bound for e^y, 0 <= y < 1."""
    assert 0 <= y < 1
    return 1 / (1 - y)


def K_hi(omega):
    """Upper bound for K(omega) = (e^{2w}+1)/8 + e^{2w}(e^{2w}-1)/(4 sqrt3)."""
    E = exp_hi(2 * omega)
    return (E + 1) / 8 + E * (E - 1) / (4 * SQRT3_LO)


def dec(q, n=8):
    return f"{float(q):.{n}f}"


# ---------------------------------------------------------------- Section 1
beta, om, s, rho = F(21, 100), F(1, 100), F(201, 200), F(1, 50)
K = K_hi(om)
q = 18 * s * beta * K + rho
ok("(3) single-link q < 997/1000", q < F(997, 1000), f"q <= {dec(q)}")
ok("(3) K(1/100) < 257/1000", K < F(257, 1000), dec(K))
# Wilson zero-radius limit 18*beta/4 < 1 iff beta < 2/9
ok("(2) zero radius gives 9beta/2", 18 * F(1, 4) == F(9, 2))


# norm (1) -> budgets for gauge-invariant terms on a graph with girth g:
# omega, p <= r * sup_{k>=g} 1/(k 2^k);  rho_s <= r * sup_{k>=g} (k-1) s^{k-1}/(k 2^k)
def sup_fac(g, s, kmax=400):
    om_f = max(F(1, k * 2 ** k) for k in range(g, kmax))
    rh_f = max(F(k - 1, k * 2 ** k) * s ** (k - 1) for k in range(g, g + 60))
    # monotone decrease after g: check ratio s k^2/(2(k^2-1)) < 1 for k >= g
    mono = all(s * k * k < 2 * (k * k - 1) for k in range(g, g + 60))
    return om_f, rh_f, mono


om3, rh3, mono3 = sup_fac(3, F(201, 200))
ok("girth 3: omega factor = 1/24", om3 == F(1, 24))
ok("girth 3: rho factor = s^2/12", rh3 == F(201, 200) ** 2 / 12 and mono3)
r = F(7, 30)
ok("r=7/30 single-link: omega <= 1/100", r * om3 <= F(1, 100), dec(r * om3))
ok("r=7/30 single-link: rho_s <= 1/50", r * rh3 <= F(1, 50), dec(r * rh3))

s4 = F(20001, 20000)
om4, rh4, mono4 = sup_fac(4, s4)
ok("girth 4: omega factor = 1/64", om4 == F(1, 64))
ok("girth 4: rho factor = 3s^3/64 < 47/1000", rh4 == 3 * s4 ** 3 / 64 and rh4 < F(47, 1000) and mono4,
   dec(rh4))

# ---------------------------------------------------------------- Section 3 (hand table)
x = F(11, 100)
lam = F(6, 5)
v = F(17, 10)
l = {"n": F(1), "e": lam}
d = {"n": 3 + lam, "e": F(4)}
vv = {"n": F(1), "e": v}
A, P, O, R = F(17, 4), F(87, 10), F(11, 4), F(9, 25)
U, Y, T = F(19, 5), F(22, 5), F(37, 100)
W, Z = F(4), F(23, 5)


def J(Pc, Ac, gi, ge):
    # rung with constant trial value Pc, spokes l*Ac; interior: 4 normals + 2 rungs;
    # end: 4 normals + end spoke (weight lam) + 1 rung
    return max(gi + x * (4 * Ac + 2 * Pc), ge + x * ((4 + lam) * Ac + Pc))


ok("return: parent-rung row J(P,A;4,4+lam) <= P", J(P, A, 4, 4 + lam) <= P, dec(J(P, A, 4, 4 + lam)))
ok("return: outward-rung row J(O,A;0,0) <= O", J(O, A, 0, 0) <= O, dec(J(O, A, 0, 0)))
for i in ("n", "e"):
    Bi = x * (d[i] * A + max(O, R * l[i] * A))
    ok(f"return spoke {i}: l+B+xP <= lA", l[i] + Bi + x * P <= l[i] * A, dec(l[i] + Bi + x * P))
    ok(f"return launch {i}: x(l+B) <= R l", x * (l[i] + Bi) <= R * l[i], dec(x * (l[i] + Bi)))
ok("phys: rung row J(Y,U;v,v) <= Y", J(Y, U, v, v) <= Y, dec(J(Y, U, v, v)))
for i in ("n", "e"):
    Ci = max(x * (d[i] * U + Y), T * l[i] + x * (d[i] + R * l[i]) * U)
    ok(f"phys spoke {i}: v+C+xY <= lU", vv[i] + Ci + x * Y <= l[i] * U, dec(vv[i] + Ci + x * Y))
    ok(f"phys launch {i}: x(v+C) <= T l", x * (vv[i] + Ci) <= T * l[i], dec(x * (vv[i] + Ci)))
ok("root: outward rung J(Z,W;v,v) <= Z", J(Z, W, v, v) <= Z, dec(J(Z, W, v, v)))
worst_norm_src = F(0)
for c in (1, 2):
    for i in ("n", "e"):
        lhs = vv[i] + c * T * l[i] + x * ((d[i] + c * R * l[i]) * W + (2 - c) * Z)
        ok(f"root spoke {i}, c={c}: (12)", lhs <= l[i] * W, dec(lhs))
    # normal source adjacent to a pinned neighbour (weight >= 1): subtract x W
    src = x * (1 + c * T + x * ((d["n"] + c * R) * W + (2 - c) * Z - W))
    worst_norm_src = max(worst_norm_src, src)
ok("normal-source event price < 191/500", worst_norm_src < F(191, 500), dec(worst_norm_src))
planar_src = x * max(lam * W, Z)
ok("planar event price = 66/125", planar_src == F(66, 125))

# event counts (own enumeration in strip_model.py agrees; here the formulas)
N = 8
nN, nP = 2 * N * N, N * (N + 1)
ratio_N = (4 * N * N + 8 * N) * F(191, 500) / (nN * 1)
ratio_P = ((4 * N * (N - 1) + 8 * N) * F(191, 500) + (2 * (N - 1) + 4) * planar_src) / (nP * v)
ok("normal directional ratio <= 191/200", ratio_N <= F(191, 200), dec(ratio_N))
ok("planar directional ratio <= 83/85", ratio_P <= F(83, 85), dec(ratio_P))
alpha0 = F(83, 85)

# block constants for N = 8
b = 6 * N * N + 2 * N
n_planar_links = 2 * N * (N - 1) + 4 * N
n_normal_links = 4 * N * N
ok("b = 400", b == 400 and n_planar_links + n_normal_links == b)
D = 2 * (n_planar_links * v + n_normal_links)
ok("D = 5008/5", D == F(5008, 5))
nmin_v = min(nN * 1, nP * v)
ok("n_+/min(n v) = 160/153", F(nN) / nmin_v == F(160, 153))

# ---------------------------------------------------------------- Section 4
Jst = F(36, 5)
ok("child spoke: U + x A J* <= J*", U + x * A * Jst <= Jst, dec(U + x * A * Jst))
ok("child rung: Y + x P J* < 12", Y + x * P * Jst < 12, dec(Y + x * P * Jst))
ok("child outward rung (leaf): Y + x O J* < 12", Y + x * O * Jst < 12, dec(Y + x * O * Jst))
ok("child end spoke: lam J* <= 12", lam * Jst <= 12)
ok("root caps <= 12", max(W, lam * W, Z) <= 12)
ratios = [Jst / 1, lam * Jst / v, (Y + x * P * Jst) / v, (Y + x * O * Jst) / v, W, lam * W / v, Z / v]
ok("z_i/v_i <= 36/5 on every state class", max(ratios) <= Jst, dec(max(ratios)))

# (16) at beta = 219/500
om16, s16, rho16 = F(1, 2000), F(20001, 20000), F(1, 2000)
K16 = K_hi(om16)
ok("(16) K(1/2000) < 251/1000", K16 < F(251, 1000), dec(K16))
ok("(16) x = beta K < 11/100", F(219, 500) * K16 < x, dec(F(219, 500) * K16))
s11 = s16 ** 11
ok("(16) s^11 < 1001/1000", s11 < F(1001, 1000), dec(s11, 10))
q13 = s11 * (alpha0 + 12 * F(160, 153) * rho16) / (1 - 12 * rho16)
ok("(16) q_strip < 99/100", q13 < F(99, 100), dec(q13))


def q17(beta, omega, s, rho):
    Kh = K_hi(omega)
    tau = max(F(1), s * beta * Kh / x)
    den = 1 - F(31, 5) * (tau - 1) - 12 * rho
    assert den > 0
    return (alpha0 * tau + 12 * F(160, 153) * rho) / den, tau


qa, ta = q17(F(11, 25), F(1, 2000), s16, F(1, 2000))
ok("box after (17): beta=11/25 q* < 999/1000", qa < F(999, 1000), f"q*={dec(qa)} tau={dec(ta, 8)}")
ok("box after (17): tau < 1 + 13/10000", ta < 1 + F(13, 10000))
qb, tb = q17(F(219, 500), F(1, 500), s16, F(9, 10000))
ok("(20): beta=219/500 q* < 999/1000, tau = 1", qb < F(999, 1000) and tb == 1, dec(qb))
# radius in norm (1): square geometry girth 4
r1 = F(1, 50)
qc, tc = q17(F(219, 500), r1 * om4, s16, r1 * rh4)
ok("r=1/50 at 219/500: q* < 9999/10000", qc < F(9999, 10000) and tc == 1, dec(qc, 10))
r2 = F(1, 64)
qd, td = q17(F(11, 25), r2 * om4, s16, r2 * rh4)
ok("r=1/64 at 11/25: q* < 9999/10000", qd < F(9999, 10000), f"q*={dec(qd, 10)} tau={dec(td, 10)}")
ok("r=1/64 at 11/25: tau < 1 + 63/100000", td < 1 + F(63, 100000))
# margins
print("margin 1-q* at r=1/50, 219/500:", dec(1 - qc, 10))
print("margin 1-q* at r=1/64, 11/25:", dec(1 - qd, 10))

# (18) limit
tau_lim = (1 + F(31, 5)) / (alpha0 + F(31, 5))
ok("(18) tau limit = 306/305", tau_lim == F(306, 305))
ok("(18) beta limit = 3366/7625", F(11, 25) * tau_lim == F(3366, 7625), dec(F(3366, 7625), 10))

# (21) transfer with Delta = 2/85, b=400, h=11
Dl = F(2, 85)
ok("(21) at 11/25: r = 1/1088000, s = 1+1/3740",
   Dl / (64 * 400) == F(1, 1088000) and Dl / (8 * 11) == F(1, 3740))


# general (21) algebra at worst case u = Delta/64
def chk21(Dl):
    u = Dl / 64
    mult = (1 + 6 * u) / (1 - 2 * u)
    inner = mult * (1 - Dl) + 6 * u
    return mult <= 1 + Dl / 7 and inner <= 1 - 3 * Dl / 4 and inner / (1 - Dl / 8) <= 1 - Dl / 2


ok("(21) algebra for Delta in {1, 1/2, 2/85, 1e-3, 2^-234}",
   all(chk21(t) for t in (F(1), F(1, 2), F(2, 85), F(1, 1000), F(1, 2 ** 234))))

# ---------------------------------------------------------------- Section 6: 5041 tail
y, t = F(51, 400), F(5041, 5100)
ok("paired tail: (128/1000)(1-y^2) < t y", F(128, 1000) * (1 - y * y) < t * y)
ok("paired tail: (16/1000)(1-y^2) < t y^2", F(16, 1000) * (1 - y * y) < t * y * y)
ok("Carbon error term 46135/2^31 = 80/2^34 + 11520*2050/2^40",
   F(46135, 2 ** 31) == F(80, 2 ** 34) + F(11520 * 2050, 2 ** 40))

# adjoint example
ok("adjoint at 219/500: |bA|<=1/27000 gives omega<=1/500, rho<=9/10000 (s=1+1/20000)",
   4 * F(1, 27000) <= F(1, 500) and 24 * s16 * F(1, 27000) <= F(9, 10000))
ok("adjoint at 11/25: |bA|<=1/50000 gives omega, rho <= 1/2000",
   4 * F(1, 50000) <= F(1, 2000) and 24 * s16 * F(1, 50000) <= F(1, 2000))

print()
print("FAILURES:", fails if fails else "none")
