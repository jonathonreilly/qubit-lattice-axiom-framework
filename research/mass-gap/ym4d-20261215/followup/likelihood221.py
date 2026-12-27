"""Finite checks of QL221. No simulated Wilson samples or empirical input."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, log1p, pi, prod, sqrt


def close(a, b):
    assert abs(a - b) <= 2e-12 * max(1, abs(a), abs(b)), (a, b)


def transfer(density, ratio):
    return [[ratio * (i == j) + (1 - ratio) * density[j]
             for j in range(2)] for i in range(2)]


def path_probability(word, initial, transition):
    return initial[word[0]] * prod(transition[i][j]
                                   for i, j in zip(word, word[1:]))


def divergence(p, q):
    return sum(float(v) * log(float(v) / q[k]) for k, v in p.items())


def finite_arms():
    # The actual path is a mixture, and the comparison has a different marginal.
    prior = [F(2, 3), F(1, 3)]
    ratio = F(1, 4)
    laws = [([F(4, 5), F(1, 5)], F(3, 4)),
            ([F(1, 3), F(2, 3)], F(1, 3))]
    p = [sum(q[i] for q, _ in laws) / 2 for i in range(2)]
    assert p != prior and p[0] != p[1]

    def kernel(i, j, u):
        return sqrt(prior[i] / prior[j]) * transfer(prior, ratio**u)[i][j]

    for u, w, n in [(1, 1, 2), (2, 1, 3), (3, 2, 4)]:
        a = u + 2*w
        joint, ref, arms, pair = {}, {}, {}, {}
        omitted = {}
        for path in product(range(2), repeat=a + 1):
            wt = sum(path_probability(path, q, transfer(q, r))
                     for q, r in laws) / 2
            x, y = path[w], path[w + u]
            retained = path[:w+1] + path[w+u:]
            joint[retained] = joint.get(retained, F()) + wt
            ref[retained] = ref.get(retained, F()) + path_probability(
                path, p, transfer(prior, ratio))
            pair[x, y] = pair.get((x, y), F()) + wt
            raw = prod(kernel(path[i], path[i+1], 1)
                       for i in [*range(w), *range(w+u, a)])
            arms[retained] = raw * sqrt(p[path[0]] * p[x] * p[y] * p[path[-1]])
            omitted[retained] = raw * sqrt(p[path[0]] * p[path[-1]])
        assert sum(pair.values()) == sum(ref.values()) == sum(joint.values()) == 1
        assert sum(arms.values()) <= 1
        ind = {(i, j): p[i]*p[j] for i, j in pair}
        base = {(i, j): p[i]*transfer(prior, ratio**u)[i][j] for i, j in pair}
        d, info = divergence(pair, base), divergence(pair, ind)
        h = -sum(float(v)*log(v) for v in p)
        e = sum(float(v)*log(kernel(i, j, u)) for (i, j), v in pair.items())
        close(info, h + e + d)
        diag = h + sum(float(p[i])*log(kernel(i, i, 2*n)) for i in range(2))
        f = sum(float(v)*log(kernel(i, j, u) /
                sqrt(kernel(i, i, 2*n)*kernel(j, j, 2*n)))
                for (i, j), v in pair.items())
        close(info - f, d + diag)
        target = divergence(joint, ref) + info - d
        close(divergence(joint, arms), target)
        assert abs(divergence(joint, omitted) - target) > .4
        assert info <= log(sum(kernel(i, i, u) for i in range(2))) + d + 1e-14
        # Check (10) before substituting the path price, on the full path.
        therm = [kernel(i, i, 2*n) for i in range(2)]
        cap = [sqrt(t/sum(therm)) for t in therm]
        full, start, opened = {}, {}, {}
        for path in product(range(2), repeat=u + 2*n + 1):
            full[path] = sum(path_probability(path, q, transfer(q, r))
                             for q, r in laws) / 2
            start[path] = path_probability(path, p, transfer(prior, ratio))
            opened[path] = cap[path[0]] * cap[path[-1]] * prod(
                kernel(i, j, 1) for i, j in zip(path, path[1:]))
        assert sum(opened.values()) <= 1
        close(divergence(full, opened) - divergence(full, start),
              log(sum(therm)) - diag)
    print("finite arms, missing inner factors, diagonal proxy and end cost passed")


def controls():
    for j in [2, 3, 4]:
        r = F(1, 2**j)
        info = ((1+r)*log(1+r)+(1-r)*log(1-r))/2
        assert float(r*r)/2 <= info <= float(r*r)
        e = sum(F(1, 2)*x*log(x) for x in [1+r, 1-r])
        close(info, e)
    # Exponential-moment comparison in a nonzero frequency cube.
    for u in (1, 2, 3):
        side = 40*u
        r2 = [exp(-4*pi*u*sqrt(sum(x*x for x in k))/side)
              for k in product(range(-2, 3), repeat=3) if any(k)]
        t = 1/8
        mean = sum(-log1p(-r)/2 for r in r2)
        log_mgf = sum(-log1p(-t*t*r)/2 for r in r2)
        assert log_mgf - t*mean/2 <= -mean/32
        assert mean >= len(r2)*exp(-pi*sqrt(3)/5)/2
    # A common reset preserves time-dependent empirical fluctuations.
    V = 16
    rho = F(3, 4)
    same = rho + (1-rho)*F(1, 2**V)
    assert 2*same*(1-same) > F(1, 3)
    assert (1-same) == (1-rho)*(1-F(1, 2**V))
    # Disappearing type has zero entropy cost per site but vanishing probability.
    for k in [8, 16, 32]:
        V = k*k
        rare_mass = F(1, 2**k)
        assert rare_mass < F(1, k) and F(k, V) == F(1, k)
    print("gapped bits, massless lower tail, shared refresh and rare flag passed")


if __name__ == "__main__":
    finite_arms()
    controls()
