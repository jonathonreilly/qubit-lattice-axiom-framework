"""Finite deterministic controls for RO44. No Wilson-law observations."""
import itertools
import numpy as np


def mul(p, q):
    u, v = p[1:], q[1:]
    return np.r_[p[0]*q[0]-u@v, p[0]*v+q[0]*u+np.cross(u, v)]


def unit(q):
    return np.asarray(q)/np.linalg.norm(q)


def rot(x, tau):
    r = np.linalg.norm(x)
    return np.r_[np.cos(tau*r), np.sin(tau*r)*x/r]


def adj(y, a):
    return mul(mul(y, np.r_[0., a]), y*[1, -1, -1, -1])[1:]


def cost():
    tau, lam = .18, 7.
    u, v = np.array([.3, -.5, .7]), np.array([.6, -.4, -.2])
    p, y = unit([6, 1, -2, 1]), unit([3, 1, 1, 2])
    z = adj(y, v)
    direct = lam**2*sum(
        p[0]-mul(mul(rot(u, s), p), rot(z, -s))[0]
        for s in (tau, -tau))/tau**2
    qi, qj = rot(u, tau), rot(v, tau)
    a, b = qi[1:]/tau, adj(y, qj[1:]/tau)
    d, f = lam*(a-b), lam*p[1:]
    base = (d@d+lam**2*((qi[0]-qj[0])/tau)**2)*p[0]
    cross = 2*d@np.cross(f, a)
    assert abs(direct-(base-cross)) < 1.e-10
    assert abs(direct-(base+cross)) > 1.
    print("Symmetric quaternion cost and reversed-sign rejection passed")


def hodge(r=4):
    pts = list(itertools.product(range(r), repeat=3))
    edges = [(i, j) for i, v in enumerate(pts) for j, w in enumerate(pts)
             if all(a <= b for a, b in zip(v, w)) and sum(w) == sum(v)+1]
    d = np.array([np.eye(len(pts))[i]-np.eye(len(pts))[j] for i, j in edges])
    inside = [i for i, v in enumerate(pts) if min(v) > 0 and max(v) < r-1]
    g = d@np.linalg.pinv(d)
    g0 = d[:, inside]@np.linalg.pinv(d[:, inside])
    t = np.eye(len(edges))-g
    assert np.linalg.norm(t@d)+np.linalg.norm(g0@t) < 1.e-10
    assert abs(np.trace(t)-(len(edges)-r**3+1)) < 1.e-9
    assert abs(np.trace(g-g0)-(r**3-1-(r-2)**3)) < 1.e-9
    u, v = np.sin(np.arange(len(edges))), np.cos(np.arange(len(edges)))
    f = v-u+d@np.sin(np.arange(len(pts)))
    assert np.linalg.norm(t@(u+f)-t@v) < 1.e-10
    assert np.linalg.norm(t@(u-f)-t@v) > 1.
    print("Free cube transverse and boundary ranks", round(np.trace(t)),
          round(np.trace(g-g0)))


def layers():
    x = 2*np.pi*np.arange(2048)/2048
    for q in (.01, .1, 1., 6., 12.):
        m = np.mean(np.cos(x)/(q+2-2*np.cos(x)))
        exact = .5*((q+2)/np.sqrt(q*(q+4))-1)
        assert abs(m-exact) < 1.e-11 and m >= 1./196
    print("Adjacent-layer multiplier controls passed")


if __name__ == "__main__":
    cost()
    hodge()
    layers()
