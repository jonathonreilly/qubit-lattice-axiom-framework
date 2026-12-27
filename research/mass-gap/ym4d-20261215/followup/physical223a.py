"""Finite PS223a controls. Run python3 -I physical223a.py with assertions."""
from fractions import Fraction as Q
from itertools import product


def test_exponents():
    # Exponents here mean R^{-b}, and h=R^x at r=R.
    a = Q(9, 4)
    v = a - 1
    crude = []
    for _ in range(2):
        b = v - 1
        growth = max(1 - b, Q(1, 2), 1 - v / 2)  # (4), d=R
        crude.append((b, growth))
        v = min(a - growth, 2 * a - 2)
    assert crude == [(Q(1, 4), Q(3, 4)), (Q(1, 2), Q(1, 2))]
    assert v == Q(7, 4)
    b0 = v - 1

    def residual(b, squared_sum_growth):
        # (9), using the square root of the second coefficient.
        return min(a - Q(3, 2) + b, 2 * a - Q(3, 2),
                   a - squared_sum_growth / 2, (3 * a - Q(5, 2)) / 2)

    assert residual(b0, Q(1)) == Q(3, 2)
    b1 = min(residual(b0, Q(1)), v - (1 - b0))  # include dyadic tree change
    assert b1 == Q(3, 2)
    assert residual(b1, Q(1)) == Q(7, 4)
    assert residual(b1, Q(1, 2)) == 2
    assert residual(b1, Q(-1)) >= 2
    # The point bound without differentiating the chosen color is too weak.
    assert (v + a - 1) / 2 < 2
    # At t=R^x all exponent differences below are affine on the two pieces.
    for x in (Q(0), Q(1, 4), Q(1)):
        err = min(2, v + x)
        gamma = v - x
        assert residual(b1, 1 - 2 * x) >= err
        assert min(gamma + b1, a) >= err
        assert min(2 * gamma + 4 * x, 2 * gamma + v + 2 * x,
                   gamma + a + 2 * x) >= 2 * err
        assert min(v + 3 * x, a + 2 * x, 2 + 2 * x) >= err + 2 * x
        assert err >= 2 * x
    for x in (Q(0), Q(1, 2), Q(1)):
        h = min(x, Q(1, 2))
        assert max(h, h / 2, 3 * x / 2 - 2 * h) <= 2 * a - 4
    for wrong_h in (Q(1, 3), Q(2, 3)):
        assert max(wrong_h, Q(3, 2) - 2 * wrong_h) > 2 * a - 4


def cross(x, y):
    return tuple(x[(i + 1) % 3] * y[(i + 2) % 3]
                 - x[(i + 2) % 3] * y[(i + 1) % 3] for i in range(3))


def test_colors():
    # Columns of a unit adjoint rotation, linearized at identity.
    axes = tuple(tuple(int(i == j) for j in range(3)) for i in range(3))
    zero = (0, 0, 0)
    nonzero = 0
    for output, selected, derivative in product(range(3), repeat=3):
        column = cross(axes[derivative], axes[selected])
        quadratic = cross(axes[selected], axes[derivative])
        assert column[output] == -quadratic[output]
        if derivative == selected:
            assert column == quadratic == zero  # (7)
        if derivative == output:
            assert column[output] == quadratic[output] == 0  # (13)
        if output == selected:
            assert column[output] == quadratic[output] == 0
        nonzero += int(column[output] != 0)
    assert nonzero == 6  # no cancellation for three distinct colors


def test_frozen_hessian():
    for a in (Q(201, 100), Q(9, 4), Q(3)):
        s = Q(1)
        while s > Q(1, 2):
            old = s
            s = max(Q(1, 2), old + 2 - a)
            assert s < old
        assert s == Q(1, 2)
        assert (3*a - 2)/2 >= 2
    assert max(Q(1, 2), 1 + 2 - 2) == 1  # endpoint stops improving
    # Two transported generators and one face, all rational unit quaternions.
    e = (Q(1), Q(0), Q(0))
    y = (Q(3, 5), Q(4, 5), Q(0))
    q, f = Q(5, 13), (0, 0, Q(12, 13))
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    pair = lambda a, b: q * dot(a, b) + dot(cross(a, b), f)
    assert pair(e, e) == q
    assert pair(e, y) == Q(63, 65)
    assert pair(e, y) != pair(y, e)
    assert 1 - dot(e, y) == sum((x-z)**2 for x,z in zip(e,y))/2
    # Variation of the pulled generator is a commutator.
    assert cross(e, e) == (0, 0, 0)
    assert cross(y, e) != (0, 0, 0)



def test_endpoint():
    # At R=floor(beta^(1/4)), split the long segment into smaller charts.
    x = Q(2, 3)
    assert 2*x-1 == x/2
    assert 2*Q(3, 4)-1 > Q(3, 8)  # a longer block need not have this bound
    growth = 1-x+x/2
    v = 2-growth
    b = v-1
    l1 = min(v+b-1, 2+v-1)
    l2 = min(2*v, 3*v-1, 2+2*v-1)
    change = v-max(0, 1-b)
    improved = min(l1, l2/2, change)
    assert (v, b, l1, l2, change) == (Q(4, 3), Q(1, 3), Q(2, 3), Q(8, 3), Q(2, 3))
    for y in (Q(0), Q(1)):
        assert max(y-improved, y-v/2) <= y/2
    for y in (Q(0), Q(1, 2), Q(1)):
        err = min(2, Q(3, 2)+y)
        gamma = Q(3, 2)-y
        assert min(2*gamma+4*y, 2*gamma+Q(3, 2)+2*y,
                   gamma+2+2*y) >= 2*err
        assert min(Q(3, 2)+3*y, 2+2*y) >= err+2*y
        assert err >= 2*y
    assert 3*2-2 == 2*2 == 4
    assert 3*2-Q(5, 2) < 4  # old unrefined L2 error does not suffice


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    test_endpoint()
    test_exponents()
    test_colors()
    test_frozen_hessian()
    print("PS223a exact controls passed: two bootstraps, weighted sums, root, colors, frozen Hessian and fourth-root endpoint")
