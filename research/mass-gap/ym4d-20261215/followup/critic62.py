"""CR62. Exact finite kernel tests and separate slow-mode diagnostics."""
from fractions import Fraction as R
from itertools import product
from math import exp, log, sqrt

Q = range(3)
basis = ((1, 1, 1), (1, 0, -1), (1, -2, 1))
eigen = (R(4), R(3, 2), R(1, 2))
W = (R(1), R(3, 2), R(7, 3))


def mean(a):
    return sum(a, R(0))/3


def inner(f, h, w=basis[0]):
    return mean(w[i]*f[i]*h[i] for i in Q)


C = [[sum(e*p[i]*p[j]/inner(p, p) for e, p in zip(eigen, basis))
      for j in Q] for i in Q]
assert min(min(row) for row in C) > 0


pairs = list(product(Q, repeat=2))
weight = [W[i]*W[j] for i, j in pairs]
modes = [([basis[a][i]*basis[b][j] for i, j in pairs], eigen[a]*eigen[b])
         for a, b in pairs]


def dot(f, g, wt=(1,)*9):
    return sum(u*v*w for u, v, w in zip(f, g, wt))/R(9)


def dual(D):
    orth = []
    for col, e in modes:
        if e*D < 1:
            continue
        v = list(col)
        for b in orth:
            c = dot(v, b, weight)/dot(b, b, weight)
            v = [a-c*x for a, x in zip(v, b)]
        orth.append(v)
    return orth


def project(f, orth):
    u = [R(0)]*9
    for b in orth:
        c = dot(f, b, weight)/dot(b, b, weight)
        u = [a+c*x for a, x in zip(u, b)]
    return u


def move(mark, D, wrong=False):
    # Four rows. The inner pair shares a single central transition.
    orth = dual(D)
    inv, kernel = [], [[C[a][i]*C[b][j] for i, j in pairs] for a, b in pairs]
    for x, (a, b) in enumerate(pairs):
        h = [t*mark[i, a, b, j] for t, (i, j) in zip(kernel[x], pairs)]
        g = project(h, orth)
        coeff = [dot(p, g)/dot(p, p)/e for p, e in modes]
        assert all(u == 0 for u, (_, e) in zip(coeff, modes) if e*D < 1)
        v = [sum(u*p[i] for u, (p, e) in zip(coeff, modes)) for i in range(9)]
        assert all(dot(row, v) == g[i] for i, row in enumerate(kernel))
        assert dot(v, v) <= D**2*dot(g, g)
        inv.append(v)
        diff = [s-t for s, t in zip(h, g)]
        for outer in kernel:
            low = [(p, dot(p, outer)/dot(p, p)) for p, e in modes if e*D >= 1]
            tail = [val-sum(c*p[i] for p, c in low) for i, val in enumerate(outer)]
            assert dot(diff, outer, weight) == dot(diff, tail, weight)
            assert dot(diff, outer, weight)**2 <= dot(h, h, weight)*dot(tail, tail, weight)
            assert D*dot(tail, tail) <= sum(dot(p, outer)**2/(dot(p, p)*e)
                                            for p, e in modes)
    w = [weight[i]*(1 if wrong else C[a][b]) for i, (a, b) in enumerate(pairs)]
    return {z: sum(t*f[j] for t, f in zip(w, inv))/(9*w[j])
            for j, z in enumerate(pairs)}


def insert(f, left, right_end):
    total = R(0)
    for x, value in f.items():
        term = value*C[x[-1]][right_end]
        for a, z in zip((left,)+x, x):
            term *= C[a][z]*W[z]/3
        total += term
    return total


# Time-asymmetric four-row reading. Test all external fields on both ends.
def value(x):
    a, b, c, d = x
    return R((3*a+b*(d+2)+2*c+4*a*d) % 11, 11)


J = {x: value(x)-value(x[::-1]) for x in product(Q, repeat=4)}
exact = move(J, 4)
bad = move(J, 4, True)
# An empty extra row multiplier is already in the transfer in each comparison.
extend = lambda f: {x: f[x[1:3]] for x in J}
err = lambda f: max(abs(insert(J, i, j)-insert(extend(f), i, j))
                    for i, j in pairs)
assert err(exact) == 0 and err(bad) > 0
print('exact paired move, omitted central weight error', err(exact), err(bad))
for D in (1, 4):
    odd = move(J, D)
    assert all(odd[p] == -odd[p[::-1]] for p in pairs)
    H = project([C[i][j]*odd[i, j] for i, j in pairs], dual(D))
    skew = max(abs(H[pairs.index(p)]+H[pairs.index(p[::-1])]) for p in pairs)
    assert skew == 0
    print('rank, skew, paired-move error', len(dual(D)), skew, err(odd))


def ln_return(j, t):
    x, y = -t, -j-t/j**2
    return max(x, y)+log(1+exp(-abs(x-y)))


for j in (20, 50, 100):
    early, late = [exp(ln_return(j, t+1)-ln_return(j, t)) for t in (1, 2*j)]
    heat = log(1+exp(-sqrt(j)))
    assert early < .38 < .99 < late
    print('j, early ratio, late ratio, static-control log heat',
          j, *(f'{v:.9g}' for v in (early, late, heat)))
