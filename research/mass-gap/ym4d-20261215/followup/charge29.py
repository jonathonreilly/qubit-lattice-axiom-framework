"""CH29 finite author-side controls. No continuum or independent proof check."""
from itertools import combinations, product
from math import log, pi, sqrt
import numpy as np

rng = np.random.default_rng(292901)
pairs = list(combinations(range(3), 2))
signs = np.array(list(product((-1., 1.), repeat=3)))


def units(shape):
    x = rng.normal(size=(*shape, 4))
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def multiply(x, y):
    a, b, u, v = x[..., :1], y[..., :1], x[..., 1:], y[..., 1:]
    return np.concatenate((a*b - (u*v).sum(axis=-1, keepdims=True),
                           a*v + b*u + np.cross(u, v)), axis=-1)


def frame(q):
    a, v = q[..., 0], q[..., 1:]
    dot = np.stack([(v[..., i, :]*v[..., j, :]).sum(axis=-1)
                    for i, j in pairs], axis=-1)
    return np.concatenate((a, 2*dot/sqrt(3), np.linalg.det(v)[..., None]), axis=-1)


def orientations():
    q = units((80, 3))
    q[0] = np.eye(4)[1:]  # Three orthogonal pure quaternions.
    q[1, :, 2:] = 0
    q[1] /= np.linalg.norm(q[1], axis=1, keepdims=True)
    total = np.zeros(len(q))
    for s in signs:
        a = q.copy()
        a[:, :, 1:] *= s[None, :, None]
        for r in (1, 2, 3):
            for I in combinations(range(3), r):
                y = np.tile([1., 0., 0., 0.], (len(q), 1))
                for i in I:
                    y = multiply(y, a[:, i])
                total += y[:, 0]**2/8
    x, v = q[:, :, 0]**2, q[:, :, 1:]
    c = [(np.cross(v[:, i], v[:, j])**2).sum(axis=1) for i, j in pairs]
    pred = 3 + 4*x.prod(axis=1) + np.linalg.det(v)**2
    pred -= sum((1+x[:, 3-i-j])*t for (i, j), t in zip(pairs, c))
    assert np.max(abs(pred-total)) < 1e-12
    assert np.all(total >= 3-2*sum(c)-1e-12)
    assert total[0] < 1.01 and total[1] >= 3-1e-12  # Removing the error fails.
    print("CH29.7 direct word enumeration and noncommuting control passed")


def derivatives():
    # Short chains test the local identity independently of the ambient n>=5.
    # Zero leaves a link unchanged, labels 1..4 insert a coordinate direction.
    idx = np.array(list(product(range(5), repeat=6)))
    degree = (idx != 0).sum(axis=1)
    for beta in (3., 23.):
        x = units((6,))
        y = np.stack([np.vstack([x[i], np.eye(4)])[idx[:, i]]
                      for i in range(6)], axis=1)
        hol = multiply(y[:, ::2], y[:, 1::2])
        vals = frame(hol)
        vals[idx[:, :].sum(axis=1) == 0] = 0
        # A derivative of a mark missing any differentiated chain vanishes.
        for j, I in enumerate([(0,), (1,), (2,), *pairs, (0, 1, 2)]):
            outside = [i for i in range(6) if i//2 not in I]
            vals[(idx[:, outside] != 0).any(axis=1), j] = 0
        measured = np.sum((vals**2).sum(axis=1)*beta**(-degree))
        v = hol[0, :, 1:]
        b = np.sum(v**2)
        c = sum(np.sum(np.cross(v[i], v[j])**2) for i, j in pairs)
        w = ((1+4/beta)**2-1)/4
        pred = 3*w + (4/3)*(2*w*b+9*w**2) + w*c + 2*w**2*b + 6*w**3
        assert np.isclose(measured, pred, rtol=1e-12, atol=1e-12)
        assert measured <= 2*(7*w+9*w**2+3*w**3)
        assert abs(measured-(pred-6*w**3)) > 1e-4
    print("CH29.2 all six-link derivative insertions and cubic-term control passed")


def charged_form():
    # Exact eight-flip orbits of a finite cloud with a positive invariant kernel.
    base = units((1, 3)) + .08*rng.normal(size=(9, 3, 4))
    base /= np.linalg.norm(base, axis=-1, keepdims=True)
    cloud = (base[:, None]*signs[None, :, :, None]).reshape(-1, 3, 4)
    F = frame(cloud)
    U = F/np.linalg.norm(F, axis=1, keepdims=True)
    assert np.linalg.norm(F, axis=1).min() >= 1
    beta = 75.
    raw = cloud.reshape(len(F), -1)
    M = np.repeat(rng.uniform(.9, 1., len(base)), 8)
    T = np.exp(beta*(raw@raw.T-3))*np.outer(M, M)
    R = T/np.linalg.eigvalsh(T)[-1]
    L = np.eye(len(F))-R
    P = np.kron(np.eye(len(base)), np.ones((8, 1))/sqrt(8))
    J = U.sum(axis=1)[:, None]*P
    assert np.allclose(J.T@J, np.eye(len(base))) and np.allclose(P.T@J, 0)
    w = 1/beta
    assert np.linalg.eigvalsh(J.T@L@J-P.T@L@P)[-1] <= 7*w+9*w*w+3*w**3
    f = P@(rng.normal(size=len(base))+1j*rng.normal(size=len(base)))
    Z = U.sum(axis=1)*f
    excess = np.vdot(Z, L@Z).real-np.vdot(f, L@f).real
    exact = .5*np.sum(R*np.outer(f.conj(), f).real*
                      ((U[:, None]-U[None])**2).sum(axis=2))
    assert abs(excess-exact) < 1e-11
    bad = F.sum(axis=1)[:, None]*P
    assert np.linalg.norm(bad.T@bad-np.eye(len(base))) > .1
    print("CH29.1 signed complex form, isometry and unnormalized control passed")


def commutators():
    n = 5
    # Compute faces and all three winding loops on an actual periodic field.
    special = np.zeros((n, n, n, 3, 4))
    special[..., 0] = 1.
    for i in (0, 1):
        special[..., i, 0] = np.cos(.005)
        special[..., i, i+1] = np.sin(.005)
    for links in (units((n, n, n, 3)), special):
        loops = []
        for i in range(3):
            f = links[..., i, :]
            w = f.copy()
            for t in range(1, n):
                w = multiply(w, np.roll(f, -t, axis=i))
            loops.append(w)
        V, lhs = 0., 0.
        for i, j in pairs:
            a, b = links[..., i, :], links[..., j, :]
            path1 = multiply(a, np.roll(b, -1, axis=i))
            path2 = multiply(b, np.roll(a, -1, axis=j))
            V += .5*np.sum((path1-path2)**2)
            x, y = loops[i], loops[j]
            lhs += .5*np.sum((multiply(x, y)-multiply(y, x))**2)/n**3
        assert lhs <= n*V*(1+1e-10)
        if links is special:
            assert lhs > .999*n*V and lhs > (n-1)*V
    print("CH29.5 periodic lattice and near-sharp noncommuting field passed")


def tube_cost():
    # Independent quadrature of the one-link radial density on a finite interval.
    u, a = np.polynomial.legendre.leggauss(120)
    for beta in (1., 16., 128.):
        rho = .5/sqrt(beta)
        t = (u+1)*rho/2
        ball = np.sum(a*t*t*np.sqrt(1-t*t/4))*rho/pi
        theta = (u+1)*pi/2
        k = np.sum(a*np.sin(theta)**2*np.exp(-beta*(1-np.cos(theta))))
        assert k <= sqrt(2/pi)*beta**(-1.5)*(1+1e-11)
        assert ball >= sqrt(3)*rho**3/(3*pi)
    C = 7.5+3*log(8*sqrt(6*pi))
    assert -25+4.5*log(2) <= -C-log(2)
    assert -8**2/4+4.5*log(2) > -C-log(2)  # Too little separation for this test.
    X = np.array([[np.prod(s[list(I)]) for s in signs]
                  for r in range(4) for I in combinations(range(3), r)])
    assert np.array_equal(X@X.T, 8*np.eye(8))
    print("CH29.3 and §4 Haar bounds, Schur tail and eight flat characters passed")


if __name__ == "__main__":
    orientations()
    derivatives()
    charged_form()
    commutators()
    tube_cost()
