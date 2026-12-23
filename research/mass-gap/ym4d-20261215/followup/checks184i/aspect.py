"""LA/RS184i free coefficients from Fourier inversion on ordinary circles."""
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigvalsh


def circle(n, omega, indices):
    freq = 2*np.pi*np.arange(n)/n
    precision = 4*(np.sinh(omega/2)**2 + np.sin(freq/2)**2)
    vec = np.exp(1j*np.outer(indices, freq))
    gram = ((vec / precision) @ vec.T.conj()).real / n
    return (gram+gram.T)/2, np.log(precision).sum()


def divergence(change, ref):
    shift = eigvalsh(change-ref, ref)
    return (shift-np.log1p(shift)).sum()/2


def mode(n, k, h, omega):
    total, price = 0.0, 0.0
    out = []
    for sign in (-1, 1):
        i = n//2 + sign*k
        changed, logdet = circle(n, omega, [0, i])
        ordinary, refdet = circle(2*i, omega, [0, i, h, 2*i-h])
        ref = ordinary[:2, :2]
        full = divergence(changed, ref)
        total += full
        price += (logdet-refdet)/2
        # Keep the conditional distribution of both tips given the pins.
        predict = np.linalg.solve(ref, ordinary[:2, :]).T
        duplicate = ordinary + predict @ (changed-ref) @ predict.T
        two = divergence(duplicate[1:, 1:], ordinary[1:, 1:])
        one = divergence(duplicate[1:3, 1:3], ordinary[1:3, 1:3])
        out.extend([full, full-two, full-one])
    return np.array(out), abs(total-price)


def radial():
    # Rescaled radial continuum density only. No nonlinear Wilson input.
    arg, w = roots_legendre(112)
    x = (arg+1)*20
    mass = 6*20*w*x**2/(2*np.pi**2)
    worst = 0.0
    for n, k, h in [(48, 1, 1), (128, 2, 3), (512, 1, 1), (768, 3, 4)]:
        values, error = zip(*(mode(n, k, h, p/n) for p in x))
        worst = max(worst, max(error))
        d, pair, single = (n**2/k**2 * (mass @ np.array(values))).reshape(2, 3).T
        ratio = pair/d * n/h
        bad = single/d * n/h
        print("period", n, "k h", k, h, "scaled KL", d, "two tips", ratio, "one", bad)
        if n >= 512:
            assert np.max(abs(d-8*np.pi**2/5)) < 0.01
            assert np.max(abs(ratio-5)) < 0.12
            assert np.min(bad) > 9.4
    print("determinant versus two KLs worst absolute error", worst)
    assert worst < 1e-10


def log_counterexample():
    v = np.array([-1., 0., 1.])
    y = np.array([1., -2., 1.])
    kernel = 1+0.5*np.outer(v, v)
    residual = y @ np.log(kernel) @ y
    assert eigvalsh(kernel)[0] > -1e-14 and residual < -0.5
    print("centered form of pointwise log", residual)


if __name__ == "__main__":
    radial()
    log_counterexample()
