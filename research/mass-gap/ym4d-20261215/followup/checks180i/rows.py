"""RE finite test on spins. The two row contractions use different sums."""
from itertools import product
import numpy as np


def words(size):
    return np.array(list(product([-1., 1.], repeat=size)))


coupling, w, r = .37, 3, 2
n = w+r
row = words(n)
edge = (row*np.roll(row, 1, axis=1)).sum(axis=1)
T = np.exp(coupling*(row@row.T + (edge[None, :]+edge[:, None])/2))
R = np.linalg.matrix_power(T, w)
ev, vec = np.linalg.eigh(T)
assert ev.min() > 0
f = (vec[:, -1]+.41*vec[:, -2])/np.hypot(1., .41)
U, sig, V = np.linalg.svd(f.reshape(2**w, 2**r), full_matrices=False)
k = 2
g = ((U[:, :k]*sig[:k])@V[:k]).ravel()
gamma = g@g
np.testing.assert_allclose(f@g, gamma)
assert g@R@g >= ev[-2]**w * gamma**2
pins = g.reshape(2, 2**(w-1), 2, 2**(r-1))


def rectangle(width, left, right, top_left, top_right):
    # Sum spins at every internal vertex directly with half weights on
    # boundary bonds. Time increases up, long sides are left and right.
    lengths = (w-1, width-1, w-1, width-1, (w-1)*(width-1))
    bits = words(sum(lengths))
    grid = np.empty((len(bits), w+1, width+1))
    grid[:, 0, 0], grid[:, 0, -1] = left, right
    grid[:, -1, 0], grid[:, -1, -1] = top_left, top_right
    a, b, c, d, inside = np.split(bits, np.cumsum(lengths)[:-1], axis=1)
    grid[:, 1:-1, 0], grid[:, 0, 1:-1] = a, b
    grid[:, 1:-1, -1], grid[:, -1, 1:-1] = c, d
    grid[:, 1:-1, 1:-1] = inside.reshape(-1, w-1, width-1)
    u = (grid[:, :, 1:]*grid[:, :, :-1]).sum(axis=2)
    v = (grid[:, 1:]*grid[:, :-1]).sum(axis=1)
    u[:, [0, -1]] *= .5
    v[:, [0, -1]] *= .5
    z = np.exp(coupling*(u.sum(axis=1)+v.sum(axis=1)))
    return z.reshape(tuple(2**i for i in lengths)).sum(axis=-1)


def split(section):
    a, s, b = np.linalg.svd(section, full_matrices=False)
    return a*np.sqrt(s), b.T*np.sqrt(s)


total = 0.
for i, j, h, l in product(range(2), repeat=4):
    A, B = split(pins[i, :, j, :])
    C, D = split(pins[h, :, l, :])
    sw, se, nw, ne = 2*np.array([i, j, h, l])-1
    X = np.einsum('abcd,bi,dj->aicj', rectangle(w, sw, se, nw, ne), A, C)
    Y = np.einsum('cbad,bi,dj->aicj', rectangle(r, se, sw, ne, nw), B, D)
    total += (X*Y).sum()
np.testing.assert_allclose(total, g@R@g, rtol=2e-13)
print("periodic and split contractions", g@R@g, total)

# One product harmonic at each end. Compare integration against a unit
# vector with bare evaluation on pin atoms using probability-normalized rows.
W = np.array([[1., 1.], [1., -1.]])/np.sqrt(2.)
pieces = []
for left, right in product(W, repeat=2):
    interior = np.einsum('a,b,aibj->ij', left, right, pins)
    assert np.linalg.matrix_rank(interior) <= k
    assert np.linalg.norm(interior, 2) <= sig[0]+1e-12
    pieces.append(np.einsum('a,b,ij->aibj', left, right, interior).ravel())
np.testing.assert_allclose(sum(pieces), g, atol=1e-15)
assert np.sqrt(g@R@g) <= sum(np.sqrt(x@R@x) for x in pieces)
bad = np.zeros_like(pins)
bad[0, 0, 0, 0] = 1.
ratio = 2*np.linalg.norm(bad[0,:,0,:], 2)/np.linalg.norm(bad.reshape(8,4), 2)
assert ratio == 2
print("retained weight and point-evaluation inflation", gamma, ratio)

# Power sums via the Gram spectrum, against a direct product Schmidt list.
p = np.linalg.eigvalsh(f.reshape(8, 4).T @ f.reshape(8, 4))
assert np.all(p > 0)
pp = np.kron(sig**2, sig**2)
for q in [3/4, 12/11]:
    entropy = np.log((p**q).sum())/(1-q)
    np.testing.assert_allclose(2*entropy, np.log((pp**q).sum())/(1-q))
    print("Renyi order, entropy", q, entropy)
