"""Exact checks for finite identities in the open-layer argument (stdlib)."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product


def chains(words, cut):
    """An oriented open segment retains one endpoint weight of each type."""
    pieces = Counter()
    for word in words:
        cuts = [i for i, letter in enumerate(word) if letter == cut]
        assert cuts
        for i, j in zip(cuts, cuts[1:] + [cuts[0]+len(word)]):
            pieces["left", (2*word)[i+1:j], "right"] += 1
    return pieces


def check_chains():
    for plus, minus in [(("AB", "AB"), ("ABAB",)),
                        (("AB", "AABB"), ("AAB", "ABB"))]:
        for cut in "AB":
            actual = chains(plus, cut)
            expected = chains(minus, cut)
            assert actual == expected
            mutant = actual.copy()
            k = next(iter(mutant))
            mutant[k] -= 1
            mutant[k[0], k[1], None] += 1
            assert mutant != expected


def check_holder():
    for h in range(1, 32):
        weights = [Q(1, h)] + [Q(1, j*(j+1)) for j in range(1, h)]
        assert sum(weights) == 1
        # Vector coefficients on the independent D_i.
        coefficients = [weights[0]] * h
        for j in range(1, h):
            for i in range(j):
                coefficients[i] += weights[j]
            coefficients[j] -= j * weights[j]
        assert coefficients == [1] + [0] * (h-1)
    assert Q(144, 1000) / (1-Q(144, 1000)) < Q(1, 2)


# Unit quaternions encoded as a signed index 1,2,3,4 corresponding to 1,i,j,k.
table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))
group = tuple(v for k in range(1, 5) for v in (k, -k))


def mul(*args):
    result = 1
    for a in args:
        sign = 1 if a * result > 0 else -1
        result = sign * table[abs(result)-1][abs(a)-1]
    return result


def inv(x):
    return x if abs(x) == 1 else -x


def w(x):
    return x if abs(x) == 1 else 0


def mark(X, Y, bonds):
    # Each vertex occurs twice in the four-cycle, once in a chain endpoint.
    # The eight coordinate points integrate products up to degree two in that
    # vertex exactly on S^3 (zero first moments, covariance I/4).
    total = 0
    for U in product(group, repeat=4):
        term = 1
        for e in range(bonds):
            term *= w(mul(X[e], U[(e+1) % 4], inv(Y[e]), inv(U[e])))
            if not term:
                break
        total += term
    return Q(total, 8**4)


def check_loop():
    I = (1, 1, 1, 1)
    # Any proper nonempty subset of distinct cycle bonds has a leaf, so its
    # integral vanishes. Thus the mixed monomial in log G equals that in G.
    for X, Y in [(I, I), ((2, 3, -4, 1), (-1, 1, 1, 1)),
                 ((3, 1, 1, 1), (4, 1, 1, 1)),
                 ((2, 3, 2, 3), (4, 2, 4, 2))]:
        tx, ty = w(mul(*X)), w(mul(*Y))
        assert mark(X, Y, 4) == Q(tx*ty, 64)
        assert mark(X, Y, 3) == 0
        connected = (mark(X, Y, 4) - mark(X, I, 4)
                     - mark(I, Y, 4) + mark(I, I, 4))
        assert connected == Q((1-tx)*(1-ty), 64)
    assert mark(I, I, 3) != Q(1, 64)


if __name__ == "__main__":
    check_chains()
    check_holder()
    check_loop()
    print("P5 words, endpoint and bond mutations, Holder weights and quartic SU(2) coefficient passed.")
