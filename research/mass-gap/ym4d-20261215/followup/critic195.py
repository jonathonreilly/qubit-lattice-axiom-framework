"""Small deterministic checks of CW195. Python 3 and NumPy, no simulation."""
import itertools
import math
import numpy as np


def su2(q):
    w, x, y, z = q
    return np.array([[w + 1j*x, y + 1j*z], [-y + 1j*z, w - 1j*x]])


def unit_sum(h, k):
    """A regular polygon in a two-plane perpendicular to h."""
    if not k:
        assert not np.any(h)
        return []
    assert k >= 2 and np.linalg.norm(h) < k
    u, v = np.linalg.svd(h[None, :], full_matrices=True)[2][1:3]
    length = math.sqrt(1 - h @ h / k**2)
    theta = 2 * math.pi * np.arange(k) / k
    result = h / k + length * (np.outer(np.cos(theta), u)
                               + np.outer(np.sin(theta), v))
    assert np.max(np.abs(np.linalg.norm(result, axis=1) - 1)) < 1e-13
    assert np.max(np.abs(result.sum(axis=0) - h)) < 1e-13
    return result


def make_faces(points, fields):
    """Translate the drawing away from seams. Exterior temporal links are I."""
    index = {x: i for i, x in enumerate(points)}
    faces = []
    for i, x in enumerate(points):
        outside = []
        for e in np.eye(3, dtype=int):
            for sign in (-1, 1):
                y = tuple(x + sign * e)
                if y not in index:
                    outside.append(sign)
                elif sign > 0:
                    faces.append((i, index[y], np.eye(2)))
        for sign, h in zip(outside, unit_sum(fields[i], len(outside)), strict=True):
            # One upper spatial transporter per boundary edge.
            faces.append((i, -1, su2(h).conj().T) if sign > 0
                         else (-1, i, su2(h)))
    return faces


def wilson(q, faces):
    u = [su2(z) for z in q] + [np.eye(2)]
    return sum(1 - (u[i] @ r @ u[j].conj().T).trace().real / 2
               for i, j, r in faces)


def frames(q):
    # Tangents in ambient R^4, one matrix per site.
    return np.array([np.linalg.svd(z[None, :])[2][1:].T for z in q])


def star():
    eye = np.eye(4)
    offsets = np.vstack([np.eye(3, dtype=int), -np.eye(3, dtype=int)])
    points = [(0, 0, 0)] + list(map(tuple, offsets))
    h = np.zeros((7, 4))
    h[1:, 1:] = offsets * np.array([1/20, 1/5, 1/2])
    faces = make_faces(points, h)
    assert len(faces) == 36
    for axis, sign in itertools.product(range(4), (-1, 1)):
        q = np.zeros_like(h)
        q[0] = sign * eye[axis]
        leaves = q[0] + h[1:]
        q[1:] = leaves / np.linalg.norm(leaves, axis=1, keepdims=True)
        basis = frames(q)
        # Ambient gradient and restriction to great circles.
        force = -h.copy()
        force[0] -= q[1:].sum(axis=0)
        force[1:] -= q[0]
        assert np.max(np.abs(np.einsum('ijk,ij->ik', basis, force))) < 1e-12
        diagonal = -np.einsum('ij,ij->i', q, force)
        d = np.diag(np.repeat(diagonal, 3))
        for i in range(1, 7):
            block = slice(3*i, 3*i+3)
            d[:3, block] = -basis[0].T @ basis[i]
            d[block, :3] = d[:3, block].T
        eig = np.linalg.eigvalsh(d)
        assert (eig < 0).sum() == axis and np.min(abs(eig)) > 1e-6
        # Differentiate actual ordered Wilson products, in several directions.
        for phase in (0.0, 0.7):
            z = np.cos(np.arange(21) + phase)
            z /= np.linalg.norm(z)
            speed = np.linalg.norm(z.reshape(7, 3), axis=1)[:, None]
            w = np.einsum('ijk,ik->ij', basis, z.reshape(7, 3))
            def cost(s):
                return wilson(q*np.cos(s*speed) + w*np.sin(s*speed)/speed, faces)
            step = 0.002
            first = (cost(step) - cost(-step)) / (2*step)
            second = (cost(step) - 2*cost(0) + cost(-step)) / step**2
            assert abs(first) < 2e-6 and abs(second - z @ d @ z) < 2e-6
        if axis == 1 and sign == 1:
            # Removing all mixed derivatives misses an actual unstable direction.
            assert np.min(diagonal) > 0 and eig[0] < 0 < eig[1]
            print("seven-link saddle, first two eigenvalues", eig[:2])


def sheet():
    side = 6
    points = [(x, y, 0) for x in range(side) for y in range(side)]
    # Construct the 2D open path Laplacian separately from the Wilson faces.
    diff = np.diff(np.eye(side), axis=0)
    path = diff.T @ diff
    lap = np.kron(path, np.eye(side)) + np.kron(np.eye(side), path)
    a = np.array([[0, (-1)**x, (-1)**y, (-1)**(x+y)]
                  for x, y, _ in points]) / 16.0
    fields = lap @ a
    faces = make_faces(points, fields)
    assert len(faces) == 6*side**2 - 2*side*(side-1)
    pole = np.array([math.sqrt(1 - 3/256), 0, 0, 0])
    plus, minus = a + pole, a - pole
    barrier = plus.copy()
    barrier[:len(points)//2] = minus[:len(points)//2]
    baseline = wilson(plus, faces)
    assert abs(wilson(minus, faces) - baseline) < 2e-12
    assert abs(wilson(barrier, faces) - baseline - 2*side*(pole@pole)) < 2e-12
    q = np.sin(1.7 * np.arange(a.size) + 0.1).reshape(a.shape)
    q /= np.linalg.norm(q, axis=1, keepdims=True)
    shifted = q - a
    square = 0.5 * np.sum(shifted * (lap @ shifted))
    observed = wilson(q, faces) - baseline
    assert abs(observed - square) < 2e-12
    # Holding the degree at four on the perimeter plants a spurious field.
    wrong = make_faces(points, fields + (4 - lap.diagonal())[:, None] * a)
    assert abs(wilson(q, wrong) - wilson(plus, wrong) - square) > 1e-3
    print("sheet wall excess", wilson(barrier, faces) - baseline)


def grid():
    n = 3
    edges = [(i, j) for i in range(n*n) for j in range(i)
             if sum(abs(a-b) for a, b in zip(divmod(i, n), divmod(j, n))) == 1]
    ratios = []
    for word in range(1, (1 << (n*n)) - 1):
        count = word.bit_count()
        boundary = sum(((word >> i) ^ (word >> j)) & 1 for i, j in edges)
        lower = math.e / n * count * math.log(n*n / count)
        ratios.append(boundary / lower)
    assert min(ratios) >= 1 - 1e-13
    assert min(ratios) < 2  # doubled boundary lower fails
    print("least grid boundary / entropy lower", min(ratios))


if __name__ == "__main__":
    star()
    sheet()
    grid()
