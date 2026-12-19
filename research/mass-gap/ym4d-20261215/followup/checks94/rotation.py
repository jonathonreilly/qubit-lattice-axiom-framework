"""Twisted differences, ordered quaternion products and a chart Jacobian."""
import numpy as np

rng = np.random.default_rng(190094)


def exp(v):
    r = np.linalg.norm(v)
    return np.r_[np.cos(r), v*np.sinc(r/np.pi)]


def log(q):
    r = np.linalg.norm(q[1:])
    return q[1:] * (np.arctan2(r, q[0])/r if r else 1.)


def inv(q):
    return q*[1, -1, -1, -1]


def mul(x, y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:] + y[0]*x[1:] + np.cross(x[1:], y[1:])]


H = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])


def shift(a, i, sign, twist=True):
    b = np.roll(a, -sign, axis=i)
    if i == 3 and twist:
        j = -1 if sign == 1 else 0
        b[:, :, :, j] = b[:, :, :, j] @ (H.T if sign == 1 else H)
    return b


def lazy(u, twist):
    return .5*u + sum(shift(u, i, k, twist) for i in range(4)
                      for k in (-1, 1))/16


def check_twist():
    boundary = np.zeros((6, 5, 5, 4, 4, 3))
    boundary[1:4, 1, 2, 0, 0, 0] = 1
    boundary[1:4, 3, 2, 0, 0, 0] = -1
    boundary[1, 1:3, 2, 0, 1, 0] = -1
    boundary[4, 1:3, 2, 0, 1, 0] = 1
    lift = np.concatenate([boundary @ np.linalg.matrix_power(H.T, i)
                           for i in range(4)], axis=3)
    u = np.zeros_like(boundary)
    v = boundary.copy()
    for _ in range(37):
        u += v/16
        v = lazy(v, True)
        lift = lazy(lift, False)
    lap = np.zeros_like(u)
    for i in range(4):
        for j in range(i):
            a, b = u[..., i, :], u[..., j, :]
            face = shift(a, j, 1)-a-shift(b, i, 1)+b
            lap[..., i, :] += shift(face, j, -1)-face
            lap[..., j, :] -= shift(face, i, -1)-face
    assert abs(v-lift[:, :, :, :4]).max() < 2e-14
    assert abs(lap-boundary+v).max() < 2e-14
    assert np.sum(u*lap) <= np.sum(u*boundary) + 1e-14

    h = exp(np.array([0, 0, np.pi/4]))
    err, bad = [], []
    for _ in range(10):
        a, b, c, d = rng.normal(size=(4, 3))

        def product(t):
            x = mul(exp(t*a), h)
            y = mul(exp(t*c), h)
            return mul(mul(x, exp(t*b)), inv(mul(exp(t*d), y)))

        diff = (product(1e-6)-product(-1e-6))[1:] / 2e-6
        err.append(np.linalg.norm(diff-(a+H@b-c-d)))
        bad.append(np.linalg.norm(diff-(a+H.T@b-c-d)))
    assert max(err) < 2e-9 and max(bad) > 1
    print("four-sheet cover and cochain residual within 2e-14")
    print("ordered derivative within 2e-9, reversed wrap error", f"{max(bad):.6f}")


def check_chart():
    # Tree 0->1, 0->2, 1->3. The fourth edge 2->3 closes a square.
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    gradient = np.array([np.eye(4)[j]-np.eye(4)[i] for i, j in edges])[:, 1:]
    proj = np.eye(4) - gradient @ np.linalg.pinv(gradient)
    base = rng.normal(size=3)
    eta = rng.normal(size=(4, 3))

    def chart(v, lam):
        inc = [exp(x/lam) for x in v.reshape(4, 3)]
        trees = [exp(np.zeros(3)), inc[0], inc[1], mul(inc[0], inc[2])]
        other = mul(mul(trees[2], mul(inc[3], exp(base/lam))), inv(trees[3]))
        coords = lam*np.array([log(g) for g in trees[1:]+[other]])
        delta = np.zeros((4, 3))
        delta[3] = coords[3]-base
        b = delta + gradient @ coords[:3]
        assert abs(proj@b-proj@delta).max() < 2e-13
        return b.ravel(), coords

    lam, step = 7., 1e-5
    jac = np.array([(chart(eta.ravel()+step*z, lam)[0]
                     - chart(eta.ravel()-step*z, lam)[0])/(2*step) for z in np.eye(12)])
    out = chart(eta, lam)[1]
    def haar(a):
        return np.sinc(np.linalg.norm(a, axis=1)/(lam*np.pi)).prod()**2
    det = abs(np.linalg.det(jac))
    assert abs(det - haar(eta)/haar(out)) < 1e-8 and abs(det-1) > 1e-4
    # For opposite simultaneous inputs the order-one energy corrections cancel.
    def energy(scale):
        pairs = []
        for v in (eta, -eta):
            q = [exp(a/scale) for a in v]
            p = [q[0], q[1], mul(q[0], q[2])]
            a, b, c = [scale*log(g) for g in p]
            x = base if v is eta else -base
            xp = scale*log(mul(mul(p[1], mul(q[-1], exp(x/scale))), inv(p[2])))
            arr = np.array([a, b, c-a, xp-x+c-b])
            pairs.append((arr**2-v**2).sum())
        return np.mean(pairs)
    ratio = energy(300)/energy(600)
    assert 3.99 < ratio < 4.01
    print("Jacobian within 1e-8, ignoring sine factors costs", f"{abs(det-1):.6f}")
    print("sign averaged energy ratio at scales 300 and 600", f"{ratio:.6f}")


if __name__ == '__main__':
    check_twist()
    check_chart()
