"""Finite checks only: R24 actual normalized Gram identities and hidden-arc controls."""
import itertools
import math
import numpy as np


def check_gram():
    # Strictly positive symmetric PSD three-state transfer.
    T = np.array([[2.0, 0.5, 0.3], [0.5, 1.5, 0.4], [0.3, 0.4, 1.0]])
    assert np.min(np.linalg.eigvalsh(T)) > 0
    A = T @ T
    A2 = A @ A
    M = np.trace(A2)
    mu = np.diag(A2) / M
    h = np.sqrt(M) * A / np.sqrt(np.outer(np.diag(A2), np.diag(A2)))
    assert np.allclose((h*h) @ mu, 1.0)
    features = h * np.sqrt(mu)[None, :]
    C = (features.T * mu) @ features
    assert np.allclose(C, A2 / M)
    assert np.allclose(np.trace(C), 1.0)
    variance = 1-np.trace(C @ C)

    k, L = 2, 2
    err_outer = 0.0
    err_inner = 0.0
    for xs in itertools.product(range(3), repeat=k):
        px = np.prod(mu[list(xs)])
        f = features[list(xs)]
        Ck = f.T @ f / k
        G = f @ f.T / k
        assert np.allclose(np.linalg.eigvalsh(Ck)[-k:], np.linalg.eigvalsh(G))
        err_outer += px * np.sum((Ck-C)**2)
        for zs in itertools.product(range(3), repeat=L):
            pz = np.prod(mu[list(zs)])
            b = h[np.ix_(xs, zs)]
            Ghat = (b @ b.T)/(k*L)
            np.fill_diagonal(Ghat, 1/k)
            err_inner += px * pz * np.sum((Ghat-G)**2)
    assert np.isclose(err_outer, variance/k, atol=1e-14)
    assert np.isclose(err_inner, (1-1/k)*variance/L, atol=1e-14)
    print("Gram mean-square identities", round(err_outer, 10), round(err_inner, 10))

    # Exact row-normalized diagonal model: fourth moment can be very large.
    D = 1000
    assert D > 100 * (1-1/D)
    print("Diagonal-reset control: global fourth moment", D, "off-diagonal integrated variance", 1-1/D)


def check_bridge():
    # Haar moment algebra is tested on Q8's eight equally weighted points.
    # Its covariance agrees exactly with S^3; this is not a full SU(2) integration.
    q = np.concatenate((np.eye(4), -np.eye(4)))
    assert np.allclose(np.mean(q, axis=0), 0.0)
    assert np.allclose(q.T @ q / len(q), np.eye(4)/4)
    M = np.array([[0., 1., 0., 0.], [-1., 0., 0., 0.],
                  [0., 0., 0., 1.], [0., 0., 1., 0.]])
    assert np.allclose(M.T @ M, np.eye(4))
    A = np.array([1., 2., 0., 0.])
    B = np.array([0., 0., -3., 2.])
    # 11 shared/unary face constants, resultants of norms <=5.
    H = 11 - (q @ A)[:, None] - (q @ B)[None, :] - q @ M @ q.T
    assert H.min() >= 0 and H.max() <= 22
    Hdc = H - H.mean(axis=0)[None, :] - H.mean(axis=1)[:, None] + H.mean()
    assert np.allclose(Hdc, -q @ M @ q.T)
    assert np.isclose(np.mean(Hdc**2), 0.25)
    f = H.ravel()

    def logz(t):
        return math.log(np.mean(np.exp(-t*f)))

    def var_t(t):
        w = np.exp(-t*f)
        w /= w.sum()
        return w @ (f - w @ f)**2

    assert min(var_t(t) for t in np.linspace(0., 1., 21)) >= math.exp(-22)/4
    defect = [logz(t)+logz(0)-2*logz(t/2) for t in (1., 2., 4.)]
    assert defect[0] >= math.exp(-22)/16
    assert np.all(np.diff(defect) >= -1e-14)
    assert all(logz(2*t)-2*logz(t)+logz(0) >= d-1e-14
               for t, d in zip((1., 2., 4.), defect))
    print("Fixed-complement bridge mixed variance and affinity", np.round(defect, 8))


def check_hidden_label():
    # Uniform mixture over balanced signs. Exhaustively compare genuine four-slice circles.
    D, b, rho = 6, 4, 0.97
    tuples = np.array(list(itertools.product(range(D), repeat=b)), dtype=int)
    mixed = np.zeros(len(tuples))
    normalizer = 1+rho**b
    for plus in itertools.combinations(range(D), D//2):
        sign = -np.ones(D)
        sign[list(plus)] = 1
        P = (1+rho*np.outer(sign, sign))/D
        ps = np.prod(P[tuples, np.roll(tuples, -1, axis=1)], axis=1)/normalizer
        assert np.isclose(ps.sum(), 1.0)
        mixed += ps/math.comb(D, D//2)
    null = np.full(len(tuples), 1/D**b)
    distinct = np.array([len(set(t)) == b for t in tuples])
    assert np.allclose(mixed[distinct]/mixed[distinct].sum(),
                       null[distinct]/null[distinct].sum())
    tv = 0.5*np.sum(np.abs(mixed-null))
    collision_bound = max(mixed[~distinct].sum(), null[~distinct].sum())
    assert tv <= collision_bound + 1e-14
    for d in range(1, b):
        actual = mixed[tuples[:, 0] == tuples[:, d]].sum()
        assert np.isclose(actual, (1+rho**d)*(1+rho**(b-d))/(D*normalizer))
        assert actual <= 4/D
    print("Hidden-sign control: TV", round(tv, 8), "collision bound", round(collision_bound, 8))


def check_massless():
    # Fixed physical time 1 and oscillator even-mode gap 4pi/L.
    box = np.array([10., 100., 1000.])
    gap = 4*np.pi/box
    ratios = np.exp(-gap)
    B = 1/(1-ratios)
    assert np.all(np.diff(ratios)>0) and ratios[-1]>0.98
    assert np.all(np.diff(B)>0)
    # At period proportional to box side heat is constant, but gap still vanishes.
    assert np.allclose(1/(1-np.exp(-gap*box)), B[0]*0+1/(1-math.exp(-4*math.pi)))
    print("Massless even oscillator: ratios", np.round(ratios, 8), "edge", np.round(gap, 8))


if __name__ == "__main__":
    check_gram()
    check_bridge()
    check_hidden_label()
    check_massless()
