"""LD279. Rational threshold checks and finite path controls. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt


def thresholds():
    # log(10/9)>2/19 by the positive odd atanh series.
    g = F(2, 19)
    for k in (1, 4):
        assert (F(10, 9)**k - 1)**3 < F(23, 50) * (k*g - F(1, 10))
    assert 4*g/(3*(4*g - F(1, 10))) < F(4, 9)
    # exp(1/20) < 20/19 by the geometric series.
    assert F(20, 19**3) < F(3, 1000)
    assert F(475, 1000)**2 / 2 > F(1, 9)
    assert F(2, 19) > F(1, 10)


def mat(n, f):
    return [[f(i, h) for h in range(n)] for i in range(n)]


def multiply(A, B):
    r = range(len(A))
    return mat(len(A), lambda i, h: sum(A[i][u]*B[u][h] for u in r))


def check(R, j, rho, *, arcs):
    n = len(R)
    r = range(n)
    L = 4*j
    P = [mat(n, lambda i, h: int(i == h))]
    for _ in range(L):
        P.append(multiply(P[-1], R))
    Z = [sum(A[i][i] for i in r) for A in P]
    G = list(map(log, Z))
    g = [sqrt(P[L][i][i]) for i in r]
    I = rho**j * Z[j]
    assert 2*sum(arcs) == j
    tol = 2e-10

    def edge(i, h, a):
        return P[L-a][i][h]/(g[i]*g[h])

    def transition(i, h, a):
        return P[a][i][h]*P[L-a][i][h]/g[i]**2

    def bounds(y):
        assert abs(sum(w for w, _ in y) - 1) < tol
        assert sum(w*x for w, x in y) >= G[j] - tol
        for sign in (-1, 1):
            for b in (j, 3*j):
                D = j*(G[b]-G[L])/(L-b)
                assert sum(w*max(0, sign*(x-G[j])) for w, x in y) <= D + tol
        q = sum(w for w, x in y if x <= .1)
        if Z[j] >= 10/9:
            assert q < .46
        if G[j] <= .05:
            assert q > .997

    repeated = []
    for i, h in product(r, repeat=2):
        x = log(I) + j*log(edge(i, h, 1)/rho)
        alt = (R[i][h]*rho)**j/I
        exact = j/2*log(transition(i, h, 1)*transition(h, i, 1)) - log(alt)
        assert abs(exact-x) < tol
        repeated.append((P[1][i][h]*P[L-1][i][h]/Z[L], x))
    bounds(repeated)
    fresh, closed = [], []
    for path in product(r, repeat=len(arcs)+1):
        mu = g[path[0]]**2/Z[L]
        omega = P[L-j//2][path[0]][path[-1]]/Z[L]
        x = log(I)
        for i, h, a in zip(path, path[1:], arcs):
            mu *= transition(i, h, a)
            omega *= P[a][i][h]
            x += 2*log(edge(i, h, a)/rho**a)
        fresh.append((mu, x))
        closed.append((omega, x))
    bounds(fresh)
    bounds(closed)
    for t in (.25, .5, 1):
        moment = sum(w*exp(-t*x/2) for w, x in fresh)
        assert exp(-t*(G[j]+G[3*j]-G[L])/2)-tol <= moment <= exp(-t*G[j]/2)+tol
    # A missing raw Perron factor changes the mean by j log rho.
    assert abs(j*log(rho)) > 1
    return G[j], sum(w*x for w, x in repeated)


if __name__ == "__main__":
    thresholds()
    # Use a lazy two-state chain with possibly tiny stationary weight.
    for j, arcs in ((8, (1, 1, 2)), (16, (1, 2, 5)), (24, (2, 4, 6))):
        for t, b in ((.9, 1e-10), (.5, .25), (exp(-1/j**2), 1e-13)):
            v = [sqrt(1-b), sqrt(b)]
            R = mat(2, lambda i, h: t*(i == h)+(1-t)*v[i]*v[h])
            print(j, t, check(R, j, .67, arcs=arcs))
        # Strictly positive Gram transfer with constant Perron vector.
        R = [[.75, .15, .10], [.15, .75, .10], [.10, .10, .80]]
        print(j, "three", check(R, j, 1.7, arcs=arcs))
    # Wrong partition replacement misses many fast directions.
    q = 10**6
    x = 1/q
    assert log(1+q*x) > .69 and log(1+q*x**4)/4 < 1e-12
