"""TR319. Finite controls using fractions and outward integer square roots only."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt

D = 10**70


def roots(x):
    assert x >= 0
    a = isqrt(x.numerator * D * D // x.denominator)
    lo, hi = F(a, D), F(a + 1, D)
    assert lo * lo <= x < hi * hi
    return lo, hi


def audit(pi, transition, b, p, w, r, label):
    """Enumerate both window laws from the transition, with no Perron fitting."""
    u, d = b // 2 - 2*w, p // 2 - w
    n, j = u + 2*d, b - 6*w - 2*r
    assert p >= b > 8*w and p % 2 == b % 2 == 0 and 1 <= r < u-w
    assert d+w < n and d-w >= u and j < p < n
    S = range(len(pi))
    assert sum(pi) == 1
    for x in S:
        assert sum(transition[x]) == 1
        for y in S:
            assert 0 < pi[x]*transition[x][y] == pi[y]*transition[y][x]

    @lru_cache(None)
    def step(t, x, y):
        if t == 1:
            return transition[x][y]
        a = t // 2
        return sum(step(a, x, z)*step(t-a, z, y) for z in S)

    def k(t, x, y):
        return step(t, x, y) / pi[y]

    def Z(t):
        return sum(step(t, x, x) for x in S)

    # X1,Y1,X2,Y2,z at times 0,w,u,u+w,u+d.
    # Compute the entire cyclic mass and both reduced marginals independently.
    mass = F(0)
    wrong_reverse = False
    for x, a, y, c, z in product(S, repeat=5):
        joint = (step(w,x,a)*step(u-w,a,y)*step(w,y,c)
                 *step(d-w,c,z)*step(d,z,x))
        mass += joint
        xz = step(u,x,y)*step(d,y,z)*step(d,z,x)
        yz = step(u,a,c)*step(d-w,c,z)*step(d+w,z,a)
        fw = k(u-w,a,y)*k(d-w,c,z)/(k(u,x,y)*k(d,y,z))
        rv = k(d,z,x)*k(u-w,a,y)/(k(d+w,z,a)*k(u,a,c))
        assert joint == xz*step(w,x,a)*step(w,y,c)*fw
        assert joint == yz*step(w,a,x)*step(w,c,y)*rv
        # Wrong arc d-w instead of d+w must be detected.
        wrong_reverse |= (joint != yz*step(w,a,x)*step(w,c,y)*rv
                          *k(d+w,z,a)/k(d-w,z,a))
    assert mass == Z(n) and wrong_reverse

    # Endpoint probabilities of P, Q by two disjoint sewings, unnormalized.
    # x,y are one pair of ends, X,Y the other. Conditional interiors cancel.
    pp = qq = lo = hi = tlo = thi = F(0)
    for x, y, X, Y in product(S, repeat=4):
        P = step(u,x,y)*step(2*w,y,Y)*step(u,Y,X)*step(2*w,X,x)
        Q = (step(2*w,x,X)*step(2*d,X,x)
             *step(2*w,y,Y)*step(2*d,Y,y))
        pp += P
        qq += Q
        a, c = roots(P*Q)
        lo += a
        hi += c
        weight = pi[x]*pi[y]*step(2*w,x,X)*step(2*w,y,Y)
        for z in S:
            hx = k(u,x,y)*k(d,x,z)*k(d,y,z)
            hX = k(u,X,Y)*k(d,X,z)*k(d,Y,z)
            a, c = roots(hx*hX)
            tlo += weight*pi[z]*a
            thi += weight*pi[z]*c
    assert pp == Z(b) and qq == Z(p)**2
    assert lo > thi                  # Cauchy, strict on these controls
    assert (tlo/Z(n))**(r+w) >= (Z(n)/Z(j))**(4*w)   # (1)
    assert Z(p)**(n-j) <= Z(j)**(n-p)*Z(n)**(p-j)    # interpolation
    assert hi < Z(p)                 # omitting the entire price would fail
    # Square to avoid any root in Z_b and then square again for the seed.
    denom = Z(b)**2*Z(p)**4
    if label == 'collapsing':
        assert hi**4 < F(79,100)*denom
    if label == 'gapped':
        assert lo**4 > F(79,100)*denom
    print(label, 'b,p,w,r,n,j =', b,p,w,r,n,j, 'passed')


def run():
    # Distinct nonconstant eigenvalues 3/4 and 2/5 from nested projections.
    pi = (F(1,6), F(1,3), F(1,2))
    S = range(3)
    T = [[F(2,5)*(x == y) + F(7,20)*2*pi[y]*((x == 2) == (y == 2))
          + F(1,4)*pi[y] for y in S] for x in S]
    audit(pi,T,16,16,1,2,'equal')
    audit(pi,T,32,72,2,7,'longer')
    # Physical lag 8, tiny hidden atom. All-function test, no polynomial error.
    m, eta = 12, F(1,10**30)
    pi = (1-eta, eta)
    for label, lam in [('collapsing',1-F(1,m*m)), ('gapped',1-F(1,m))]:
        T = [[lam*(x == y)+(1-lam)*pi[y] for y in range(2)] for x in range(2)]
        audit(pi,T,8*m,16*m,1,5,label)
    # Exact endpoint of the sharp family, N = base^q, lambda = 1/base.
    # The exponent ratio is compared by cross-products, no logarithm needed.
    for b,p in [(16,16),(16,32),(16,64)]:
        q, base = p+b//2, 5
        N, lam = base**q, F(1,base)
        Z = lambda t: 1 + N*lam**t
        assert Z(q) == 2
        # Square of affinity via the persistent paths at the absorbing limit.
        sumroots = 1 + N*lam**(b//2)*lam**p
        assert sumroots**2 / (Z(b)*Z(p)**2) == Z(q)**2 / (Z(b)*Z(p)**2)
        assert F(1,2) + F(q-p,q-b) == F(1,2)+F(b,2*p-b)
        assert Z(q) < Z(p)
    print('sharp family and negative controls passed')


if __name__ == '__main__':
    run()
