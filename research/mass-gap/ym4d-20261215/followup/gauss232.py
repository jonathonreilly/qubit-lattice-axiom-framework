"""Exact Hermite coefficient controls for GP232, using rational rotations."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def check(k, d, s):
    # Basis is the unnormalized Wick monomial in Y,Z1 with Z1 degree h.
    # All inner products divided by prod(k_j!). U_j,V_j here are
    # the normalized columns in the note divided by sqrt(k_j).
    m = len(k)
    assert all(d[i]**2 + s[i]**2 == 1 for i in range(m))
    indices = list(product(*(range(t+1) for t in k)))
    def coefficient(i, t, h):
        if h < 0 or h > t:
            return F(0)
        return comb(t, h)*d[i]**(t-h)*s[i]**h
    def inner(a, b):
        return sum(a[h]*b[h]/prod(comb(t, u) for t, u in zip(k, h))
                   for h in indices)
    def rotated(j, h):
        # V_j inserts Z2_j=s_j Y_j-d_j Z1_j in the rotated tensor.
        return prod(coefficient(i, k[i], h[i]) if i != j else
                    s[i]*coefficient(i, k[i]-1, h[i])
                    - d[i]*coefficient(i, k[i]-1, h[i]-1)
                    for i in range(m))
    X = {h: rotated(-1, h) for h in indices}
    Y = {h: F(sum(h) == 0) for h in indices}
    U = [{h: F(sum(h) == h[j] == 1) for h in indices} for j in range(m)]
    V = [{h: rotated(j, h) for h in indices} for j in range(m)]
    p = inner(X, Y)
    assert p == prod(t**n for t, n in zip(d, k))
    ell = [inner(u, X) for u in U]
    assert ell == [inner(v, Y) for v in V]
    assert ell == [p*y/x for x, y in zip(d, s)]
    residual = []
    for j in range(m):
        residual.append({h: U[j][h]-V[j][h]-ell[j]*(X[h]-Y[h])/(1-p)
                         for h in indices})
        assert inner(residual[-1], X) == inner(residual[-1], Y) == 0
    for i, j in product(range(m), repeat=2):
        identity = F(i == j, k[i])
        assert inner(U[i], U[j]) == inner(V[i], V[j]) == identity
        assert inner(U[i], V[j]) == ell[i]*ell[j]/p-identity*p/d[i]**2
        gram = (ell[i]*ell[j]/(1-p*p)
                + p*inner(residual[i], residual[j])/(2*(1+p)))
        assert gram == identity*p*(1+p/d[i]**2)/(1+p)
        assert gram <= identity
        for alpha in (F(2), F(1,3)):
            gamma = 1 / alpha
            t = alpha**2 + gamma**2
            def weighted_column(j):
                # Project the weighted difference off both x and y.
                a = ell[j]*(alpha + gamma*p)/(1-p*p)
                b = -ell[j]*(gamma + alpha*p)/(1-p*p)
                return {h: alpha*U[j][h]-gamma*V[j][h]-a*X[h]-b*Y[h]
                        for h in indices}
            gram = (ell[i]*ell[j]/(1-p*p)
                    + p*inner(weighted_column(i), weighted_column(j))/(2+p*t))
            assert gram == identity*p*(t+2*p/d[i]**2)/(2+p*t)
            assert gram <= identity
    # Symmetric reading f=X+Y in the two marginal Hermites.
    score = sum(n*l*l for n, l in zip(k, ell))
    non_score = 1-p*p-score
    signed = -p*(1-p*p) + p*score
    assert non_score >= 0 and signed == -p*non_score
    if len(k) == 1 and k[0] == 2:
        assert non_score == (1-d[0]**2)**2 > 0
        assert signed == -d[0]**2*non_score


if __name__ == "__main__":
    d = (F(3,5), F(5,13), F(20,29))
    s = (F(4,5), F(12,13), F(21,29))
    cases = 0
    for m in range(1, 4):
        for k in product(range(1, 5), repeat=m):
            if sum(k) >= 2:
                check(k, d[:m], s[:m])
                cases += 1
    print("Exact signed Gaussian occupation checks:", cases)

    assert 1-F(1, 25)-18/F(9, 2)**2 == F(16, 225)
    assert 1-F(1, 25)-18/F(4)**2 < 0
    for lam, mu in product((F(119, 100), F(4), F(9, 2), F(6)), repeat=2):
        z = mu / lam
        assert z/(lam*mu) == 1/lam**2
        assert 1/(z*lam*mu) == 1/mu**2
