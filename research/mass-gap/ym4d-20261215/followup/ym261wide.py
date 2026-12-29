"""Finite controls of WG261. All arithmetic is exact."""
from fractions import Fraction as F
from itertools import product


def ordered_bonds():
    def mul(q, p):
        a, b, c, d = q
        w, x, y, z = p
        return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
                a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)

    unit = (1, 0, 0, 0)

    def word(*factors):
        out = unit
        for f in factors:
            out = mul(out, f)
        return out

    def inv(p):
        a, b, c, d = p
        return (a, -b, -c, -d)

    x = (F(3, 5), F(4, 5), 0, 0)
    y = (F(5, 13), 0, F(12, 13), 0)
    z = (F(7, 25), 0, 0, F(24, 25))
    ku = (x, y, z)
    kv = (z, x, y)
    pairs = ((0, 1), (1, 2), (2, 0))
    gu = [word(inv(ku[j]), ku[i]) for i, j in pairs]
    gv = [word(inv(kv[j]), kv[i]) for i, j in pairs]
    assert word(*reversed(gu)) == word(*reversed(gv)) == unit
    assert word(*gu) != unit
    axes = [unit, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
    for i, j in pairs:
        left, right = mul(z, x), mul(x, y)
        direct = word(ku[i], left, inv(kv[i]), kv[j], inv(right), inv(ku[j]))[0]
        twisted = word(inv(right), gu[i], left, inv(gv[i]))[0]
        assert direct == twisted
        # The four axes average conjugation to the scalar part exactly.
        avg = sum(word(u, inv(right), inv(u), gu[i], v, left, inv(v), inv(gv[i]))[0]
                  for u, v in product(axes, repeat=2))/16
        assert avg == left[0]*right[0]*word(gu[i], inv(gv[i]))[0]


def twists():
    # Three center signs with product +1 at every vertex.
    a = [(x, y, x*y) for x, y in product((-1, 1), repeat=2)]
    # Use exp(w) = 2 on the four-edge cycle.
    def torus(pattern):
        value = F()
        for spins in product(a, repeat=4):
            energy = sum(v*x*y for i, b in enumerate(pattern)
                         for v, x, y in zip(b, spins[i-1], spins[i]))
            value += F(2)**energy
        return value/len(a)**4

    flat = (1, 1, 1)
    z = torus([flat]*4)
    for b in product((-1, 1), repeat=3):
        u = torus([b]+[flat]*3)
        assert u <= z
        if b != flat:
            assert u < z
        assert torus([b]*4) <= z
    # Independent sign coordinates would have zero cubic product.
    assert all(x*y*z == 1 for x, y, z in a)


def parent_choices():
    # Old coordinates are even, new ones odd. Couple the child endpoints
    # using the same three Bernoulli choices in the averaging formula.
    def parent(x, bits):
        return tuple(t if t % 2 == 0 else t+bits[i] for i, t in enumerate(x))

    for x in product(range(-2, 2), repeat=3):
        for axis in range(3):
            y = tuple(t+(i == axis) for i, t in enumerate(x))
            dist = []
            for bits in product((-1, 1), repeat=3):
                p, q = parent(x, bits), parent(y, bits)
                dist.append(sum(abs(i-j) for i, j in zip(p, q)))
            assert sorted(dist) == [0]*4+[2]*4
            wrong = [sum(abs(i-j) for i, j in zip(parent(x, b), parent(y, c)))
                     for b, c in product(product((-1, 1), repeat=3), repeat=2)]
            if any(v % 2 and i != axis for i, v in enumerate(x)):
                assert max(wrong) > 2


def selector():
    # Sines/cosines, with exact unit weight on the finest level.
    for a, b in product([(F(3, 5), F(4, 5)), (F(0), F(1)), (F(1), F(0))], repeat=2):
        w = (a[0], a[1]*b[0], a[1]*b[1])
        assert sum(x*x for x in w) == 1
    assert 1+F(3, 5)**2 > 1  # retaining a child at full weight fails
    # Common Gaussian coefficients give zero difference variance on
    # identical normalized frames. Fresh independent copies cost two.
    same = (F(3, 5), F(4, 5))
    assert sum((i-j)**2 for i, j in zip(same, same)) == 0
    assert 2*sum(i*i for i in same) == 2


def reflection():
    # The two halves are independent given their shared cut.
    for n in range(1, 9):
        values = range(n)
        lhs = sum((x-y)**2 for x, y in product(values, repeat=2))
        rhs = 2*n*sum((x-3)**2 for x in values)
        assert rhs-lhs == 2*sum(x-3 for x in values)**2
    # Matched marginals with opposite increments can break this.
    assert (1-(-1))**2 > 2*1**2


if __name__ == '__main__':
    for test in (ordered_bonds, twists, parent_choices, selector, reflection):
        test()
        print('passed', test.__name__)
