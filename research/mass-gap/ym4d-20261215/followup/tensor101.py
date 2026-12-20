"""DE101 exact checks. No Monte Carlo or Wilson large-volume conclusion."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import prod

def torus(s):
    vertices = tuple(product(range(s), repeat=3))
    hidden = {(x, 0) for x in vertices if x[1] % 2 == 0}

    def up(x, axis):
        return tuple((a + (j == axis)) % s for j, a in enumerate(x))

    incidence = Counter()
    used = set()
    for x, axis in hidden:
        walk = ((x, 1), (up(x, 1), 0), (up(x, 0), 1))
        assert not hidden.intersection(walk)
        face = frozenset(walk + ((x, axis),))
        assert len(face) == 4 and face not in used
        used.add(face)
        incidence.update(walk)
    assert 2 * len(hidden) == s**3 and max(incidence.values()) <= 4
    assert any(e[1] == 0 for e in incidence)  # Erasing every parallel breaks the paths.
    print("side, detours, max uses", s, len(used), max(incidence.values()))

def conditional_ratio(law, x, y, c):
    """Return the list of likelihood ratios, before taking the expected log."""
    def marginal(indices):
        masses = Counter()
        key = lambda s: tuple(s[j] for j in indices)
        for s, p in law.items():
            masses[key(s)] += p
        return {s: masses[key(s)] for s in law}
    a, b = marginal(c+x+y), marginal(c)
    d, e = marginal(c+x), marginal(c+y)
    return {s: a[s]*b[s]/(d[s]*e[s]) for s in law}

def signed():
    # G,U,D,Z,C,Q with a fixed one-bit omission. Q is a fresh noisy read of D.
    def channel(x, y, prob):
        return prob if x == y else 1-prob
    law = {}
    for g, u, d, z, c, q in product((0,1), repeat=6):
        law[g,u,d,z,c,q] = F(1,2) * prod([
            channel(g,u,F(2,3)), channel(g,d,F(4,5)),
            channel(d,z,F(7,10)), channel(d,c,F(5,8)), channel(d,q,F(3,4))])
    assert sum(law.values()) == 1
    def ratio(x,y,*c):
        return conditional_ratio(law,(x,),(y,),c)
    a, b = ratio(0,3,1,4), ratio(0,3,1,4,5)
    d, e = ratio(3,5,1,4), ratio(3,5,1,4,0)
    assert all(a[s]*e[s] == b[s]*d[s] for s in law)
    assert any(a[s] != b[s] for s in law) and any(e[s] != 1 for s in law)
    print("signed identity and nonzero second term", len(law), "atoms")

def mixture():
    # A backward flag is sampled under the marginal at Y.
    # The true flag D is informative about G even given the reading.
    mass = {(d,g,y): F(1,2)*(F(4,5) if d == g else F(1,5))*
            (F(2,3) if y == d else F(1,3))
            for d,g,y in product(range(2),repeat=3)}
    dy, gy, yy = Counter(), Counter(), Counter()
    for (d,g,y), p in mass.items():
        dy[d,y] += p
        gy[g,y] += p
        yy[y] += p
    fake = {(d,g,y): dy[d,y]*gy[g,y]/yy[y] for d,g,y in mass}
    assert sum(fake.values()) == 1 and fake != mass
    assert all(v == 1 for v in conditional_ratio(fake,(0,),(1,),(2,)).values())
    assert any(v != 1 for v in conditional_ratio(mass,(0,),(1,),(2,)).values())
    assert all(sum(fake[d,g,y] for d in range(2)) == gy[g,y]
               for g,y in gy)
    print("backward flag differs from true flag", sum(abs(mass[s]-fake[s]) for s in mass)/2)

def redraw():
    # Conditional squared change, repeated versus independent draws.
    for p in (F(1,4),F(3,5),F(1,2)):
        mass = (1-p,p)
        price = sum(mass[i]*mass[j]*(i-j)**2 for i,j in product(range(2),repeat=2))
        assert price == 2*p*(1-p) > 0
        assert sum(mass[i]*(i-i)**2 for i in range(2)) == 0
    print("independent vs reused draws", price, 0)

if __name__ == "__main__":
    for size in (8,10,16):
        torus(size)
    signed()
    mixture()
    redraw()
