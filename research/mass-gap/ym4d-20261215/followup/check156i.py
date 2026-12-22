"""Finite controls for the disk exchange. No sampling of a Wilson law."""
import os
import resource
import sys
from itertools import combinations, product

if not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) <= 0:
    raise RuntimeError("need assertions and positive niceness")
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    if os.getenv(key) != "1":
        raise RuntimeError("set " + key + "=1 before starting")

import numpy as np
import scipy
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import lsmr


def memory():
    n = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    n *= 1 if sys.platform == "darwin" else 1024
    if n >= 900_000_000:
        raise MemoryError(n)
    return n


def shift(x, j):
    return tuple(v + (i == j) for i, v in enumerate(x))


class Box:
    def __init__(self, n):
        self.n = n
        points = list(product(range(-n, n + 1), repeat=4))
        edges = [(x, j) for x in points for j in range(4) if x[j] < n]
        self.idx = dict(zip(edges, range(len(edges))))
        self.disk = np.array([not x[0] and j != 0 for x, j in edges])
        self.wall = np.array([any(abs(x[k]) == n for k in range(4) if k != j)
                              for x, j in edges])
        faces = [(x, i, j) for x in points for i, j in combinations(range(4), 2)
                 if x[i] < n and x[j] < n]
        self.loop = np.array([[self.idx[e] for e in
                               ((x, i), (shift(x, i), j), (shift(x, j), i), (x, j))]
                              for x, i, j in faces])
        self.d = csr_matrix((np.tile([1., 1., -1., -1.], len(faces)),
                             self.loop.ravel(), np.arange(0, 4 * len(faces) + 1, 4)),
                            shape=(len(faces), len(edges)))
        self.faces = faces
        memory()

    def extend(self, q, fixed):
        free = ~self.disk
        if fixed:
            free &= ~self.wall
        u = q.copy()
        u[free] = lsmr(self.d[:, free], -(self.d @ q), atol=1e-14,
                       btol=1e-14, maxiter=2000)[0]
        v = self.d @ u
        assert np.max(abs((self.d.T @ v)[free])) < 2e-10
        return u, v


def projections(box, rng):
    e = np.zeros(len(box.idx))
    e[box.idx[((0, 0, 0, 0), 1)]] = 1
    other = np.zeros_like(e)
    other[box.idx[((0, 0, 1, 0), 1)]] = 1
    jump = box.d @ np.array([abs(x[0]) * (j == 1) for x, j in box.idx])
    assert np.max(abs((box.d.T @ jump)[~(box.disk | box.wall)])) == 0
    z = rng.normal(size=len(e))
    z[box.disk] = 0
    results = []
    for q in (e, e - other):
        u, v = box.extend(q, True)
        _, w = box.extend(q, False)
        h = v - w
        for y in (box.d @ z, jump):
            assert abs(y @ v - y @ h) < 2e-9
        assert abs(jump @ h + 2 * q.sum()) < 2e-9
        assert abs(w @ h) < 2e-9
        correction = np.zeros_like(h)
        for i, j in combinations(range(4), 2):
            mask = np.array([(k, l) == (i, j) for x, k, l in box.faces])
            if i == 0:
                assert abs(h[mask].sum()) < 1e-9
            else:
                disk = mask & np.array([x[0] == 0 for x, k, l in box.faces])
                correction[disk] = h[mask].sum() / disk.sum()
        assert abs(correction @ (box.d @ q)) < 1e-11
        assert abs(correction @ (box.d @ z)) < 1e-11
        results.append((u, v, h))
    print("n", box.n, "faces", len(box.faces), "boundary norms",
          [round(float(np.linalg.norm(row[2])), 9) for row in results],
          "jump", [round(float(jump @ row[2]), 8) for row in results])
    memory()
    return e, other, results


def mul(a, b):
    s, v = a[..., :1], a[..., 1:]
    t, w = b[..., :1], b[..., 1:]
    return np.concatenate((s*t - (v*w).sum(-1, keepdims=True),
                           s*w + t*v + np.cross(v, w)), axis=-1)


def inv(a):
    return a * np.array([1., -1., -1., -1.])


def expq(z):
    t = np.linalg.norm(z, axis=-1, keepdims=True)
    return np.concatenate((np.cos(t), np.sinc(t / np.pi)*z), axis=-1)


def action(box, links):
    a, b, c, d = (links[idx] for idx in box.loop.T)
    chord = mul(a, b) - mul(d, c)
    return (chord * chord).sum() / 2


def nonlinear(box, rng, data):
    e, other, rows = data
    u, v, h = rows[0]
    up, vp, hp = rows[1]
    a, b = rng.normal(size=(2, len(e), 3))
    b[box.disk] = a[box.disk]
    p = np.array([1., -1., .3])
    r = np.array([.2, -.7, -1.])
    b += e[:, None]*p + other[:, None]*r
    ua, ub = u[:, None]*p, (u-up)[:, None]*r
    va, vb = v[:, None]*p, (v-vp)[:, None]*r
    cx = va + vb
    z = box.d @ (b-a)
    prediction = ((cx-z)*cx).sum()
    by_boundary = ((cx-z)*(h[:, None]*p+(h-hp)[:, None]*r)).sum()
    assert abs(prediction - by_boundary) < 1e-9
    omitted = abs(2*(va*vb).sum())
    assert omitted > .01
    errors = []
    for t in (2.**-12, 2.**-13, 2.**-14):
        x, y = expq(t*a), expq(t*b)
        new_x = mul(mul(expq(t*ua), expq(t*ub)), x)
        new_y = mul(mul(expq(-t*ua), expq(-t*ub)), y)
        new_x[box.disk], new_y[box.disk] = y[box.disk], x[box.disk]
        change = action(box, new_x) + action(box, new_y) - action(box, x) - action(box, y)
        errors.append(float(abs(change/t**2 - prediction)))
    assert 0 < errors[-1] < omitted / 10
    assert all(1.9 < x/y < 2.1 for x, y in zip(errors, errors[1:]))
    print("action errors after division by t^2", errors, "omitted cross", float(omitted))
    memory()


def half_exchange(box, rng, data):
    # Split by cell, not by a time convention at the base of a crossing edge.
    e, other, rows = data
    u, v, h = rows[0]
    vv, hh = rows[1][1:]
    responses = np.array([h, h-hh])
    field = np.stack((u, u-rows[1][0]))
    coeff = np.array([[.5, -.6, .2], [.1, .4, .8]])
    ext = field.T @ coeff
    curl = np.stack((v, v-vv)).T @ coeff
    a, b = rng.normal(size=(2, len(e), 3))
    b[box.disk] = (a + ext)[box.disk]
    z = box.d @ (b-a)
    assert np.max(abs(z-curl)) > 1.
    times = np.array([x[0] + .5*(j == 0) for x, j in box.idx])
    faces = np.array([x[0] + .5*(i == 0) for x, i, j in box.faces])
    assert np.array_equal(times == 0, box.disk)
    predictions = []
    residuals = []
    mixed = []
    for sign in (-1, 1):
        move = sign*times > 0
        inside = sign*faces > 0
        # Keep both disks, exchange only the indicated side and move the fillings.
        left, right = a.copy(), b.copy()
        left[move], right[move] = (b-ext)[move], (a+ext)[move]
        assert np.max(abs((box.d @ left)[inside] - (box.d @ (b-ext))[inside])) < 1.e-12
        masked = (curl-z)*inside[:, None]
        res = np.max(abs((np.stack((v, v-vv))-responses) @ masked))
        assert res < 1.e-10
        prediction = float((masked*curl).sum())
        alt = float((masked*(responses.T @ coeff)).sum())
        assert abs(prediction-alt) < 1.e-10
        direct = sum(np.sum((box.d @ f)**2) for f in (left, right))
        direct -= sum(np.sum((box.d @ f)**2) for f in (a, b))
        assert abs(direct/2-prediction) < 2.e-10
        errors = []
        for t in (2.**-11, 2.**-12, 2.**-13):
            p, q = expq(t*a), expq(t*b)
            x, y = p.copy(), q.copy()
            x[move] = mul(expq(-t*ext[move]), q[move])
            y[move] = mul(expq(t*ext[move]), p[move])
            change = action(box, x)+action(box, y)-action(box, p)-action(box, q)
            errors.append(float(abs(change/t**2-prediction)))
        assert all(1.8 < x/y < 2.2 for x, y in zip(errors, errors[1:]))
        mixed.append(box.d @ left)
        predictions.append(prediction)
        residuals.append(errors)
    assert abs(sum(predictions)-((curl-z)*curl).sum()) < 1.e-11
    mismatch = responses @ (sum(mixed)-box.d @ (a+b))
    assert np.linalg.norm(mismatch+responses @ curl) < 1.e-10
    assert np.linalg.norm(mismatch) > 1.e-4
    print("half costs", predictions, "scaled errors", residuals,
          "disk correction", float(np.linalg.norm(mismatch)))
    memory()


def pinned_windows():
    # Two paths with a shared symbol, a free central trit, one intermediate
    # trit and an endpoint trit per moving half. The other half stays fixed.
    def weight(s, x, a, b, kept):
        return (1+int(x == kept)+s*x)*(2+int(x == a))*(1+2*int(a == b))*(1+b)

    total = {}
    changed = {}
    unmoved_end = {}
    seen = set()
    for s in range(2):
        for x, y, a, b, c, d in product(range(3), repeat=6):
            pin = (s, x, y, b, d)
            old = weight(s, x, a, b, 0)*weight(s, y, c, d, 1)
            m, n = (c+x-y) % 3, (a+y-x) % 3
            new = weight(s, x, m, d, 0)*weight(s, y, n, b, 1)
            out = (s, x, y, d, b)
            seen.add((*out, m, n))
            total[pin] = total.get(pin, 0)+old
            changed[out] = changed.get(out, 0)+new
            unmoved_end[pin] = unmoved_end.get(pin, 0)+new
    assert len(seen) == 2*3**6 and total == changed
    fail = sum(unmoved_end[key] != value for key, value in total.items())
    assert fail > 0
    print("half permutations", len(seen), "incorrect endpoint bins", fail)


def product_check(rng):
    vectors = rng.normal(size=(5, 3))
    vel = rng.normal(size=(4, 3))

    def ordered(factors):
        result = np.array([1., 0., 0., 0.])
        for factor in factors:
            result = mul(result, factor)
        return result

    errors = []
    for t in (.025, .0125, .00625):
        start = expq(t*vectors)
        free = expq(t*(vectors[:-1]+vel))
        total = ordered(start)
        last = mul(inv(ordered(free)), total)
        assert np.linalg.norm(ordered([*free, last]) - total) < 2e-14
        wrong = ordered([*free, mul(total, inv(ordered(free)))])
        assert np.linalg.norm(wrong-total) > .001*t
        errors.append(float(np.linalg.norm(last-expq(t*(vectors[-1]-vel.sum(0))))))
    assert all(3.5 < x/y < 4.5 for x, y in zip(errors, errors[1:]))
    print("product linearization errors", errors)


if __name__ == "__main__":
    print("versions", sys.version.split()[0], np.__version__, scipy.__version__,
          "nice", os.getpriority(os.PRIO_PROCESS, 0))
    rng = np.random.default_rng(156)
    for size in (2, 3):
        b = Box(size)
        data = projections(b, rng)
        if size == 2:
            nonlinear(b, rng, data)
            half_exchange(b, np.random.default_rng(1562), data)
    product_check(rng)
    pinned_windows()
    print("peak bytes", memory())
