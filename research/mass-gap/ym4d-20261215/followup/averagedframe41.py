"""AF41 finite diagnostics only. No samples from, or limit for, a Wilson law."""
from fractions import Fraction as F
from itertools import product
import numpy as np


def mul(p, q):
    x, y = p[1:], q[1:]
    return np.r_[p[0]*q[0] - x@y, p[0]*y + q[0]*x + np.cross(x, y)]


def inv(p):
    return np.r_[p[0], -p[1:]]


def unit(p):
    return p / np.linalg.norm(p)


def rot(v):
    a = np.linalg.norm(v)
    return np.r_[np.cos(a), np.sinc(a/np.pi)*v]


def frame_test():
    # Two-dimensional slice with noncommuting links. Every displacement from
    # an origin to a target is monotone inside its translated dyadic box.
    size = 4
    pts = list(product(range(size), repeat=2))
    one = np.array([1., 0., 0., 0.])

    def gauge(x):
        i, j = x
        return rot(np.array([.11*i+.07, .1*j-.09, .021*i*j]))

    def link(x, d, changed):
        i, j = x
        z = rot(.013*np.array([i-2*d, j+d, 1+i*j]))
        if not changed:
            return z
        y = i+(d == 0), j+(d == 1)
        return mul(mul(gauge(x), z), inv(gauge(y)))

    def word(h, x, changed):
        y = [-i for i in h]
        ans = one
        for step in (4, 2, 1):
            for d in range(2):
                if x[d]-y[d] >= step:
                    for _ in range(step):
                        ans = mul(ans, link(tuple(y), d, changed))
                        y[d] += 1
        assert tuple(y) == x
        return ans

    def average(changed):
        legs = {h: inv(word(h, (0, 0), changed)) for h in pts}
        ts = {x: np.array([mul(legs[h], word(h, x, changed))
                           for h in pts]) for x in pts}
        means = {x: ts[x].mean(axis=0) for x in pts}
        assert min(np.linalg.norm(z) for z in means.values()) > .5
        return ts, {x: unit(z) for x, z in means.items()}

    trees, scaled = average(False)
    _, other = average(True)
    anchor = gauge((0, 0))
    worst = 0.
    for x in pts:
        equiv = mul(mul(anchor, scaled[x]), inv(gauge(x)))
        assert np.linalg.norm(other[x]-equiv) < 2e-13
        for d in range(2):
            if x[d] == size-1:
                continue
            y = x[0]+(d == 0), x[1]+(d == 1)
            edge = link(x, d, False)
            raw = [np.linalg.norm(mul(t, edge)-s)
                   for t, s in zip(trees[x], trees[y])]
            err = np.linalg.norm(mul(scaled[x], edge)-scaled[y])
            assert err <= 4*np.mean(raw) + 2e-13
            worst = max(worst, max(raw)-err)
    assert worst > 1e-3
    # Removing the common anchoring allows cancellation even of flat data.
    assert np.linalg.norm((one + (-one))/2) == 0.
    print(f"aligned frame equivariant, largest single-shift excess {worst:.6f}")


def derivative_test():
    # All 32 positive links of the open four-dimensional two-site cube.
    vertices = list(product(range(2), repeat=4))
    index = {x: j for j, x in enumerate(vertices)}
    edges = [(j, index[x[:d]+(1,)+x[d+1:]])
             for j, x in enumerate(vertices) for d in range(4) if not x[d]]
    b = np.zeros((len(edges), len(vertices)))
    for i, (z, y) in enumerate(edges):
        b[i, z], b[i, y] = -1., 1.
    h = 1./(1.+np.arange(len(edges)))
    v = np.array([1., 0., 0.])
    w = h[:, None]*v
    delta = b[:, 1:]
    lead = np.r_[0., np.linalg.solve(delta.T@delta, delta.T@h)]
    A = np.sin(np.arange(len(edges)*3).reshape(-1, 3) + .13)
    # Jw = a0 w + w x a. T xi = a0(xi_tail - xi_head)
    # + (xi_tail + xi_head) x a. d* is b.T.
    results = []
    for scale in (64, 256, 1024):
        a = A/scale
        c = np.sqrt(1.-np.sum(a*a, axis=1))
        links = np.c_[c, a]

        def gen(xi):
            return -c[:, None]*(b@xi) + np.cross(abs(b)@xi, a)

        def linear(z):
            xi = np.vstack([np.zeros(3), z.reshape(-1, 3)])
            return (delta.T@gen(xi)).ravel()

        n = 3*delta.shape[1]
        jac = np.column_stack([linear(col) for col in np.eye(n)])
        direct = c[:, None]*w + np.cross(w, a)
        rootless = np.linalg.solve(jac, -(delta.T@direct).ravel())
        xi = np.vstack([np.zeros(3), rootless.reshape(-1, 3)])
        answer = gen(xi)+direct
        assert np.linalg.norm(b.T@answer) < 5e-14
        assert np.linalg.norm(b.T@direct) > 1.
        assert np.linalg.norm(xi[0]) == 0.

        def finite(t):
            return np.array([
                mul(mul(rot(t*xi[z]), mul(rot(t*w[i]), links[i])),
                    rot(-t*xi[y]))[1:]
                for i, (z, y) in enumerate(edges)])

        t = 1e-5
        assert np.max(abs((finite(t)-finite(-t))/(2*t)-answer)) < 2e-9
        err = np.max(abs(xi-lead[:, None]*v))
        comm = np.linalg.norm(np.cross(xi, v))
        bad = np.linalg.norm(np.cross(xi, np.roll(v, 1)))
        results.append((scale, err, comm, bad))
    for s, err, comm, bad in results:
        print(f"lambda {s:4d}  scaled derivative error {s*err:.6f}"
              f"  aligned {comm:.6f}  misaligned {bad:.6f}")
    # With 4-fold steps an error O(1/lambda) should decrease, while the
    # deliberately orthogonal comparison keeps the scalar leading term.
    for (_, e1, c1, b1), (_, e2, c2, b2) in zip(results, results[1:]):
        assert 0 < e2 < e1 / 2 and 0 < c2 < c1 / 2 and b2 > b1 / 2


def seam_test():
    # Exact count of translated grids separating x and y at a fixed level.
    m = 8
    x = (1, 2, 3, 3)
    for y in ((1, 2, 3, 4), (2, 3, 4, 6), (7, 7, 7, 7)):
        for l in (1, 2, 4, 8):
            fail = sum(any((a+t)//l != (b+t)//l
                       for a, b, t in zip(x, y, h))
                       for h in product(range(m), repeat=4))
            match = 1
            for a, b in zip(x, y):
                match *= max(l-abs(a-b), 0)
            assert F(fail, m**4) == 1-F(match, l**4)
            assert F(fail, m**4) <= F(sum(abs(a-b) for a, b in zip(x, y)), l)
    at = F(6, 5)
    prices = lambda p: (2-7*p/4, 3-5*p/2)
    assert prices(at) == (F(-1, 10), 0)
    assert max(prices(at+F(1, 100))) < 0 < max(prices(at-F(1, 100)))
    # Charging the full side-M seam at a single edge loses the sup bound.
    assert 2-at > 0 and 1-at < 0
    print("translated seam counts exact, telescope exponents at 6/5 are -1/10, 0")


if __name__ == "__main__":
    seam_test()
    frame_test()
    derivative_test()
