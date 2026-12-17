"""SL44 finite geometry and periodic linear controls, no Wilson sampling."""
from itertools import product

import numpy as np


def path(x):
    here = [0] * 4
    answer = []
    for bit in range(max(x).bit_length() - 1, -1, -1):
        for axis, coord in enumerate(x):
            if (coord >> bit) & 1:
                for _ in range(1 << bit):
                    answer.append((*here, axis))
                    here[axis] += 1
    assert tuple(here) == x
    return answer


def geometry():
    for power in range(1, 25):
        n = 2**power
        k = sum(1 << j for j in range(0, power, 2))
        for q in (2**i for i in range(1, power + 1)):
            assert q <= 4*(k % q) and 3*(k % q) <= 2*q
        assert 3*n < 16*k and 16*k < 13*n
    count = 0
    for x in product(range(8), repeat=4):
        p = path(x)
        for index, e in enumerate(p):
            assert path(e[:-1]) == p[:index]
            count += 1
    print("dyadic residue levels", 24, "verified prefixes", count)


def difference(a, i):
    return np.roll(a, -1, axis=i) - a


def adjoint(a, i):
    return np.roll(a, 1, axis=i) - a


def curl_laplacian(a):
    out = np.zeros_like(a)
    for i in range(4):
        for j in range(i + 1, 4):
            flux = difference(a[..., j, :], i) - difference(a[..., i, :], j)
            out[..., j, :] += adjoint(flux, i)
            out[..., i, :] -= adjoint(flux, j)
    return out


def green(a):
    axes = tuple(range(4))
    q = np.zeros(a.shape[:4])
    for k in np.ogrid[tuple(slice(n) for n in a.shape[:4])]:
        q += 4*np.sin(np.pi*k/a.shape[0])**2
    q[(0,)*4] = np.inf
    return np.fft.ifftn(np.fft.fftn(a, axes=axes)/q[..., None, None], axes=axes).real


def cycles():
    side = 2
    points = list(product(range(side), repeat=4))
    tree = {e for x in points for e in path(x)}
    assert len(tree) == len(points) - 1
    rows = []
    for x in points:
        for axis in range(4):
            e = (*x, axis)
            if x[axis] + 1 == side or e in tree:
                continue
            y = list(x)
            y[axis] += 1
            rows.append((path(x) + [e], path(tuple(y))))
    assert len(rows) == 4*(side-1)*side**3 - side**4 + 1
    shape = (6,)*4 + (4, len(rows))
    source = np.zeros(shape)
    for i, (forward, reverse) in enumerate(rows):
        for e in forward:
            source[e + (i,)] += 1
        for e in reverse:
            source[e + (i,)] -= 1
    matrix = source.reshape(-1, len(rows))
    sigma = matrix.T @ green(source).reshape(matrix.shape)
    eig, basis = np.linalg.eigh(sigma)
    assert min(eig) >= 1/16 - 1e-12
    L = (basis/np.sqrt(eig)) @ basis.T
    j = source @ L
    h = green(j)
    assert np.max(np.abs(curl_laplacian(h) - j)) < 1e-11
    assert np.max(np.abs(L @ matrix.T @ h.reshape(matrix.shape)
                         - np.eye(len(rows)))) < 1e-11
    assert np.max(np.abs(sum(difference(h, i).reshape(matrix.shape).T
                              @ difference(h, i).reshape(matrix.shape)
                              for i in range(4)) - np.eye(len(rows)))) < 1e-11
    # Removing a closing tree edge destroys the transverse identity.
    broken = source[..., :1].copy()
    broken[rows[0][1][-1] + (0,)] += 1
    assert np.linalg.norm(curl_laplacian(green(broken)) - broken) > 0.1
    print("periodic cycles", len(rows), "curl, whitening, energy < 1e-11")
    print("open path curl defect > 0.1")


if __name__ == "__main__":
    geometry()
    cycles()
