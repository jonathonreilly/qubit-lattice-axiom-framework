"""CC246 finite algebra diagnostics. Run python3 -E critic246.py (NumPy)."""
from itertools import combinations, product
from math import exp, log, pi, sqrt
import numpy as np

rng = np.random.default_rng(246)
axes = range(4)
pairs = list(combinations(axes, 2))


def curl(side, torus):
    vertices = list(product(range(side), repeat=4))
    lookup = {x: j for j, x in enumerate(vertices)}

    def edge(x, i, j=None):
        if j is not None:
            x = tuple((u + int(a == j)) % side for a, u in enumerate(x))
        return 4 * lookup[x] + i

    rows, faces = [], []
    for x in vertices:
        for i, j in pairs:
            if not torus and max(x[i], x[j]) >= side-1:
                continue
            row = np.zeros(4 * len(vertices))
            row[edge(x, i)] = row[edge(x, j, i)] = 1
            row[edge(x, j)] = row[edge(x, i, j)] = -1
            rows.append(row)
            faces.append((x, i, j))
    return np.array(rows), faces


def image(d):
    u, s, _ = np.linalg.svd(d, full_matrices=False)
    return u[:, s > 1e-9]


# A finite periodic projection and a strict subprojection of compact curls.
# Periodic harmonic modes are excluded. No infinite diagonal is imposed.
d, faces = curl(3, True)
u = image(d)
assert u.shape[1] == 3 * (3**4 - 1)
p = u @ u.T
assert np.max(np.abs(np.diag(p) - u.shape[1]/len(p))) < 1e-12
basis = image(d[:, ::4])
pb = basis @ basis.T
assert np.linalg.norm(p @ pb - pb) < 1e-10
cost = 1.5 * (p**2 - pb**2)
for mat in [cost, 3*np.diag(np.diag(p-pb))-cost]:
    assert np.linalg.eigvalsh(mat).min() > -1e-10
# Entrywise squares are essential.
assert np.linalg.norm(cost - 1.5 * (p @ p - pb @ pb)) > 1
rows = rng.normal(size=(5, len(p)))
rows[0] = 0
rows[0, 0] = 1
rows[1, :4] = [3, -3, 5, -5]
w = np.linalg.qr(rows.T)[0].T
# Compute the same residual Gram by pairings in independent color coordinates.
t = np.array([u.T @ (a[:, None]*u) for a in w])
j = u.T @ basis
s = np.array([j @ (basis.T @ (a[:, None]*basis)) @ j.T for a in w])
gram = lambda x, y: 1.5 * np.einsum('iab,jba->ij', x, y)
assert np.allclose(gram(t-s, t-s), w @ cost @ w.T, atol=1e-11)
assert np.max(abs(gram(t-s, s))) < 1e-11
assert np.linalg.norm(gram(t-2*s, t-2*s) - w @ cost @ w.T) > .01

# Open-box Jacobian. Check directly as a derivative of the action.
d, faces = curl(3, False)
a = rng.normal(size=(len(d.T), 3))
b = rng.normal(size=a.shape)
G = d @ a
J = np.einsum('fe,fc->fec', d, G).reshape(len(d), -1)
act = lambda a: .5*((d @ a)**2).sum(axis=1)
assert np.allclose(J @ b.ravel(), (act(a+b)-act(a-b))/2)
sv = np.linalg.svd(J, compute_uv=False)
assert sv[-1] > 1e-7
# Suppress two colors. Closed cube relations now force row dependence.
assert np.linalg.matrix_rank(d * G[:, :1]) < len(d)
for x, i, _ in faces:
    group = [r for r, (y, j, l) in enumerate(faces) if x == y and i in (j,l)]
    assert np.linalg.matrix_rank(G[group]) == len(group)

# Nearly indistinguishable values still permit exact discontinuous decoding.
x = rng.normal(size=512)
bit = rng.integers(2, size=512)
n = 2**16
y = (np.floor(n*x) + bit/2)/n
assert max(abs(y-x)) <= 1/n and np.array_equal((2*n*y).astype(int) % 2, bit)
# A hidden level pays bounded log heat while retaining after every wait.
for L in (128, 256, 512, 1024):
    E = L**-2
    for wait in (0, L, L*L):
        assert abs(exp(-2*(wait+1)*E)/exp(-2*wait*E)-exp(-2*E)) < 1e-12
    tau = log(L)
    assert log(1+exp(-tau*E)) <= log(2)
    k = int(L/(12*tau))
    assert 2*pi*sqrt(3)*k*tau/L < 1
print("CC246 finite algebra and controls OK. Open-box Jacobian",
      J.shape, "least singular value", round(float(sv[-1]), 6))
