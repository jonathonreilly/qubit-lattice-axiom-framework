"""Angular orbit check for the holonomy tilt. This omits bridge fluctuations."""
import numpy as np

x, weights = np.polynomial.legendre.leggauss(40)


def orbit(s, k, beta):
    theta = .25
    R = np.sqrt(s)/k
    t = 1/(beta*R)
    n = s**1.5
    phase = theta/(s*k)
    W = n*np.sin(phase)*x/R

    def log_factor(a):
        return beta*n*n*(-2*np.sin(a/(2*n))**2*np.cos(phase)
                         + np.sin(a/n)*np.sin(phase)*x)

    def score(a):
        return np.cos(a/n)*W - np.sin(a/n)*np.cos(phase)*n/R

    assert abs(weights @ score(0)) < 1e-14
    p = weights*np.exp(log_factor(t))
    p /= p.sum()
    mean = p @ score(t)
    var = p @ (score(t) - mean)**2
    # At the trivial second pin take its constant identity path.
    trivial = -np.sin(t/n)*n/R
    assert mean - trivial > .019 and var > .019
    # Independent continuous sphere average, evaluated by differentiation.
    def log_z(a):
        b = beta*n*n*np.sin(a/n)*np.sin(phase)
        return -beta*n*n*2*np.sin(a/(2*n))**2*np.cos(phase) + np.log(np.sinh(b)/b)

    deriv = (log_z(1.0001*t)-log_z(.9999*t))/.0002
    assert abs(mean-deriv) < 1e-10
    print(f"s={s} k={k}  tilted mean {mean:.7f}  variance {var:.7f}")


if __name__ == "__main__":
    for side, period in ((8, 4), (64, 8), (512, 16)):
        orbit(side, period, 1.e14)
