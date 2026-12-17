"""Exact finite controls for DC44. No simulations or Wilson limit tests."""
from fractions import Fraction as Q


def powers():
    for delta in (Q(1, 1000), Q(1, 500), Q(1, 200)):
        m = Q(37, 36)-delta
        M = Q(5, 6)-delta/4
        d = m-M
        R = 3*m/2
        z = Q(1, 2)+delta/4
        costs = (3*d+z*M-1, d+Q(9, 10)*M-1, 5*d-1,
                 3*m-2*M-R, 2*d+M/2-1, 2*d-M/2, 2*d-m)
        upper = (-2*delta, Q(-1, 18), Q(-1, 36), Q(-1, 8),
                 Q(-1, 6), Q(-1, 36), Q(-1, 2))
        assert all(x <= y < 0 for x, y in zip(costs, upper, strict=True))
        assert R < min(2*m, 2)
        assert 2*d+z*R-1 > 0    # a single giant seam in the inner ball
        assert 2*d > 0          # no cancellation at the outer cutoff
        print("delta", delta, "largest power", max(costs))
    assert 3*(Q(37, 36)-Q(5, 6))+Q(5, 12)-1 == 0
    print("endpoint lacks strict slack, giant seam rejected")


def ancestors():
    for start in (0, 1):
        lo, hi = Q(0), Q(1)
        for j in range(12):
            e = (j+start) % 2
            lo, hi = (lo+e)/2, (hi+e)/2
            if j >= 1:
                assert Q(1, 4) <= lo < hi <= Q(3, 4)
    assert Q(1, 2**12) < Q(1, 4)
    print("alternating ancestors retain quarter margin, repeated lower child fails")


def prod(u, v):
    a, b, c, d = u
    e, f, g, h = v
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(u):
    a, b, c, d = u
    return a, -b, -c, -d


def orientation():
    # A,B,C,D are the positive i,j,i,j links at bottom, right, top, left.
    A = (Q(3, 5), Q(4, 5), 0, 0)
    B = (Q(5, 13), 0, Q(12, 13), 0)
    C = (Q(7, 25), 0, 0, Q(24, 25))
    D = (Q(4, 5), Q(-3, 5), 0, 0)
    positive = prod(prod(A, B), prod(inv(C), inv(D)))
    reflected = prod(prod(inv(A), D), prod(C, inv(B)))
    assert reflected == prod(prod(inv(A), inv(positive)), A)
    assert reflected != inv(positive)
    assert reflected != prod(prod(inv(A), positive), A)
    print("reversed face needs base transport and minus sign")


def reflection():
    # A single fixed-plane value, two independent copies conditioned on it.
    atoms = [(Q(-1), Q(1, 4)), (Q(2), Q(3, 4))]
    g = lambda x: max(-1, min(x, 1))
    square = sum(p*g(x)**2 for x, p in atoms)
    def loss(sign):
        return sum(p*q*(g(x)-g(sign*y))**2 for x, p in atoms for y, q in atoms)
    assert loss(-1) >= 2*square > loss(1)
    assert loss(-1) == 2*square+2*sum(p*g(x) for x, p in atoms)**2
    print("odd reflection loss", loss(-1), "wrong sign", loss(1), "floor", 2*square)


if __name__ == "__main__":
    powers()
    ancestors()
    orientation()
    reflection()
