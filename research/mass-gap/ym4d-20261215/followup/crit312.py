"""Exact scalar checks for PW312. No Wilson data or inference from samples."""
from fractions import Fraction as F
from math import prod


def secants():
    # A two-color model with a common raw partition 1+y^volume.
    # At y=1 both colors persist at every period.
    # Ratios of periods 2:3 suffice for a scalar test.
    n, m = 2, 3

    for y in (F(1), F(1, 2), F(31, 32)):
        def w(volume):
            return 1 + y**volume

        for j in range(4):
            v = n**(4-j) * m**j
            # Pressure at a mixed enlargement. Clear logarithms and lengths.
            # (2m-n) log W(v) <= n log W(mv/n)
            #                         + 2(m-n) log W(v/2).
            assert w(v)**(2*m-n) <= w(v*m//n)**n * w(v//2)**(2*(m-n))
        cost = w(n**4//2)**2 / w(n**4)
        assert w(n**4)**(m**4) <= cost**((2*m-n)**4-m**4) * w(m**4)**(n**4)
        assert w(n**4) <= cost**15
        if y == 1:
            assert cost == 2 and w(n**4) == 2  # two equal colors
            assert w(n**4)**(m**4) > w(m**4)**(n**4)  # dropped correction fails
    for i in range(1, 42):
        r = F(i-1, i)
        L = F(5*i+2, 7*i)
        x = F(0)
        for _ in range(4):
            x += (1-r)*(L+x)
        assert x == (F((i+1)**4, i**4)-1)*L


def aggregates():
    for k in range(1, 42):
        losses = [F((i*i+7) % 13, i) for i in range(1, k+1)]
        d = F(0)
        for i, loss in enumerate(losses, 1):
            r = F(i-1, i)
            d = ((2-r)**4-1)*loss + r**4*d
        weights = [(i+1)**4-i**4 for i in range(1, k+1)]
        assert sum(weights) == (k+1)**4-1
        assert d == sum(w*l for w,l in zip(weights,losses))/k**4
    assert 1/F(114,100)**2 > F(13,25)  # even grid using SD311 §6
    k = 100
    C = F((k+1)**4-1,k**4)
    first = F(15,k**4)
    t = F(7,10)
    assert 1+t+t*t/2+t**3/6>2  # log 2 < 7/10
    assert (C-1+first)*t-(C-first)/26 < -F(1,100)
    k = 8
    weights = [(i+1)**4-i**4 for i in range(1, k+1)]
    # D < log 2 iff this product exceeds 2^(-k^4).
    def passes(p):
        return prod(a**w for a,w in zip(p,weights))*2**(k**4) > 1
    p = [F(1,4)]+[F(2,3)]*(k-1)
    assert min(p) < F(1,2) and passes(p)
    bad = [F(1,2**300)]+[F(1)]*(k-1)
    arithmetic = sum(a*w for a,w in zip(bad,weights))/sum(weights)
    assert arithmetic > F(99,100) and not passes(bad)
    # Finite Abel sum including its terminal value.
    J,M = 5,39
    a = [F((i+2)**2, i+1) for i in range(M+1)]
    l = F(0)
    for i in range(J,M):
        l += a[i]-F(i,i+1)**4*a[i+1]
    left = a[J]+sum((1-F(i-1,i)**4)*a[i] for i in range(J+1,M))
    assert left == l+F(M-1,M)**4*a[M] and left > l


def weights():
    # Extremal q-phase weights at a given floor attain (2a)'s pointwise factor.
    for q in range(1, 8):
        for r in range(9):
            floor = F(r,8*q)
            probs = [1-(q-1)*floor] + [floor]*(q-1)
            assert sum(probs)==1 and min(probs)>=floor
            variation = sum(abs(v-F(1,q)) for v in probs)/2
            assert variation == (1-F(1,q))*(1-q*floor)
            if r==8:
                assert len(set(probs))==1 and probs[0]==F(1,q)


def binary():
    # Signed distances u between laws with common equal-mixture center.
    def moments(weights,u,Y):
        assert sum(weights)==1 and sum(w*x for w,x in zip(weights,u))==0
        delta = sum(w*x*x for w,x in zip(weights,u))
        P = [[w*(1+s*x) for w,x in zip(weights,u)] for s in (1,-1)]
        m = [sum(w*y for w,y in zip(p,Y)) for p in P]
        v = [sum(w*(y-t)**2 for w,y in zip(p,Y)) for p,t in zip(P,m)]
        diff = (m[0]-m[1])**2
        assert diff*(1-delta) <= 2*delta*sum(v)
        for k in range(1,12):
            assert sum(w*x**(2*k) for w,x in zip(weights,u)) >= delta**k
        return diff,sum(v),delta
    for z in (F(0),F(1,3),F(7,8),F(127,128)):
        a,b,d = moments([F(1,2)]*2,[z,-z],[1,-1])
        assert d==z*z and a*(1-d)==2*d*b
        if z:
            assert a*(1-d)>d*b  # losing a factor of two in (6) fails
    moments([F(1,4),F(1,4),F(1,2)],[F(1),F(-1,2),F(-1,4)],[1,-1,4])


if __name__=="__main__":
    secants()
    aggregates()
    weights()
    binary()
    print("PW312 exact secants, weights, endpoint, binary and adverse controls passed")
