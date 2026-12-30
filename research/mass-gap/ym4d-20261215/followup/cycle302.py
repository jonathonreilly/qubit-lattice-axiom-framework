"""CY302. Exact finite controls. Run python3 cycle302.py."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod


def falling(x, k):
    return prod(x-j for j in range(k))


def test_cycle():
    # Counting measure. Vacuum (3,4)/5, step ratio 1/3 and ||T||=3.
    u = [F(3,5), F(4,5)]
    def R(t, x, y):
        return u[x]*u[y] + F(1,3)**t * ((x == y)-u[x]*u[y])

    B, M, k, n = 2, 10, 4, 2
    q, r, arcs = M//B, k*n, (2, 2, 3, 3)
    z, Z = 1+F(1,3)**B, 1+F(1,3)**M
    mu = [R(B,i,i)/z for i in range(2)]
    assert sum(mu) == 1 and mu[0] != mu[1]
    # Train on one zero pin at degree zero, intentionally off the top.
    theta = R(2*B,0,0)/R(B,0,0)
    L = 3**B * theta
    scores = [R(B,0,i)**2/(R(B,0,0)*R(B,i,i)) for i in range(2)]
    c = sum(p*x for p,x in zip(mu, scores))
    assert c == theta/z and theta < 1

    weights = {}
    for word in product(range(2), repeat=k):
        edges = list(zip(arcs, word, word[1:]+word[:1]))
        # Products remove all square roots, even at unequal lengths.
        value = prod(R(h,x,y)/mu[x] for h,x,y in edges)
        raw = L**(k-q)*prod(3**h*R(h,x,y)/(3**B*R(B,x,x)) for h,x,y in edges)
        assert raw/c**k == value/theta**q
        assert raw/c**q != value/theta**q
        weights[word] = value
    assert weights[(0,0,1,1)] != weights[(0,1,0,1)]
    # A path made of the same row at every position is biased.
    assert sum(mu[i]*weights[(i,)*k] for i in (0,1)) != Z
    totals = [[F(0),F(0)] for _ in range(2)]
    sums = [F(0)]*(r+1)
    for pins in product(range(2), repeat=r):
        s = pins.count(0)
        prob = prod(mu[x] for x in pins)
        # All ordered distinct assignments, counted by their binary word.
        distinct = sum(val*falling(s,w.count(0))*falling(r-s,w.count(1))
                       for w,val in weights.items())/falling(r,k)
        grouped = sum(weights[tuple(pins[n*j+i] for j,i in enumerate(indices))]
                      for indices in product(range(n),repeat=k))/n**k
        sums[s] += grouped-distinct
        for row, v in zip(totals,(distinct,grouped)):
            row[0] += prob*v
            row[1] += prob*v*v
    assert not any(sums)  # group conditional mean given the total
    for expectation, second in totals:
        assert expectation == Z
        assert second/Z**2-1 <= (1+z*F(k,r))**k-1
    assert totals[0][1] <= totals[1][1]


def test_overlap():
    for r,k in ((8,4),(13,5),(10,8)):
        law = {j:F(comb(k,j)*comb(r-k,k-j),comb(r,k)) for j in range(k+1)}
        assert sum(law.values()) == 1
        for l in range(k+1):
            moment = sum(comb(j,l)*w for j,w in law.items())
            assert moment == F(comb(k,l)*falling(k,l),falling(r,l))
            assert moment <= comb(k,l)*F(k,r)**l
    # Diagonal example with z=2, r=k*n, n fixed. The distinct read
    # collapses despite a perfect top value and exact calibration at S=r/2.
    for k in (8,32,128):
        r, s = 4*k, 2*k
        read = F(falling(s,k),falling(r,k))*F(r,s)**k
        assert read <= (1+F(1,s)-F(1,r))**(-k*(k-1)//2)
        assert read < F(1,2)**(k//8)


def test_width():
    for B in range(2,18,2):
        for M in range(2*B,10*B+1):
            q = F(M,B)
            for k in range(2,int(q)+1):
                d = max(0, q//(2*k)-1)
                assert (2*d+2)*B <= max(2*B,(M+k-1)//k)
                assert 2*d+1 >= q/(4*k)
            assert (M+int(q)-1)//int(q) <= 2*B


if __name__ == "__main__":
    test_cycle()
    test_overlap()
    test_width()
    print("CY302 exact calibration, cycle moments, overlap, collapse and width passed")
