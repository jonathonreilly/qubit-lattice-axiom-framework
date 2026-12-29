"""RA273. Exact midpoint, off-by-one and noncentral radius checks."""
from fractions import Fraction as Q
from itertools import product


def move(k, i, j):
    return (1+(-1)**(i-j+2)*Q(1, 2)**k)/2


def test():
    ids = range(2)
    for j in range(1, 5):
        f = [(-1)**j, 1]
        direct = lambda n: sum(f[a]*f[b]*move(n, a, b)*move(16-n, b, a)
                               for a, b in product(ids, repeat=2))
        paired = sum(sum(move(4, i, a)*f[a]*move(4, a, k) for a in ids)**2
                     for i, k in product(ids, repeat=2))
        assert direct(8) == paired
        if j == 1:
            assert direct(6) > paired > 0
    # Integrate the squares of four independent translated normals.
    beta, c = Q(4), Q(1)
    for x in [Q(3), Q(7, 2)]:
        h = 2*beta - x**2/2
        means = [1+x**2, 1, 1, 1]
        r1 = sum(means)
        r2 = 12 + 6*x**2 + x**4 + r1**2 - sum(y*y for y in means)
        off = 4+4*beta-2*c
        l1 = -(r1-off)/2
        l2 = (r2-2*off*r1+off**2)/4
        assert l1 == h-c
        assert l2-l1**2 == 2+4*beta-2*h
        assert l2+2*l1-2-4*beta+2*c == (h-c)**2
        assert l2-2-4*beta+2*c != (h-c)**2
    print("RA273: four antipodal moments, shifted-cut failure, radial correction passed.")


if __name__ == "__main__":
    test()


def test_distinct():
    # Two conditionally independent copies of a two-edge array.
    # Marginal means vanish, and the covariance label survives.
    z = (-1, 1)
    q = Q(1, 32)
    def avg(fn):
        return sum(fn(i*j, s*i*s*j) for i,j,s in product(z,repeat=3))/8
    assert avg(lambda a,b: Q(a+b)) == 0
    distinct = avg(lambda a,b: (1+q*a)*(1+q*b))
    assert distinct == 1 + q*q > 1
    # Verify log(1+x)>=x-x^2 by checking monotonicity on either
    # side of zero through the numerator x(1+2x) of its derivative.
    for k in range(-32,33):
        x = Q(k,64)
        deriv = 1/(1+x) - 1 + 2*x
        assert deriv*(1+x) == x*(1+2*x)
        assert deriv*x >= 0
    a = Q(37,72)
    assert 4*a-4 == -Q(35,18) and 2*a-2 == -Q(35,36)
    assert 4*a-2 > 0  # The first centering alone loses the window.
    print('RA273: distinct-pair witness, log derivative and second centering passed.')


if __name__ == "__main__":
    test_distinct()
