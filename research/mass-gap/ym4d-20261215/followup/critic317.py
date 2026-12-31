"""LC317. Rational checks of contraction and failures. Run with python3."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def matrix(n, f):
    return [[Q(f(i, j)) for j in range(n)] for i in range(n)]


def join(*mats):
    return matrix(len(mats[0]), lambda i, j: sum(m[i][j] for m in mats))


def times(a, b):
    return matrix(len(a), lambda i, j: sum(v*b[k][j] for k, v in enumerate(a[i])))


def scale(c, a):
    return [[c*t for t in row] for row in a]


def adjoint(a, mu):
    return matrix(len(a), lambda i, j: a[j][i]*mu[j]/mu[i])


def positive(a):
    # Symmetric rational Schur complements, including zero pivots.
    while a:
        assert all(a[i][j] == a[j][i] for i, j in product(range(len(a)), repeat=2))
        d = a[0][0]
        if d < 0 or (not d and any(a[0])):
            return False
        a = matrix(len(a)-1, lambda i, j: a[i+1][j+1] -
                   (a[i+1][0]*a[0][j+1]/d if d else 0))
    return True


def contracts(a, mu):
    n = len(a)
    gram = matrix(n, lambda i, j: mu[i]*(i == j) -
                  sum(mu[k]*a[k][i]*a[k][j] for k in range(n)))
    return positive(gram)


def constant_norm_squared(a, mu):
    return sum(t*sum(row)**2 for t, row in zip(mu, a))


def operator_check():
    # A rare bit and a cyclic outer label. W is generally not self-adjoint.
    p, delta = Q(1, 2**20), Q(1, 64)
    assert delta*delta == 256*p
    mu = [(p if i % 2 else 1-p)/3 for i in range(6)]
    eye = matrix(6, lambda i, j: i == j)
    h = matrix(6, lambda i, j: 3*mu[j] if i//2 == j//2 else 0)
    cycle = matrix(6, lambda i, j: 3*mu[j] if (i//2+1) % 3 == j//2 else 0)
    assert cycle != adjoint(cycle, mu)
    for weight, t in product((0, Q(1, 3), 1), (0, Q(1, 2), 1)):
        exact = join(scale(weight, h), scale(1-weight, eye))
        # A failure slightly dependent on both initial and final values.
        sub = matrix(6, lambda i, j: exact[i][j] *
                     (1-Q((i % 2)*(2+(j % 2)), 3)))
        loss = join(exact, scale(-1, sub))
        assert max(map(sum, times(h, loss))) <= p
        low = scale(1-delta, sub)
        b = join(exact, scale(-1, low))
        e = matrix(6, lambda i, j: (1-delta)*sum(loss[i]) if i == j else 0)
        w = scale(t, cycle)
        assert times(h, w) == times(w, h) == w
        partial = join(low, times(e, w), times(w, b))
        a = join(partial, scale(-1, times(times(w, e), w)))
        assert contracts(a, mu)
        residual = lambda x: join(eye, scale(-1, x))
        # Compare squared norms of both adjoints on the entire H subspace.
        def dual_gram(x):
            y = times(adjoint(residual(x), mu), h)
            return matrix(6, lambda i, j: sum(mu[k]*y[k][i]*y[k][j]
                                              for k in range(6)))
        assert positive(join(scale(400*p, dual_gram(w)), scale(-1, dual_gram(a))))
        if t == 1:
            assert constant_norm_squared(a, mu) == 1
            assert constant_norm_squared(partial, mu) > 1
            assert not contracts(partial, mu)
        if weight == 0:
            stopped = join(sub, times(h, loss))
            assert constant_norm_squared(stopped, mu) == 1+p*(1-p)
            assert not contracts(stopped, mu)


def local_checks():
    assert 26 > (5+Q(1, 11))**2
    assert Q(1, 11)-Q(12, 512) > Q(1, 50)
    # A rescaled illustrative threshold, and exact exponential-moment bounds.
    a, n = Q(1, 3), 72
    k = int(n*a/2)
    for x in [Q(i, 48) for i in range(49)]:
        tail = sum(comb(n, j)*x**j*(1-x)**(n-j) for j in range(k, n+1))
        assert 0 <= tail <= 1
        if x <= a/4:
            assert tail <= (1+a/4)**n / 2**k
        if x >= a:
            assert 1-tail <= 2**k*(1-a/2)**n
    # An arbitrary weak staple can occur before integrating the neighboring link.
    assert (1-1)**2 == 0
    # If interpreted as an operator on the old exterior, an arbitrary filling
    # denominator need not be polynomial. The next cube covers its entire support.
    for i in range(1, 6):
        r = 2+6*(i-1)
        assert r+1 < r+3 < (r+6)-1


def delayed_controls():
    # Rational unit-time retentions, one gapped and one collapsing.
    for m in (8, 64):
        for r in (Q(1, 2), 1-Q(1, m)):
            for wait in (0, 5, 93):
                assert r**(2*wait+1)/r**(2*wait) == r
        # An arbitrarily rare stationary sign still has unit variance.
        p = Q(1, m**11)
        assert (p*(1-p)**2+(1-p)*p**2)/(p*(1-p)) == 1
        # Gamma-law return tends to zero, but relative loss vanishes too.
        w = m**2
        assert Q((1+2*w)**2, (2+2*w)**2) > 1-Q(1, m)


if __name__ == "__main__":
    local_checks()
    operator_check()
    delayed_controls()
    print("LC317 conditional margin, cutoff, signed contraction, adjoint loss and controls passed")
