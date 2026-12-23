"""Haar quadrature for LS182i on two coupled SU(2) variables and a box interior."""

import numpy as np
from numpy.polynomial.legendre import leggauss


def haar():
    # For z in the first complex coordinate of S^3 the other phase integrates out.
    t = np.arange(64) * (2*np.pi/64)
    u, w = leggauss(16)
    z = np.sqrt((u[:, None]+1)/2)*np.exp(1j*t)
    return z.real.ravel(), z.imag.ravel(), np.repeat(w/128, 64)


def agree(name, x, y):
    error = np.max(abs(x-y))
    print(name, f"{error:.3g}")
    assert error < 1e-10


def integrate_box(x, y, wt):
    a, b = x[:, None], y[:, None]
    dot, cross = a*x+b*y, a*y-b*x
    field = .8*x-.4*y
    df = -.8*y-.4*x
    g = np.exp(.5*a + 1.2*dot + field)*wt
    mass = g.sum(axis=1)
    mean = lambda m: (g*m).sum(axis=1)/mass
    # First differentiate directly at the input while leaving the interior fixed.
    score = -.5*b + 1.2*cross
    f = mean(score)
    deriv = mean(score**2 - .5*a - 1.2*dot) - f**2
    # Then move the interior by its own input-dependent rotation.
    speed = .2 + .4*y + .3*a
    s = -.5*b + 1.2*(1-speed)*cross + speed*df
    t = -.5*a - 1.2*(1-speed)**2*dot - speed**2*field
    missing = np.max(abs(mean(s)-f))
    assert missing > .01
    print("omitted Jacobian error", f"{missing:.6g}")
    s += .4*x
    t -= (.4*x)**2
    agree("local projection", mean(s), f)
    agree("projected derivative", mean(t+s**2)-f**2, deriv)
    return mass, f, deriv


def check():
    x, y, wt = haar()
    mass, f, deriv = integrate_box(x, y, wt)
    p = wt*mass*np.exp(.6*y)
    p /= p.sum()
    ref_score = f + .6*x
    other = wt*np.exp(x-.2*y)
    other /= other.sum()
    base = np.outer(p, other)
    for sign in (1, -1):
        tilt = sign*(1.7*(np.outer(x, x)+np.outer(y, y)) + .6*y[:, None])
        q = base*np.exp(tilt)
        q /= q.sum()
        b = sign*(1.7*(np.outer(x, y)-np.outer(y, x)) + .6*x[:, None])
        qx, qy = q.sum(axis=1), q.sum(axis=0)
        r = qx/p
        marginal = (q*b).sum(axis=1)/qx
        # Rotation generator on the first coordinate via the Fourier derivative.
        frequencies = np.fft.fftfreq(64, 1/64)
        coeff = np.fft.fft(np.log(r).reshape((-1, 64)), axis=1)
        numerical = np.fft.ifft(1j*frequencies*coeff, axis=1).real.ravel()
        agree("marginal derivative", numerical, marginal)
        ytest = deriv + f*ref_score
        signal = (q*b*f[:, None]).sum()
        expression = 2*ytest + f*marginal
        agree("Hellinger identity", signal, qx @ ((1/np.sqrt(r)-1)*expression))
        h2 = p @ (np.sqrt(r)-1)**2
        kl = qx @ np.log(r)
        assert signal**2 <= h2*(qx @ expression**2) + 1e-12
        assert h2 < kl
        joint = np.sum(q*np.log(q/base))
        slack = joint - kl - qy @ np.log(qy/other)
        agree("product comparison slack", slack, np.sum(q*np.log(q/np.outer(qx, qy))))
        assert slack > .001
        print(f"signal {signal:.6g} square distance {h2:.6g} divergence {kl:.6g}")


if __name__ == "__main__":
    check()
