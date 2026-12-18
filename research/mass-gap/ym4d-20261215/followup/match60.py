"""Finite algebra probes for MA60. No Wilson sampling or fitted constants."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, cos, exp, fsum, isclose, log, pi as PI, sqrt


def checkclose(x, y):
    assert isclose(float(x), float(y), rel_tol=1e-11, abs_tol=1e-12), (x, y)


def marginal(law, indices):
    out = {}
    for path, value in law.items():
        event = tuple(path[i] for i in indices)
        out[event] = out.get(event, F(0)) + value
    return out


def kl(q, p):
    return fsum(float(t) * log(t / p[x]) for x, t in q.items() if t)


def chain_probe(pi, step, n, h):
    """Compare full path enumeration to cutwise formulas, including zeros."""
    states = range(len(pi))
    assert sum(pi) == sum(a * b * b for a, b in zip(pi, h)) == 1
    p = sum(t for t, b in zip(pi, h) if b)
    paths = {}
    tilted = {}
    for path in product(states, repeat=n + 1):
        weight = pi[path[0]]
        for x, y in zip(path, path[1:]):
            weight *= (1 - step) * pi[y] + step * (x == y)
        paths[path] = weight
        tilted[path] = weight * h[path[0]] * h[path[-1]]
    assert sum(paths.values()) == 1
    c = sum(tilted.values())
    eh = sum(a * b for a, b in zip(pi, h))
    assert c == step**n + (1 - step**n) * eh**2
    q = {path: t / c for path, t in tilted.items()}
    u = [{(x,): step**i * h[x] + (1 - step**i) * eh for x in states}
         for i in range(n + 1)]
    z = []
    one_kl = []
    two_kl = []
    bounded_costs = []
    for i in range(n + 1):
        q1 = marginal(q, (i,))
        p1 = marginal(paths, (i,))
        zi = {x: q1[x] / p1[x] for x in p1}
        assert all(zi[x] == u[i][x] * u[n - i][x] / c for x in p1)
        z.append(zi)
        assert fsum(float(p1[x]) * sqrt(zi[x]) for x in p1) <= sqrt(p / c) + 1e-12
        one_kl.append(kl(q1, p1))
        assert one_kl[-1] >= log(c / p) - 1e-12
        if i < n:
            q2 = marginal(q, (i, i + 1))
            p2 = marginal(paths, (i, i + 1))
            for x, y in p2:
                assert q2[x, y] * c == p2[x, y] * u[i][x,] * u[n-i-1][y,]
            two_kl.append(kl(q2, p2))
            # Calculate (5a) from the original conditionals, without Q entropies.
            value = 0.0
            for y in states:
                mean = sqrt(p) * float(u[i+1][y,])
                entropy = -mean * log(mean)
                for x in states:
                    a = sqrt(p) * float(u[i][x,])
                    if a > 0:
                        entropy += float(p2[x, y]/pi[y]) * a * log(a)
                value += float(pi[y] * u[n-i-1][y,]) * sqrt(p) * entropy
            bounded_costs.append(value)
    bad = sum(t for path, t in q.items()
              if any(z[i][x,] * 64 * p < c * c for i, x in enumerate(path)))
    assert bad <= F(1, 4)
    if len(pi) == 2:
        # The rare event is x = 1. On this bit u[i] is its posterior times h[1].
        # Check (10) on the *ordinary* law, not the endpoint-conditioned one.
        def events(path, t):
            return [min(u[i][x,], u[n-i][x,]) > t*h[1] for i, x in enumerate(path)]
        r = step**n
        t = r / 5
        traversal = sum(v for path, v in paths.items() if all(events(path, t)))
        assert traversal >= p*r/2
        mismatch = F(0)
        means = [F(0)]*(n + 1)
        for path, v in paths.items():
            mask = events(path, t)
            mismatch += v * sum(a != b for a, b in zip(mask, mask[1:]))
            for i, event in enumerate(mask):
                means[i] += v * event
        assert max(means) <= 8*p/r
        assert mismatch**2 <= 64**2 * p**2 * n / r**3
        # Repeated cuts are not independent. The erroneous product is much smaller.
        wrong = F(1)
        for prob in means:
            wrong *= prob
        assert wrong < traversal / 10**30
        print(f"ordinary   traversal/p={float(traversal/p):.9g} "
              f"sum mismatch/p={float(mismatch/p):.9g}")
    costs = [v - (one_kl[i] + one_kl[i + 1]) / 2 for i, v in enumerate(two_kl)]
    assert min(costs) >= -1e-12
    total = fsum(costs)
    checkclose(fsum(bounded_costs)/float(p*c), total)
    assert fsum(bounded_costs) <= float(p)*exp(-1)
    for i, value in enumerate(bounded_costs):
        checkclose(value/float(p*c), two_kl[i] - one_kl[i+1])
    checkclose(total, kl(q, paths) - (one_kl[0] + one_kl[-1]) / 2)
    ref = {(x,): pi[x] * h[x]**2 for x in states}
    correction = sum(kl(marginal(q, (i,)), ref) for i in (0, n)) / 2
    checkclose(total + correction, -log(c))
    for left in range(n):
        for right in range(left + 1, n + 1):
            joint = marginal(paths, (left, right))
            overlap = fsum(float(v) * sqrt(z[left][x,] * z[right][y,])
                           for (x, y), v in joint.items())
            assert fsum(costs[left:right]) >= -log(overlap) - 1e-11
    return float(c), float(bad), total, correction


def controls():
    rare = F(1, 10**8)
    c, bad, cost, corr = chain_probe((1 - rare, rare), F(1, 2), 7, (0, 10**4))
    assert 0 < bad < 0.001
    checkclose(cost, -log(c))
    checkclose(corr, 0)
    print(f"rare bit   c={c:.10f} simultaneous miss={bad:.9g} cost={cost:.10f}")
    # h has two distinct nonzero values. The endpoint correction is strict.
    c, bad, cost, corr = chain_probe((F(19, 20), F(1, 40), F(1, 40)),
                                    F(3, 5), 5, (0, 2, 6))
    assert corr > 1e-5 and cost < -log(c)
    print(f"three-state cost={cost:.10f} endpoint correction={corr:.10f}")
    q = F(1, 64)
    # Equidistant quadrature for one circle, with geometric alias tails.
    ngrid = 32
    angles = [2*PI*i/ngrid for i in range(ngrid)]
    kernel = [(1 - float(q)**2)/(1 - 2*float(q)*cos(a) + float(q)**2) for a in angles]
    checkclose(fsum(kernel)/ngrid, (1+float(q)**ngrid)/(1-float(q)**ngrid))
    checkclose(fsum(k*cos(a) for k, a in zip(kernel, angles))/ngrid,
               (float(q)+float(q)**(ngrid-1))/(1-float(q)**ngrid))
    checkclose(fsum((sqrt(2)*cos(a))**4 for a in angles)/ngrid, 1.5)
    d, s, rho = 2**20, float(q) * 0.75, 1e-6
    bound = float(q)**2 + float(q) * sqrt(3*rho/s) + rho/s
    acceptance = exp(-d*q*q/8)
    assert bound < s and 1 - 10 * acceptance > 0.99999
    print(f"circles    d={d} exchange upper={acceptance:.8g} "
          f"cut upper={bound:.9f} s={s:.9f}")
    # A single pair of independently chosen Hamming balls is shielded.
    m = 10**6
    k = 4*ceil(log(m))
    fmass = F(sum(comb(k, j) for j in range(k//4)), 2**k)
    pmass = fmass + F(comb(k, k//4), 2**k)
    flip = (1-float(q)**(1/m))/2
    escape = comb(k, 2)*flip**2
    assert pmass/6 <= fmass <= pmass
    assert fmass*(1-escape) > pmass/7
    ratio = escape * m / log(1/pmass)
    assert ratio < 0.01
    print(f"shield     bits={k} one-step entropy/scaled target <= {ratio:.8g}")
    # Finite partial sums only. The infinite spectral assertion is analytic.
    def ret(t):
        return fsum(2.0**(-k) * exp(-t/k) for k in range(1, 513))
    ratios = [ret(t + 1) / ret(t) for t in (8, 64, 512, 4096)]
    assert all(float(q) < a < b < 1 for a, b in zip(ratios, ratios[1:]))
    print(f"gapped increment={float(q):.6f} mixture ratios="
          + " ".join(f"{r:.7f}" for r in ratios))


if __name__ == "__main__":
    controls()
