"""Exact power tests for PS224b. Run python3 -I physical224b.py."""
from fractions import Fraction as Q


def rough(w, b, a):
    # Prices p denote O(R**(-p)). See PS224 section 2.
    first = min(w+b-1, a+w-1)
    second = min(2*w, 3*w-1, a+2*w-1)
    transfer = w-max(0, 1-b)
    return min(first, second/2, transfer)


def check(a, eta, x0, delta, refined, keep_square=False):
    v, rho = a-Q(1, 2), a-Q(3, 2)
    tail = 4-a
    assert Q(3, 2) < a < 2 and 0 < eta < x0 < a/2 < 1
    # Initial block and segment estimates
    d = Q(1, 2)
    assert d < a/2 and a-1-2*d >= -d/2
    w = min(a-1+d/2, 2*a-2)
    assert 1 < w <= v and 2*w >= 1
    b = w-1
    for _ in range(3):
        b = rough(w, b, a)
    assert min(b, w/2) >= Q(1, 2)
    assert 2*a-2 >= v
    b = Q(1, 2)
    for _ in range(3):
        b = rough(v, b, a)
    assert b >= v and rough(v, v, a) >= v

    # Inner inequality. Every term in its second coefficient can carry a log.
    first = min(3*v-2, a+2*v-2, a+v-1)
    old = a+3*v-2
    derivative = min(a+4*v-2, a+3*v-1) if refined else old
    assert first >= tail and min(4*v, 6*v-2, derivative) > 2*tail
    assert (old <= 2*tail) == refined
    # Far outer inequality. Keeping both local distances is essential here.
    assert 2*a+eta/2 == 4
    assert min(a+rho, 2*v, (3*a-Q(3, 2)+eta/2)/2) >= tail
    assert (a+2*v-1+eta)/2 < tail
    smooth = v
    for _ in range(2):
        smooth = min(2, v+1, rho+smooth, tail)
    assert smooth == 2 and rho+smooth >= tail

    # Near estimate, Hessian and scalar expansion
    assert min(a-3*eta/2+v, a+v-eta, 2*a-3*eta) >= a
    assert min(4*v, a+2*v-eta) >= 2*a
    assert min(2*a+eta, 3*a-3*eta, 4*a) >= 4
    projection = v
    if refined and not keep_square:
        projection = a-eta/2
        assert min(2*v-1, a+rho, 2*v, (a+2*v-1)/2, 2*x0, a) >= projection
        assert 2*a-4*eta+v < 4
    if keep_square:
        assert refined and 2*a-4*eta+(a-eta/2) < 4
        assert min(2*a-2*eta+v, 3*a-3*eta) >= 4
        assert 3*v-2 == tail
    else:
        assert 2*a-4*eta+projection == 4

    # Every price minus its target is a minimum of affine functions in x.
    for x in (x0, Q(1)):
        target = 2+2*x
        assert min(2*x, a) >= projection
        assert (a+2*v-1+x)/2 >= tail  # size-t residual and change of tree
        assert min(v+x, rho+smooth, tail) >= 2
        assert min(v+3*x, a+4*x) >= target  # mixed derivative
        assert min(2*x, a)+tail >= target  # discarded far cross and square
        assert min(2*x, a)+2*a-3*eta >= target
        if keep_square:
            assert 2*a-3*eta+2*x >= target
            assert a-2*eta+min(v+2*x, v+3*x, a+2*x) >= target
            assert a-2*eta+3*x < target  # a longitudinal smooth derivative would fail
        else:
            assert a-2*eta+min(v+2*x, 3*x, a+2*x) >= target
    assert min(a-2*x0, 3*a/4-x0) >= delta  # PS223a section 9
    print(f"R power {1/(2*a)}, h power {eta}, small-lag saving {delta}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check(Q(73, 38), Q(6, 19), Q(5, 6), Q(1, 4), False)
    check(Q(40, 21), Q(8, 21), Q(6, 7), Q(4, 21), True)
    check(Q(15, 8), Q(1, 2), Q(3, 4), Q(3, 8), True, True)
