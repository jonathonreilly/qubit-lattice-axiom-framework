"""Finite free-box checks for CA and RS159i. Use numeric-lock and one thread."""
import itertools
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    if os.environ.get(key) != "1":
        raise RuntimeError(f"set {key}=1")
if os.getpriority(os.PRIO_PROCESS, 0) < 10 or not __debug__:
    raise RuntimeError("run at nice 10 or higher with assertions")

import numpy as np


def incidence(n):
    sites = list(itertools.product(range(n), repeat=4))
    label = {x: i for i, x in enumerate(sites)}

    def plus(x, i):
        return x[:i]+(x[i]+1,)+x[i+1:]

    edges = [(x, i) for x in sites for i in range(4) if x[i] < n-1]
    pos = {e: j for j, e in enumerate(edges)}
    a = np.array([label[x] for x, i in edges])
    b = np.array([label[plus(x, i)] for x, i in edges])
    d = np.eye(len(sites))[b]-np.eye(len(sites))[a]
    faces = [(pos[x, i], pos[plus(x, i), j], pos[plus(x, j), i], pos[x, j])
             for x in sites for i, j in itertools.combinations(range(4), 2)
             if max(x[i], x[j]) < n-1]
    curl = np.zeros((len(faces), len(edges)))
    curl[np.arange(len(faces))[:, None], np.array(faces)] = [1, 1, -1, -1]
    assert np.max(abs(curl@d)) == 0
    return d, curl, a, b, np.array(faces)


def unitary(v):
    # Map pure imaginary quaternion units to -i times the Pauli matrices.
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    length = np.linalg.norm(v, axis=1)
    return (np.cos(length)[:, None, None]*np.eye(2)
            - 1j*np.sinc(length/np.pi)[:, None, None]*np.einsum("na,aij->nij", v, pauli))


def inv(u):
    return u.conj().transpose(0, 2, 1)


def check(n):
    d, curl, a, b, faces = incidence(n)
    rng = np.random.default_rng(23159+n)
    g = rng.standard_normal((len(d), 3))
    # Use separate dense solves on vertex and face complexes.
    lap = d.T@d
    psi = np.linalg.solve(lap+1/len(lap), d.T@g)
    w = g-d@psi
    lift = np.linalg.lstsq(curl, curl@g, rcond=1e-12)[0]
    err = max(np.max(abs(lift-w)), np.max(abs(d.T@w)),
              np.max(abs(curl@g-curl@w)))
    assert err < 1e-10

    def traces(u):
        j, k, l, r = faces.T
        p = u[j]@u[k]@inv(u[l])@inv(u[r])
        return np.trace(p, axis1=1, axis2=2).real/2

    errors = []
    for scale in (32., 64., 128.):
        vertex, base = unitary(psi/scale), unitary(w/scale)
        out = inv(vertex[a])@base@vertex[b]
        assert np.max(abs(traces(out)-traces(base))) < 3e-15
        # The opposite endpoint convention must fail the linear term.
        wrong = vertex[a]@base@inv(vertex[b])
        assert scale*np.max(abs(wrong-unitary(g/scale))) > .2
        errors.append(scale*np.max(abs(out-unitary(g/scale))))
    ratios = np.array(errors[:-1])/errors[1:]
    assert np.max(abs(ratios-2)) < .12
    # A vertex-independent color trace kills the linear sector.
    rotations = [np.diag(signs) for signs in itertools.product([-1, 1], repeat=3)
                 if np.prod(signs) == 1]
    assert np.max(abs(sum(rotations))) == 0
    assert all(np.array_equal(o.T@o, np.eye(3)) for o in rotations)
    print(n, "edges, faces, lift error, scaled residual ratios",
          len(d), len(curl), err, ratios)


if __name__ == "__main__":
    for side in (2, 3, 4):
        check(side)
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    peak *= 1 if sys.platform == "darwin" else 1024
    assert peak < 500_000_000
    print("peak bytes", peak)
