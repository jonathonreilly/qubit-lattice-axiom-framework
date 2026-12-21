"""Exact finite checks for the shell and endpoint identities in SH133."""
from fractions import Fraction as F
from itertools import product
bits = (0, 1)
rows = tuple(product(bits, repeat=2))


def one(i, j):
    return F(1) if i == j else F(1, 3)


def crossing(x, y):
    return one(x[0], y[0]) * one(x[1], y[1])


def weight(x):
    return F(1, x[0] + 1) * F(1, 1 + int(x[0] != x[1]))


def shell(x, z):
    return F(1, 2 + int(x[1] != z))


def mean(values):
    values = list(values)
    return sum(values) / len(values)


def apply(values):
    return {x: mean(crossing(x, y) * values[y] for y in rows) for x in rows}


def boundary_conjugate(values, z):
    mid = {(i, b): shell((i, b), z) *
           mean(one(b, c) * values[i, c] for c in bits) for i, b in rows}
    return {(i, b): (9 * mid[i, b] - 3 * mid[i, 1-b]) / 4 for i, b in rows}


def check(seed):
    def last(t, u, a):
        return F((seed + 3*t + 5*u[0] + 2*u[1] + 4*a) % 13 - 6, 9)

    def middle(t, y):
        return mean(crossing(y, u)*one(t, a)*weight(u)*shell(u, a)*last(t, u, a)
                    for u, a in product(rows, bits))

    sq_next = mean(weight(u)*shell(u, a)*last(t, u, a)**2
                   for t, u, a in product(bits, rows, bits))
    q = {t: {u: mean(one(t, a)*shell(u, a)*last(t, u, a) for a in bits)
             for u in rows} for t in bits}
    assert mean(weight(u)*q[t][u]**2 for t, u in product(bits, rows)) <= sq_next
    tmid = {t: {y: middle(t, y) for y in rows} for t in bits}
    wq = {t: {u: weight(u)*q[t][u] for u in rows} for t in bits}
    assert all(apply(wq[t]) == tmid[t] for t in bits)
    conj = {t: boundary_conjugate(wq[t], t) for t in bits}
    for z in bits:
        p = {y: mean(one(z, t)*shell(y, t)*tmid[t][y] for t in bits) for y in rows}
        f = {u: mean(one(z, t)*conj[t][u] for t in bits) for u in rows}
        assert apply(f) == p
        prev = apply({y: weight(y)*p[y] for y in rows})
        direct = {x: mean(crossing(x, y)*weight(y)*one(z, t)*shell(y, t)*tmid[t][y]
                          for y, t in product(rows, bits)) for x in rows}
        assert prev == direct
        exact = mean(weight(x)*shell(x, z)*direct[x]**2 for x in rows)
        dropped = mean(weight(x)*prev[x]**2 for x in rows)
        assert exact < dropped <= 3*exact
        paired = mean(weight(y)*p[y]**2 for y in rows)
        assert paired == mean(prev[x]*f[x] for x in rows)
        assert paired**2 <= dropped * mean(f[x]**2/weight(x) for x in rows)


for k in range(13):
    check(k)
print("13 signed tables, 26 previous endpoints, shell conjugation and pairings exact")
print("Omitting the previous shell factor failed all 26 equality tests")
