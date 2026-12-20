"""Small exact controls for RP114. No sampling or Wilson asymptotic input."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, isqrt, prod


def bits(d):
    return list(product((0, 1), repeat=d))


def center_pair():
    # Two links, 1+1 dimensional center model, tanh(beta)=3/4, period four.
    # Build both time steps with all temporal links summed, then square entries.
    x = bits(2)
    def step(a, b):
        return sum(prod(4+3*(-1)**(a[i]+b[i]+v[i]+v[1-i])
                        for i in range(2)) for v in x)
    t = {(a, b): step(a, b) for a in x for b in x}
    p = {(a, b): sum(t[a, c]*t[c, b] for c in x)**2 for a in x for b in x}
    # Independent parity expansion. Only the empty or full cycle survives.
    for a, b in p:
        expected = 1+Q(9, 16)**2*(-1)**(sum(a)+sum(b))
        assert p[a, b] == (4*64**2*expected)**2
    return p


def encoded(p, coordinates):
    words = bits(len(coordinates))
    def weight(a, w):
        return 3**sum(a[i] == v for i, v in zip(coordinates, w))
    mass = {(u, w): sum(v*weight(a, u)*weight(b, w)
                       for (a, b), v in p.items())
            for u in words for w in words}
    assert sum(mass.values()) == sum(p.values())*16**len(coordinates)
    return mass


def test_chain(pairs):
    n = sum(pairs.values())
    m = len(next(iter(pairs))[0])
    prefix = defaultdict(int)
    for (u, w), t in pairs.items():
        for i, j in product(range(m+1), repeat=2):
            prefix[u[:j], w[:i]] += t
    # Root affinity bracket by integer squares. All other quantities rational.
    scale = 10**24
    aj = Q(0)
    ej = Q(0)
    f = Q(0)
    one = (1,)
    for (u, w), t in pairs.items():
        v = Q(t*prefix[u, ()]*prefix[(), w], n**3)
        aj += Q(isqrt(v.numerator*scale**2//v.denominator), scale)
        factors = []
        for i in range(m):
            z = w[:i]
            a = Q(prefix[u, z+one], prefix[u, z])
            b = Q(prefix[(), z+one], prefix[(), z])
            assert Q(1, 4) <= min(a, b) <= max(a, b) <= Q(3, 4)
            factors.append(1-(a-b)**2/2)
            ej += Q(t, n)*(a-b)**2
        f += Q(t, n)*prod(factors)
    assert aj**4 <= f
    assert f**16 <= (aj+Q(len(pairs), scale))**3
    # Evaluate (5) separately on rectangles of earlier values.
    cost = Q(0)
    for (y, z), t in prefix.items():
        if max(len(y), len(z)) == m:
            continue
        pu = Q(prefix[y+one, z], t)
        pw = Q(prefix[y, z+one], t)
        cov = Q(prefix[y+one, z+one], t)-pu*pw
        cost += Q(t, n)*cov**2/(pu*(1-pu))
    assert cost == ej
    return ej, f, aj


def batch():
    # Enumerate the two binomials and convolve independently for the product.
    for a, b, k in product((Q(1,4), Q(1,2), Q(3,4)), repeat=3):
        k = int(4*k)
        def law(p):
            return [(i, comb(k,i)*p**i*(1-p)**(k-i)) for i in range(k+1)]
        dist = defaultdict(Q)
        for (x, px), (y, py) in product(law(a), law(b)):
            dist[Q(x-y, k)] += px*py
        mu = 1-(a-b)**2/2
        one_batch = sum(p*(1-x*x/2) for x,p in dist.items())
        assert one_batch < mu
        first = second = Q(0)
        for (x,p), (y,q) in product(dist.items(), repeat=2):
            val = 1-x*y/2
            first += p*q*val
            second += p*q*val**2
        assert first == mu and second <= (1+Q(1,k*k))*mu


def sparse(n, d):
    # One-plus word against the all-zero reference.
    alphabet = [x for x in bits(n) if sum(x) == 1]
    pair = encoded({(x, x): 1 for x in alphabet},
                   [i for i in range(n) for _ in range(d)])
    den = 16**(n*d)
    variance = Q(0)
    for (u, w), v in pair.items():
        reference = 3**(2*n*d-sum(u)-sum(w))
        variance += Q(reference, den)*(Q(v, n*reference)-1)**2
    # E_0 [(P_1/P_0)^2] = (3/4)^2/(1/4)+(1/4)^2/(3/4).
    assert variance == (Q(7, 3)**(2*d)-1)/n
    print('sparse n=%d d=%d chi-square %s' % (n, d, variance))


if __name__ == '__main__':
    pair = center_pair()
    for coordinates in ((0,), (0,1), (0,0,1,1)):
        ej, f, a = test_chain(encoded(pair, coordinates))
        print('center %s EJ %.10f F %.10f affinity %.10f' %
              (coordinates, ej, f, a))
        if len(coordinates) == 1:
            assert ej == 0 and f == 1
        else:
            assert ej > 0 and f < 1
    batch()
    for n, d in ((2,1),(3,1),(2,2),(3,2)):
        sparse(n,d)
