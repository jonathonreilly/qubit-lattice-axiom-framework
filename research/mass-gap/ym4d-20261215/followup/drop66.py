"""Exact finite-state sums evaluated in double precision for HD66."""
import math
import numpy as np

x = np.array([[-1., -1.], [-1., 1.], [1., -1.], [1., 1.]])
h = np.exp(0.42 * x[:, 0] * x[:, 1])
T = h[:, None] * np.exp(.57 * x @ x.T) * h[None, :]
T /= np.linalg.eigvalsh(T)[-1]


def heat(p):
    return math.log(np.trace(np.linalg.matrix_power(T, p)))


def mi(p):
    return np.sum(p * np.log(p / np.outer(p.sum(axis=1), p.sum(axis=0))))


def check(r, B):
    p = B - 2 * r
    power = [np.linalg.matrix_power(T, t) for t in range(2 * B + 1)]
    a, b, c = np.indices((4, 4, 4)).reshape(3, -1)
    trip = power[r][a, b] * power[r][b, c]

    def joint(t):
        return (np.outer(trip, trip) * power[t - 2 * r][c[:, None], a]
                * power[2 * B - t - 2 * r][a[:, None], c]
                / np.trace(power[2 * B]))

    P = joint(B)
    assert abs(P.sum() - 1) < 1e-12
    middle = np.eye(4)[b]
    cost = mi(P) - mi(middle.T @ P)
    assert 0 < cost <= 2 * (heat(p) - heat(2 * B))
    # A completely persistent two-valued label cancels from the cost.
    doubled = np.kron(np.eye(2) / 2, P)
    short = np.kron(np.eye(2), middle)
    def sparse_mi(q):
        nonzero = q > 0
        base = np.outer(q.sum(axis=1), q.sum(axis=0))
        return (q[nonzero] * np.log(q[nonzero] / base[nonzero])).sum()
    assert abs(sparse_mi(doubled) - sparse_mi(short.T @ doubled) - cost) < 1e-12
    assert sparse_mi(doubled) > mi(P) + 0.69

    mu = P.sum(axis=1)
    O = (x[c] - x[a]) / 2
    pred = np.zeros_like(O)
    for i in range(2):
        for j in range(len(O)):
            mask = (b == b[j]) & np.all(O[:, :i] == O[j, :i], axis=1)
            pred[j, i] = np.average(O[mask, i], weights=mu[mask])
    L = O - pred
    assert abs(pred[:, 1]).max() > 0.01
    assert np.allclose(L + L.reshape((4, 4, 4, 2)).swapaxes(0, 2).reshape(-1, 2), 0)
    c_t = np.array([-np.trace(L.T @ joint(t) @ L) / 2
                    for t in range(2 * r, 2 * B - 2 * r + 1)])
    assert np.all(c_t > 0)
    assert np.all(np.diff(np.log(c_t), 2) >= -1e-10)
    assert 2 * cost >= 2 * c_t[p] ** 2
    assert c_t[p] >= c_t[2] ** (p / 2)
    assert heat(p) - heat(2 * B) <= (p + 4 * r) * (heat(p) - heat(p + 2)) / 2
    print(f"r={r} p={p}  conditional information={cost:.8f}  odd return={c_t[p]:.8f}")


if __name__ == "__main__":
    for radius, period in [(1, 6), (2, 12), (4, 16)]:
        check(radius, period)
    print("a persistent bit changes the raw information and cancels from the difference")
