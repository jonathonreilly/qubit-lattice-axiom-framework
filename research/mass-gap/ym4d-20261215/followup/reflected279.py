"""RF279. Exact transfer, geometry and signed-subset controls."""
from fractions import Fraction as F
from itertools import product


def mul(a, b):
    return tuple(tuple(sum(u*v for u,v in zip(x,y))
                       for y in zip(*b)) for x in a)


def power(a, n):
    out = ((1,0), (0,1))
    for _ in range(n):
        out = mul(out, a)
    return out


def tr(a):
    return a[0][0]+a[1][1]


def check():
    D = ((3,1),(1,2))
    A = ((1,5),(3,1))
    T = tuple(zip(*A))
    for q,r,n in product(range(1,6),range(5),range(2,7)):
        Y = power(mul(A,T), q)
        C = mul(Y,power(D,r))
        assert tr(power(C,n)) <= tr(C)**n
        if r:
            assert mul(D,Y) != mul(Y,D)
    # The unreflected positive entry matrix has a negative eigenvalue.
    assert tr(power(A,2)) > tr(A)**2
    for s in range(8,48,2):
        for b in range(1,s//4+1):
            q,r = divmod(s,2*b)
            for parity in (0,1):
                for offset in range(b+1):
                    pts = [i*b+(offset if parity == 0 else b-offset)
                           for i in range(parity,2*q,2)]
                    assert len(set(x % s for x in pts)) == q
                    assert all((y-x) == 2*b for x,y in zip(pts,pts[1:]))
                    assert (pts[0]+s-pts[-1]) == 2*b+r
    # Two sites, correlated signs. Removing a location from the square
    # decreases its exponential expectation. A single pair can reverse it.
    states = list(product((-1,1),repeat=2))
    weights = [1,30,30,1]
    for four in (False, True):
        values = [F(0)]*2
        for ids in product(range(4), repeat=(4 if four else 2)):
            w = 1
            for i in ids:
                w *= weights[i]
            score = []
            for l in (0,1):
                d = states[ids[0]][l] - states[ids[1]][l]
                if four:
                    d *= states[ids[2]][l] - states[ids[3]][l]
                score.append(d)
            for a in (0,1):
                values[a] += w* F(2)**sum(score[:a+1])
        assert (values[1] > values[0] if four else values[1] < values[0])
    assert 1-5*F(215,1000)<0
    print("RF279 positive sandwich, gaps, parity, square and tilt checks passed.")


if __name__ == "__main__":
    check()
