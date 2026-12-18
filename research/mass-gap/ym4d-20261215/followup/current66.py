"""Rotating-frame telescoping and a direct odd-current transfer test."""
import numpy as np

rng = np.random.default_rng(6618)


def frame_check(m):
    l = 2 * m
    q = rng.normal(size=(l + 2, 3)).cumsum(axis=0)
    rot = np.array([np.linalg.qr(rng.normal(size=(3, 3)))[0] for _ in q])

    def rotate(mat, v):
        return np.einsum("nij,nj->ni", mat, v)

    R = rot[:-1] @ rot[1:].transpose(0, 2, 1)
    y = rotate(rot, q)
    inc = rotate(R, y[1:]) - y[:-1]
    assert np.max(abs(inc - rotate(rot[:-1], np.diff(q, axis=0)))) < 1e-12
    val = np.exp(-(y ** 2).sum(axis=1) / m)
    grad = -2 * y / np.sqrt(m) * val[:, None]
    past = rotate(R[:-1].transpose(0, 2, 1), inc[:-1])
    scores = ((inc[1:] + past) * grad[1:-1]).sum(axis=1)
    wrong = ((inc[1:] - past) * grad[1:-1]).sum()
    trapezoid = ((grad[1:-1] + rotate(R[1:], grad[2:])) * inc[1:]).sum(axis=1)
    boundaries = grad[1] @ past[0] - (R[-1] @ grad[-1]) @ inc[-1]
    assert abs(scores.sum() - trapezoid.sum() - boundaries) < 2e-12
    assert abs(wrong - trapezoid.sum() - boundaries) > 1e-5
    error = trapezoid - 2 * np.sqrt(m) * np.diff(val[1:])
    assert np.max(abs(error) * m / np.linalg.norm(inc[1:], axis=1) ** 3) < 3


def transfer_check(m):
    # One oscillator on a finite grid in units of sqrt(m).
    x = np.linspace(-3., 3., 101)
    omega = 1 / m
    T = np.exp(-m * ((x[:, None] - x) ** 2 / 2
                     + (np.cosh(omega) - 1) * (x[:, None] ** 2 + x ** 2) / 2))
    T /= np.linalg.eigvalsh(T)[-1]
    h = -2 * x * np.exp(-x ** 2)
    V = np.sqrt(m) * (x - x[:, None]) * ((T * h) @ T)
    assert np.max(abs(V + V.T)) < 1e-12
    B = 12 * m
    u = 2 * B
    powers = [np.eye(len(x))]
    for _ in range(u):
        powers.append(powers[-1] @ T)
    Z = np.trace(powers[u])
    A = np.array([-np.trace(V @ powers[t - 2] @ V @ powers[u - t - 2]) / Z
                  for t in range(2, B + 1)])
    assert np.min(A) > 0 and np.max(np.diff(A)) < 1e-14
    assert np.min(np.diff(np.log(A), 2)) > -1e-5
    # Compare the midpoint with the direct four-pin gradient.
    d = B // 2
    K = powers[d]
    pred = (T * (np.sqrt(m) * x)) @ powers[d - 1] / K
    # Integrating the opposite pin leaves y,w weighted by T^B.
    law = K[:, :, None] * K[:, None, :] * powers[B][None, :, :] / Z
    projected = (law * (h[:, None, None] * (pred[:, :, None] - pred[:, None, :])) ** 2).sum()
    assert A[-1] <= projected
    print(f"m={m}  scaled returns {m * A[m-2]:.6f} {m * A[2*m-2]:.6f}  pin bound holds")


if __name__ == "__main__":
    for size in (8, 16, 32, 64, 128):
        frame_check(size)
    print("5 noncommuting frame tests, wrong incoming sign rejected")
    for size in (4, 8, 16):
        transfer_check(size)
