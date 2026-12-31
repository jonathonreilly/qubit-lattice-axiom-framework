"""PL321 finite algebra controls. Exact rational arithmetic, no Wilson data."""
from fractions import Fraction as F

bit = (0, 1)


def sign(i):
    return 2 * i - 1


def reset(a, q):
    return [[q * (i == j) + (1 - q) * aj for j, aj in enumerate(a)]
            for i in range(len(a))]


def close_ratio(x, y):
    return x > 0 and y > 0 and max(x/y, y/x) <= 1 + F(1, 32)


def shells(e):
    # Middle Haar substitute with five points. Three points reproduce
    # polynomials through degree two, but not the quartic perturbation.
    z = [F(i, 2) for i in range(-2, 3)]
    pins = [z[i] for i in (0, 2, 4)]
    alpha = [F(1, 4), F(1, 2), F(1, 4)]
    quartic = sum(t**4 for t in z)/5
    b = lambda y,t: 1 + sign(y)*(t/2 + e*(t**4-quartic))
    a = lambda t,x: (1 + sign(x)*t/2)/2
    for y in bit:
        assert sum(b(y,t) for t in z) == 5
    g = [sum(s*b(y,t) for s,t in zip(alpha,pins)) for y in bit]
    assert (g[0] == g[1] == 1) == (e == 0)
    w = [[s*b(y,t)/g[y] for s,t in zip(alpha,pins)] for y in bit]
    true = [[sum(b(y,t)*a(t,x) for t in z)/5 for x in bit] for y in bit]
    approx = [[sum(w[y][i]*a(t,x) for i,t in enumerate(pins))
               for x in bit] for y in bit]
    assert (true == approx) == (e == 0)
    for y in bit:
        assert sum(w[y]) == sum(true[y]) == sum(approx[y]) == 1
        assert all(close_ratio(*uv) for uv in zip(true[y], approx[y]))
    prior = [F(1,3), F(2,3)]
    q = F(3,5)
    R = reset(prior,q)
    mass = lambda h: sum(prior[y]*h[y] for y in bit)
    idx = range(3)
    mu = [mass(v) for v in zip(*w)]
    assert sum(mu) == 1
    P, Ppin = [], []
    for i,t in enumerate(pins):
        cond = [prior[y]*w[y][i]/mu[i] for y in bit]
        pin = [prior[y]*b(y,t) for y in bit]
        pin = [v/sum(pin) for v in pin]
        assert all(close_ratio(*uv) for uv in zip(cond,pin))
        accepted = [pin[y]*min(g)/g[y] for y in bit]
        assert sum(accepted) >= F(31,32)
        assert [v/sum(accepted) for v in accepted] == cond
        for dist, out in ((cond,P), (pin,Ppin)):
            out.append([sum(dist[y]*R[y][u]*w[u][j]
                            for y in bit for u in bit) for j in idx])
            assert sum(out[-1]) == 1
    assert (P == Ppin) == (e == 0)
    assert all(close_ratio(P[i][j],Ppin[i][j]) for i in idx for j in idx)
    # With a two-point exterior the Gram has rank at most two.
    U = [[mu[i]*P[i][j] for j in idx] for i in idx]
    lam = sum(P[i][i] for i in idx)-1
    assert 0 < lam < q
    assert sum(P[i][j]*P[j][i] for i in idx for j in idx) == 1+lam**2
    assert sum(P[i][j]**2 for i in idx for j in idx) != 1+lam**2
    # The candidate is the full exterior indicator pair. Check the
    # projected matrix before the common diagonal mass normalization.
    G = [[prior[y]*R[y][u] for u in bit] for y in bit]
    det = G[0][0]*G[1][1]-G[0][1]**2
    inv = [[G[1][1]/det,-G[0][1]/det],[-G[0][1]/det,G[0][0]/det]]
    C = [[sum(G[y][u]*w[u][i] for u in bit) for i in idx] for y in bit]
    for i in idx:
        for j in idx:
            assert U[i][j] == U[j][i]
            assert U[i][j] == sum(C[y][i]*inv[y][u]*C[u][j]
                                   for y in bit for u in bit)
    assert U[0][0] != sum(C[y][0]**2 for y in bit)
    # Inner centered return bounded by the label return and then the
    # exterior return. The nonzero perturbation also tests the allowance.
    u = [r[1] for r in true]
    val = q*(mass([v*v for v in u])-mass(u)**2)/(mass(u)*(1-mass(u)))
    assert 0 < val <= lam if e == 0 else 0 < val <= (1+F(1,32))*lam+F(3,32)


def signs():
    for p in [F(1,2), F(1,10**32)]:
        a = [1-p,p]
        q = F(4,5)
        for wait in (0,1,8,63):
            v = q**(wait+1)
            P = reset(a,v)
            assert P[0][1]*P[1][0] == a[0]*P[0][1]**2/a[1]
            assert sum(P[i][i] for i in bit)-1 == v
            assert sum(P[i][j]*P[j][i] for i in bit for j in bit) == 1+v**2
            assert p*(P[1][1]-p) == v*p*(1-p)
            P2 = reset(a,v**2)
            assert sum(P[i][i]-P2[i][i] for i in bit) == v-v**2
    # At a fixed positive lag the rare bit is invisible to a bounded
    # indicator in the limit but retains its normalized eigenvalue.
    assert p*(1-p) < F(1,10**32)
    # A common redraw is not an independent conditional pair.
    assert reset(a,F(0))[1][1] == p < 1


if __name__ == "__main__":
    shells(F(0))
    shells(F(1,100))
    signs()
    print("PL321 exact finite controls passed")
