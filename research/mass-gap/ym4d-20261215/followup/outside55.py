"""OF55. Finite bridge checks, not a Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import cos, sin, exp, pi, cosh, sinh

Q = F(49, 100)
K = F(5, 4)


def bracket(t, b, d):
    """Squared maximal correlation from indicators, trace and determinant."""
    ids = range(len(t))
    table = [[t[b][i]*t[i][k]*t[k][j]*t[j][d] for k in ids]
             for i, j in product(ids, repeat=2)]
    masses = list(map(sum, zip(*table)))
    total = sum(masses)
    diag = [sum(F(row[k]**2, sum(row)*masses[k]) for row in table) for k in ids]
    lower = max((total*a-u)/(total-u) for a, u in zip(diag, masses))
    upper = min(F(1), sum(diag)-1)
    if len(t) == 3:
        # One eigenvalue is 1. Iterate an upper root bound from the trace.
        d = [[sum(F(row[k]*row[l],sum(row)*masses[k]) for row in table)
              for l in ids] for k in ids]
        det = sum(d[0][k]*(d[1][k-2]*d[2][k-1]-d[1][k-1]*d[2][k-2]) for k in ids)
        for _ in range(3):
            if upper:
                upper = min(upper, sum(diag)-1-det/upper)
    assert 0 <= lower <= upper
    return lower, upper


def reciprocal(t, table):
    ids = range(len(t))
    def expectation(b, i, j):
        w = [t[i][d]*t[d][j] for d in ids]
        return sum(w[d]/(Q+K-table[b,d]) for d in ids)/sum(w)
    return max(expectation(b, i, j) for b, i, j in product(ids, repeat=3))


def exact():
    t = [[18, 5, 7], [5, 72, 78], [7, 78, 178]]
    assert 18*72 > 25 and 18*(72*178-78**2)-5*(5*178-7*78)+7*(5*78-7*72) > 0
    pairs = list(product(range(3), repeat=2))
    lower, upper = zip(*(bracket(t, *p) for p in pairs))
    paid = reciprocal(t, dict(zip(pairs, upper)))
    assert lower[0] > F(54, 100) and paid < F(4, 5)
    print("three-state lower on worst angle squared, upper on payment",
          f"{float(lower[0]):.7f}", f"{float(paid):.7f}")
    for e in (F(1,1000), F(1,10**6)):
        t = [[1-e-e**4, e, e**4], [F(1,2), F(1,2)-e, e],
             [e**3/2, e, 1-e-e**3/2]]
        p = [s/(1+4*e) for s in (1,2*e,2*e)]
        assert all(sum(row) == 1 for row in t)
        assert all(p[i]*t[i][j] == p[j]*t[j][i] for i,j in pairs)
        ray = (t[2][2]-p[2])/(1-p[2])
        lower, upper = zip(*(bracket(t, *ij) for ij in pairs))
        trans = {(i,j):sum(t[i][a]*t[a][b]*t[b][c]*t[c][j]
                            for a,b,c in product(range(3), repeat=3)) for i,j in pairs}
        avg = sum(p[i]*trans[i,j]*v for (i,j),v in zip(pairs,upper))
        bad = reciprocal(t, dict(zip(pairs, lower)))
        assert ray > 1-2*e and avg < F(27,100) and bad > F(4,5)
        assert abs(avg-F(7,27)) < 10*e
        print("rare bit Rayleigh, upper on unconditional mean, lower on payment",
              *(f"{float(x):.7f}" for x in (ray,avg,bad)))
    # Binary heat-bath bridge has linear prediction and saturates the threshold.
    for x in (F(1,3), F(9999,10000)):
        t = [[1+x,1-x],[1-x,1+x]]
        a = 2*x*x/(1+x*x)**2
        assert all(bracket(t,b,d) == (a,a) for b,d in product(range(2),repeat=2))
        assert ((1-x)**2/(1+x*x)-1)**2 == 2*a
        # Closing the stationary four-cycle of fresh binary refreshments.
        # With opposite endpoints the midpoint law is uniform by symmetry.
        step = [[(1+a)/2,(1-a)/2],[(1-a)/2,(1+a)/2]]
        fresh = sum(step[i][j]*step[j][k]*step[k][l]*step[l][i]
                    for i,j,k,l in product(range(2),repeat=4))
        stale = step[0][0]+step[1][1]
        assert fresh == 1+a**4 < stale
    # An initially tiny positive squared overlap dominates eventually.
    r, x, eta = F(1,3), F(9999,10000), F(1,10**50)
    def weight(w):
        return (1-eta)*r**(2*w)+eta*x**(2*w)
    assert weight(1)/weight(0) < F(1,8) and weight(201)/weight(200) > F(999,1000)
    print("binary sharpness and late overlap passed")


def ring():
    import numpy as np
    # Direct conjugation by the square root of the cyclic probability.
    t = np.array([[18.,5,7],[5,72,78],[7,78,178]])
    m = 5
    rows = list(product(range(3), repeat=m))
    pos = dict(zip(rows,range(len(rows))))
    w = np.array([np.prod([t[x[i-1],x[i]] for i in range(m)]) for x in rows])
    h = []
    for i in range(m):
        a = np.eye(len(rows))
        for j, x in enumerate(rows):
            z = [pos[x[:i]+(v,)+x[i+1:]] for v in range(3)]
            a[j,z] -= np.sqrt(w[j]*w[z])/w[z].sum()
        h.append(a)
    H = sum(h)
    assert np.linalg.norm(H@np.sqrt(w))/np.linalg.norm(np.sqrt(w)) < 1.e-12
    gap = np.linalg.eigvalsh(H)[1]
    assert gap > .5-float(Q)
    # Independent check of the square bound before scalar relaxation.
    t = [[int(e) for e in row] for row in t]
    c = {(b,d):float(bracket(t,b,d)[1]) for b,d in product(range(3),repeat=2)}
    E = np.zeros_like(H)
    for i in range(m):
        a = np.array([c[x[i-2],x[(i+2)%m]] for x in rows])
        E += h[i] @ (a[:,None]*h[i])
    B = sum(h[i]@h[(i+2)%m] for i in range(m))
    assert np.linalg.eigvalsh(H@H-.5*H+E-1.25*B)[0] > -1.e-10
    assert np.linalg.eigvalsh(float(Q)*H+1.25*B-E)[0] > -1.e-10
    print("five-row projection gap",f"{gap:.7f}")


def sphere():
    for r in (.01,1.,10.,100.):
        t = [pi*(i+.5)/2048 for i in range(2048)]
        w = [exp(r*(cos(u)-1))*sin(u)**2 for u in t]
        mean = sum(a*cos(u) for a,u in zip(w,t))/sum(w)
        var = sum(a*(cos(u)-mean)**2 for a,u in zip(w,t))/sum(w)
        assert abs(var-(1-3*mean/r-mean**2)) < 1.e-11 and var < mean/r < .25
    print("sphere variance identities passed")


def barriers():
    for a in (.02, .5, 3.):
        beta = 1/(6+cosh(a)+2*cosh(a/2))
        assert 9*beta < 1
        for j in (1,2,12):
            for left,right,f in [
                (-j,j,lambda y: cosh(a*y)/cosh(a*j)),
                (0,2*j,lambda y: sinh(a*(2*j-y))/sinh(2*a*j))]:
                for i in range(2*left+1,2*right):
                    y = i/2
                    if i%2:
                        g = 6*f(y)+6*f(y-.5)+6*f(y+.5)
                    else:
                        g = 12*f(y)+2*f(y-.5)+2*f(y+.5)+f(y-1)+f(y+1)
                    assert g*beta/2 <= f(y)*(1+1.e-12)
            v = sinh(a*j)/sinh(2*a*j)/cosh(a*j)
            x = exp(-a*j)
            assert abs(v-2*x*x/(1+x*x)**2) < 1.e-12
    print("Wilson slab barriers passed")


if __name__ == "__main__":
    exact()
    ring()
    sphere()
    barriers()
