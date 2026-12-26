#!/usr/bin/env python3
"""Guide computation (not a proof step) for repair 2522.

Free massless real scalar in four Euclidean dimensions with the stress
    J_ab = d_a phi d_b phi - (1/2) delta_ab (d phi)^2 - xi (d_a d_b - delta_ab box) phi^2 .
Exact Wick contraction with G(x) = 1/(4 pi^2 x^2), then the rest projection
    Z_AB(t) = (2 pi)^-3 * integral over R^3 of <A(x,t) B(0)>  (connected),
for A, B among D (trace), X = J_11 - J_22, Y_i = J_ii - J_44.
Prints t^5 Z_AB as exact expressions in pi and xi.
Everything is exact rational arithmetic in sympy; no floating point enters.
"""
import itertools
import sympy as sp

x1, x2, x3, x4 = X = sp.symbols('x1 x2 x3 x4', real=True)
xi = sp.Symbol('xi', real=True)
S = x1**2 + x2**2 + x3**2 + x4**2
G = 1 / (4 * sp.pi**2 * S)

_dcache = {}


def dG(idx):
    """Derivative of G with respect to the sorted index tuple idx."""
    idx = tuple(sorted(idx))
    if idx not in _dcache:
        if not idx:
            _dcache[idx] = G
        else:
            _dcache[idx] = sp.together(sp.diff(dG(idx[:-1]), X[idx[-1]]))
    return _dcache[idx]


def W(alpha, gamma):
    """<d^alpha phi(x) d^gamma phi(0)> = (-1)^|gamma| d^(alpha+gamma) G(x)."""
    return (-1) ** len(gamma) * dG(tuple(alpha) + tuple(gamma))


# A bilinear operator is a list of (coefficient, alpha, beta): coefficient * d^alpha phi * d^beta phi.
def bilinear_J(a, b):
    terms = [(sp.Integer(1), (a,), (b,))]
    if a == b:
        for c in range(4):
            terms.append((-sp.Rational(1, 2), (c,), (c,)))
    # -xi d_a d_b (phi^2) = -xi (2 d_a d_b phi * phi + 2 d_a phi d_b phi)
    terms.append((-2 * xi, (a, b), ()))
    terms.append((-2 * xi, (a,), (b,)))
    if a == b:
        # + xi box (phi^2) = xi * sum_c (2 d_c d_c phi * phi + 2 d_c phi d_c phi)
        for c in range(4):
            terms.append((2 * xi, (c, c), ()))
            terms.append((2 * xi, (c,), (c,)))
    return terms


def add(*ops):
    out = []
    for coef, op in ops:
        out += [(coef * c, al, be) for (c, al, be) in op]
    return out


def corr(A, B):
    """Connected two-point function <A(x) B(0)> by Wick's theorem."""
    tot = 0
    for (ca, al, be) in A:
        for (cb, ga, de) in B:
            tot += ca * cb * (W(al, ga) * W(be, de) + W(al, de) * W(be, ga))
    return sp.factor(sp.together(tot))


def dfact(n):
    return sp.Integer(1) if n <= 0 else n * dfact(n - 2)


def rest_integral(C):
    """(2 pi)^-3 * integral over (x1,x2,x3) of C at x4 = 1, exactly.

    C must be P(x)/(c * S^n) with P a polynomial. Monomials are integrated over
    the unit 2-sphere with the standard even-moment formula, and then radially with
    integral_0^oo rho^(2+m) (1+rho^2)^-n d rho = Gamma(p) Gamma(n-p) / (2 Gamma(n)), p = (m+3)/2.
    """
    num, den = sp.fraction(sp.together(C))
    den = sp.factor(den)
    # read off the power of S in the denominator
    n = 0
    rest = den
    while True:
        q, r = sp.div(sp.expand(rest), sp.expand(S), *X)
        if r == 0:
            rest = q
            n += 1
        else:
            break
    const = sp.simplify(rest)
    assert not const.free_symbols & set(X), const
    P = sp.Poly(sp.expand(num.subs(x4, 1)), x1, x2, x3)
    total = 0
    for (a, b, c), coef in P.terms():
        if a % 2 or b % 2 or c % 2:
            continue
        m = a + b + c
        ang = dfact(a - 1) * dfact(b - 1) * dfact(c - 1) / dfact(m + 1)  # mean over S^2
        p = sp.Rational(m + 3, 2)
        qq = n - p
        assert qq > 0, (m, n)
        radial = 4 * sp.pi * sp.gamma(p) * sp.gamma(qq) / (2 * sp.gamma(p + qq))
        total += coef * ang * radial
    return sp.simplify(sp.simplify(total / const) / (2 * sp.pi) ** 3)


J = {(a, b): bilinear_J(a, b) for a in range(4) for b in range(4)}
D = add(*[(1, J[(a, a)]) for a in range(4)])
Xop = add((1, J[(0, 0)]), (-1, J[(1, 1)]))
Y1 = add((1, J[(0, 0)]), (-1, J[(3, 3)]))
Y2 = add((1, J[(1, 1)]), (-1, J[(3, 3)]))
J44 = J[(3, 3)]

results = {}
for name, (A, B) in {
    'D,D': (D, D), 'X,X': (Xop, Xop), 'Y1,Y2': (Y1, Y2), 'J44,J44': (J44, J44),
    'J44,D': (J44, D), 'J11,J22': (J[(0, 0)], J[(1, 1)]),
}.items():
    C = corr(A, B)
    val = sp.factor(rest_integral(C))
    results[name] = val
    print(f't^5 Z[{name}] =', val)

wD, wX, wK = results['D,D'], results['X,X'], results['Y1,Y2']
print('check trace value         :', sp.simplify(wD - 3 * (1 - 6 * xi) ** 2 / (32 * sp.pi ** 5)))
print('check spin-two value      :', sp.simplify(wX - 1 / (160 * sp.pi ** 5)))
print('check K = Z_D/9 - Z_X/6   :', sp.simplify(wK - (wD / 9 - wX / 6)))
print('check K closed form       :', sp.simplify(wK - (10 * (1 - 6 * xi) ** 2 - 1) / (960 * sp.pi ** 5)))
print('pointwise <D D> x^8 pi^4  :', sp.simplify(corr(D, D) * S ** 4 * sp.pi ** 4))

# Conformal two-point structure: <J_mn(x) J_rs(0)> = C_T I_{mn,rs}(x) / x^8,
# I_{mn,rs} = (I_mr I_ns + I_ms I_nr)/2 - delta_mn delta_rs / 4, I_mn = delta_mn - 2 x_m x_n / x^2.
CT = sp.Symbol('C_T', positive=True)


def Imn(m, n):
    return (1 if m == n else 0) - 2 * X[m] * X[n] / S


def conf(m, n, r, s):
    return CT * ((Imn(m, r) * Imn(n, s) + Imn(m, s) * Imn(n, r)) / 2
                 - sp.Rational(1, 4) * (1 if m == n else 0) * (1 if r == s else 0)) / S ** 4


cXX = sp.together(conf(0, 0, 0, 0) + conf(1, 1, 1, 1) - 2 * conf(0, 0, 1, 1))
print('conformal t^5 Z[X,X]      =', sp.factor(rest_integral(cXX)))
print('  at C_T = 1/(3 pi^4)     =', sp.simplify(rest_integral(cXX).subs(CT, 1 / (3 * sp.pi ** 4))))
cDD = sp.together(sum(conf(m, m, r, r) for m in range(4) for r in range(4)))
print('conformal trace two-point =', sp.simplify(cDD))
cK = sp.together(conf(0, 0, 1, 1) - conf(0, 0, 3, 3) - conf(3, 3, 1, 1) + conf(3, 3, 3, 3))
print('conformal t^5 K           =', sp.factor(rest_integral(cK)))
