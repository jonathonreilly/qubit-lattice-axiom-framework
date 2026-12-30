"""OB281. Rational certificate, local curl counts and finite character diagnostics."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def shifted(x, i, step):
    return tuple(y + (step if j == i else 0) for j, y in enumerate(x))


def curl_square(u):
    # Sparse D*D on the infinite cubic lattice. Form D via each plaquette incidence.
    faces = defaultdict(int)
    for (x, i), value in u.items():
        for j in range(3):
            if i == j:
                continue
            pair = (min(i, j), max(i, j))
            sign = 1 if i < j else -1
            faces[x, pair] += sign * value
            faces[shifted(x, j, -1), pair] -= sign * value
    edges = defaultdict(int)
    for (x, (i, j)), value in faces.items():
        edges[x, i] += value
        edges[shifted(x, i, 1), j] += value
        edges[shifted(x, j, 1), i] -= value
        edges[x, j] -= value
    return {k: v for k, v in edges.items() if v}


def certificate():
    e = ((0, 0, 0), 0)
    u = {e: 1}
    moments = []
    for _ in range(3):
        u = curl_square(u)
        moments.append(u[e])
    assert moments == [4, 28, 216]
    m1, m2, m3 = moments
    a, b, d = F(7, 20), F(-1, 40), F(2, 3)
    pi_lo, pi_hi = F(314, 100), F(22, 7)
    q_lo, q_hi = pi_lo/2 - a, pi_hi/2 - a

    def quadratic(q):
        return (d*(q*q+a*a) + 2*m1*b*(a-q) + 2*m2*b*b
                + m1*a*a + 2*m2*a*b + m3*b*b)

    c = d*q_lo - m1*b
    assert 0 < c < d*q_hi-m1*b < 1
    upper = quadratic(q_hi) - (c**4/12-c**6/360)
    assert upper < F(1365, 1000)
    threshold_lo = 6*pi_lo**2/11-4
    threshold_hi = 6*pi_hi**2/11-4
    assert F(137, 100) < threshold_lo
    # Replacing h by its quadratic upper at the core loses the strict threshold.
    assert quadratic(q_lo) > threshold_hi
    print('curl moments', moments, 'action upper', upper, 'threshold lower', threshold_lo)


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in zip(*b)) for r in a)


def hs2(a):
    return sum(x*x for row in a for x in row)


def diff(a, b):
    return tuple(tuple(x-y for x, y in zip(r, s)) for r, s in zip(a, b))


def characters():
    # Unnormalized two-state positive transfer. R, U deliberately do not commute.
    r = ((3, 1), (1, 2))
    z = ((1, 0), (0, 1))
    u = ((0, 1), (1, 0))
    assert mul(u, r) != mul(r, u)

    def chain(ops):
        out = r
        for op in ops:
            out = mul(mul(out, op), r)
        return out

    for k in [2, 3, 4]:
        bare = chain([z]*k)

        def loss(signs):
            return hs2(diff(chain([((1, s), (s, 1)) for s in signs]), bare))

        independent = F(sum(loss(ss) for ss in product([-1, 1], repeat=k)), 2**k)
        words = sum(hs2(chain(ops)) for ops in product([z, u], repeat=k)
                    if ops != (z,)*k)
        single = sum(hs2(chain([z]*j+[u]+[z]*(k-1-j))) for j in range(k))
        assert independent == words > single
        assert F(loss([1]*k)+loss([-1]*k), 2) != words
    print('independent character identities, singleton lower and shared-character control verified')


if __name__ == '__main__':
    certificate()
    characters()
