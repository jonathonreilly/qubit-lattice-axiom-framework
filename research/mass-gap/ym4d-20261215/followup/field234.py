"""CF234. Finite tests with NumPy. Run with Python 3."""
from math import pi
import numpy as np

q, w = np.polynomial.legendre.leggauss(150)
t = (q+1)*pi/2
x, s = np.cos(t), np.sin(t)
u = 1+.3*x-.1*x*x
du = -s*(.3-.2*x)


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=1e-10, atol=1e-11)


for k in (.25, 3., 18., 80.):
    # Ground state transform in the conditional Haar integral.
    tilt = np.exp(k*(x-1))
    y = np.sqrt(tilt)*u
    dy = np.sqrt(tilt)*(du-k*s*u/2)
    lhs = w@(s*s*tilt*du**2)
    rhs = w@(s*s*(dy**2 + (.25*k*k*s*s-1.5*k*x)*y**2))
    close(lhs, rhs)
    assert abs(lhs-w@(s*s*dy**2)) > 1e-4
    close(w@((x*y+s*dy)**2), w@(s*s*(y**2+dy**2)))


def cross(a):
    return np.cross(a,np.eye(3)).T


def adj(a):
    return np.eye(3)+2*cross(a)@(cross(a)+np.sqrt(1-a@a)*np.eye(3))


rng = np.random.default_rng(234)
for _ in range(64):
    pair = rng.normal(size=(3,2))
    pair /= 1+np.linalg.norm(pair)
    gram = sum((adj(z)-np.eye(3)).T@(adj(z)-np.eye(3)) for z in pair.T)
    val = np.linalg.svd(pair,compute_uv=False)[-1]
    close(np.linalg.eigvalsh(gram)[0],4*val**2)
    a,b = pair.T
    assert np.linalg.norm(np.cross(a,b))/max(np.linalg.norm(a),np.linalg.norm(b)) <= np.sqrt(2)*val+1e-12
a = np.array([.8,0.,0.])
close((adj(a)-np.eye(3))@a, np.zeros(3))
print("CF234: conjugation, radial identity, adjoint pair and parallel control passed")
