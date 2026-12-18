"""Direct sums on an interacting binary row. Small adjoint and entropy checks."""
import itertools
import math
import numpy as np

rows = list(itertools.product((-1, 1), repeat=3))
x = np.array(rows)
n = len(rows)
half = np.exp(0.32 * (x[:, 0] * x[:, 2] - x[:, 1] * x[:, 2]))
T = np.outer(half, half) * np.exp(0.61 * (x @ x.T))
eig = np.linalg.eigvalsh(T)
assert min(eig) > 0


def power(l):
    return np.linalg.matrix_power(T, l)


def heat(l):
    return math.log(sum((eig / eig[-1]) ** l))


def info(p):
    return (p * np.log(p / np.outer(p.sum(axis=1), p.sum(axis=0)))).sum()


def operators(y, z):
    # Third bit is untouched. Only the second operation reads the first.
    ops = []
    for i in (0, 1):
        m = np.zeros((n, n))
        for j, row in enumerate(rows):
            a = list(row)
            a[i] *= -1
            b = -row[i] * (y[i] + 0.24 * z[2] + 0.15 * row[2])
            if i:
                b *= 0.3 - row[0] * y[2]
            m[j, rows.index(tuple(a))] = b
        ops.append(m)
    return ops


def check(d):
    u = 4 * d
    norm = np.trace(power(u))
    p = [None] + [power(j) * power(u - j) / norm for j in range(1, u)]
    mi = [None] + [info(a) for a in p[1:]]
    full = floor = signal = 0.0
    wrong = 0.0
    for y, z in itertools.product(range(n), repeat=2):
        f = power(d)[:, y]
        F = power(2 * d)[:, z]
        wt = f * F * power(d)[y, z] / norm
        true = T * power(d - 1)[:, y] / f[:, None]
        ref = T * power(2 * d - 1)[:, z] / F[:, None]
        joint = wt[:, None] * true
        cost = (joint * np.log(true / ref)).sum()
        full += cost
        l, r = operators(x[y], x[z])
        t = 0.00004
        p1, p2 = np.eye(n) + t * l, np.eye(n) + t * r
        q1, q2 = np.linalg.inv(p1.T), np.linalg.inv(p2.T)
        U, V = p2 @ p1, q2 @ q1
        assert np.allclose(U.T @ V, np.eye(n), rtol=0, atol=2e-14)
        wrong = max(wrong, abs(U.T @ (q1 @ q2) - np.eye(n)).max())
        for a, b in ((p2, p1), (q2, q1)):
            assert abs((a @ b @ T) / T - ((a @ T) / T) * ((b @ T) / T)).max() < 1e-13
        test = (joint * (np.log((U @ T) / T) + np.log((V @ T) / T))).sum()
        assert cost >= test - 2e-14
        floor += test
        k = l + r
        mark = (k @ T) / T
        first = (joint * (((k - k.T) @ T) / T)).sum()
        # Independent forward and backward samples given x,y,z.
        direct = np.einsum("x,xa,xc,xac->", wt, true, ref,
                           mark[:, :, None] - mark[:, None, :])
        assert abs(first - direct) < 2e-14
        signal += direct
    assert wrong > 1e-10
    assert floor > 0 and signal > 0
    for k in range(1, d):
        drop = mi[k] - mi[d]
        assert (d - k) * full <= drop + 2e-13
        assert drop <= 2 * (heat(2 * k) - heat(u)) + 2e-13
    assert mi[2 * d] >= heat(u) - 2e-13
    print(f"d={d}  divergence={full:.8f}  paired test={floor:.9f}  linear={signal:.7f}")


if __name__ == "__main__":
    for spacing in (2, 3, 5, 7):
        check(spacing)
    print("all cut positions tested, reversed adjoint order rejected")
