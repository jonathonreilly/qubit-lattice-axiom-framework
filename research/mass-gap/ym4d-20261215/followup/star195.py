"""ST195 checks by derivatives of ordered SU(2) matrix products. Python 3, NumPy."""
import itertools
import numpy as np

identity = np.eye(2, dtype=complex)
g = np.array([[[1j, 0], [0, -1j]], [[0, 1], [-1, 0]], [[0, 1j], [1j, 0]]])
origin = ((0, 0, 0, 0), 0)


def basis_coords(x):
    return np.array([-np.trace(gen @ x).real/2 for gen in g])


def geometry(n):
    faces = []
    for x in itertools.product(range(n), repeat=4):
        for i, j in itertools.combinations(range(4), 2):
            y = tuple((np.array(x) + np.eye(4, dtype=int)[i]) % n)
            z = tuple((np.array(x) + np.eye(4, dtype=int)[j]) % n)
            face = [((x, i), 1), ((y, j), 1), ((z, i), -1), ((x, j), -1)]
            if (origin, -1) in face:
                face = [(e, -s) for e, s in reversed(face)]
            if (origin, 1) in face:
                k = face.index((origin, 1))
                face = face[k:] + face[:k]
            faces.append(face)
    star = {e for f in faces if f[0][0] == origin for e, _ in f}
    assert len(star) == 19
    indices = {e: slice(3*i, 3*i+3) for i, e in enumerate(sorted(star))}
    incident = [f for f in faces if any(e in star for e, _ in f)]
    return indices, incident


def product(factors):
    return factors[0] @ factors[1] @ factors[2] @ factors[3]


def test(n, random):
    ix, faces = geometry(n)
    rng = np.random.default_rng(1950+n)
    q = {}
    for e in sorted({e for f in faces for e, _ in f}):
        if random:
            a = rng.normal(size=4)
            a /= np.linalg.norm(a)
            q[e] = a[0]*identity + np.einsum('i,ijk->jk', a[1:], g)
        else:
            q[e] = (identity + np.sqrt(24)*g[0])/5 if e == origin else identity
    h = np.zeros((57, 57))
    z = np.zeros((57, 3))
    z[ix[origin]] = np.eye(3)
    wrong = z.copy()
    bound = np.zeros((3, 3))
    total = 0.
    for face in faces:
        links = []
        rows = {}
        for i, (e, sign) in enumerate(face):
            links.append(q[e] if sign > 0 else q[e].conj().T)
            if e in ix:
                deriv = g @ q[e]
                rows[i] = deriv if sign > 0 else deriv.conj().transpose(0, 2, 1)
        p = product(links)
        a = np.trace(p).real/2
        # Direct mixed differentiation in physical link coordinates.
        for i in rows:
            s = ix[face[i][0]]
            h[s, s] += a*np.eye(3)
            for j in rows:
                if i == j:
                    continue
                v = links.copy()
                v[i], v[j] = rows[i][:, None], rows[j][None, :]
                h[s, ix[face[j][0]]] -= np.trace(product(v), axis1=-2, axis2=-1).real/2
        if face[0][0] != origin:
            continue
        total += a
        b = 19/45
        imag = basis_coords(p)
        w = a*np.eye(3) + np.cross(imag, np.eye(3)).T
        bound += a*np.eye(3) - (np.eye(3)-np.outer(imag, imag))/(1/b + a)
        prefix = links[0]
        for j in range(1, 4):
            e, sign = face[j]
            change = np.column_stack([basis_coords(prefix @ d @ links[j].conj().T
                                      @ prefix.conj().T) for d in rows[j]])
            coeff = (1/5 if j == 2 else 1/9) / (1+b*a)
            z[ix[e]] = -coeff * change.T @ w
            wrong[ix[e]] = sign*z[ix[e]]
            prefix = prefix @ links[j]
    assert np.linalg.norm(h-h.T) < 1e-12
    assert np.linalg.eigvalsh(z.T @ z)[-1] < 3
    assert np.linalg.eigvalsh(z.T @ h @ z - bound)[-1] < 1e-11
    eig = np.linalg.eigvalsh(h)
    if total <= 1.2 + 1e-12:
        assert np.linalg.eigvalsh(bound)[1] <= -9/610 + 1e-12
        assert eig[1] <= -3/610 + 1e-12
    if not random:
        assert abs(total-1.2) < 1e-12
        assert np.linalg.eigvalsh(wrong.T @ h @ wrong - bound)[-1] > .01
    print("period", n, "six-face sum", round(total, 6), "second", round(eig[1], 6))


if __name__ == "__main__":
    for side in (4, 5):
        test(side, False)
        test(side, True)
