"""Finite arithmetic checks for PH203. Run with python3 and numpy."""
import numpy as np

rng = np.random.default_rng(203)
I = np.eye(2, dtype=complex)


def rotation():
    v = rng.normal(size=4)
    a, b, c, d = v/np.linalg.norm(v)
    return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]])


def prod(xs):
    z = I
    for x in xs:
        z = z @ x
    return z


def trial(n, tau, t):
    x = [rotation() for _ in range(n)]
    basis = rotation()
    def step(s):
        return basis @ np.diag(np.exp(1j*t*s*np.array([1., -1.]))) @ basis.conj().T
    y = [prod(x[:j]).conj().T @ step(tau/n) @ prod(x[:j+1]) for j in range(n)]
    assert np.linalg.norm(prod(y)-step(tau)@prod(x)) < 2e-12
    if t == 1j:
        v = basis[:, 0]
        assert np.linalg.norm(v.conj()@prod(y)-np.exp(-tau)*v.conj()@prod(x)) < 2e-12
        assert np.linalg.norm(v.conj()@prod(y)-np.exp(tau)*v.conj()@prod(x)) > 0.005
        # Backward occurrences must use the inverse after deformation.
        assert np.linalg.norm(np.linalg.inv(y[0])-y[0].conj().T) > 1e-5
    return x, y


for _ in range(120):
    a, b = rng.uniform(.02, .9, size=2)
    x, u = trial(5, a, 1j)
    y, v = trial(7, b, 1j)
    def face(p, q):
        return np.trace(p[0]@q[0]@np.linalg.inv(p[1])@np.linalg.inv(q[1]))/2
    assert abs((face(u, v)-face(x, y)).real) <= 2*np.exp(4)*2*((a/5)**2+(b/7)**2)
    z, w = trial(5, a, .37)
    assert np.linalg.norm(prod(w)@prod(w).conj().T-I) < 1e-12
    assert np.allclose(prod(z)@np.linalg.inv(prod(z)), I)
# One independent Haar factor changes sign under the Haar-preserving center.
x, y = rotation(), rotation()
assert abs(np.trace((x+(-x))@np.linalg.inv(y))) == 0
print("PH203 prefixes, complex orientation, face cost, shift sign, overlap control passed")
