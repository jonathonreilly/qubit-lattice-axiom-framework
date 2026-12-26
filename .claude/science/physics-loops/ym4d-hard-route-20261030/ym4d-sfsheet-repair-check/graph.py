# Independent rebuild of the two-colour graph G (row 2117 check).
import itertools, sys
J = {0:0, 1:2, 2:3, 3:1}
def col(z, i):
    c = i
    for j in range(4):
        if z[j] % 2: c ^= J[i ^ j]
    return c
def add(z, i, s, P):
    w = list(z); w[i] = (w[i] + s) % P[i]; return tuple(w)
def links(P):
    for z in itertools.product(*[range(p) for p in P]):
        for i in range(4): yield (z, i)
def plaqs(P):
    for z in itertools.product(*[range(p) for p in P]):
        for i in range(4):
            for j in range(i+1, 4):
                # boundary as oriented traversal: (link, +1 forward / -1 backward)
                yield (z, i, j), [((z, i), +1), ((add(z, i, 1, P), j), +1),
                                  ((add(z, j, 1, P), i), -1), ((z, j), -1)]
def endpoints(l, P):
    z, i = l; return z, add(z, i, 1, P)
def parity(z): return sum(z) % 2
