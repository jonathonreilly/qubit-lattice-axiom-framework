"""RA231. Exact finite controls of the topology, charged sets and normalization.

No sampling, asymptotic Wilson estimate or external dependencies.
"""
from fractions import Fraction as Q
from itertools import combinations, product


def collar_betti(dim, hole, radius):
    """GF(2) cellular matrices for closed cubical shells incl. both walls."""
    cells = [[] for _ in range(4)]
    for k in range(4):
        for axes in combinations(range(dim), k):
            for x in product(*(range(-radius, radius+1-(i in axes))
                               for i in range(dim))):
                # One coordinate interval must miss the open inner cube.
                if any(z >= hole or z+(i in axes) <= -hole
                       for i, z in enumerate(x)):
                    cells[k].append((x, axes))
    ranks = [0]
    for k in range(1, 4):
        idx = {s: i for i, s in enumerate(cells[k-1])}
        basis = {}
        for x, axes in cells[k]:
            col = 0
            for a in axes:
                f = tuple(i for i in axes if i != a)
                y = x[:a]+(x[a]+1,)+x[a+1:]
                col ^= (1 << idx[x, f]) | (1 << idx[y, f])
            while col:
                i = col.bit_length()-1
                if i not in basis:
                    basis[i] = col
                    break
                col ^= basis[i]
        ranks.append(len(basis))
    return tuple(len(cells[k])-ranks[k]-ranks[k+1] for k in range(3))


def topology():
    for a, b in ((1, 1), (2, 2), (1, 2)):
        assert collar_betti(4, a, b) == (1, 0, 0)
    # The same primitive assertion would be false with an S^2 hole.
    assert collar_betti(3, 1, 2) == (1, 0, 1)
    assert collar_betti(2, 1, 2) == (1, 1, 0)
    print("4D cubical collar and wall ranks, lower-dimensional counterexamples ok")


def exchange():
    # Exact curl test on a 3D strip of cubes. Each horizontal square h_i
    # and one side square v_i can carry marks. Toggling a particular
    # horizontal edge at height i toggles h_i and adjacent v's.
    n = 24
    walls = {0, n}
    def curl(edges):
        return {(j, "h") for j in edges} | {
            (j, "v") for j in range(n) if (j in edges) != (j+1 in edges)}
    cubes = [{(i, "h"), (i+1, "h"), (i, "v")} for i in range(n)]
    def parts(faces):
        rem = set(faces)
        while rem:
            p = {rem.pop()}
            while True:
                new = rem.intersection(set().union(*(c for c in cubes if p & c)))
                if not new:
                    break
                p |= new
                rem -= new
            yield p
    def touches(p, wall):
        return (wall, "h") in p
    def good(a):
        return all(len(p) < 3 or not any(touches(p, w) for w in walls)
                   for p in parts(curl(a)))
    def flip(a, b):
        union = list(parts(curl(a) | curl(b)))
        selected = set().union(*(p for p in union if touches(p, 0)))
        assert not touches(selected, n)
        z = a ^ b
        primitive = {j for j in z if (j, "h") in selected}
        assert curl(primitive) == selected & (curl(a) ^ curl(b))
        assert primitive & walls == z & {0}
        return a ^ primitive, b ^ primitive
    def energy(a):
        # Identity reference lifted by centre signs, h_p is 0 or 2.
        return 2*len(curl(a))
    # Includes an overlap of marks. Swapping a single face can break closure.
    a, b = {0, 2, 8, n}, {1, 3, 9}
    c, d = flip(a, b)
    assert good(a) and good(b) and good(c) and good(d)
    assert flip(c, d) == (a, b)
    assert energy(a)+energy(b) == energy(c)+energy(d)
    assert (0 in c, 0 in d, n in c, n in d) == (0 in b, 0 in a, n in a, n in b)
    assert all(len(p & curl(a)) % 2 == 0 for p in cubes)
    assert any(len(p & (curl(a) ^ {(0, "h")})) % 2 for p in cubes)
    # Both flags can hold on a crossing. No individual component spans it.
    a, b = set(range(0, n+1, 2)), set(range(1, n, 2))
    assert good(a) and good(b)
    assert len(list(parts(curl(a) | curl(b)))) == 1
    i, j = a-walls, b-walls
    t = len(curl(i) | curl(j))
    assert len(list(parts(curl(i) | curl(j)))) == 1 and t >= 3
    assert curl(i) <= curl(a) and curl(j) <= curl(b)
    assert curl(i) & curl(j)  # counting each overlap just once loses action
    assert good(a ^ i) and good(b ^ j)
    gain = energy(a)+energy(b)-energy(a ^ i)-energy(b ^ j)
    assert gain == 2*(len(curl(i))+len(curl(j))) > 2*t
    # Deleting a wall component would change the wall data.
    assert (a ^ i) & walls == a & walls != (a ^ {0}) & walls
    print("component swap, involution, crossing despite two flags and deletion ok")


def weights():
    # A finite polymer comparison, separate from the Wilson statement.
    # s is a chain of marks with activity 1/32 and a factor 2 for each
    # adjacent pair. x and y are endpoint bits, a the shared observation.
    # The exterior y is absent on the auxiliary copy. Its normalizer
    # must still include the interior x with its actual boundary weight.
    rare = Q(1, 10**40)
    states = list(product((0, 1), repeat=9))
    def cell(a, x, y, flag):
        total = Q(0)
        for s in states:
            if flag and (all(s[:3]) or all(s[-3:])):
                continue
            pairs = sum(i*j for i, j in zip(s, s[1:]))
            left = (rare if x else 1) * (1+3*(s[0] == x)+a*(1+x))
            right = 1 if y is None else 1+2*(s[-1] == y)+a*y
            total += Q(2**pairs, 32**sum(s)) * left * right
        return total
    z = {}
    for a in (0, 1):
        aux = [cell(a, x, None, True) for x in (0, 1)]
        z[a] = sum(aux)
        for y in (0, 1):
            original = [cell(a, x, y, False) for x in (0, 1)]
            accepted = [cell(a, x, y, True) for x in (0, 1)]
            assert 0 < original[1]/sum(original) < 10*rare
            for x in (0, 1):
                actual = original[x]
                decoded = sum(accepted)*aux[x]/z[a]
                # Direct finite rational comparison, no fitted rates.
                assert 0 < actual-accepted[x] < actual/1000
                assert abs(decoded-actual) < actual/1000
                assert abs(decoded-accepted[x]) < accepted[x]/10**8
                # Omitting division by Z_a fails on this same comparison.
                assert abs(decoded*z[a]-actual) > actual
    assert z[0] != z[1]
    print("exact tilted polymer weights and rejection of missing normalization ok")


def static():
    for k in (2, 10, 40):
        f = Q(1, 10**k)
        p = f*f
        # Reading has mass p plus a false alarm from the common state.
        raw = p+(1-p)*f
        assert raw/p > 1/f and p/raw < f
        assert raw-(1-p)*f == p
        for x in (Q(0), Q(2, 3), Q(1)):
            joint = lambda t: p*p+p*(1-p)*t
            assert (joint(x)-p*p)/(p*(1-p)) == x
            assert (joint(x)-joint(x*x))/(p*(1-p)) == x*(1-x)
    print("rare false alarms, static and nonstatic returns ok")


def overlap():
    # H is a hidden label. A=1 on H and on a false alarm of conditional
    # probability f outside H. Reject exactly those false alarms. In the
    # absence of a flag the optimal classifier can lose every rare input.
    for k in (3, 25):
        f = Q(1, 10**k)
        p = f*f
        obs = [(p, (1-p)*f), (Q(0), (1-p)*(1-f))]
        kept = [(p, Q(0)), (Q(0), (1-p)*(1-f))]
        def risk(rows):
            direct = min(sum(u if not pick else v
                             for (u, v), pick in zip(rows, choice))
                         for choice in product((0, 1), repeat=len(rows)))
            assert direct == sum(min(row) for row in rows)
            return direct/p
        assert risk(obs) == 1 and risk(kept) == 0
        # With no information about H and both classes accepted, risk is one.
        assert risk([(p, 1-p)]) == 1
        # A classifier with symmetric small relative error.
        e = Q(1, 97)
        assert risk([(p*(1-e), p*e), (p*e, 1-p-p*e)]) == 2*e
    print("accepted overlap, direct classifier enumeration and rare-label failure ok")


if __name__ == "__main__":
    topology()
    exchange()
    weights()
    static()
    overlap()

