"""SU(2) face insertions and an adaptive Haar differential, without sampling."""

import numpy as np


def mul(a, b):
    return np.r_[a[0] * b[0] - a[1:] @ b[1:],
                 a[0] * b[1:] + b[0] * a[1:] + np.cross(a[1:], b[1:])]


def inv(q):
    return q * [1, -1, -1, -1]


def pure(v):
    return np.r_[0, v]


def rotate(q, v):
    return mul(mul(q, pure(v)), inv(q))[1:]


def step(q, v, t):
    size = np.sqrt(v @ v)
    return mul(np.r_[np.cos(t * size), np.sin(t * size) / size * v], q)


def hol(q):
    x, y, z, l = q
    return mul(mul(x, y), inv(mul(l, z)))


def face_test(q, v):
    x, _, _, l = q
    a, b, c, d = v
    u = hol(q)
    w = rotate(l, c)
    du = mul(pure(rotate(x, b)), u) - mul(u, pure(d))
    expected = [(a - w) @ u[1:],
                (a - w) @ (a - w) * u[0] + 2 * np.cross(a, w) @ u[1:],
                (a - w) @ du[1:] - 2 * np.cross(d, w) @ u[1:]]

    def action(t, s):
        return -hol([step(q[i], v[i], s if i % 2 else t) for i in range(4)])[0]

    def approx(h):
        return np.array([
            (action(h, 0) - action(-h, 0)) / (2 * h),
            (action(h, 0) - 2 * action(0, 0) + action(-h, 0)) / h**2,
            (action(h, h) - action(-h, h) - action(h, -h)
             + action(-h, -h)) / (4 * h**2),
        ])

    return abs((4 * approx(0.001) - approx(0.002)) / 3 - expected)


def field(q):
    x, y, z, l = q
    # The parallel outputs omit both parallel inputs. The transverse
    # outputs read all links and have nonzero diagonal derivatives.
    return np.array([rotate(l, y[1:]), hol(q)[1:] + 0.3 * y[1:],
                     rotate(y, l[1:]), mul(y, inv(l))[1:] + 0.2 * x[1:]])


def jacobian_test(q):
    def mapping(values, t):
        return np.array([step(p, u, t) for p, u in zip(values, field(values))])

    # Differentiate the actual map in each tangent by complex steps.
    h = 1e-20
    jets = []
    for i in range(4):
        for e in np.eye(3):
            z = q.astype(complex)
            z[i] += 1j * h * mul(pure(e), q[i])
            jets.append(z)

    def logdet(t):
        out = mapping(q, t)
        columns = []
        for z in jets:
            dy = mapping(z, t).imag / h
            columns.append(np.concatenate([mul(a, inv(b))[1:]
                                           for a, b in zip(dy, out)]))
        sign, value = np.linalg.slogdet(np.transpose(columns))
        assert sign == 1
        return value

    dv = np.stack([field(z).imag.ravel() / h for z in jets], axis=1)
    ad = np.zeros_like(dv)
    for i, velocity in enumerate(field(q)):
        block = slice(3 * i, 3 * (i + 1))
        ad[block, block] = (2 * np.cross(velocity, np.eye(3))).T
    first = np.trace(dv)
    trace = np.trace(dv @ dv)
    correction = np.trace(ad @ dv)

    def approx(delta):
        plus, minus = logdet(delta), logdet(-delta)
        return np.array([(plus - minus) / (2 * delta),
                         (plus + minus - 2 * logdet(0)) / delta**2])

    found = (4 * approx(0.001) - approx(0.002)) / 3
    return abs(found - [first, -trace - correction]), abs(found[1] + trace)


def main():
    rng = np.random.default_rng(173)
    errors, omitted = [], []
    for _ in range(12):
        q = rng.normal(size=(4, 4))
        q /= np.linalg.norm(q, axis=1, keepdims=True)
        errors.extend(face_test(q, rng.normal(size=(4, 3))))
        residual, wrong = jacobian_test(q)
        errors.extend(residual)
        omitted.append(wrong)
    print("comparisons", len(errors), "max_absolute_error", max(errors))
    print("min_error_without_commutator", min(omitted))
    assert max(errors) < 1e-7
    assert min(omitted) > 1e-4


if __name__ == "__main__":
    main()
