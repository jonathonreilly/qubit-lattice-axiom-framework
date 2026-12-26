"""WA208. Exact finite product control with random one-site conditional laws."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def law(params, x):
    return prod(t if z else 1-t for t, z in zip(params, x))


def coordinate(f, p, i, center):
    result = {}
    for x, v in f.items():
        a, b = [x[:i]+(z,)+x[i+1:] for z in (0, 1)]
        mean = (1-p[i])*f[a]+p[i]*f[b]
        result[x] = v-mean if center else mean
    return result


def project(f, p, mask):
    for i, center in enumerate(mask):
        f = coordinate(f, p, i, center)
    return f


def norm2(f, p):
    return sum(law(p, x)*v*v for x, v in f.items())


def check():
    n = 3
    words = list(product((0, 1), repeat=n))
    # A wall value selects the mixing distribution of the local neighbors.
    # Conditional on them each coordinate has a different heat bath.
    table = [(Q(1, 11), Q(6, 7)), (Q(2, 9), Q(5, 6)), (Q(3, 8), Q(1, 2))]
    examples = 0
    for w in words:
        params = tuple(Q(1+3*t+i, 8) for i, t in enumerate(w))
        p = tuple((1-z)*a+z*b for z, (a, b) in zip(params, table))
        f = {(x, y, z): Q(5*x*y+2*x*z-9*y*z+7*x*y*z-1) for x, y, z in words}
        assert sum(norm2(project(f, p, mask), p) for mask in words) == norm2(f, p)
        budgets = {neighbor: Q(0) for neighbor in words}
        for mask in words:
            lhs = project(f, p, mask)
            mean = dict.fromkeys(words, Q(0))
            upper = raw = Q(0)
            for neighbor in words:
                pi = tuple(row[i] for row, i in zip(table, neighbor))
                weight = law(params, neighbor)
                term = project(f, pi, mask)
                for x in words:
                    mean[x] += weight*term[x]
                cost = prod(max(a/b, (1-a)/(1-b)) for a, b, keep in zip(p, pi, mask) if keep)
                upper += weight*cost*norm2(term, pi)
                raw += weight*norm2(term, pi)
                budgets[neighbor] += norm2(term, pi)
            # Averaging commutes with the product of independent one-coordinate maps.
            assert lhs == mean
            examples += norm2(lhs, p) > raw
            for i, keep in enumerate(mask):
                if keep:
                    mean = coordinate(mean, p, i, True)
            assert mean == lhs
            assert norm2(lhs, p) <= upper
        for neighbor, total in budgets.items():
            pi = tuple(row[i] for row, i in zip(table, neighbor))
            assert total == norm2(f, pi)
    assert examples
    print(f"Checked {len(words)**2} wall/subset pairs, {examples} violate the bound without a norm cost")


if __name__ == "__main__":
    check()
