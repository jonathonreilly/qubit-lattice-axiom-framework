"""Exact finite controls for joining279.md. Uses Python standard library only."""
from fractions import Fraction
from itertools import product


def diameter_test():
    # Three possible means retained by a jointly stationary label.
    points = [(0, 0), (1, 1), (-1, 1)]
    def difference(a, b):
        return (a[0]-b[0], a[1]-b[1])
    def dot(v, w):
        return v[0]*w[0] + 2*v[1]*w[1]
    differences = [difference(x, y) for x, y in product(points, repeat=2)]
    diameter2 = max(dot(v, v) for v in differences)
    best = max(dot(v, w) for v,w in product(differences, repeat=2))
    # Optimizing the two coordinates separately would overstate the maximum.
    separate = sum(a * max(v[i]**2 for v in differences) for i,a in enumerate((1,2)))
    assert best == diameter2 < separate
    print("four-law maximum, squared diameter, separate maxima",best,diameter2,separate)


def partition(bits, U):
    # rare probability 2^-bits, uV = U log(2)
    r = Fraction(1, 2**bits)
    terms = Fraction()
    for x in product((-1,1), repeat=4):
        k = x.count(1)
        score = (x[0]-x[1])*(x[2]-x[3])
        terms += r**k * (1-r)**(4-k) * Fraction(2)**(score*U)
    direct = 1+2*r*r*(1-r)**2 * (2**(4*U)+Fraction(1,2**(4*U))-2)
    assert direct == terms
    return terms


if __name__ == "__main__":
    diameter_test()
    for U in (8, 32, 128):
        # Volume U^2. Compare fixed cost per volume to cost 1/U^2.
        fixed = partition(U*U, U)
        moving = partition(1, U)
        assert 1 < fixed < 1 + Fraction(1, 2**U)
        assert 2**(4*U-4) < moving <= 2**(4*U)
    print("separated cost and tilt at three volumes")
