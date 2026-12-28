"""Finite tests of the signed response. Python 3 and NumPy, no sampling."""
from itertools import combinations
import numpy as np


def adj(a):
    return a.conj().T


def same(a, b):
    np.testing.assert_allclose(a, b, atol=4e-11, rtol=4e-11)


def mul(a, b):
    # Hamilton product extended complex linearly, with the scalar first.
    r, x = a[:, :1], a[:, 1:]
    s, y = b[:, :1], b[:, 1:]
    return np.hstack([r*s-(x*y).sum(axis=1, keepdims=True),
                      r*y+s*x+np.cross(x, y)])


def product(a, b):
    # Truncated multiplication in x,t retaining x^1 and t^2.
    c = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items():
            if i+k < 2 and j+l < 3:
                c[i+k, j+l] = c.get((i+k, j+l), 0) + mul(u, v)
    return c


def link(z, y, m, reverse, wrong):
    # Columns are variations of the base, m is the covariant derivative.
    # U(x,t) = exp(t(z+x*l)) (1+x*y) to the retained orders.
    Y = np.column_stack([np.zeros(12), y.T])
    Z = np.tile(np.r_[0., z], (12, 1))
    I = np.tile(np.r_[1., np.zeros(3)], (12, 1))
    L = np.column_stack([np.zeros(12), m.T])
    if not wrong:
        L[:, 1:] -= mul(Z, Y)[:, 1:]
    a = {(0, 0): I, (1, 0): Y, (0, 1): Z, (1, 1): L+mul(Z, Y),
         (0, 2): mul(Z, Z)/2,
         (1, 2): (mul(Z, L)+mul(L, Z)+mul(mul(Z, Z), Y))/2}
    if reverse:
        for v in a.values():
            v[:, 1:] *= -1
    return a


def jets(k, z, y, m, wrong=False):
    e = np.exp(1j*k)
    out = [[], [], []]
    for i, j in combinations(range(4), 2):
        dirs = [(i, 1, False), (j, e[i], False), (i, e[j], True),
                (j, 1, True)]
        f = {}
        for mu, phase, reverse in dirs:
            s = slice(3*mu, 3*mu+3)
            u = link(z[mu], phase*y[s], phase*m[s], reverse, wrong)
            f = product(f, u) if f else u
        for a in range(3):
            out[a].append(f[1, a].T * (2 if a == 2 else 1))
    return tuple(np.vstack(v) for v in out)


def test(k):
    z = np.zeros((4, 3))
    z[0] = [2, 3, -6]
    z /= np.linalg.norm(z)
    # Recover the horizontal solution from the actual curl and the
    # variation at parallel velocities, without prescribing the symbol M.
    identity = np.eye(12, dtype=complex)
    T, W, _ = jets(k, z, identity, np.zeros_like(identity))
    B = adj(T)@T
    d = np.trace(B).real/9
    H = B/d
    same(H@H, H)
    J = adj(W)@T+adj(T)@W
    MH = -(identity-H/2)@J@H/d
    same(B@MH+MH@B, -J@H)
    T2, D, Z = jets(k, z, H, MH)
    same(T, T2)
    same(D, W@H+T@MH)
    u = abs(1-np.exp(1j*k[0]))**2
    s2 = 4*np.sin(k[0])**2
    same(np.vdot(D, D).real, 2*(d+8-2*s2/d))
    same(np.vdot(T, Z).real, -4*(d+4+u+2*s2/d))
    # Compare actual polynomial tests and intentionally broken versions.
    for n in [1, 4, 13]:
        p = sum(np.linalg.matrix_power(identity-B/32, i)
                for i in range(n))/32
        r = 1-(1-d/32)**n
        same(np.trace(p@adj(T)@Z).real, r*np.vdot(T, Z).real/d)
        dual = D@p
        same(2*np.vdot(D, dual).real-np.vdot(dual, dual@B).real,
             (2*r-r*r)*np.vdot(D, D).real/d)
    _, bad_d, bad_z = jets(k, z, H, MH, wrong=True)
    assert abs(np.vdot(D, D)-np.vdot(bad_d, bad_d)) > 1e-3
    assert abs(np.vdot(T, Z-bad_z).real) > 1e-3
    _, _, raw_z = jets(k, z, H, np.zeros_like(MH))
    assert abs(np.vdot(T, Z-raw_z).real) > 1e-3


if __name__ == '__main__':
    for k in [[.3, .5, -.8, .9], [1.3, -.6, -2.5, 2.3],
              [2.4, .1, -.7, .03], [.09, .11, .04, -.2]]:
        test(np.array(k))
    print('Plaquette jets, signed traces and polynomial tests agree. '
          'Missing connection and missing velocity response detected.')
