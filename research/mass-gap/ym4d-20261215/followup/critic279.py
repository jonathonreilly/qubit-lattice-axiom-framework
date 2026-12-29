"""Deterministic decimal checks for CR279. No sampling or external packages."""
from decimal import Decimal as D, getcontext
from itertools import product

getcontext().prec = 395
one = D(1)
half = D("0.5")


def matrix(f):
    return tuple(tuple(f(i, j) for j in range(2)) for i in range(2))


def multiply(a, b):
    return matrix(lambda i, j: sum(a[i][r] * b[r][j] for r in range(2)))


def power(a, k):
    b = ((one, 0), (0, one))
    while k:
        if k & 1:
            b = multiply(b, a)
        k //= 2
        a = multiply(a, a)
    return b


def check(j, a, s, *, enumerate_paths=False, rare_power=1, hidden=False):
    k = j // (2 * a)
    assert k * 2 * a == j and a >= 2
    t = ((-one / j**2).exp() if hidden else (-2 * D(j).ln() / j).exp())
    b = D(j) ** (-2 * rare_power)
    v = ((1 - b).sqrt(), b.sqrt())
    R = matrix(lambda i, h: t * (i == h) + (1 - t) * v[i] * v[h])
    A, L, Djj = power(R, a), power(R, j - a), power(R, j)
    Z = Djj[0][0] + Djj[1][1]
    g = tuple(Djj[i][i].sqrt() for i in range(2))
    ell = matrix(lambda i, h: L[i][h] / (g[i] * g[h]))
    B = matrix(lambda i, h: A[i][h] * ell[i][h] ** (1 - s))
    P = power(B, k)
    pairs = tuple(product(range(2), repeat=2))
    moment = sum(g[i] * P[i][h] * g[h] for i, h in pairs) / Z ** (1 + s/2)
    drift = sum(A[i][h] * L[i][h] * ell[i][h].ln() for i, h in pairs) / Z
    entropy = Z.ln() + 2 * k * drift
    if enumerate_paths:
        total, read = D(0), D(0)
        for path in product(range(2), repeat=k+1):
            probability = Djj[path[0]][path[0]] / Z
            W = Z.sqrt()
            for i, h in zip(path, path[1:]):
                probability *= A[i][h] * L[i][h] / Djj[i][i]
                W *= ell[i][h]
            total += probability
            read += probability * W ** (-s)
        assert abs(total - 1) < D("1e-220")
        assert abs(read - moment) < D("1e-220")
    return Z.ln(), moment.ln(), entropy


def main():
    for j, a in ((12, 2), (16, 2), (24, 3)):
        for s in (half / 2, half, 3 * half / 2, one):
            check(j, a, s, enumerate_paths=True)

    n = 2**155
    j = 4 * n**2
    u = D(j) ** -2
    length = -u.ln()
    N = int(1 / (u * length))
    more = int(1 / (u * length.sqrt()))
    for a in (2, n):
        for s in (half / 2, half, 3 * half / 2):
            log_z, log_moment, entropy = check(j, a, s)
            loss = 1 - 2**s / (1 + s)
            assert abs(N * entropy - (1 - D(2).ln())) < D("0.006")
            assert abs(N * log_moment + loss / 2) < D("0.004")
            assert more * log_z < D("0.05")
            if s == half:
                assert 4 * N * log_moment < D("0.9").ln()
                assert (more * log_moment).exp() < D("0.7")
            print(f"a={a} s={s} N logZ={N * log_z:.8f}"
                  f" N entropy={N * entropy:.8f} N log moment={N * log_moment:.8f}")
        # Changing the stationary weight removes the order-one moment loss.
        assert abs(N * check(j, a, half, rare_power=2)[1]) < D("0.01")
        # A near-static hidden bit defeats both tests, irrespective of this loss.
        log_z, log_moment, entropy = check(4096, 32, half, hidden=True)
        assert entropy >= log_z > D("0.69")
        assert log_moment <= -log_z / 4 + D("1e-200")


if __name__ == "__main__":
    main()
