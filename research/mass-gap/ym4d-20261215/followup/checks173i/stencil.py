"""Check JM (7) on a finite free torus and (8) on a continuous circle."""

import itertools

import numpy as np


def operators(s):
    """Return real incidence matrices with sites inside each component."""
    points = np.arange(s**4).reshape((s,) * 4)
    eye = np.eye(points.size)
    shifts = [eye[np.roll(points, -1, axis=i).ravel()] for i in range(4)]
    grad = [t - eye for t in shifts]
    rows = []
    for i, j in itertools.combinations(range(4), 2):
        row = [np.zeros_like(eye)] * 4
        row[j], row[i] = grad[i], -grad[j]
        rows.append(np.hstack(row))
    return shifts, grad, np.vstack(rows)


def greens(lap, tau, depth):
    step = np.eye(len(lap)) - tau * lap
    result = np.zeros_like(step)
    for _ in range(depth):
        result = tau * np.eye(len(lap)) + step @ result
    return result


def real_space(s, tau, depth):
    shifts, grad, curl = operators(s)
    n = len(shifts[0])
    lap3 = sum(d.T @ d for d in grad[1:])
    lap4 = lap3 + grad[0].T @ grad[0]
    cov = np.kron(np.eye(4), np.linalg.pinv(lap4, hermitian=True))
    g3 = greens(lap3, tau, depth)
    g4 = greens(lap4, tau, depth)
    b = curl[3 * n:]
    a = np.kron(np.eye(3), g3) @ b[:, n:].T @ b
    w = np.kron(np.eye(3), (shifts[0] - shifts[0].T) @ g4) @ a
    f = curl[:3 * n]
    dw = curl[:, n:] @ w

    def pair(left, right):
        # One unit color axis has two perpendicular colors.
        return 2 * np.sum((left @ cov) * right) / n

    return np.array([
        4 * (pair(a, a) + pair(a, f)),
        4 * (-pair(w, f) + pair(a, dw[:3 * n])),
        pair(dw, dw),
        -2 * np.trace(w[:, n:] @ w[:, n:]) / n,
    ])


def frequencies(s, tau, depth):
    vals = np.zeros(4)
    for k, *q in itertools.product(2 * np.pi * np.arange(s) / s, repeat=4):
        omega = sum(2 - 2 * np.cos(qi) for qi in q)
        if omega == 0:
            continue
        lam = omega + 2 - 2 * np.cos(k)
        a = 1 - (1 - tau * omega) ** depth
        w = a * (1 - (1 - tau * lam) ** depth)
        l = 16 * np.sin(k) ** 2 / lam**2
        vals += [16 * a * (a + np.cos(k) - 1) / lam,
                 -2 * l * w * (1 + a), l * w**2, l * w**2]
    return vals / s**4


def main():
    errors = []
    for depth in (1, 4, 19, 100):
        actual = real_space(3, 0.04, depth)
        predicted = frequencies(3, 0.04, depth)
        errors.extend(abs(actual - predicted))
        assert actual[1] < 0 < actual[3]
    # A finite Fourier sum need not integrate a total derivative to zero.
    # Separately check the continuous identity for fixed transverse energy.
    k = np.arange(4096) * (2 * np.pi / 4096)
    wrong = []
    for omega in (0.003, 0.1, 0.4, 1, 2, 7, 11):
        lam = omega + 2 - 2 * np.cos(k)
        stiff = 16 * np.mean(np.cos(k) / lam)
        price = 16 * np.mean(np.sin(k) ** 2 / lam**2)
        errors.append(abs(stiff - 4 * price + price + price))
        wrong.append(stiff - 4 * price + price)
    assert max(errors) < 2e-10
    assert max(wrong) < -0.04
    print("comparisons", len(errors), "max_absolute_error", max(errors))
    print("largest_without_trace", max(wrong))


if __name__ == "__main__":
    main()
