"""BI198 finite tests. Python 3 and NumPy. No continuum numerics."""
import numpy as np


def sandwich():
    # Two slow nonconstant directions, many fast ones and a null direction.
    pi0 = np.array([.13, .32, .55])
    v = np.sqrt(pi0)
    q = np.outer(v, v)
    T = q + .987*(np.eye(3)-q)
    pp = np.array([.76, .24])
    F = np.outer(np.sqrt(pp), np.sqrt(pp))
    fast = F + .35*(np.eye(2)-F)
    T = np.kron(np.kron(T, fast), np.ones((2, 2))/2)
    psi = np.kron(np.kron(v, np.sqrt(pp)), np.ones(2)/np.sqrt(2))
    assert np.max(abs(T@psi-psi)) < 1.e-13 and np.min(T) > 0
    eig, Q = np.linalg.eigh(T)
    A, eta = 3, .05
    band = eig**A >= 1-eta
    assert sum(band) == 3 and min(eig) < 1e-13
    U, ev = Q[:, band], eig[band]
    def inv(k):
        return (U * ev**(-k)) @ U.T
    def advance(k):
        return np.linalg.matrix_power(T, k)
    P = U@U.T
    k1, k2, d = 67, 80, 5
    g = np.linspace(-1, 1, len(psi))
    g -= (psi**2)@g
    B = advance(2) @ np.diag(g) @ advance(d-2)
    larger = advance(k1) @ B @ advance(k2)
    assert np.linalg.norm(inv(k1)@larger@inv(k2)-P@B@P) < 1e-11
    assert np.linalg.norm(P@larger@P-P@B@P) > .1
    assert np.linalg.norm(inv(k1), 2) <= (1-eta)**(-k1/A)
    # Original-width displacement with a mark after two steps.
    v0 = U[:, 0]
    event = (g > .5).astype(float)
    x = ((v0**2)/psi) @ advance(2) @ (event*psi)
    cost = (advance(2)@v0) @ (event*(advance(d-2)@v0))
    assert x > 0 and abs(x-cost) <= np.sqrt(x*2*np.ceil(d/A)*eta)
    assert abs(psi@B@psi) < 1e-13


def rates():
    for p in (2, 3, 6, np.inf):
        alpha = 2-2/p
        for eta in (.02, .005, .001):
            assert np.isclose(np.sqrt(eta)*eta**(.5-1/p), eta**(alpha/2))
            assert np.isclose(eta*eta**(-1/p), eta**(alpha/2))
        # Integrate against a probability with cumulative mass u**alpha.
        y = 1.
        for n in range(1, 150):
            y *= n/(n+alpha)
            assert y <= 2/(1+n)**alpha
    # A coherent normalized sum can survive despite vanishing individual projections.
    for n in (8, 128, 2048):
        v = np.full(n, n**(-.5))
        assert np.max(abs(v)) < 2/np.sqrt(n)
        assert abs(v@v-1) < 1e-12 and np.sum(abs(v)) > .99*np.sqrt(n)


if __name__ == "__main__":
    sandwich()
    rates()
    print("BI198 inverse, displacement, band integral and coherence controls passed")
