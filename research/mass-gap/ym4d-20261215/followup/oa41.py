"""OA41. Finite deterministic controls, independent of the Wilson limit."""
from math import cosh, exp, expm1, log, sinh
import numpy as np


def angular():
    # One invariant angular orbit of a mixture of two competing directions.
    beta, k, n = 24, 6, 4096
    t = 2*np.pi*np.arange(n)/n
    poles = np.array([0.3, 1.6, 3.8])
    strength = np.array([33., 36., 30.])
    weight = np.array([1., 0.09, 3.])
    a = np.array([[1.01, 0.2], [-0.7, 0.11], [-0.6, -0.4]])

    def terms(z):
        v = np.expand_dims(z, -1)-poles
        p = weight*np.exp(strength*np.cos(v))
        b = a[:, 0]*np.cos(v)+a[:, 1]*np.sin(v)
        bp = -a[:, 0]*np.sin(v)+a[:, 1]*np.cos(v)
        sp = -strength*np.sin(v)
        return [np.sum(j, axis=-1) for j in (p, p*b, p*sp, p*(bp+sp*b))]

    w, h, wp, hp = terms(t)
    s, u = wp/w, h/w
    d = hp/w-s*u
    pi = w/w.sum()
    step = 2*np.pi*17/n
    shifted = np.roll(h, -17)/w
    lhs = pi@(shifted**2)
    rhs = pi@((u**2)*w/np.roll(w, 17))
    assert abs(lhs-rhs) < 1e-11
    for shift in [-0.7, -0.2, 0.12, 0.42]:
        assert log(pi@np.exp(shift*s)) <= 3*beta*shift**2
    radius = .4/((beta*k)**.5*log(2*k))
    derivative = np.zeros_like(h, dtype=complex)
    for r in radius*np.exp(2j*np.pi*np.arange(32)/32):
        derivative += terms(t+r)[1]/(32*r*w)
    err = np.max(abs(derivative-s*u-d))
    assert err < 1e-10
    print("angular shift and Cauchy errors below 1e-10")


def one_mode(m, e, wait):
    r = exp(-e/m)
    sigma2 = -expm1(-2*e/m)
    q = r/sigma2
    amp, freq = 1.0, 1.0
    # Iterate the actual Gaussian conditional map on a sine.
    def norm2():
        return -.5*amp**2*expm1(-2*freq**2)
    def update():
        nonlocal amp, freq
        amp *= exp(-.5*sigma2*freq**2)
        freq *= r
    for _ in range(wait):
        update()
    initial = norm2()
    costs = 0.
    for _ in range(m):
        update()
        costs += .5*amp**2*freq**2*(1+exp(-2*freq**2))/q
    final = norm2()
    for j, value in ((wait, initial), (wait+m, final)):
        expected = exp(-1)*sinh(exp(-2*j*e/m))
        assert abs(value/expected-1) < 1e-9
    assert r/cosh(1)-1e-8 <= costs/(initial-final) <= r+1e-8
    return np.array([initial, final, costs])


def check():
    print("m   slow energy    early ratio     late ratio    late derivative")
    for m in (256, 1024, 4096):
        for e in (2., 1/m):
            result = []
            for wait in (0, 75*m):
                initial, final, cost = one_mode(m, 1., wait) + 2.**(-140)*one_mode(m, e, wait)
                result.append((final/initial, cost/initial))
            ratio, deriv = result[1]
            print(f"{m:4d} {e:13.9f}  {result[0][0]:13.9f} {ratio:13.9f}  {deriv:13.9f}")
            assert result[0][0] < .14
            if e == 2.:
                assert ratio < .14 and deriv > .5
            else:
                assert ratio > .98 and deriv < .02


if __name__ == "__main__":
    angular()
    check()
