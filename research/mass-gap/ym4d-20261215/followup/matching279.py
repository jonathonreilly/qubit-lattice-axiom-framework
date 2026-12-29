"""Finite tests of the signed-grid argument in matching279.md.

Dyadic tilts are represented with integer numerators. This is a check of the
fold and reflection signs on a positive two-dimensional spin transfer, not a
Wilson trajectory. Run with Python 3 and the standard library.
"""
from fractions import Fraction
from itertools import product


def check_fold():
    # Positive transfer from nearest-neighbor weight 2 for equality, 1 else.
    # On a face h is the mixed difference of the spin. Reflections in x and
    # y both reverse its sign. Folding requires both signs in the checkerboard.
    L = 4
    sites = list(product(range(L), repeat=2))
    def index(x, y):
        return L * (x % L) + y % L
    faces = [tuple(index(x+a, y+b) for a, b in [(0,0),(1,0),(0,1),(1,1)])
             for x, y in sites]
    checker = [(-1)**(x+y) for x,y in sites]
    alt = [(-1)**(x*y+x+(y//2)) for x,y in sites]
    grid = [index(x, y) for x,y in sites if x%2 == y%2 == 0]
    totals = [0]*7
    shift = 32  # minimum exponent of 2 in any source is >= -32
    for bits in range(1 << (L*L)):
        spins = [(bits >> i) & 1 for i in range(L*L)]
        equality = 0
        h = []
        for a,b,c,d in faces:
            equality += (spins[a]==spins[b])+(spins[a]==spins[c])
            h.append(spins[a]-spins[b]-spins[c]+spins[d])
        h_grid = sum(h[j] for j in grid)
        exps = [0, sum(h), sum(a*b for a,b in zip(checker,h)),
                sum(a*b for a,b in zip(alt,h)), 4*h_grid, -4*h_grid, 2*h_grid]
        for j,x in enumerate(exps):
            totals[j] += 1 << (shift+equality+x)
    base, constant, reflected, mixed, dense, negative, half = totals
    assert constant == base < mixed <= reflected <= max(dense, negative)
    assert reflected > half and reflected > constant
    print("mixed, reflected, parity, half tilt", *(str(Fraction(x,base)) for x in
          (mixed, reflected, dense, half)))


def check_rare():
    # P(+1)=2^(-3U), h=sign-E(sign). Evaluate exact roots to their powers.
    # With tilt (log 2)*U the normalized log of the cosh pressure is small.
    for U in (4, 8, 16, 32, 64):
        d = Fraction(1,2**(3*U))
        dk = d*(2*(1-d))**U + (1-d)*(2*d)**U
        assert Fraction(1,5)**U < dk < Fraction(1,3)**U
        # E exp(log(2) U h) <= 1+2^(-U), and -h has the same bound
        # with the easier rough error 2 U d, using 2^x <= 1+x for x in [0,1].
        assert d*2**(2*U) == Fraction(1,2**U)
        assert 2*U*d < Fraction(1,2**U)
        # A larger exponent sees the rare atom.
        assert d*2**(3*U+U//2) > 1 and 4*(1-d)>=Fraction(7,2)
    print("rare sign: nonzero order-U root, small tilt, failure after doubling")


if __name__ == "__main__":
    check_fold()
    check_rare()
