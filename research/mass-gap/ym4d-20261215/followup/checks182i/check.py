"""Finite algebra controls for round 182i. These systems have no continuum limit here."""

import itertools
from functools import lru_cache

import numpy as np


def close(x, y, tag):
    residual = float(np.max(np.abs(np.asarray(x) - y)))
    assert residual < 2e-11, (tag, residual)
    errors[tag] = max(errors.get(tag, 0.0), residual)


def entropy(p, q):
    return float(np.sum(p * np.log(p / q)))


def strip(t, n, i, h):
    """Compute the loss both by conditioning and by deleting a marginal."""
    power = np.linalg.matrix_power
    g = lambda m: np.log(np.trace(power(t, m)))
    l = n - i
    p = power(t, h)
    u = power(t, i - h)
    v = power(t, l + h)
    # x,u,v,z are separate indices, including the two tips.
    common = np.einsum("xu,xv,uz->xuvz", p, p, u)
    base = common * u[None, None, :, :]
    ref = base / np.exp(g(2 * i))
    tilt = base * (power(t, l) / power(t, i))[:, None, None, :] / np.exp(g(n))
    trial = common * v[None, None, :, :] / np.exp(g(n + 2 * h))
    for law in (ref, tilt, trial):
        close(law.sum(), 1, "four-row normalization")
    xlaw = lambda law: law / law.sum(axis=0, keepdims=True)
    close(xlaw(trial), xlaw(ref), "conditional reference")
    cost = entropy(tilt, ref)
    loss = cost - entropy(tilt.sum(axis=0), ref.sum(axis=0))
    close(loss, np.sum(tilt * np.log(xlaw(tilt) / xlaw(ref))), "strip deletion")
    price = entropy(tilt, trial)
    close(price - loss, entropy(tilt.sum(axis=0), trial.sum(axis=0)), "third law")
    assert -1e-11 <= loss <= min(price, cost) + 1e-11
    return loss, price, cost


def matrix_test():
    # Ends of a four-spin open chain have disjoint collars.
    x = np.array(list(itertools.product((-1., 1.), repeat=4)))
    beta = .75
    d = np.exp(.13 * (x[:, 1:] * x[:, :-1]).sum(axis=1) + x @ [.05, -.02, .07, .03])
    t = np.exp(beta * (x @ x.T)) * np.outer(d, d)
    t /= np.linalg.eigvalsh(t)[-1]
    power = lambda l: np.linalg.matrix_power(t, l)
    c = np.exp(beta * np.array([[1., -1.], [-1., 1.]]))
    ops = []
    for site in (0, 3):
        block = np.array([[0., 1.], [-1., 0.]]) @ c
        op = np.ones((1, 1))
        for s in range(4):
            op = np.kron(op, block if site == s else np.eye(2))
        op *= d[None, :] / d[:, None]
        y, z = op - op.T, -op.T - op
        scale = max(np.abs(m @ t / t).max() for m in (y, z))
        # A redundant pair of labels must not incur a rank factor.
        ops.extend([(w * y / scale, w * z / scale) for w in (.6, .8)])
    y, z = map(np.array, zip(*ops))
    close(t @ z + z @ t, t @ y - y @ t, "mixed operator relation")
    hy, hz = y @ t / t, z @ t / t
    wrong = 0.
    for marks, sign in ((hy, 1), (hz, -1)):
        for u, v in itertools.product(range(16), repeat=2):
            cond = t[:, u] * t[:, v]
            cond /= cond.sum()
            one = marks[:, :, u] @ cond
            close(one + sign * marks[:, :, v] @ cond, 0., "two-arm centering")
            wrong = max(wrong, abs(one).max())
    assert wrong > 1e-3
    print(f"single-arm centering fails by {wrong:.6g}")
    cross = 0.
    for a, b in ((3, 5), (4, 8), (5, 7)):
        n = a + b
        zn = np.trace(power(n))

        def trace(p, q, r):
            return np.einsum("pij,qji->pq", power(r) @ p, power(n-r) @ q) / zn

        def raw(marks):
            return np.einsum("ij,pij,qij->pq", t * power(n-1), marks, marks) / zn

        h = raw(hy)
        cy = lambda r: -trace(y, y, r)
        close(h[:2, 2:], -cy(0)[:2, 2:], "skew off-block")
        close(raw(hz)[:2, 2:], trace(z, z, 0)[:2, 2:], "even off-block")
        assert np.linalg.eigvalsh(h - sum(cy(r) for r in range(1, n))).min() > -1e-12
        ell = trace(y, z, b)
        cross = max(cross, np.max(abs(ell[:2, 2:])))
        close(ell, sum(trace(z, z, r) for r in range(a, b)), "matrix telescope")
        assert np.linalg.eigvalsh(ell).min() > -1e-12
        for i, sign in ((a, 1), (b, -1)):
            # Accumulate first/last marked bonds while summing all interior paths.
            direct = np.zeros_like(ell)
            for u, v in itertools.product(range(16), repeat=2):
                pair = np.outer(t[:, u], t[:, v]) * power(n-i) * power(i-2)[u, v]
                direct += hy[:, :, u] @ pair @ hz[:, :, v].T / zn
            close(direct, sign * ell, "marked paths")
            loss = strip(t, n, i, 1)[0]
            assert (ell**2).sum() <= 20 * loss + 1e-12
    assert cross > 1e-12
    print(f"nonzero cross-block matrix entry {cross:.6g}")


def periods():
    # An explicitly lazy positive transfer with appreciable late curvature.
    t = np.array([[1., .015, .006], [.015, .97, .018], [.006, .018, .98]])
    values, vecs = np.linalg.eigh(t)
    t /= values[-1]
    psi = abs(vecs[:, -1])
    pi = psi**2
    skew = np.array([[0., 1., 2.], [-1., 0., -.7], [-2., .7, 0.]])
    power = lru_cache(None)(lambda l: np.linalg.matrix_power(t, l))
    g = lambda m: np.log(np.trace(power(m)))
    signed = lambda m: 2*g(m) - g(2*m)
    kappa = lambda m: g(m-2) + g(m+2) - 2*g(m)
    density = lambda l: power(l) / np.outer(psi, psi)
    info = lambda l: np.sum(np.outer(pi, pi) * density(l) * np.log(density(l)))
    p = lambda l: (skew @ power(l)) / power(l)
    missing, min_long = 0., np.inf
    for n in (32, 46, 80):
        j = n // 2
        zn = np.trace(power(n))
        curv = lambda k: g(n-2*k) + g(n+2*k) - 2*g(n)
        expectation = lambda l: np.sum(power(l)*power(n-l)*np.log(density(l)))/zn
        contrast = lambda k: expectation(j-k) - expectation(j+k)
        close(signed(n) - signed(n+2), 2*sum(kappa(m) for m in range(n+2, 2*n+1, 2))
              + kappa(2*n+2), "signed curvature")
        cap = n // 4
        for h in (1, 2, 4):
            losses = []
            costs = []
            for k in range(1, cap+1):
                a, b = j-k, j+k
                lo, pl, dl = strip(t, n, a, h)
                hi, ph, dh = strip(t, n, b, h)
                close(dl + dh, curv(k), "two divergences")
                close(pl, contrast(k+h)-contrast(k)+g(n+2*h)-g(n), "forward price")
                close(ph, contrast(k)-contrast(k-h)+g(n+2*h)-g(n), "backward price")
                assert signed(2*a) - signed(n) >= curv(k) - 1e-12
                costs.append(dh)
                assert dh >= costs[0]+sum((k-r)*kappa(n+2*r) for r in range(1, k))-1e-12
                losses.append(lo + hi)
                if h != 1:
                    continue
                # Direct x,y,w,z law on the circle. Includes w=z when r=k.
                r = min(k, 3)
                law = np.einsum("xy,yw,wz,zx->xywz", power(j), power(r),
                                power(k-r), power(a))/zn
                mark = p(j).T[:, :, None, None] + p(r)[None, :, :, None]
                close((law*mark).sum(axis=1), 0., "bridge centering")
                missing = max(missing, abs((law*p(r)[None, :, :, None]).sum(axis=1)).max())
                trace = np.trace(power(j) @ skew @ power(j) @ skew.T) / zn
                delta = p(j)[:, :, None, None] - p(b)[:, None, None, :]
                close((law*mark*delta).sum(), -2*trace, "midpoint sign")
                long = np.sum(power(a)*power(b)*p(b)*(p(a)-p(b))) / zn
                close(long, (law*delta**2).sum(), "long projection variance")
                min_long = min(long, min_long)
            assert sum(losses) <= 2*h*curv(cap+h)+1e-12
            ratio = sum(l/curv(k) for k, l in enumerate(losses, 1))
            assert ratio <= 5*h*(1+np.log(curv(cap+h)/curv(h)))
    assert missing > 1e-4 and min_long > 0
    print(f"missing midpoint term fails by {missing:.6g}, least long variance {min_long:.6g}")
    a, h = 8, 3
    # Large complementary power versus stationary KL and conditional information.
    lo, pl, dl = strip(t, a+2048, a, h)
    hi, ph, dh = strip(t, a+2048, 2048, h)
    close([pl, ph, dl, dh], [info(a-h)-info(a), info(a)-info(a+h),
                             g(2*a)-info(a), info(a)], "stationary limits")
    transition = lambda l: density(l) * pi
    star = np.einsum("x,xu,xv,xz->xuvz", pi, transition(h), transition(h), transition(a))
    prod = star.sum(axis=3, keepdims=True) * star.sum(axis=0, keepdims=True)
    prod /= star.sum(axis=(0, 3), keepdims=True)
    close(hi, entropy(star, prod), "stationary conditional information")
    assert lo > 0 and hi > 0
    w = (skew @ psi)/psi
    target = transition(a) @ w
    sign = np.sign(target)
    close(psi @ skew @ power(a) @ (sign*psi), -pi @ abs(target), "stationary adjoint")


if __name__ == "__main__":
    errors = {}
    matrix_test()
    periods()
    for tag, value in sorted(errors.items()):
        print(f"{tag}: {value:.3g}")
    print("finite controls passed")
