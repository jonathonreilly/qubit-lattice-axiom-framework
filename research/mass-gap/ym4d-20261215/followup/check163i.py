"""Local algebra controls for DG, LC, MI and RT. No large-volume inference."""
import os
import resource
from fractions import Fraction as Q
from itertools import combinations
from math import factorial

assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
            "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[key] == "1"
import numpy as np


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss  # bytes on Darwin
    assert peak < 1_800_000_000
    return peak


def mul(a, b):
    u, v = a[..., 1:], b[..., 1:]
    s, t = a[..., :1], b[..., :1]
    return np.concatenate((s*t - (u*v).sum(-1, keepdims=True),
                           s*v + t*u + np.cross(u, v)), axis=-1)


def inv(a):
    return a * [1., -1., -1., -1.]


def exp(v):
    r = np.linalg.norm(v, axis=-1, keepdims=True)
    return np.concatenate((np.cos(r), v*np.sinc(r/np.pi)), axis=-1)


def rotate(q, v):
    a, u = q[..., :1], q[..., 1:]
    return v + 2*np.cross(u, a*v + np.cross(u, v))


def helmert(n):
    h = np.zeros((n, n-1))
    for j in range(1, n):
        h[:j, j-1] = 1
        h[j, j-1] = -j
    return h / np.linalg.norm(h, axis=0)


def logabs(a):
    values = np.linalg.svd(a, compute_uv=False)
    assert np.min(values) > 1e-6, np.min(values)
    return np.log(values).sum()


def coordinates():
    # Two sites per axis for small dense differential tests only.
    rng = np.random.default_rng(163)
    n = 16
    step = np.arange(n)[:, None] ^ (1 << np.arange(4))
    h = helmert(n)
    hv, hl = np.kron(h, np.eye(3)), np.kron(h, np.eye(12))
    const = np.kron(np.ones((n, 1))/np.sqrt(n), np.eye(12))
    q = exp(rng.standard_normal((4, 3))*.09)
    z = (hl @ rng.standard_normal(hl.shape[1])).reshape(n, 4, 3)*.04
    phi = hv.T.reshape(-1, n, 3)
    dphi = rotate(q, phi[:, step]) - phi[:, :, None, :]
    d = dphi.reshape(len(phi), -1).T
    assert np.linalg.norm(const.T @ d) < 1e-13
    pinned = phi - phi[:, :1]
    u = np.broadcast_to(q, (n, 4, 4))

    def check(z0):
        base = mul(exp(z0), u)

        def forward(phi0, a, links, t):
            gauge = exp(t*phi0)
            moved = mul(exp(t*a/np.sqrt(n)), q)
            y = z0 + t*links
            placed = mul(mul(gauge[:, :, None], mul(exp(y), moved[:, None])),
                         inv(gauge[:, step]))
            # Compute D* independently by summing backward differences.
            back = sum(rotate(inv(moved[:, None, i]), y[:, step[:, i], i])
                       - y[:, :, i] for i in range(4))
            out = mul(placed, inv(base))[..., 1:].reshape(len(y), -1)
            return np.hstack([out, back.reshape(len(y), -1) @ hv])

        p = np.zeros((len(phi)+12+hl.shape[1], n, 3))
        p[:len(phi)] = pinned
        a = np.zeros((len(p), 4, 3))
        a[len(phi):len(phi)+12] = np.eye(12).reshape(-1, 4, 3)
        b = np.zeros((len(p), n, 4, 3))
        b[-hl.shape[1]:] = hl.T.reshape(-1, n, 4, 3)
        t = 1e-5
        jac = ((forward(p, a, b, t)-forward(p, a, b, -t))/(2*t)).T

        # Independent tangent calculation of each column, including pin and angles.
        v = np.cross(z0, b)
        tangent = b.copy()
        for j in range(1, 13):
            tangent += v * (2**j / factorial(j+1))
            v = np.cross(z0, v)
        top = (p[:, :, None] - rotate(base, p[:, step]) + tangent
               + rotate(exp(z0), a[:, None]/np.sqrt(n)))
        corr = -2*rotate(inv(q), np.cross(a[:, None]/np.sqrt(n), z0))
        bottom = b.reshape(len(b), -1) @ d + sum(
            corr[:, step[:, i], i] for i in range(4)).reshape(len(b), -1) @ hv
        expected = np.hstack([top.reshape(len(p), -1), bottom]).T
        err = np.max(np.abs(expected-jac))
        assert err < 3e-10
        return jac, err

    zero, e0 = check(z*0)
    moved, e1 = check(z)
    det_error = abs(logabs(zero)-logabs(d.T@d))
    frozen = moved.copy()
    frozen[-len(phi):, len(phi):len(phi)+12] = 0
    control = np.max(np.abs(moved-frozen))
    assert det_error < 1e-7 and control > .001
    print("DG shape, column errors, zero logdet error, frozen error",
          zero.shape, e0, e1, det_error, control)
    print("DG logdet shift, frozen logdet shift", logabs(moved)-logabs(zero),
          logabs(frozen)-logabs(zero))


def faces():
    rng = np.random.default_rng(251)
    side = 4
    n = side**4
    grid = np.arange(n).reshape([side]*4)
    step = np.array([np.roll(grid, -1, i).ravel() for i in range(4)])
    pairs = list(combinations(range(4), 2))
    b = rng.standard_normal((4, n, 3))
    weights = rng.random((6, n))

    def cost(t):
        u = exp(t*b)
        return sum((weights[l]*np.sum(
            (mul(u[i], u[j, step[i]]) - mul(u[j], u[i, step[j]]))**2, axis=-1)
                    ).sum()/2 for l, (i, j) in enumerate(pairs))

    def cubic(z, w):
        out = 0.
        for l, (i, j) in enumerate(pairs):
            a, b1 = z[i], z[j, step[i]]
            c, d = z[j], z[i, step[j]]
            out += np.sum(w[l, :, None]*(a+b1-c-d)
                          * (np.cross(a, b1)-np.cross(c, d)))
        return out

    def odd(t):
        return (cost(t)-cost(-t))/(2*t**3)

    h = .001
    analytic = cubic(b, weights)
    coeff_error = abs((4*odd(h/2)-odd(h))/3 - analytic)
    # Reflect at a vertex plane. A reversed link and a face containing it
    # both use the base one link below the reflected base.
    r = grid[(-np.arange(side)) % side].ravel()
    rev = np.roll(grid, 1, axis=0).ravel()[r]
    rb = b[:, r].copy()
    rb[0] = -b[0, rev]
    rw = np.array([weights[j, rev if 0 in pair else r]
                   for j, pair in enumerate(pairs)])
    reflected_error = abs(cubic(rb, rw)-analytic)
    wrong = abs(cubic(rb, weights[:, r])-analytic)
    assert coeff_error < 2e-7 and reflected_error < 1e-10 and wrong > 1
    print("LC cubic coefficient, errors, wrong face shift",
          analytic, coeff_error, reflected_error, wrong)


def covariance():
    # Exact Fourier blocks for both the two-path differential and divergence.
    # The source at zero and observation at one use different vertex frames.
    basis = np.eye(4)[1:]
    angles = np.array([[.65, .1, -.25], [-.1, .63, .4],
                       [.01, -.1, .68], [.17, -.26, .2]])
    pairs = list(combinations(range(4), 2))
    for m in (4, 8, 12, 16):
        q = exp(angles/m)
        rot = np.array([rotate(g, np.eye(3)).T for g in q])
        z = np.exp(2j*np.pi*np.arange(m)/m)
        z3 = np.stack(np.meshgrid(z, z, z, indexing="ij"), -1).reshape(-1, 3)
        c = np.zeros((12, 12), dtype=complex)
        scalar = 0j
        for t in z:
            wave = np.column_stack([np.full(len(z3), t), z3])
            wave = wave[np.any(wave != 1, axis=1)]
            div = (wave[:, :, None, None]*rot - np.eye(3)).reshape(-1, 12, 3)
            curl = np.zeros((len(wave), 24, 12), dtype=complex)
            for u, (i, j) in enumerate(pairs):
                for r, s, sign in ((i, j, 1), (j, i, -1)):
                    sl = slice(4*u, 4*u+4)
                    curl[:, sl, 3*r:3*r+3] += sign*mul(mul(basis, q[r]), q[s]).T
                    curl[:, sl, 3*s:3*s+3] += (
                        sign*wave[:, r, None, None]*mul(q[r], mul(basis, q[s])).T)
            adj = lambda x: x.swapaxes(-1, -2).conj()
            precision = adj(curl) @ curl + div @ adj(div)
            inverse = np.linalg.inv(precision)
            c += t*inverse.sum(0)
            scalar += t*(1/(np.abs(wave-1)**2).sum(axis=1)).sum()
            memory()
        assert np.max(np.abs(c.imag))/m**4 < 1e-10
        expected = np.eye(12)*scalar.real
        scale = np.kron(np.eye(4), rot[0])
        right = np.linalg.norm(scale@c.real-expected)/m**4
        wrong = np.linalg.norm(scale.T@c.real-expected)/m**4
        assert right < wrong/2
        print("LC side, scaled frame errors (right M^2, reversed M)",
              m, right*m**2, wrong*m)


def interpolation():
    # Exact arithmetic. The target is the value at zero, outside the
    # interior of all the averaging blocks. Check also one degree too many.
    for size in (7, 31, 100):
        for order in range(1, 9):
            rows = [[sum(Q(i, size)**r for i in range(j*size, (j+1)*size))
                     / size for j in range(order)] + [Q(int(r == 0))]
                    for r in range(order+1)]
            for r in range(order):
                pivot = rows[r][r]
                rows[r] = [x/pivot for x in rows[r]]
                for t in range(order+1):
                    if t != r:
                        rows[t] = [x-rows[t][r]*y for x, y
                                   in zip(rows[t], rows[r])]
            assert rows[-1][-1] != 0
            weights = [row[-1] for row in rows[:-1]]
            for r in range(order):
                assert sum(w*sum(i**r for i in range(j*size, (j+1)*size))
                           for j, w in enumerate(weights))/size == int(r == 0)
    print("MI 24 rational block formulas through degree seven passed")


def entropy():
    # A global bit shared across a whole separating record. Uniform
    # marginals on every proper sublist do not bound its conditional cost.
    n = 10
    p = Q(1, 1000000)
    stay = Q(1, 64)
    transition = [[stay*int(i == j)+(1-stay)*prob
                   for j, prob in enumerate((1-p, p))] for i in range(2)]
    r = [row[1] for row in transition]
    ret = sum(transition[1][j]*r[j] for j in range(2))
    assert ret == stay**2+(1-stay**2)*p
    prior = [((1-p, p)[x.bit_count() % 2]) / 2**(n-1) for x in range(2**n)]
    post = [a*r[x.bit_count() % 2]**2/(p*ret) for x, a in enumerate(prior)]
    assert sum(post) == sum(prior) == 1
    for i in range(n):
        for x in range(2**n):
            y = x ^ (1 << i)
            assert post[x]+post[y] == prior[x]+prior[y] == Q(1, 2**(n-1))
    logz = np.log(np.array([float(z/a) for z, a in zip(post, prior)]))
    div = np.array(post, dtype=float) @ logz
    lower = np.log(float(ret/p))
    assert div >= lower > 5
    print("RT comparison outside Wilson, return, full entropy, lower",
          float(ret), div, lower)


if __name__ == "__main__":
    print("numpy", np.__version__)
    for test in (coordinates, faces, covariance, interpolation, entropy):
        test()
        memory()
    print("peak bytes", memory())
