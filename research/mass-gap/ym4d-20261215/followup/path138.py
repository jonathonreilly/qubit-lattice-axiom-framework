"""PH138. Exact finite proof diagnostics. No oscillator or Wilson sampling."""
from fractions import Fraction as Q
from itertools import product


def plus(*qs):
    return tuple(map(sum, zip(*qs)))


def scale(c, q):
    return tuple(c*x for x in q)


def diff(x, y):
    return plus(x, scale(-1, y))


def norm2(q):
    return sum(x*x for x in q)


def mul(x, y):
    a, b, c, d = x
    p, q, r, s = y
    return (a*p-b*q-c*r-d*s, a*q+b*p+c*s-d*r,
            a*r-b*s+c*p+d*q, a*s+b*r-c*q+d*p)


one = (1, 0, 0, 0)
basis = [tuple(int(i == j) for j in range(4)) for i in range(4)]


def path(seq):
    out = one
    for factor in seq:
        out = mul(out, factor)
    return out


def derivative(m, delta):
    return plus(*(path(m[:i] + [d] + m[i+1:]) for i, d in enumerate(delta)))


def checks():
    x = [scale(Q(1, 5), z) for z in [(3, 4, 0, 0), (3, 0, -4, 0), (0, 0, 3, 4)]]
    y = [scale(Q(1, 5), z) for z in [(0, 4, 3, 0), (4, 0, 0, 3), (3, 0, 0, 4)]]
    assert all(norm2(v) == 1 for v in x+y)
    m = [scale(Q(1, 2), plus(u, v)) for u, v in zip(x, y)]
    delta = [diff(u, v) for u, v in zip(x, y)]
    d = [diff(path(x[:i]), path(m[:i])) for i in range(len(x)+1)]
    for n in (1, 2, 3):
        linear = derivative(m[:n], delta[:n])
        rem = plus(*(path([d[i], delta[i]] + m[i+1:n]) for i in range(n)))
        assert scale(2, d[n]) == plus(linear, rem)
        assert 2*norm2(d[n]) <= norm2(linear) + sum(map(norm2, delta[:n]))*sum(map(norm2, d[:n]))
    assert 2*norm2(d[-1]) != norm2(linear)/2  # cannot omit the remainder
    # Centered two-point perturbations test the conditional multilinear identity.
    def noisy(signs):
        inputs = [plus(v, scale(Q(sign, 3), basis[i+1]))
                  for i, (v, sign) in enumerate(zip(m, signs))]
        return derivative(inputs, delta)

    samples = [noisy(s) for s in product((-1, 1), repeat=3)]
    assert scale(Q(1, 8), plus(*samples)) == linear
    assert scale(Q(1, 2), plus(noisy([1]*3), noisy([-1]*3))) != linear
    # A slot used twice has nonzero Euclidean Laplacian, unlike distinct slots.
    repeated = plus(*(plus(path([u, u]), path([scale(-1, u)]*2)) for u in basis))
    assert repeated != (0, 0, 0, 0)
    for n in (4, 8, 16, 32):
        u = scale(Q(1, 4*n*n+1), (4*n*n-1, 4*n, 0, 0))
        v = (u[0], -u[1], 0, 0)
        assert n*n*norm2(diff(u, v)) <= 4
        assert norm2(diff(path([u]*n), path([v]*n))) >= 2


def endpoint():
    # Symmetric lazy walk. Uniform stationary measure and a signed non-eigenvector.
    p = [[Q(3, 4), Q(1, 4), 0], [Q(1, 4), Q(1, 2), Q(1, 4)], [0, Q(1, 4), Q(3, 4)]]
    labels = [basis[0], basis[1], scale(Q(1, 5), (0, 3, 4, 0))]
    f = [2, -3, 1]
    h = [[Q(norm2(diff(u, v)), 2) for v in labels] for u in labels]
    total = sum(x*x for x in f)
    indices = range(3)
    one_loss = sum(p[i][j]*(f[i]-f[j])**2 for i, j in product(indices, repeat=2))/(2*total)
    one_col = 1-sum(p[i][j]*f[i]*f[j]*(1-h[i][j]) for i, j in product(indices, repeat=2))/total
    a = [[Q(i == j) for j in indices] for i in indices]
    previous = Q(1)
    for lag in range(1, 9):
        a = [[sum(a[i][k]*p[k][j] for k in indices) for j in indices] for i in indices]
        def avg(g):
            return sum(a[i][j]*g(i, j) for i, j in product(indices, repeat=2))/total

        loss = 1-avg(lambda i, j: f[i]*f[j])
        col_loss = 1-avg(lambda i, j: f[i]*f[j]*(1-h[i][j]))
        signed = avg(lambda i, j: f[i]*f[j]*h[i][j])
        raw = avg(lambda i, j: f[i]**2*h[i][j])
        correction = avg(lambda i, j: (f[i]-f[j])**2*h[i][j]/2)
        assert signed == col_loss-loss and raw == signed+correction
        assert 0 < correction <= 2*loss and 0 < loss <= lag*one_loss
        assert col_loss <= lag*one_col and raw <= lag*one_col+loss
        waited = [sum(row[k]*f[k] for k in indices) for row in a]
        loss_w = sum(p[i][j]*(waited[i]-waited[j])**2 for i, j in product(indices, repeat=2))
        loss_w /= 2*sum(t*t for t in waited)
        assert loss_w <= min(previous, one_loss)
        previous = loss_w


if __name__ == "__main__":
    checks()
    endpoint()
    print("PH138 finite controls passed")
