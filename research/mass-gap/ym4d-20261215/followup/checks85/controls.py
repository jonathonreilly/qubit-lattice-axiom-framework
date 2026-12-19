"""Round 85 finite controls. Run under the lane numeric lock."""
import math
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    if os.environ.get(key) != "1":
        raise RuntimeError(f"set {key}=1 before running")
if os.getpriority(os.PRIO_PROCESS, 0) <= 0:
    raise RuntimeError("run at positive nice")
if not __debug__:
    raise RuntimeError("assertions required")

import numpy as np


def memory_check():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    assert peak < 2_000_000_000


def close(a, b, tol=1e-9):
    assert np.allclose(a, b, rtol=tol, atol=tol), (a, b)


def logdet(a):
    sign, value = np.linalg.slogdet(a)
    assert sign > 0
    return value


def divergence(a, b):
    return (np.trace(np.linalg.solve(b, a)) - len(a) + logdet(b) - logdet(a)) / 2


def root(a):
    w, v = np.linalg.eigh(a)
    assert w.min() > 0
    return (v * np.sqrt(w)) @ v.T


def circle(length, lam):
    diff = np.eye(length) - np.roll(np.eye(length), 1, axis=1)
    return np.linalg.inv(diff.T @ diff + lam * np.eye(length))


def conditional_row(cov, indices):
    sub = cov[np.ix_(indices, indices)]
    return cov[1, indices] @ np.linalg.inv(sub) @ np.eye(len(cov))[indices]


def tests(d, lam, h):
    eye = np.eye(4)
    full = circle(4*d, lam)
    short = circle(2*d, lam)[::d, ::d]
    u = full[::d, ::d]
    p = np.kron(np.eye(2), short)
    gu, gp = np.linalg.inv(u), np.linalg.inv(p)
    om = math.acosh(1 + lam/2)
    a = 2*math.sinh(om)/math.tanh(d*om)
    b = math.sinh(om)/math.sinh(d*om)
    cycle = np.roll(eye, 1, axis=1) + np.roll(eye, -1, axis=1)
    close(gu, a*eye - b*cycle)
    close(gp, a*eye - 2*b*eye[[1, 0, 3, 2]])
    close(divergence(u, p), -math.log(math.tanh(d*om)))
    z = 1/math.cosh(d*om)
    uh, ph = u + 2*h*eye, p + 2*h*eye
    ratios = [1 + i*z/(1 + 2*h*a*(1 + i*z)) for i in (-1, 1)]
    close(divergence(uh, ph), sum(r - 1 - math.log(r) for r in ratios)/2)
    delta = np.linalg.inv(ph) - np.linalg.inv(uh)
    force = np.trace(delta @ uh @ delta.T)
    close(force, a*z*z/(1+2*h*a)*sum((1+2*h*a*(1+i*z))**-2 for i in (-1, 1)))
    eps = 1e-5 * min(1, h)
    by_diff = (divergence(uh-2*eps*eye, ph-2*eps*eye)
               - divergence(uh+2*eps*eye, ph+2*eps*eye))/(2*eps)
    close(force, by_diff, 3e-7)
    # Direct prediction of the change of one incoming link, using all time sites.
    weights = conditional_row(full, [0, d]) - conditional_row(full, [0, 2*d])
    var = weights @ full @ weights
    ak = lambda k: math.sinh((k-1)*om)/math.sinh(k*om)
    w = ak(2*d) - ak(d)
    close(var, w)
    close(np.trace((gp-gu) @ u @ (gp-gu).T), 8*w)
    obs = full[::d, ::d][:3, :3].copy()
    precision = np.linalg.inv(obs)[0, 0]
    close(precision, lam+2-ak(d)-ak(2*d))
    obs[0, 0] += 2*h
    close(np.linalg.inv(obs)[0, 0], precision/(1+2*h*precision))
    cross = (weights @ full)[::d][:3]
    close(cross @ np.linalg.solve(obs, cross), w-2*h*w*w/(1+2*h*precision))
    # Push the joint covariance through the posterior map at fixed display.
    cu, cp = (np.linalg.inv(g+eye/(2*h)) for g in (gu, gp))
    t = root(cp) @ np.linalg.inv(root(cu))
    move = np.block([[t, (cp - t @ cu)/(2*h)], [np.zeros_like(t), eye]])
    initial = np.block([[u, u], [u, uh]])
    target = np.block([[p, p], [p, ph]])
    moved = move @ initial @ move.T
    close(divergence(moved, target), divergence(uh, ph))
    cost = np.trace(np.linalg.solve(target, moved-initial))/2 - logdet(move)
    close(cost, divergence(uh, ph)-divergence(u, p))
    # Deliberately omitting the Jacobian must fail to match this cost.
    return abs(logdet(move))


def twist_check(rng):
    d, lam, h = 2, 0.31, 0.4
    u = np.kron(circle(4*d, lam)[::d, ::d][:2, :2], np.eye(3))
    u += 2*h*np.eye(6)
    om = math.acosh(1+lam/2)
    a, b = 2*math.sinh(om)/math.tanh(d*om), math.sinh(om)/math.sinh(d*om)

    def loss(r1, r2):
        off = -b * (r1+r2)
        g = np.block([[a*np.eye(3), off], [off.T, a*np.eye(3)]])
        mult = np.eye(6)+2*h*g
        return logdet(mult) + np.trace(np.linalg.solve(mult, g) @ u)

    def rotation():
        q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        return q * np.linalg.det(q)

    base = loss(np.eye(3), np.eye(3))
    assert min(loss(rotation(), rotation()) for _ in range(80)) > base
    assert loss(np.eye(3), np.diag([1, -1, -1])) > base


def copy_check(rng):
    def entropy(p, dims):
        probs = p.sum(axis=tuple(i for i in range(4) if i not in dims))
        return -np.sum(probs*np.log(probs))

    for _ in range(100):
        p = rng.exponential(size=(2, 3, 3, 2))
        p /= p.sum()

        def info(i, j, *given):
            return (entropy(p, given+(i,)) + entropy(p, given+(j,))
                    - entropy(p, given) - entropy(p, given+(i, j)))

        m = info(0, 1)
        e = info(2, 0, 1)+info(2, 1, 0)
        for k in (1, 2, 5, 19):
            upper = info(0, 2, 1)+info(0, 2, 3)+info(1, 3)+m/k+(k-1)*e/2
            assert upper >= info(0, 2)-1e-12


def graph_check():
    limit = (102+24*math.sqrt(5))/11
    for n in (1, 2, 5, 20, 64):
        # Spatially constant sector in the orthonormal class basis.
        mat = np.diag([12.]*n+[6.])
        for i in range(n):
            mat[i, i+1] = mat[i+1, i] = 1 if i+1 < n else math.sqrt(12)
        val = np.linalg.eigvalsh(mat)[-1]
        if n == 1:
            close(val, 9+math.sqrt(21))
        assert val <= limit+1e-12
    close(val, limit)
    for side in (8, 10, 34, 96):
        for period in (4, 8, 31):
            kernels = 3*(period-1)+3*period*(side**2-1)
            close(-1.5*kernels-3, -4.5*period*side**2+1.5)


def profile(t, steps):
    # Midpoint integration in log frequency. Use log1p for the two-channel loss.
    dy = 25/steps
    x = np.exp(-21 + dy*(np.arange(steps)+.5))
    z = 1 / np.cosh(x)
    a = 2*x/np.tanh(x)
    loss = np.zeros_like(x)
    force = np.zeros_like(x)
    for sign in (-1, 1):
        gamma = (2*np.sinh(x/2)**2 / np.cosh(x)) if sign < 0 else 1+z
        den = 1+2*t*a*gamma
        diff = sign*z/den
        ratio = gamma*(1+2*t*a)/den
        log_ratio = np.log1p(np.maximum(diff, -.75))
        mask = diff < -.75
        log_ratio[mask] = np.log(ratio[mask])
        loss += (diff-log_ratio)/2
        force += a*z**2/(1+2*t*a)/den**2
    return 3*dy/math.pi**2 * np.array([x**3 @ loss, x**3 @ force])


def main():
    memory_check()
    errors = [tests(d, lam, h) for d in (2, 3, 6, 13)
              for lam in (.014, .5, 2., 9.) for h in (.02, .25, 2.)]
    assert max(errors) > .01
    print("48 circle inversions and posterior maps agree")
    print("Maximum mismatch without log Jacobian", format(max(errors), ".8f"))
    rng = np.random.default_rng(85)
    twist_check(rng)
    copy_check(rng)
    graph_check()
    print("Rotation tests, 400 copy inequalities, slab spectra and wrap counts agree")
    print("t   Phi   negative derivative   fraction remaining")
    for t in (0., .01, .1, .5, 1., 10., 100., 10000.):
        p, f = profile(t, 16384)
        close([p, f], profile(t, 8192), 1e-10)
        if not t:
            close([p, f], [math.pi**2/64, 3*math.pi**2/16])
        print(f"{t:8g} {p:.11g} {f:.11g} {64*p/math.pi**2:.9g}")
        memory_check()
    ratio = 4*math.pi*(2*t)**1.5*p
    print("Tail ratio at last grid time", format(ratio, ".8f"))
    assert abs(ratio - 1) < .03
    print("All finite checks passed. No Wilson asymptotics tested numerically.")


if __name__ == "__main__":
    main()
