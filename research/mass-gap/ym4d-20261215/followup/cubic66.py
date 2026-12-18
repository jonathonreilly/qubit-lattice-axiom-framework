"""Direct curl projection, Gaussian polarization and action Taylor controls."""
from itertools import combinations, product
import numpy as np

rng = np.random.default_rng(6621)


def projection(L, phase):
    # Fix one eigenphase of the twisted time shift. Build in position space.
    axis = range(4)
    sites = list(product(range(L), repeat=3))

    def valid(x, i):
        return i == 3 or x[i] + 1 < L

    edges = [(x, i) for x in sites for i in axis if valid(x, i)]
    faces = [(x, i, j) for x in sites for i, j in combinations(axis, 2)
             if valid(x, i) and valid(x, j)]
    index = {e: k for k, e in enumerate(edges)}
    d = np.zeros((len(faces), len(edges)), complex)
    diff = np.exp(1j * phase) - 1
    for row, (x, i, j) in enumerate(faces):
        for a, b, sign in ((i, j, 1), (j, i, -1)):
            if a == 3:
                d[row, index[x, b]] += sign * diff
            else:
                y = tuple(v + int(k == a) for k, v in enumerate(x))
                d[row, index[y, b]] += sign
                d[row, index[x, b]] -= sign
    # Clear the rooted tree and the temporal potential at the root.
    cols = [k for k, (x, i) in enumerate(edges) if
            (i == 3 and sum(x)) or (i < 3 and sum(x[i+1:]))]
    A = d[:, cols]
    exact = A @ np.linalg.solve(A.conj().T @ A, A.conj().T)
    out = np.zeros_like(exact)

    def basis(a, j, edge):
        if j == 0:
            return 0. if edge else 1 / np.sqrt(L)
        w = np.pi * j / L
        return np.sqrt(2/L) * (-np.sin(w*(a+1)) if edge else np.cos(w*(a+.5)))

    for p in sites:
        r = np.r_[2*np.sin(np.pi*np.array(p)/(2*L)), diff]
        size = np.vdot(r, r).real
        if not size:
            continue
        W = np.zeros((len(faces), 4), complex)
        for k, (x, i, j) in enumerate(faces):
            psi = np.prod([basis(x[a], p[a], a in (i, j)) for a in range(3)])
            W[k, j] = r[i] * psi
            W[k, i] = -r[j] * psi
        out += W @ W.conj().T / size
    assert np.max(abs(exact - out)) < 1e-10
    if phase:
        assert np.max(abs(exact - out.conj())) > 1e-3
    print(f"L={L} phase={phase}  direct projection agrees")


def polarization():
    O = np.column_stack(([1, 1, 1] / np.sqrt(3), [1, -1, 0] / np.sqrt(2),
                         [1, 1, -2] / np.sqrt(6)))
    z = rng.normal(size=7)
    R = rng.normal(size=(7, 7))
    A, B, C = rng.normal(size=(3, 3, 7))

    def tri(x, y, t):
        return (A @ x) @ np.cross(B @ y, C @ t)

    # Degree-three cubature by signed columns, independent for each noise.
    points = np.sqrt(7) * np.vstack([R.T, -R.T])
    lhs = np.mean([tri(*(O @ np.stack((z, u, v))))
                   for u in points for v in points]) * 3**1.5
    terms = np.mean([(tri(z, g, g), tri(g, z, g), tri(g, g, z))
                     for g in points], axis=0)
    assert np.min(abs(terms)) > .01
    assert abs(lhs - tri(z, z, z) + terms.sum()) < 1e-10
    print("independent symmetric cubature verifies three nonzero contractions")


def action():
    X = rng.normal(size=(4, 3))
    F = X.sum(axis=0)
    cubic = sum(F @ np.cross(i, j) for i, j in combinations(X, 2))
    assert abs(cubic) > .01
    for stereo in (False, True):
        errors = []
        for h in (.02, .01, .005, .0025):
            a, y = 1., np.zeros(3)
            for x in X * h:
                r = np.linalg.norm(x)
                if stereo:
                    b, z = (1-r*r/4)/(1+r*r/4), x/(1+r*r/4)
                else:
                    b, z = np.cos(r), x*np.sinc(r/np.pi)
                a, y = a*b-y@z, a*z+b*y+np.cross(y, z)
            value = ((1-a)**2 + y@y)/(2*h*h)
            errors.append(abs(value - F@F/2 - h*cubic))
        ratio = np.array(errors[:-1]) / np.array(errors[1:])
        assert np.max(abs(ratio - 4)) < .3
        print("stereographic" if stereo else "exponential", "quadratic remainder")


if __name__ == "__main__":
    for size in (2, 3, 4):
        for angle in (0., .21, 2.1):
            projection(size, angle)
    polarization()
    action()
