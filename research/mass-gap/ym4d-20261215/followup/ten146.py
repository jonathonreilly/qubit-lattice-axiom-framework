"""Finite checks for TC146. No simulation of Wilson dynamics."""
from fractions import Fraction as F
from itertools import product


def adaptive_score():
    # Volumes t^3 and u^3 in ratio 1:64. A product law fixes the
    # optimizing indices, then the same choices are tested on joined laws.
    tested = set()
    for x0, x1, y0, y1 in product(range(5), repeat=4):
        x, y = (x0, x0 + x1), (y0, y0 + y1)
        q = [[F(i*j) for j in y] for i in x]
        diagonal = min(range(2), key=lambda i: q[i][i]/64**i)
        cross = max(range(2), key=lambda i: q[i][1-i])
        tested.add((diagonal, cross))

        def score(m):
            return m[diagonal][diagonal]/64**diagonal - m[cross][1-cross]/8

        assert score(q) <= 0
        for w in (F(1, 7), F(1), F(35)):
            joined = [[w, 2*w], [3*w, 64*w]]
            assert score(joined) >= w/2
    assert len(tested) == 4
    # Replacing the smaller diagonal by the larger can reverse the sign.
    assert F(1) - F(1, 8) > 0


def replication():
    # All-subset control gives the product bound by expansion. Matching
    # each one-site mean can fail at the very first repeated use.
    z = F(1, 8)
    for n in range(2, 9):
        iid = F(0)
        for word in product((F(0), F(2)), repeat=n):
            term = F(1)
            for w in word:
                term *= 1 + z*w
            iid += term / 2**n
        copied = (1 + (1 + 2*z)**n)/2
        assert iid == (1 + z)**n < copied


def r_entry(lam, n, x, y):
    return (1 + (-1)**(x+y)*lam**n)/2


def six_rows():
    # Build both normalized transfer contractions on exactly the same
    # six-row support. A common lower term has no permutation dependence.
    lengths = 3, 6, 9
    for lam in (F(1, 9), F(2, 3), F(31, 32)):
        z = lambda n: 1 + lam**n
        sums, correlations = [0, 0], [0, 0]
        common = 0
        for word in product(range(2), repeat=6):
            x, y = word[:3], word[3:]
            inside = F(1)
            for i, length in enumerate(lengths):
                inside *= r_entry(lam, length-1, x[i], y[i])
            lower = inside*((1-lam)/2)**3
            common += lower
            for a, perm in enumerate(((0, 2, 1), (1, 0, 2))):
                weight = inside
                for i, j in enumerate(perm):
                    weight *= r_entry(lam, 1, y[i], x[j])
                assert lower <= weight
                sums[a] += weight
                correlations[a] += (-1)**(y[1]+x[2])*weight
        assert common == (1-lam)**3
        assert sums == [z(3)*z(15), z(9)**2]
        assert correlations[1] == 0
        assert correlations[0]/sums[0] == (lam + lam**14)/z(15) >= lam
        assert sums[0] >= sums[1]
        # Multiplying by static multiplicity or a common exponential
        # leaves the comparison invariant.
        changed = lambda n: 17*F(5, 3)**n*z(n)
        assert changed(3)*changed(15)/changed(9)**2 == sums[0]/sums[1]


def disjoint_faces():
    # Axis labels 0 (time), 1 (pivot), 2, 3. Check periodic indexing
    # including a side not divisible by four and the minimum side.
    for s in (8, 11, 12, 15):
        marks = set()
        for pos in product(range(0, s-s%4, 4), repeat=3):
            through = set()
            for time in range(2):
                for axis in (0, 2, 3):
                    for offset in (0, -1):
                        origin = [time, *pos]
                        origin[axis] = (origin[axis] + offset) % s
                        through.add((tuple(origin), axis))
            assert len(through) == 11
            assert not marks.intersection(through)
            marks.update(through)
    assert F(95, 100) + F(30, 100)/5 == F(101, 100)
    assert 2*F(30, 100) < 1


if __name__ == "__main__":
    adaptive_score()
    replication()
    six_rows()
    disjoint_faces()
    print("TC146 finite checks passed")
