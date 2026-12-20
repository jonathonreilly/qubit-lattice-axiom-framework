"""Exact finite diagnostics for MC106. Python 3.12 with SymPy 1.14."""
from fractions import Fraction as F
from itertools import product
from math import prod
from sympy import Matrix, Poly, Rational, factorial2, symbols, zeros


def powers():
    # Values are exponents in n. Products become sums, squares double.
    eta = F(1, 10000)
    u, t, v, lam = 3*eta, F(1, 100), F(4, 5), F(2)
    rmax = 1+u
    aux = max(-3*v/2, 2*u + max(v, rmax/2) - lam)
    assert aux < -F(7, 6)
    aux = -F(7, 6)
    B = 2*u + rmax/2 - lam
    # For (4), both sides are affine on each side of r = 1/4.
    for r in (F(0), F(1, 4), rmax):
        lhs = max(2*u + r + aux - lam, 2*u+r-2*lam,
                  (4*u-2*lam+max(-r, -lam))/2,
                  (4*u-2*lam-2*r)/2, (6*u+rmax/2-3*lam)/2,
                  (4*u+rmax-3*lam)/2)
        rhs = 4*u-lam+max(-r/2, -F(1, 8))
        assert lhs <= rhs
    for h in (0, 1):
        lhs = max(-h*rmax+B+aux, -h*rmax+B-lam,
                  (B-(2+2*h)*rmax-lam)/2, B-(1+h)*rmax,
                  (2*B-(1+2*h)*rmax-lam)/2)
        assert lhs < -(2+h)*rmax
    worst = {}
    for m in (1-eta, 1+eta):
        s = 2*m-lam
        terms = {
            "cutoff": 2*(m-rmax),
            "real": 2*m+rmax-2*lam,
            "packet": s+4*u+max(-m/2, -F(1, 8)),
            "face": m+B,
            "frame": max(v, 2*m+aux)-lam,
            "tail": s+4*u+max(-t/2, -F(1, 8)),
            "hessian": 2*s+4*u-2*t,
            "Taylor": max(s, 2*s)+10*u+10*t-lam,
            "conditional": max(s, 2*s)+8*t+aux,
            "squared-error": 14*eta-F(3, 1000),
            "smooth": 4*m-3*lam,
        }
        assert s+4*u <= 14*eta
        assert terms["tail"] < -F(3, 1000)
        assert max(terms.values()) < 0
        for k, a in terms.items():
            worst[k] = max(a, worst.get(k, a))
    print("Exponents", {k: str(a) for k, a in worst.items()})


def gaussian(poly, variables):
    def moment(k):
        return 0 if k % 2 else factorial2(k-1)
    return sum(c*prod(moment(k) for k in exps)
               for exps, c in Poly(poly, *variables).terms())


def adjoint():
    x, y, l, h = symbols("x y l h")
    # For a standard normal and D = (1+x**2) d/dx the score is x**3-x.
    # Choose the exterior parameter z freely. Check uncentered identities.
    def derivative(f):
        return (1+x*x)*f.diff(x)
    score = x**3-x
    cases = missed = 0
    for z, a in product(range(-4, 5), range(-3, 4)):
        X = z+x+z*x*x+a*x**3
        A = X-score
        E = lambda p: gaussian(p, (x,))
        good = A*A+2*derivative(X)-derivative(score)
        assert E(X*X) == E(good)
        missed += E(X*X) != E(good+derivative(score))
        cases += 1
    assert missed == cases
    print("Adjunction", cases, "missing-DY failures", missed)
    E = lambda p: gaussian(p, (x, y, l, h))
    def centered_square_cov(X, Y):
        return E(X*X*Y*Y)-E(X*X)*E(Y*Y)
    z = (3*x+4*y)/5
    private = centered_square_cov(x+l, z+h)
    shared = centered_square_cov(x+l, z+l)
    assert private == centered_square_cov(x, z) == Rational(18, 25)
    assert shared == Rational(128, 25)
    print("Private and shared", private, shared)


def projection():
    # Exact graph cochains. The local cycles are killed by the projection
    # onto gradients. The two bridges leave a nonzero cross projection.
    edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3),
             (0, 3), (1, 4)]
    D = zeros(8, 6)
    for i, (a, b) in enumerate(edges):
        D[i, a], D[i, b] = -1, 1
    A = D[:, 1:]
    P = A*(A.T*A).inv()*A.T
    assert P*P == P == P.T
    basis = [Matrix.eye(8)[:, i] for i in range(8)]
    def modify(i, k, j):
        block = 3*(i//3)
        cycle = sum(basis[block:block+3], zeros(8, 1))
        assert P*cycle == zeros(8, 1)
        return basis[i]-k*D[:, block+2]-j*cycle
    count = nonzero = internal = 0
    for i, j, g, h, l, k in product(range(3), range(3, 6), *([range(-1, 2)]*4)):
        u, v = modify(i, g, h), modify(j, l, k)
        assert (u.T*P*v)[0] == P[i, j]
        count += 1
        nonzero += int(P[i, j] != 0)
        internal += int((u.T*P*u)[0] != P[i, i])
    assert nonzero and internal
    print("Disjoint projections", count, "nonzero", nonzero, "self changes", internal)


if __name__ == "__main__":
    powers()
    adjoint()
    projection()
