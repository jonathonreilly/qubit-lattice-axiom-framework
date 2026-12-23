"""One continuous reversible kernel and disintegration of a finite path."""
from itertools import product
import numpy as np


def diagonal():
    # The row step has only frequencies up to one. The grid integrates every
    # internal product exactly. Differentiate the two diagonal kernels by FFT.
    m = 41
    x = 2*np.pi*np.arange(m)/m
    a = np.array([1+.12*np.sin(x), .78*np.sin(x), .76*np.cos(x)]).T
    da = np.array([.12*np.cos(x), .78*np.cos(x), -.76*np.sin(x)]).T
    t = a @ a.T / m
    assert np.min(t) > 0
    err, omitted, false_pointwise = [], [], []
    for i, c in [(4, 7), (7, 4), (4, 4), (5, 6)]:
        k = np.linalg.matrix_power(t, i)
        h = np.linalg.matrix_power(t, c)
        u = da @ a.T @ np.linalg.matrix_power(t, i-1) / (m*k)
        v = da @ a.T @ np.linalg.matrix_power(t, c-1) / (m*h)
        q, p = k*h, k*k
        score = np.sum(q*u, axis=1)/q.sum(axis=1) - np.sum(p*u, axis=1)/p.sum(axis=1)

        def logprime(n):
            g = np.diag(np.linalg.matrix_power(t, n))
            return np.fft.ifft(1j*np.fft.fftfreq(m, 1/m)*np.fft.fft(g)).real/g
        direct = logprime(i+c)-logprime(2*i)
        err.append(max(abs(direct-2*score)))
        if i != c:
            omitted.append(max(abs(direct-score)))
            false_pointwise.append(np.max(abs(u-v)))
        else:
            assert max(abs(direct)) == 0
    print("diagonal error, missing factor, unequal scores", max(err),
          min(omitted), min(false_pointwise))
    assert max(err) < 2e-13 and min(omitted) > 1e-8 and min(false_pointwise) > .001


def kl(q, p):
    assert abs(q.sum()-1) < 1e-12 and abs(p.sum()-1) < 1e-12
    return (q*np.log(q/p)).sum()


def paths():
    # Enumerate all binary histories in the reference. Multiply by a pin
    # likelihood, then sum the actual common arm using two different cuts.
    t = np.array([[1., .22], [.22, .91]])
    power = lambda j: np.linalg.matrix_power(t, j)
    for i, c in [(4, 5), (5, 4), (4, 8)]:
        x = np.array(list(product(range(2), repeat=2*i)))
        p = np.prod(t[x, np.roll(x, 1, axis=1)], axis=1)
        p /= p.sum()
        q = p * (power(c)/power(i))[x[:, 0], x[:, i]]
        q /= q.sum()

        def marginal(g, idx):
            bits = x[:, idx] @ 2**np.arange(len(idx))
            return np.bincount(bits, weights=g)

        def drop(g, idx):
            return kl(marginal(g, idx), marginal(p, idx))

        cost = kl(q, p)
        assert abs(cost - drop(q, [0, i])) < 1e-14
        term = drop(q, [i])
        rest = [drop(q, list(range(h, 2*i-h))) if h == 0 else
                drop(q, list(range(h, 2*i-h+1))) for h in range(i+1)]
        assert np.all(np.diff(rest) <= 1e-14) and abs(rest[-1]-term) < 1e-14
        assert 0 < term < cost/2
        g = q.copy()
        for j in (0, i):
            other = [k for k in range(2*i) if k != j]
            labels = x[:, other] @ 2**np.arange(len(other))
            g = p * (marginal(g, other)/marginal(p, other))[labels]
        assert cost-kl(g, p) <= 2*(cost-rest[1])+1e-14
        assert abs(drop(g, [2])-term) < 1e-14
        wrong = drop(g, [0])
        assert abs(wrong-term) > 1e-9
        for length in range(i+1):
            a = (i-length)//2
            value = drop(q, list(range(a, a+length+1)))
            weights = [power(length)*power(n-length) for n in (i+c, 2*i)]
            # At length zero the observation is a single row.
            if length == 0:
                weights = [np.diag(w) for w in weights]
            assert abs(value-kl(*(w/w.sum() for w in weights))) < 1e-14
        pins = power(i)**2
        pins /= pins.sum()
        mi = kl(pins, np.outer(pins.sum(axis=0), pins.sum(axis=1)))
        heat = np.log(((np.linalg.eigvalsh(t)/np.linalg.norm(t, 2))**(2*i)).sum())
        assert 0 < heat <= mi
        print("arms, terminal share, first loss, touched error", i, c,
              term/cost, 1-rest[1]/cost, abs(wrong-term))


if __name__ == "__main__":
    diagonal()
    paths()
