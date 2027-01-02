"""Refutation-style check of the logit/mean identities for the one-cell mark (row 2220).

Toy class: m cells on a cycle, a finite face variable between neighbouring cells,
uniform reference measure, positive cell factors A(u,v), B(u,v).  This has the same
algebraic structure as eq. (12) of gap-uvrate-astra62.md (product of positive
cell factors over a common face measure, linear interpolation per cell).
Exact rational arithmetic for C1, C2, C4; mpmath quadrature (50 digits) for C3,
which is a guide, not a proof step.
"""
import random
import sympy as sp
import mpmath as mp

mp.mp.dps = 50
random.seed(2220)
t, x = sp.symbols('t x', positive=True)
k = 3  # face alphabet


def rand_mat():
    return sp.Matrix(k, k, lambda i, j: sp.Rational(random.randint(1, 9), random.randint(1, 9)))


def J_poly(A, B, m):
    M = (1 - t) * A + t * B
    return sp.expand((M ** m).trace())


def p_of_t(A, B, m):
    M = (1 - t) * A + t * B
    return t * (B * M ** (m - 1)).trace() / (M ** m).trace()


def p_of_x(A, B, m):
    M = A + x * B
    return x * (B * M ** (m - 1)).trace() / (M ** m).trace()


A, B = rand_mat(), rand_mat()
m, q = 2, 3
ok = True

# C1: (p - t)/(t(1-t)) == (1/m) d/dt log J  (exact rational-function identity)
for mm in (m, q * m):
    lhs = (p_of_t(A, B, mm) - t) / (t * (1 - t))
    rhs = sp.diff(J_poly(A, B, mm), t) / (mm * J_poly(A, B, mm))
    c1 = sp.simplify(lhs - rhs) == 0
    print(f"C1 m={mm}: identity exact: {c1}")
    ok &= c1

# C2: average mark probability nondecreasing in s = log x: x dp/dx >= 0 at rational x
for mm in (m, q * m):
    dp = sp.diff(p_of_x(A, B, mm), x) * x
    vals = [dp.subs(x, sp.Rational(a, b)) for a in range(1, 40, 3) for b in (1, 7, 50)]
    c2 = all(v >= 0 for v in vals)
    print(f"C2 m={mm}: x dp/dx >= 0 at {len(vals)} rational points: {c2}, min={min(vals).evalf(6)}")
    ok &= c2


# C3: signed integral == difference of logit means == difference of log-mass ratios
def mpf_fun(expr, var):
    f = sp.lambdify(var, expr, 'mpmath')
    return lambda z: f(mp.mpf(z))


pm_t, pq_t = mpf_fun(p_of_t(A, B, m), t), mpf_fun(p_of_t(A, B, q * m), t)
I12 = mp.quad(lambda s: (pm_t(s) - pq_t(s)) / (s * (1 - s)), [0, mp.mpf(1) / 2, 1])
Jm, Jq = J_poly(A, B, m), J_poly(A, B, q * m)
logratio = lambda J, mm: mp.log(mp.mpf(sp.Rational(J.subs(t, 1)) / sp.Rational(J.subs(t, 0)))) / mm
rhs = logratio(Jm, m) - logratio(Jq, q * m)
pm_x, pq_x = mpf_fun(p_of_x(A, B, m), x), mpf_fun(p_of_x(A, B, q * m), x)


def one_minus_p_of_x(A, B, m):
    M = A + x * B
    return (A * M ** (m - 1)).trace() / (M ** m).trace()


def mean_logit(px, qx):
    # E X = int_0^inf (1-F) ds - int_-inf^0 F ds, F(s) = p(e^s); 1-F computed without cancellation.
    # Tails beyond |s| = 300 are below e^-250 (both tails are O(e^-|s|)).
    a = mp.quad(lambda s: qx(mp.e ** s), mp.linspace(0, 300, 31))
    b = mp.quad(lambda s: px(mp.e ** s), mp.linspace(-300, 0, 31))
    return a - b


qm_x, qq_x = mpf_fun(one_minus_p_of_x(A, B, m), x), mpf_fun(one_minus_p_of_x(A, B, q * m), x)
mu_m, mu_q = mean_logit(pm_x, qm_x), mean_logit(pq_x, qq_x)
print(f"C3 integral(12)={mp.nstr(I12, 20)}")
print(f"C3 log-mass form={mp.nstr(rhs, 20)}  mu_qm-mu_m={mp.nstr(mu_q - mu_m, 20)}")
print(f"C3 mu_m={mp.nstr(mu_m, 15)} vs -(1/m)log(J(1)/J(0))={mp.nstr(-logratio(Jm, m), 15)}")
c3 = abs(I12 - rhs) < mp.mpf('1e-30') and abs(I12 - (mu_q - mu_m)) < mp.mpf('1e-30') and abs(mu_m + logratio(Jm, m)) < mp.mpf('1e-30')
print(f"C3 agree to 1e-30: {c3}")
ok &= c3

# Control 1: wrong weight 1/t must NOT reproduce the identity
Iwrong = mp.quad(lambda s: (pm_t(s) - pq_t(s)) / s, [0, mp.mpf(1) / 2, 1])
ctrl1 = abs(Iwrong - rhs) > mp.mpf('1e-6')
print(f"Control 1 (weight 1/t) differs from identity: {ctrl1}  ({mp.nstr(Iwrong, 12)})")

# Control 2: without translation invariance a single-cell mark probability can decrease in s,
# while the average still increases.  Diagonal factors force all faces equal (state w in {0,1}).
cfac = sp.Rational(1, 1000)
cells = [(sp.diag(1, 1), sp.diag(10, sp.Rational(1, 100))),
         (sp.diag(1, cfac), sp.diag(sp.Rational(1, 100), 100 * cfac)),
         (sp.diag(1, 1), sp.diag(sp.Rational(1, 100), 100))]
Ms = [a + x * b for a, b in cells]
Z = (Ms[0] * Ms[1] * Ms[2]).trace()
p0 = x * (cells[0][1] * Ms[1] * Ms[2]).trace() / Z
pavg = x * sp.diff(Z, x) / (3 * Z)
v0 = [p0.subs(x, sp.Rational(a, 10)) for a in (3, 10)]
dav = [sp.diff(pavg, x).subs(x, sp.Rational(a, 100)) for a in range(30, 101, 5)]
found = v0[1] < v0[0] and all(d >= 0 for d in dav)
print(f"Control 2: single-cell p0(0.3)={sp.N(v0[0], 6)} > p0(1)={sp.N(v0[1], 6)}: {v0[1] < v0[0]}; "
      f"average nondecreasing on [0.3,1] grid: {all(d >= 0 for d in dav)}")
print("ALL CHECKS PASS" if ok and ctrl1 and found else "SOME CHECK FAILED")
