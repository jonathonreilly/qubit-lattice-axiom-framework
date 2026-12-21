"""FO137 finite diagnostics. No Wilson trajectory or convergence claims."""
from fractions import Fraction
from itertools import combinations, product
from math import factorial


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def match_edges(left, right, radius):
    return [(i, j) for i, a in enumerate(left) for j, b in enumerate(right)
            if abs(b-a) < radius]


def order_tests():
    # Grid spacing in a list is at least 8, matching requires distance below 2.
    values = range(20)
    grid = [a for n in range(4) for a in combinations(values, n)
            if all(y-x >= 8 for x, y in zip(a, a[1:]))]
    counts = [0, 0, 0]
    for a, b in product(grid, repeat=2):
        edges = match_edges(a, b, 2)
        i_set, j_set = ({edge[k] for edge in edges} for k in (0, 1))
        require(len(i_set) == len(edges) == len(j_set), "vertex collision")
        if len(i_set) == len(a) and len(j_set) == len(b):
            require(len(a) == len(b) and all(i == j for i, j in edges),
                    "perfect pairing must be ordered")
            counts[0] += 1
        else:
            # Locate an isolated vertex directly, including within-list distances.
            c = a + b
            require(any(all(i == j or abs(x-y) >= 2 for j, y in enumerate(c))
                        for i, x in enumerate(c)), "unmatched implies isolated")
            counts[1 + int(len(a) != len(b))] += 1
    # These two lists need no common divider for their first and second slots.
    a, b = (0, 8), (9, 17)
    require(max(a[0], b[0]) >= min(a[1], b[1]) and
            match_edges(a, b, 2) == [(1, 0)], "different divider control")
    require(len(match_edges((1, 1), (1, 1), 2)) > 2, "tie creates ambiguity")
    require(len(match_edges((0, 8), (4,), 5)) == 2, "excessive matching radius")
    print("ordered, unmatched equal, unmatched unequal", counts)


def apply(mat, x):
    return tuple(sum(a*b for a, b in zip(row, x)) for row in mat)


def transpose(mat):
    return tuple(zip(*mat))


def sq(x):
    return sum(a*a for a in x)


def matrix_tests():
    # Integer energy levels, fixed positive transfer, and signed real weights.
    n = 10
    a = tuple(tuple(((3*i + 7*j + 5) % 9 - 4) if i-j in (1, 2) else 0
                    for j in range(n)) for i in range(n))
    adj = transpose(a)
    tests = 0
    detects = False
    for seed in range(1, 8):
        v = tuple((seed * (i+1)) % 11 - 5 for i in range(n))
        for _ in range(n):
            av, w = apply(a, v), apply(adj, v)
            x, y = apply(adj, av), apply(a, w)
            left = sq(av) - sq(w)
            right = sum(z * (s-t) for z, s, t in zip(v, x, y))
            require(left == right, "commutator sign")
            detects |= (left != -right)
            require(sq(w)**2 <= sq(v)*sq(y), "descending Cauchy")
            v = w
            tests += 1
        require(sq(v) == 0, "positive transfer terminates")
    require(detects, "commutator should detect reversed order")
    # Adding a zero-transfer slot prevents the lowering argument.
    wrong = tuple(tuple(val+int(i == j) for j, val in enumerate(row))
                  for i, row in enumerate(adj))
    v = (1,) + (0,)*(n-1)
    for _ in range(n):
        v = apply(wrong, v)
    require(sq(v) > 0, "zero transfer countercontrol")
    print("matrix descent steps", tests)


def normalization_tests():
    weights = [Fraction(j, 21) for j in range(1, 7)]
    for n in range(7):
        def term(js):
            a = Fraction((1 + sum(js))**2)
            for j in js:
                a *= weights[j]
            return a
        # Discrete ties have positive mass, so explicitly exclude them.
        full = sum(term(js) for js in product(range(6), repeat=n) if len(set(js)) == n)
        ordered = sum(term(js) for js in combinations(range(6), n))
        require(full == factorial(n)*ordered, "symmetric restriction")
        if n >= 2:
            require(full != ordered, "omitted normalization")
    print("symmetric sector normalizations through n=6")


if __name__ == "__main__":
    order_tests()
    matrix_tests()
    normalization_tests()
