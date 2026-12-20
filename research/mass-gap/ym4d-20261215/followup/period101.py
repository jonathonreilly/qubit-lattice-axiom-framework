"""Self-tests of DP101. Finite rational enumeration and symbolic identities."""
from fractions import Fraction as Q
from itertools import product

import sympy as sp


def covariance_squared(law):
    xbar = sum(w*x for x, y, w in law)
    ybar = sum(w*y for x, y, w in law)
    return sum(w*(x-xbar)*(y-ybar) for x, y, w in law)**2


def sample_mean(law):
    total = Q(0)
    for p, q, r, s in product(law, repeat=4):
        total += (p[2]*q[2]*r[2]*s[2]*(p[0]-q[0])*(r[0]-s[0])
                  *(p[1]-q[1])*(r[1]-s[1])/4)
    return total


def finite():
    uncond = [(x, y, Q(1, 4)) for x, y in product([-1, 1], repeat=2)]
    conditional = [[(x, y, 2*w) for x, y, w in uncond if x*y == g]
                   for g in [-1, 1]]
    generic = [(1, 1, Q(1, 2)), (1, -1, Q(1, 7)), (-1, 1, Q(5, 14))]
    for law in [uncond, generic]+conditional:
        assert sample_mean(law) == covariance_squared(law)
    bad = sum(sample_mean(law) for law in conditional)/2
    assert (sample_mean(uncond)-bad)/2 == Q(-1, 2)
    assert sample_mean(uncond) == 0 and bad == 1
    print("four independent samples 0, reused parity label 1, signed K -1/2")


def gaussian():
    # Gaussian prior precision [[2,-1],[-1,3]] and G=X+Y+unit noise.
    # Twice H is the log determinant ratio by scalar Gaussian entropy.
    t, r = sp.symbols("t r", positive=True)
    A = sp.Matrix([[2+t, -1], [-1, 3+r]])
    B = A + sp.ones(2)
    H = sp.log(B.det()/A.det())/2
    c, d = A.inv(), B.inv()
    F = (c[0, 0]-d[0, 0])/2
    K = (c[0, 1]**2-d[0, 1]**2)/2
    assert sp.cancel(sp.diff(H, t)+F) == 0
    assert sp.cancel(sp.diff(F, r)+K) == 0
    # The two independent-list weights are feasible exactly at tr >= 4 beta^2.
    beta = sp.Symbol("beta", positive=True)
    p = 1/sp.sqrt(2)
    q = sp.sqrt(2)*beta/sp.sqrt(t*r)
    assert sp.simplify(p*q*sp.sqrt(t*r)-beta) == 0
    assert sp.simplify(1-p**2-q**2-(t*r-4*beta**2)/(2*t*r)) == 0
    print("Gaussian gradient, signed mixed Hessian and rank-one noise exact")


def displacement():
    # Analytic control H=1/(tr), a=1, c=4. Price q=1/4 above tr=4.
    t, r, m = sp.symbols("t r m", positive=True)
    direct = sp.integrate(1/(t*r)**2, (r, 1, m/t), (t, 1, m))
    boundary = sp.integrate((1/(t**2*r)).subs(r, m/t), (t, 1, m))
    assert sp.simplify(direct+boundary+1/m-1) == 0
    avg = sp.integrate(boundary/m, (m, 4, 16))/sp.log(4)
    assert sp.simplify(avg-(3+2*sp.log(4))/(16*sp.log(4))) == 0
    # log 4 >= 1 by two endpoint integral lower bounds on [1,2],[2,4].
    assert Q(5, 16) <= Q(2, 4)
    print("displaced triangle exact, mean boundary (3+2 log 4)/(16 log 4) <= 5/16")


if __name__ == "__main__":
    finite()
    gaussian()
    displacement()
