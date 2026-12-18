"""Two-angle pinned integral and independent polynomial/ordering controls."""
import math
import itertools
import numpy as np
from numpy.polynomial import legendre


def circle(beta, n):
    h = np.arange(n) * (2 * np.pi / n)
    x, y = np.meshgrid(h, h, indexing="ij")
    offsets = np.array([[0., 0.], [1., 1.], [-1., 1.7], [1.9, -1.2]])
    p = np.array([1., 4., 3., 2.])
    q = np.array([4., 1., 2., 3.])
    root = math.sqrt(beta)

    def steps(a, b):
        return np.exp(beta * (np.cos(a[..., None] - offsets[:, 0])
                              + np.cos(b[..., None] - offsets[:, 1]) - 2))

    k = steps(x, y)
    f, g = k @ p, k @ q
    mu = f * g
    mu /= mu.sum()
    truth = k * p / f[..., None]
    ref = k * q / g[..., None]
    joint = truth * mu[..., None]
    info = (joint * np.log(truth / ref)).sum()
    v = -root * np.sin(x[..., None] - offsets[:, 0])
    w = -root * np.sin(y[..., None] - offsets[:, 1])
    m1 = (v * (truth - ref)).sum(axis=2)
    m2 = (w * (truth - ref)).sum(axis=2)
    b1 = ((mu * m1).sum(axis=1) / mu.sum(axis=1))[:, None]
    b2 = m2

    def derivative(b, axis):
        freq = np.fft.fftfreq(n, 1 / n)
        if axis == 0:
            freq = freq[:, None]
        return np.fft.ifft(1j * freq * np.fft.fft(b, axis=axis), axis=axis).real / root

    d1, d2 = derivative(b1, 0), derivative(b2, 1)
    t = 0.01
    assert t * max(abs(d1).max(), abs(d2).max()) < 0.5
    moved = steps(x + t * b1 / root, y + t * b2 / root)
    jac = (1 + t * d1) * (1 + t * d2)
    identity = (jac * (moved @ p) * (moved @ q)).sum() / (f * g).sum()
    wrong = ((moved @ p) * (moved @ q)).sum() / (f * g).sum()
    assert abs(identity - 1) < 1e-11 and abs(wrong - 1) > 1e-6
    paired = (joint * np.log(jac[..., None] * (moved / k) ** 2)).sum()
    predicted = (mu * (b1 ** 2 + b2 ** 2)).sum()
    linear = (mu * (d1 + d2)).sum()
    linear += 2 * (joint * (b1[..., None] * v + b2[..., None] * w)).sum()
    assert abs(predicted - linear) < 1e-10
    assert 0 < paired <= info
    return np.array([info, paired, predicted])


def polynomial_test():
    for n in (2, 6, 18, 40):
        # Evaluate weighted derivative energy without using eigenvalues.
        x, wt = legendre.leggauss(n + 2)
        co = np.arange(n + 1, dtype=float) ** 2
        deriv = legendre.legval(x, legendre.legder(co))
        square = (wt * (1 - x ** 2) * deriv ** 2).sum()
        analytic = sum(2 * k * (k + 1) * co[k] ** 2 / (2 * k + 1)
                       for k in range(n + 1))
        assert math.isclose(square, analytic, rel_tol=1e-12)
        assert square <= n * (n + 1) * (wt * legendre.legval(x, co) ** 2).sum()
    print("4 weighted polynomial energies agree with quadrature")


def later_links():
    n = 5
    angle = np.arange(4) * math.pi / 2
    value = np.sin(np.indices((4,) * n).sum(axis=0) * angle[1])
    for order in itertools.permutations(range(n)):
        total = 0.
        for i in range(n):
            projected = value.mean(axis=order[i + 1:])
            total += np.mean(projected ** 2)
        assert abs(total - 0.5) < 1e-13
    print("120 orders retain 1/5 of the gradient energy")


if __name__ == "__main__":
    for coupling in (1, 3, 8):
        a = circle(coupling, 192)
        b = circle(coupling, 384)
        assert max(abs(a - b)) < 1e-10
        print(f"beta={coupling} info={b[0]:.8f} test={b[1]:.8f} projected={b[2]:.8f}")
    polynomial_test()
    later_links()
