"""Finite falsification controls for 161i. Run as in sources161i.md."""
import itertools as it
import math
import os
import sys

from check160i import edges, free, monitor, move, np, square


def periodic_solution(shape, face_data, wrong_parity=False):
    # Extend relative two-forms, take periodic adjoint, invert scalar Laplacian.
    periods = tuple(2*n for n in shape)
    rhs = np.zeros((4, *periods))
    coords = np.indices(periods)
    for (i, j), data in face_data.items():
        sign = np.ones(periods)
        folded = []
        for k, n in enumerate(shape):
            t = coords[k]
            if k in (i, j):
                folded.append(np.minimum(t, 2*n-1-t))
            else:
                folded.append(np.minimum(t, 2*n-t))
                if not wrong_parity:
                    sign[t > n] *= -1
        a = sign * data[tuple(folded)]
        rhs[j] += np.roll(a, 1, axis=i)-a
        rhs[i] -= np.roll(a, 1, axis=j)-a
    lam = sum(4*np.sin(np.pi*t/n)**2 for t, n in zip(coords, periods))
    lam.flat[0] = np.inf
    return [-np.fft.ifftn(np.fft.fftn(a)/lam).real for a in rhs]


def wall(shape):
    full = list(edges(shape))
    wall_edges = [e for e in full if not free(shape, e)]
    inside = [e for e in full if free(shape, e)]
    index = {e: j for j, e in enumerate(wall_edges+inside)}
    count = len(wall_edges)
    faces, weights, data = [], [], {}
    pin = np.sin(0.183*np.arange(count)+0.17)
    for i, j in it.combinations(range(4), 2):
        dims = tuple(n+(k not in (i, j)) for k, n in enumerate(shape))
        data[i, j] = np.zeros(dims)
        for x in np.ndindex(*dims):
            row = np.zeros(len(full))
            for e, s in zip(square(i, j, x), [1, 1, -1, -1]):
                row[index[e]] = s
            planes = sum(k not in (i, j) and t in (0, shape[k])
                         for k, t in enumerate(x))
            if planes == 0:
                data[i, j][x] = row[:count]@pin
            weights.append(0.5**planes)
            faces.append(row)
    curl = np.array(faces)
    scaled = np.sqrt(weights)[:, None]*curl
    b, a = scaled[:, :count], scaled[:, count:]
    # Compare both against orthogonal residuals without a gauge constraint.
    x = np.linalg.lstsq(a, -b@pin, rcond=None)[0]
    via_images = []
    for wrong in [False, True]:
        solution = periodic_solution(shape, data, wrong)
        via_images.append(np.array([solution[i][p] for i, p in inside]))
    err = np.linalg.norm(x-via_images[0])
    bad = np.linalg.norm(x-via_images[1])
    assert err < 1.e-10 and bad > 0.01
    vertices = list(it.product(*(range(1, n) for n in shape)))
    d = np.zeros((len(inside), len(vertices)))
    for r, (i, p) in enumerate(inside):
        for v, s in [(move(p, i), 1), (p, -1)]:
            if v in vertices:
                d[r, vertices.index(v)] = s
    lap = a.T@a + d@d.T
    k = b.T@(b-a@np.linalg.solve(lap, a.T@b))
    energy = np.linalg.norm(a@x+b@pin)**2
    residual = abs(energy-pin@k@pin)
    assert residual < 1.e-8 and np.max(np.abs(k-k.T)) < 1.e-12
    assert abs(energy-np.linalg.norm(curl@np.r_[pin, x])**2) > 1
    phi = np.cos(np.arange(math.prod(n+1 for n in shape)))
    phi = phi.reshape(tuple(n+1 for n in shape))
    grad = np.array([phi[move(p, i)]-phi[p] for i, p in wall_edges])
    assert np.linalg.norm(k@grad) < 1.e-10
    # Cut a gradient against zero, recording what would be missed by retaining
    # only entries with the same label. Also try two nonzero arrays and caps.
    r = np.array([[max(p), max(move(p, i))] for i, p in wall_edges])
    jump = 0.0
    for j in range(1, max(shape)+1):
        swap = r[:, 0] < j
        hit = swap != (r[:, 1] < j)
        left = grad*swap
        right = grad*(~swap)
        cost = left@k@left+right@k@right
        jump = max(jump, cost)
        assert abs(cost+2*left@k@right) < 1.e-9
        old = np.stack([grad, pin])
        new = np.where(swap, old[::-1], old)
        new[:, hit] = np.array([[0.01], [-0.01]])
        affected = (swap[:, None] != swap) | hit[:, None] | hit
        change = (new.T@new-old.T@old)*k
        assert np.max(np.abs(change[~affected]), initial=0) < 1.e-12
        envelope = (old**2).sum(axis=0)+2.e-4
        upper = np.abs(k)*(envelope[:, None]+envelope)
        assert abs(change.sum()) <= upper[affected].sum()+1.e-11
    assert jump > 0.05
    print("HW", shape, "FFT residual, wrong parity, energy residual, jump",
          err, bad, residual, jump)
    monitor()


def sparse():
    # Non-coordinate observations and a missing constant mode.
    size = 24
    lap = 2*np.eye(size)-np.roll(np.eye(size), 1, axis=1)
    lap -= np.roll(np.eye(size), -1, axis=1)
    eig, frame = np.linalg.eigh(lap)
    basis = frame[:, 1:]/np.sqrt(eig[1:])
    a = basis[[0, 4, 7, 18]]
    plus = a.T@np.linalg.inv(a@a.T)
    desired = np.array([0.2, -0.3, 0.7, 0.9])
    x = plus@desired
    constraint = np.vstack((np.eye(size)[[0, 4, 7, 18]], np.ones(size)))
    block = np.block([[lap, constraint.T], [constraint, np.zeros((5, 5))]])
    other = np.linalg.solve(block, np.r_[np.zeros(size), desired, 0])[:size]
    assert np.linalg.norm(basis@x-other) < 1.e-10
    assert np.linalg.norm(a@a.T@desired-desired) > 0.1
    v, o = np.linalg.eigh(a@a.T)
    white = (o/np.sqrt(v))@o.T
    t = (-1.)**np.arange(1, size)/np.arange(1, size)**0.25
    rel = white@(a*t)@a.T@white
    cost = np.linalg.norm(rel)**2
    ceiling = np.sum(t[:4]**2)
    assert 0 < cost <= ceiling+1.e-10
    # Quadrature for the centered quadratic derivative factor including
    # a nonzero raw mean before centering.
    nodes, weights = np.polynomial.hermite_e.hermegauss(4)
    total = np.zeros(3)
    for i, j in it.product(range(4), repeat=2):
        u, v = nodes[[i, j]]
        f = u*u+u*v+3*v*v
        total += weights[i]*weights[j]/(2*np.pi)*np.array(
            [(f-4)**2, (2*u+v)**2+(u+6*v)**2, f*f])
    assert abs(2*total[0]-total[1]) < 1.e-10
    assert abs(2*total[2]-total[1]) > 1
    print("SP precision cost, compressed HS square, ceiling, moments",
          x@x, cost, ceiling, total)
    monitor()


def surface():
    # A finite Markov field, exactly enumerated. Each pin has its own filling.
    w = np.array([[0.15, 0.61, 0.24], [0.72, 0.15, 0.13], [0.04, 0.1, 0.86]])
    p = np.array([0.61, 0.34, 0.05])
    joint = w.T@np.diag(p)@w
    fill = np.array([[0.9, 0.1], [0.4, 0.6], [0.01, 0.99]])
    both = np.einsum("ij,ia,jb->iajb", joint, fill, fill).reshape(6, 6)
    def likelihood(table):
        marginal = table.sum(axis=1)
        ratio = table/np.outer(marginal, marginal)
        return marginal, ratio, (table*ratio).sum()
    marginal, k, moment = likelihood(joint)
    _, full, whole = likelihood(both)
    assert np.max(np.abs(full-np.repeat(np.repeat(k, 2, 0), 2, 1))) < 1.e-13
    assert abs(moment-whole) < 1.e-13
    assert likelihood(fill.T@joint@fill)[2] < moment-0.01
    for subset in [[0], [1, 2], [0, 2]]:
        f = np.isin(np.arange(3), subset).astype(float)
        assert np.dot(marginal, (k@(marginal*f))**2) <= f@joint@f+1.e-14
    # A nonpositive symmetric transition has no such diagonal bound.
    flip = np.array([[0., 1.], [1., 0.]])
    assert np.linalg.matrix_power(flip, 2)[0, 0] > flip[0, 0]
    print("SR squared likelihood, with fillings, deleting the pins",
          moment, whole, likelihood(fill.T@joint@fill)[2])
    monitor()


if __name__ == "__main__":
    print("Python", sys.version.split()[0], "NumPy", np.__version__)
    print("priority", os.getpriority(os.PRIO_PROCESS, 0))
    for lengths in [(2, 2, 3, 3), (3, 4, 3, 3), (4, 4, 4, 4)]:
        wall(lengths)
    sparse()
    surface()
    print("Checks passed, peak bytes", monitor())
