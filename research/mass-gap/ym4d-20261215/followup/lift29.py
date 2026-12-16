"""Finite controls for L29. Run with Python 3 and NumPy. No Wilson limit is tested."""
import numpy as np

rng = np.random.default_rng(291216)
h0 = 1 / 16
tau = h0**2 / 512


def entropy(a, b):
    keep = a > 0
    return float(np.sum(a[keep] * (np.log(a[keep]) - np.log(b[keep]))))


def binary(b):
    return sum(-x * np.log(x) for x in (b, 1 - b) if x > 0)


def refresh(pi, lam):
    r = np.sqrt(pi)
    return lam * np.eye(len(pi)) + (1 - lam) * np.outer(r, r)


def blockmatrix(weights, copies, eps):
    pi = np.repeat(np.asarray(weights) / copies, copies)
    r = np.sqrt(pi)
    k = len(pi)
    q = np.kron(np.eye(len(weights)), np.ones((copies, copies)) / copies)
    a = rng.uniform(.1, 1, (k, k))
    a = a @ a.T
    lap = np.diag((a @ r) / r) - a
    lap /= np.linalg.eigvalsh(lap)[-1]
    return pi, .26 * np.eye(k) + .74 * q - eps * lap


def spectral(R):
    ev, vec = np.linalg.eigh(R)
    return ev[::-1], vec[:, ::-1]


def swap(R, pi, s):
    # Euclidean coordinates via conjugation by sqrt(pi). Half-kernel
    # entries are sqrt(pi_i*pi_j)*L_ij; the factors cancel in W.
    ev, V = spectral(R)
    assert np.min(R) > 0 and ev[-1] > -1e-13
    assert np.max(np.abs(R @ np.sqrt(pi) - np.sqrt(pi))) < 1e-12
    S = np.linalg.matrix_power(R, s)
    M = np.trace(S @ S)
    J = S**2 / M
    nu = J.sum(axis=1)
    U = np.outer(nu, nu)
    H = entropy(U, J)
    aff = np.sqrt(U * J).sum()
    assert abs(aff - np.sqrt(nu) @ S @ np.sqrt(nu) / np.sqrt(M)) < 2e-12
    assert min(H, entropy(J, U)) + 2e-12 >= np.log(M)
    P = J[:, :, None, None] * J[None, None, :, :]
    Q = P.transpose(0, 3, 2, 1)
    W = (S[:, None, None, :] * S.T[None, :, :, None] /
         (S[:, :, None, None] * S[None, None, :, :]))
    assert np.max(np.abs(P * W**2 - Q)) < 1e-12
    p = np.sum(P * 2 * W / (1 + W**2))
    assert abs(p - np.sum(P * W)) < 2e-12
    assert abs(p - np.sum(ev**(4 * s)) / M**2) < 2e-12
    assert p <= 1 / M + 2e-12
    # Conditional projection under Q.
    assert np.max(np.sum(Q / W, axis=(2, 3)) - np.sqrt(U * J)) < 1e-12
    # A two-state nonvacuum vector is fixed by orthogonality to sqrt(pi).
    # Generic eigensolvers round its tiny component to zero at rho=1e-60.
    f = (np.array([np.sqrt(pi[1]), -np.sqrt(pi[0])])
         if len(pi) == 2 else V[:, 1])
    assert np.linalg.norm(R @ f - ev[1] * f) < 1e-12
    g = np.maximum(f, 0)
    h = np.maximum(-f, 0)
    alpha, beta = np.linalg.norm(g), np.linalg.norm(h)
    g, h = g / alpha, h / beta
    C = g @ S @ h
    z = ev[1]**s
    assert C <= alpha * beta * (1 - z) + 2e-12
    Vcross = (np.outer(g**2, h**2) + np.outer(h**2, g**2)) / 2
    b = 2 * z**4 / M**2
    assert np.min(U - b * Vcross) > -1e-12
    assert abs(np.sqrt(Vcross * J).sum() - np.sqrt(2 / M) * C) < 1e-12
    assert H + 1e-8 >= b * np.log(M / (2 * alpha**2 * beta**2 *
                                            (1 - z)**2)) - binary(b)
    out = []
    for t in (1e-4, .003, .03, .11, .3, .71, 1.3):
        q = P[W < t].sum()
        out.append((t, q))
        exact = b * max(0, 1 - np.sqrt(M) * C / (t * z**2))
        assert q + 2e-10 >= exact
        rhs = max(0, 2 * p**2 - q) / (8 * p**2 + p**1.5 / t)
        assert 1 - z + 1e-12 >= rhs
    return p, out, H, M, S


def many(R, pi, cells, s, read):
    p, tails, H, M, S = read
    vectors, z = [], []
    for ids in cells:
        ev, eig = spectral(R[np.ix_(ids, ids)])
        v = np.zeros(len(pi))
        v[ids] = np.abs(eig[:, 0])
        vectors.append(v)
        z.append(ev[0]**s)
    G = np.column_stack(vectors)
    z = np.array(z)
    assert np.max(abs(G.T @ G - np.eye(len(z)))) < 1e-12
    assert np.min(S @ G - G * z) >= -1e-12
    W2 = np.outer(z**2, z**2) / M**2
    np.fill_diagonal(W2, 0)
    b, E = W2.sum(), np.sum(1 - z)
    QQ = (G**2) @ W2 @ (G**2).T
    nu = (S**2).sum(axis=1) / M
    assert np.max(QQ - np.outer(nu, nu)) < 1e-12
    assert np.sqrt(QQ * S**2 / M).sum() <= E / M**1.5 + 1e-12
    assert H + 1e-8 >= b * np.log(M**3 * b / E**2) - binary(b)
    for t, q in tails:
        assert q + 1e-10 >= b - E / (t * M**1.5)
    return b, E


def bridge(L, p0):
    pi = np.full(L + 1, p0 / (L - 1))
    pi[0] = pi[-1] = (1 - p0) / 2
    c = p0 / (8 * (L - 1))
    lap = np.diff(np.eye(L + 1), axis=0)
    lap = c * (lap.T @ lap) / np.sqrt(np.outer(pi, pi))
    eps = c / L**2
    R = (1 - eps) * (np.eye(L + 1) - lap) + eps * refresh(pi, 0)
    return pi, R, c, eps


def cut(R, pi, d, u):
    ev, V = spectral(R)
    A = np.linalg.norm(V[:, :d], axis=1) / np.sqrt(pi)
    F = V[:, :d] / np.sqrt(pi)[:, None]
    w = F / A[:, None]
    c = np.clip(w @ w.T, -1, 1)
    mu = A**2 * pi
    z = np.log(A[:, None] / A[None, :])
    rho = np.sqrt(np.maximum(0, 2 * (1 - c) + z**2))
    b = (c**2 * (1 - c * np.exp(-z**2 / 2))) @ mu
    D1 = np.sum(1 - ev[:d])
    D = np.sum(1 - ev[:d]**u)
    B = D / (1 - ev[d]**u)
    assert mu @ b <= 2 * B + 1e-11
    good = b <= tau
    ids = np.flatnonzero(good)
    groups = []
    while len(ids):
        same = rho[ids[0], ids] < h0
        group = ids[same]
        assert rho[np.ix_(group, group)].max() < h0
        ids = ids[~same]
        if len(ids):
            assert rho[np.ix_(group, ids)].min() >= 6 * h0
        if mu[group].sum() >= .5:
            groups.append(group)
    assert len(groups) == d, "chosen controls must have the intended classes"
    dist = np.stack([rho[:, g].min(axis=1) for g in groups], axis=1)
    masses = np.array([mu[g].sum() for g in groups])
    v = np.stack([mu[g] @ w[g] / masses[j] for j, g in enumerate(groups)])
    score = F @ v.T
    G = np.zeros_like(score)
    for j in range(d):
        G[:, j] = np.maximum(0, score[:, j] -
                             np.maximum(0, np.delete(score, j, axis=1).max(axis=1)))
    m0 = min(1, masses.min())
    bs = max(mu[g] @ b[g] / mu[g].sum() for g in groups)
    delta = np.sqrt(max(0, bs) / (9 * h0**2 * m0))
    constant = (2 + 2 * delta) / (m0 * (1 - 2 * bs / m0 - delta)**2)
    assert constant < 4.3
    assert np.all(G[dist < h0] > 0)
    diff = lambda X: np.sum((X[:, None] - X[None, :])**2, axis=2)
    assert np.max(diff(G) - (2 + 2 * delta) * diff(F)) < 1e-10
    cells = [np.flatnonzero(G[:, j] > 0) for j in range(d)]
    loss = sum(1 - np.linalg.eigvalsh(R[np.ix_(c, c)])[-1] for c in cells)
    assert D1 - 1e-12 <= loss <= constant * D1 + 1e-12
    # Integrate the actual hard-exit statistic over every constant-support
    # interval. Test the tent and circle bounds on each one separately.
    endpoints = np.unique(np.clip(np.r_[h0 / 2, dist.ravel(), h0], h0 / 2, h0))
    avg = 0
    for lo, hi in zip(endpoints[:-1], endpoints[1:]):
        r = (lo + hi) / 2
        tent = A[:, None] * np.maximum(0, 1 - dist / r)
        assert np.max(diff(tent) - (1 + np.sqrt(2) / r)**2 * diff(F)) < 1e-8
        fail, tops, traces = 0, 0, 0
        for j in range(d):
            ids = np.flatnonzero(dist[:, j] < r)
            K = R[np.ix_(ids, ids)]
            x = np.sqrt(pi[ids] / pi[ids].sum())
            fail += 1 - x @ np.linalg.matrix_power(K, u) @ x
            tops += 1 - np.linalg.eigvalsh(K)[-1]
            traces += np.trace(np.linalg.matrix_power(K, 2 * u))
        assert tops <= 2 * (1 + np.sqrt(2) / r)**2 * D1 + 1e-12
        assert traces >= d - 2 * u * tops - 1e-12
        avg += fail * (hi - lo) / (h0 / 2)
    assert avg <= 256 * 66 * D / h0**2 + 16 * np.sqrt(132 * B * D / tau) / h0
    return cells, loss / D1, avg, D, B


def run():
    for k in (3, 5, 7, 9):
        for i in range(8):
            a = rng.uniform(.01, 1, (k, k))
            a = a @ a.T
            weights = a.sum(axis=1)
            pi = weights / weights.sum()
            R = a / np.sqrt(np.outer(weights, weights))
            R = .28 * np.eye(k) + .72 * R
            swap(R, pi, 2 + i % 3)
    print("32 positive PSD chains, both information directions and two-circle tests passed")
    pi = np.full(8, 1 / 8)
    p, qs, _, _, _ = swap(refresh(pi, .75), pi, 2)
    t, q = qs[1]
    assert p < .5 and q < 2 * p**2
    print("passing low-p control: p=%.7g t=%.4g q=%.5g" % (p, t, q))
    pi, R = blockmatrix([.6, .399, .001], 3, 2e-6)
    read = swap(R, pi, 2)
    cells, ratio, avg, D, B = cut(R, pi, 3, 4)
    b, E = many(R, pi, cells, 2, read)
    print("rare perturbed classes: K=%d b=%.7g E=%.7g cone/D1=%.7g" %
          (len(cells), b, E, ratio))
    for rho in (.2, 1e-8, 1e-60):
        pi = np.array([rho, 1 - rho])
        p, qs, H, M, S = swap(refresh(pi, 1 - 1e-5), pi, 2)
        t, q = qs[3]
        assert abs(q - .5) < 1e-5 and abs(p - .5) < 1e-5
        # A planted false bound that deletes the failure probability.
        assert 2 * p**2 / (8 * p**2 + p**1.5 / t) > 1 - (1 - 1e-5)**2
        print("two labels: rho=%.0e p=%.7g q=%.7g H=%.7g" % (rho, p, q, H))
    for z in (.45, .3, .2):
        rho = np.exp(-1 / z**4)
        pi = np.array([rho, 1 - rho])
        S = refresh(pi, z)
        J = S**2 / (1 + z**2)
        nu = J.sum(axis=1)
        H = entropy(np.outer(nu, nu), J)
        assert H > 1 / (2 * z**2)
        print("rare outlier: z=%.2g Pr(W=1)>=%.6g H=%.7g" %
              (z, J[-1, -1]**2, H))
    for L in (16, 32, 64, 128):
        pi, R, c, eps = bridge(L, 1e-5)
        cells, ratio, avg, D, B = cut(R, pi, 2, 2)
        assert avg >= 4 * (1 - eps) * c - 1e-13
        assert 1.78 < ratio < 2.02
        if L >= 64:
            assert avg > 20 * D  # A constant-20 hard-exit estimate fails.
        print("bridge: L=%3d cone/D1=%.6g hard/D=%.6g hard/sqrt(BD)=%.6g" %
              (L, ratio, avg / D, avg / np.sqrt(B * D)))


if __name__ == "__main__":
    run()
