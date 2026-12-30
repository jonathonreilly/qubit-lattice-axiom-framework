"""KS292/VS292 exact finite diagnostics, stdlib only. Run with assertions."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def pin_check():
    """Two independent nonuniform refresh bits, reference law their product."""
    points = list(product(range(2), repeat=2))
    base = ((F(1, 3), F(2, 3)), (F(1, 7), F(6, 7)))
    w = {x: prod(m[u] for m, u in zip(base, x)) for x in points}
    levels = (F(4, 5), F(1, 3))
    L = 2

    def kernel(t, x, y):
        return prod(1 + p**t * (int(i == j)/m[j] - 1)
                    for p, m, i, j in zip(levels, base, x, y))

    def dot(u, v):
        return sum(w[x]*u[x]*v[x] for x in points)

    def determinant_and_read(pins, t):
        x, y = pins
        c, f = [kernel(2*L, i, i) for i in (x, y)]
        d = kernel(2*L, x, y)
        det = c*f-d*d
        num = (f*kernel(t, x, x) + c*kernel(t, y, y)
               - 2*d*kernel(t, x, y))
        return det, num/det

    vals = [prod(p**i for p, i in zip(levels, x))**(2*L) for x in points]
    e2, e3 = [sum(prod(c) for c in combinations(vals, j)) for j in (2, 3)]
    weights = residual = flat = plain = 0
    for pins in combinations(points, 2):
        pair = prod(w[x] for x in pins)
        det, read = determinant_and_read(pins, 4*L)
        assert det > 0
        # Direct projection against the two columns, orthogonalized using w.
        p, q = ({x: kernel(L, x, y) for x in points} for y in pins)
        t = dot(p, q)/dot(p, p)
        q = {x: q[x]-t*p[x] for x in points}
        assert dot(p, q) == 0 and dot(p, p)*dot(q, q) == det
        res = 0
        for y in points:
            v = {x: kernel(L, x, y) for x in points}
            res += w[y]*(dot(v, v) - sum(dot(v, z)**2/dot(z, z) for z in (p, q)))
        assert res == sum(vals) - read
        assert res != sum(vals) - determinant_and_read(pins, 4*L-1)[1]
        weights += det*pair
        residual += det*pair*res
        flat += pair*res
        plain += pair
    assert weights == e2 and residual/weights == 3*e3/e2
    assert residual/weights <= 2*(sum(vals)-max(vals))
    assert flat/plain != residual/weights   # Omitting the determinant changes it.


def filter_check():
    for h in (4, 9, 35):
        z = F(1, h)
        slow = 1-z**4
        for k in (1, 2, 17, 83):
            true_loss = 1-slow**(2*k)
            for j in (0, 2):
                # A rescaled unnormalized transfer with top 5. The first
                # vacuum column is orthogonal to the tilted second column.
                def moment(t):
                    return (5*slow)**t + z*z*(5*z)**t

                a = moment(2*j+1)/moment(2*j)/5
                v = z*(z/slow)**j
                assert a == (slow+z*v*v)/(1+v*v)
                loss = 1-a**(2*k)/(1+v*v)
                if j == 0 and k == 1:
                    assert loss >= z*z/(1+z*z) and loss > 5*true_loss
                if j == 2:
                    assert 0 <= loss/true_loss-1 < 4*z*z
                    assert 0 <= slow**k+z**k-a**k < 2*z


def local_bound_check():
    # Worst case for the Gaussian envelope is antiparallel displacement.
    for i, j in product(range(18), repeat=2):
        x, y = F(i, 5), F(j, 7)
        assert -(x*x+y*y)/2 + 2*x*y + (x+y)**2/8 <= 4*x*x
    # Perturb the factor 2 charged to the absolute Taylor tail.
    x, y = F(1), F(4)
    assert -(x*x+y*y)/2 + 4*x*y + (x+y)**2/8 > 4*x*x


if __name__ == "__main__":
    assert __debug__
    pin_check()
    filter_check()
    local_bound_check()
    print("KS292/VS292 rational pin, filter and Gaussian diagnostics passed")

