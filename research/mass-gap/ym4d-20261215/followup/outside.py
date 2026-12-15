"""Deterministic finite controls for the wedge kernel. No Wilson estimates."""
from math import pi, exp, sqrt, acosh
import numpy as np
from scipy.linalg import eigh

def value(s, radius, spacing):
    n = int(np.ceil(2 * radius / spacing))
    dx = 2 * radius / n
    y = dx * (np.arange(n) + .5) - radius
    # Scale by exp(s), then restore the Boltzmann factor after diagonalization.
    a = np.exp(-.5 * s * (np.cosh(y) - 1.))
    mat = (dx / (2*pi)) * np.outer(a, a) / np.cosh(.5 * (y[:, None] - y[None,:]))
    return exp(-s) * eigh(mat, eigvals_only=True, subset_by_index=(n-1,n-1))[0]

def approx(s, step=.16):
    return value(s, acosh(1 + 45 / s), step / max(1., sqrt(s)))

def checks():
    # A finite real subspace in C^2. Its imaginary-pairing matrix has
    # nonzero least singular value only with a large enough witness set.
    u = np.array([[1, 3j/5], [0, 4/5]], dtype=complex)
    assert np.allclose((u.conj().T @ u).real, np.eye(2))
    c = (u.conj().T @ u).imag
    wr = np.vstack([(1j*u).real, (1j*u).imag])
    x = np.vstack([u.real, u.imag])
    rho2 = np.linalg.norm((np.eye(4)-wr@wr.T)@x, 2)**2
    assert np.isclose(rho2, 16/25)
    assert np.isclose(np.linalg.eigvalsh(c@c.T)[0], 1.-rho2)
    assert np.linalg.eigvalsh(c[:,:1]@c[:,:1].T)[0] == 0.
    grid = [exp(-j) for j in (16, 8, 4, 2)] + [.25, .5, 1, 3, 10, 30, 100]
    last = 1.
    print('      s              F(s)      scaled large-s')
    for s in grid:
        x = approx(s)
        y = approx(s, .1)
        assert abs(x-y) < 2e-9 * x
        assert 0 < x < min(exp(-s), last)
        last = x
        print(f'{s:12.5g} {x:16.8g} {x*exp(s)*sqrt(2*pi*s):16.8g}')
    assert abs(last * exp(100) * sqrt(200*pi)-1) < .01

    # At zero mass any finite grid suggests a strict inequality. Its margin
    # vanishes when support is enlarged. The factor two error fails the norm bound.
    vals = [value(0, r, .2) for r in (3,6,12,24,48)]
    assert all(0 < x < y < 1 for x,y in zip(vals,vals[1:]))
    assert vals[-1] > .99 and 2 * vals[1] > 1
    print('zero mass, increasing rapidity windows', [round(float(x),8) for x in vals])

    # Discarding the boost penalty instead gives exp(-s), refuted by the grid.
    assert approx(1.) < .7*exp(-1.)
    asym = [(1-approx(exp(-r),.2))*r*r for r in (16,32,64,96)]
    print('log² small-s coefficient', [round(float(x),5) for x in asym], 'target', pi**4/8)
    assert all(x < y < pi**4/8 for x,y in zip(asym,asym[1:]))
    assert abs(asym[-1]/(pi**4/8)-1)<.1

if __name__ == '__main__':
    checks()
