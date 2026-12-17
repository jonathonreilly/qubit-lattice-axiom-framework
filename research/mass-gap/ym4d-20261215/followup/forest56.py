"""FH56 geometric and normalization controls. Python 3 and NumPy."""
from collections import Counter
from itertools import combinations, product
import numpy as np

sizes = (6, 8, 4, 6)
sites = list(product(*[range(s) for s in sizes]))
dirs = range(4)


def shift(x, i, step=1):
    return tuple((u+(step if j == i else 0)) % sizes[j] for j, u in enumerate(x))


def field(x):
    return int('0023312112133200'[sum((x[i] % 2) << i for i in dirs)])


fixed = {(x, field(x)) for x in sites}
active = {(x, i) for x in sites for i in dirs} - fixed
faces = []
counts = Counter()
for x in sites:
    assert field(shift(x, field(x))) == field(x)
    for i, j in combinations(dirs, 2):
        edges = ((x, i), (shift(x, i), j), (shift(x, j), i), (x, j))
        assert sum(edge in fixed for edge in edges) == 1
        faces.append(edges)
        for edge in set(edges) & active:
            counts[edge] += 2
assert set(counts) == active and set(counts.values()) == {12}
for origin in (0, 1):
    for x, i in fixed:
        reflected = ((2*origin-x[0]-(i == 0)) % sizes[0], *x[1:])
        assert (reflected, i) in fixed

lines = []
used = set()
for x in sites:
    if x in used:
        continue
    i = field(x)
    line = [(shift(x, i, t), i) for t in range(sizes[i])]
    assert all(edge in fixed and edge[0] not in used for edge in line)
    used.update(u for u, _ in line)
    lines.append(line)
assert len(used) == len(sites)
print("sites", len(sites), "cycles", len(lines), "faces", len(faces),
      "active degree", max(counts.values()))

# Deterministic noncommuting SU(2) elements and a genuine gauge change.
def element(n):
    a, b, c, d = np.array([n % 7 - 3., n % 5 - 2., n % 11 - 5., 1.])
    return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]]) / (a*a+b*b+c*c+d*d)**.5


U = {(x, i): element(4*k+i) for k, x in enumerate(sites) for i in dirs}
ident = np.eye(2)
G = {}
target = {}
for line in lines:
    W = ident
    for edge in line:
        W = W @ U[edge]
    g = element(23)
    h = g.conj().T @ W
    q = ident
    for k, edge in enumerate(line):
        G[edge[0]] = q
        a = g if k == 0 else (h if 2*k == len(line) else ident)
        target[edge] = a
        q = a.conj().T @ q @ U[edge]
    assert np.max(abs(q-ident)) < 2e-14
V = {(x, i): G[x] @ u @ G[shift(x, i)].conj().T for (x, i), u in U.items()}
assert max(np.max(abs(V[a]-target[a])) for a in fixed) < 2e-14


def traces(data):
    return np.array([(data[a] @ data[b] @ data[c].conj().T @ data[d].conj().T).trace().real/2
                     for a, b, c, d in faces])


assert np.max(abs(traces(U) - traces(V))) < 2e-14
bad = V.copy()
bad[lines[0][0]] = ident
assert np.max(abs(traces(U)-traces(bad))) > .1
print("split-product change preserved every half trace, dropped holonomy rejected")

# Two distinct normalized transfers: cancellation of extensive log partitions.
P = np.array([[3., 2., 1.], [1., 3., 2.]])
Q = P @ P.T
w = np.linalg.eigvalsh(Q)
h = np.log((w/w[-1])**5 @ np.ones(2))
def heat(multiplier):
    logw = np.log(w*multiplier)
    return np.logaddexp.reduce(5*logw) - np.logaddexp.reduce(500*logw)/100


assert abs(heat(1)-h) < 1e-12 and abs(heat(2)-h) < 1e-12
assert abs(heat(2)-5*np.log(2)-h) > 3
print(f"pair log heat={h:.9f} wrong common top shift={5*np.log(2):.7f}")
