"""Finite contraction tests, not the 4D measure or a bound on its gap."""
import numpy as np

# Unit quaternions +1,+i,+j,+k,-1,-i,-j,-k. Half trace is scalar part.
basis = np.vstack((np.eye(4, dtype=int), -np.eye(4, dtype=int)))


def product(a, b):
    w, x = basis[a, 0], basis[a, 1:]
    v, y = basis[b, 0], basis[b, 1:]
    z = np.r_[w*v-x@y, w*y+v*x+np.cross(x, y)]
    return int(np.argmax(basis @ z))


ids = np.arange(8)
mul = np.array([[product(i, j) for j in ids] for i in ids])
inv = np.argmin(mul, axis=1)
assert np.all(mul[ids, inv] == 0) and mul[1, 2] != mul[2, 1]


def half(s, t):
    # One periodic spectator link per vertex, beta=log 4, half face on a side.
    h = mul[mul[s, ids], inv[mul[ids, t]]]
    return 2 ** (1+basis[h, 0])


def tile(sw, se, ne, nw):
    a, b, c, d = np.ix_(ids, ids, ids, ids)
    loop = mul[mul[mul[a, b], inv[c]], inv[d]]
    factor = 4 ** (1+basis[loop, 0])
    return (factor * half(sw, se)[a] * half(se, ne)[b]
            * half(nw, ne)[c] * half(sw, nw)[d])


# Unnormalized counting measures and integer weights. Use Python integers
# for the final sums. Tie the pins mirrored across the rising diagonal.
s, l, p, t, j, f = 1, 1, 2, 3, 2, 6
sw = tile(s, l, p, l)
se = tile(l, t, j, p)
nw = tile(l, p, j, t)
ne = tile(p, j, f, j)
assert np.array_equal(nw, se.transpose(3, 2, 1, 0))

# Horizontal sweep in the original coordinates. Sum over a,u with b fixed,
# and over d,z' with c fixed, then join the two rows at u',z.
lower = np.einsum('auva,bczu->bcvz', sw, se)
upper = np.einsum('vycb,zddy->bcvz', nw, ne)
direct = int((lower.astype(object) * upper).sum())

# Separate the angular tests, use the two different legs of the southeast
# square, then form a quadratic form. Reverse one join for a negative test.
Y = np.einsum('auva->uv', sw)
Z = np.einsum('zddy->zy', ne)
mat = se.transpose(3, 2, 0, 1).reshape(64, 64)
assert all(np.linalg.eigvalsh(x).min() > -1e-8 for x in (Y, Z))


def pair(test):
    return int((mat * (test.astype(object) @ mat)).sum())


contact = pair(np.kron(Y, Z))
wrong = pair(np.kron(Y[:, inv], Z))
assert direct == contact and wrong != contact
print("Q8 direct, angular, reversed one join", direct, contact, wrong)

# Factor the SAME southeast square on the other diagonal independently by
# the square root of the plaquette weight on paths from northwest to southeast.
paths = mul[ids[:, None], inv]
central = 4 ** (1+basis[paths, 0])
eig, vec = np.linalg.eigh(central)
assert eig.min() > 0
root = (vec*np.sqrt(eig)) @ vec.T
x, y = np.ix_(ids, ids)
L = root[mul[inv[x], y]] * (half(l,p)[x]*half(l,t)[y])[..., None]
R = root[mul[x, inv[y]]] * (half(p,j)[x]*half(t,j)[y])[..., None]
np.testing.assert_allclose(L.reshape(64,8) @ R.reshape(64,8).T,
                           se.transpose(3,0,2,1).reshape(64,64), atol=1e-8)
rng = np.random.default_rng(180)
errors = []
for k, h in [(1, 3), (3, 5), (7, 2), (8, 8)]:
    A = rng.normal(size=(8, k))
    B = rng.normal(size=(8, h))
    X = np.einsum('abcd,di,cj->iajb', se, A, B).reshape(8*k, 8*h)
    H = np.einsum('dax,di->iax', L, A).reshape(8*k, 8)
    J = np.einsum('cbx,cj->jbx', R, B).reshape(8*h, 8)
    errors.append(np.linalg.norm(X-H@J.T)/np.linalg.norm(X))
    np.testing.assert_allclose((X*X).sum(), np.trace(H.T@H@J.T@J))
    assert (X*X).sum() <= np.linalg.norm(H.T@H)*np.linalg.norm(J.T@J)*(1+1e-12)
assert max(errors) < 1e-12
print("signed columns, max relative Frobenius error", max(errors))
