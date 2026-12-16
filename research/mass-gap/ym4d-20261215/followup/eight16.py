"""Exact checks for eight16. The matrix check tests insertion order only."""
from fractions import Fraction as F


def costs(e):
    l, r = F(8, 7)+e, 1+e/2
    d, g, aux = r-l, -F(5, 7), -F(3, 7)
    h, field = -F(12, 7)-e/2, F(2, 7)-e/2
    assert r+h == g and field-l <= g
    assert r/2-l > g  # previous perimeter-only replacement loses a power
    assert max(-F(1, 2), F(1, 2)-l, -F(3, 2), field-l) <= aux
    for i in range(1, 6):
        prev, target = F(1-i, 7), -F(i, 7)
        assert max(d+prev, r+h, r+20*d, prev+2*d,
                   aux+2*d, r-2, field-l) <= target
    assert 3+g-2*l == -2*e
    print("slack", e, "old error excess", r/2-l-g, "total", 3+g-2*l)


def mul(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])


def matrix(*factors):
    out = (1, 0, 0, 1)
    for factor in factors:
        out = mul(out, factor)
    return out


def inv(a):
    assert a[0]*a[3]-a[1]*a[2] == 1
    return (a[3], -a[1], -a[2], a[0])


def insertion():
    # Formal noncommuting determinant-one matrices with integer entries.
    p, u, q = (1, 1, 0, 1), (2, 1, 1, 1), (1, 0, 2, 1)
    tree, color = (3, 2, 1, 1), (0, 1, -1, 0)
    gen = matrix(inv(tree), color, tree)
    assert matrix(p, gen, u, q) == matrix(matrix(p, inv(tree)), color,
                                          matrix(tree, u, q))
    # Both sides omit the common minus sign of a reversed insertion.
    assert matrix(p, inv(u), gen, q) == matrix(matrix(p, inv(u), inv(tree)),
                                               color, matrix(tree, q))
    assert matrix(p, inv(u), gen, q) != matrix(p, gen, inv(u), q)


for slack in (F(0), F(1, 100), F(1, 317), F(1, 10000)):
    costs(slack)
insertion()
print("formal insertion checks passed")
