"""CW272. Exact exponent and shared-label checks, without a Wilson simulation."""
from fractions import Fraction as F
from itertools import product


def exponents():
    p = F(215, 1000)
    # beta powers when a=beta^v / sqrt(V), up to fixed log powers
    def prior(v):
        return 2*v-2

    def gained(v):
        return prior(v)-2*F(21, 20)

    assert gained(2) == -F(1, 10) < 0 < prior(2)
    assert gained(F(21, 10)) > 0
    # Volume powers with s=2M, V=s^3, a=s^-w
    def terms(w):
        return (3-4*w, 3-2*w-p, 3-4*w, 3-2*w-1)

    assert max(terms(F(7, 5))) < 0 < max(terms(F(139, 100)))


def shared():
    # Two observations on either side using a noisy common class.
    def law(bits, refreshed):
        def one(x, label):
            return F(3 if x == label else 1, 4)
        return sum(one(bits[0], a)*one(bits[1], a)*one(bits[2], b)*
                   one(bits[3], b)*F(1 if refreshed or a == b else 0,
                                       4 if refreshed else 2)
                   for a, b in product((-1, 1), repeat=2))
    space = list(product((-1, 1), repeat=4))
    for refreshed in (False, True):
        p = [law(x, refreshed) for x in space]
        assert sum(p) == 1
        assert sum(x[0]*x[2]*v for x, v in zip(space, p)) == (
            0 if refreshed else F(1, 4))
        assert sum(x[0]*x[1]*v for x, v in zip(space, p)) == F(1, 4)


def entropy_cost():
    # Conditional means of ordinary independent signs after one common reveal.
    # Check the sum for every binary record on three bits. The elementary
    # subgaussian bound yields sum E m_i^2 <= 2 I <= 2 log 2 < 7/5.
    space = list(product((-1, 1), repeat=3))
    for mask in range(1, 255):
        groups = [[x for i, x in enumerate(space) if ((mask >> i) & 1) == y]
                  for y in (0, 1)]
        score = sum(F(sum(x[j] for x in g)**2, 8*len(g))
                    for j in range(3) for g in groups)
        assert score < F(7, 5)
    # Replacing the product input by three copies defeats the same price.
    assert 3 > F(7, 5)


if __name__ == "__main__":
    exponents()
    shared()
    entropy_cost()
    print("CW272 exact exponent, sharing and prediction controls passed")
