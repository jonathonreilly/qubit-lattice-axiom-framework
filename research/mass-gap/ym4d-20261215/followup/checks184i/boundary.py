"""Finite controls for RT and RS. Build the curl from faces in position space."""
from itertools import combinations, product

import numpy as np
from scipy.linalg import block_diag, eigh, null_space


def step(x, a):
    return tuple(v + (i == a) for i, v in enumerate(x))


def box(l):
    sites = list(product(range(l), repeat=3))
    edges = [(x, a) for x in sites for a in range(3) if x[a] < l - 1]
    vertex = {x: j for j, x in enumerate(sites)}
    link = {e: j for j, e in enumerate(edges)}
    grad = np.zeros((len(edges), len(sites)))
    boundary = []
    for j, (x, a) in enumerate(edges):
        grad[j, vertex[x]] = -1
        grad[j, vertex[step(x, a)]] = 1
        if any(x[b] in (0, l - 1) for b in range(3) if b != a):
            boundary.append(j)
    curls = []
    for x in sites:
        for a, b in combinations(range(3), 2):
            if (x, a) in link and (x, b) in link:
                row = np.zeros(len(edges))
                row[[link[x, a], link[step(x, a), b]]] = 1
                row[[link[x, b], link[step(x, b), a]]] = -1
                curls.append(row)
    transverse = null_space(grad.T)
    c = np.array(curls) @ transverse
    mu, basis = eigh(c.T @ c)
    return edges, boundary, mu, transverse @ basis


def periodic(l, phase, temporal_mass, edges, frames=True):
    # Scalar covariant Green function acting on conserved spatial currents.
    # This uses the gauge-fixed scalar inverse instead of the chart slice.
    n = 2 * l
    sites = list(product(range(n), repeat=3))
    index = {x: j for j, x in enumerate(sites)}
    eye = np.eye(n**3)
    lap = temporal_mass * eye.astype(complex)
    for a in range(3):
        shift = [index[tuple(v % n for v in step(x, a))] for x in sites]
        d = np.exp(1j * phase[a]) * eye[shift] - eye
        lap += d.conj().T @ d
    green = np.linalg.inv(lap)
    origin, axis, sign = [], [], []
    for rev in product(range(2), repeat=3):
        base = (n - 1) * np.array(rev)
        orient = 1 - 2 * np.array(rev)
        for x, a in edges:
            y = base + orient * x
            v = np.exp(1j * phase @ (y - base))
            if rev[a]:
                y[a] -= 1
                v *= -np.exp(-1j * phase[a])
            origin.append(index[tuple(y)])
            axis.append(a)
            sign.append(v if frames else orient[a])
    cov = green[np.ix_(origin, origin)] * np.equal.outer(axis, axis)
    return cov * np.outer(sign, np.conj(sign))


def check_boundary():
    l = 4
    edges, boundary, mu, basis = box(l)
    phase = np.array([2.1, -2.7, 1.9]) / (2 * l)
    mass = 4 * np.sin(0.31 / 2)**2
    whiten = block_diag(*([basis * np.sqrt(mu + mass)] * 8))
    def matrix(frames):
        cov = periodic(l, phase, mass, edges, frames)
        return whiten.T @ cov @ whiten
    b = matrix(True)
    eig = np.linalg.eigvalsh(b)
    assert eig[0] > -1e-10 and eig[-1] < 1 + 1e-10
    assert np.linalg.norm(b - b.conj().T) < 1e-10
    # Currents with no tangential edges are candidates for exact lifts.
    residuals = []
    for threshold in (3.1, 6.2, 20.0):
        select = mu < threshold
        nb = null_space(basis[boundary][:, select], rcond=1e-10)
        trial = np.zeros((len(mu), nb.shape[1]))
        trial[select] = nb * np.sqrt(mu[select, None] + mass)
        trial = block_diag(*([trial] * 8))
        residuals.append(np.linalg.norm(b @ trial - trial))
        chosen = np.tile(select, 8)
        deficit = np.sum(1 - b.diagonal()[chosen].real)
        assert deficit <= chosen.sum() - trial.shape[1] + 1e-8
        print("band", threshold, "trials", trial.shape[1], "trace deficit", deficit)
    assert trial.shape[1] > 0 and max(residuals) < 1e-9
    wrong = np.linalg.norm(matrix(False) @ trial - trial)
    assert wrong > 0.1
    print("saturation residual", max(residuals), "missing parallel transport", wrong)
    # A negative quadratic invalidates monotonicity of the log moment.
    gain = 0.5 * np.log(2 / (1 + eig)).sum()
    assert 0.01 < gain <= 0.5 * np.sum(1 - eig)
    print("log gain on negative tilt", gain, "linear deficit bound", 0.5 * np.sum(1 - eig))


def log_volume(a):
    return np.log(np.diag(np.linalg.cholesky(a)).real).sum() * 2


def check_twist():
    # Twisted determinants by real-space cyclic precision, including planes.
    error = 0.0
    bad = 0.0
    for l in (2, 3, 5):
        _, _, mu, _ = box(l)
        grid = np.arange(2 * l)
        one = 4 * np.sin(np.pi * grid / (2 * l))**2
        spectrum = (one[:, None, None] + one[None, :, None] + one[None, None, :]).ravel()[1:]
        for t, angle in ((4, 0.7), (7, 3.19)):
            identity = np.eye(t)
            shift = np.roll(identity, 1, axis=1).astype(complex)
            def dets(q):
                shift[-1, 0] = np.exp(1j * q)
                prec = (shift - identity).conj().T @ (shift - identity)
                return np.array([log_volume(prec + v * identity) for v in mu])
            cost = dets(angle) - dets(0)
            def penalty(m):
                freq = 2 * np.arcsinh(np.sqrt(m) / 2)
                return np.log1p((1 - np.cos(angle)) / (np.cosh(t * freq) - 1))
            error = max(error, abs(8 * cost.sum() - 8 * penalty(mu).sum()))
            assert 8 * cost.sum() <= 2 * penalty(spectrum).sum() + 1e-10
            # Wrongly grant two polarizations at every nonzero octant point.
            freqs = one[:l]
            octant = np.add.outer(np.add.outer(freqs, freqs), freqs).ravel()[1:]
            bad = max(bad, 16 * penalty(octant).sum() - 2 * penalty(spectrum).sum())
    assert error < 1e-9 and bad > 0.01
    print("twist residual", error, "excess with two on every plane", bad)


if __name__ == "__main__":
    check_boundary()
    check_twist()
