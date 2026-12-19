"""Small finite controls for AT91, FU91, SG91, WI91 and CH91. No Wilson simulation."""

from collections import defaultdict
from itertools import combinations, product
from math import comb, cos, exp, fsum, log, pi, prod, sin
from resource import RUSAGE_SELF, getrusage
from sys import platform


def check_memory():
    scale = 1 if platform == "darwin" else 1024
    assert scale * getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000


def marginal(law, ids):
    result = defaultdict(float)
    for row, mass in law.items():
        result[tuple(row[i] for i in ids)] += mass
    return dict(result)


def entropy(law, ids):
    return -fsum(v * log(v) for v in marginal(law, ids).values() if v)


def info(law, x, y, z=()):
    return (entropy(law, x + z) + entropy(law, y + z)
            - entropy(law, z) - entropy(law, x + y + z))


def normalize(law):
    total = fsum(law.values())
    return {k: v / total for k, v in law.items()}


def div(q, p):
    return fsum(v * log(v / p[k]) for k, v in q.items())


def close(a, b, tol=2e-12):
    if abs(a - b) > tol:
        raise AssertionError((a, b, tol))


def subsets(items):
    for k in range(len(items) + 1):
        yield from combinations(items, k)


def signed():
    # Two labels. The second shares separate signals with 0,1 and a parity with 2,3.
    # An additive tilt alone leaves the four sites independent before labeling,
    # making all pair changes nonpositive when the base is empty.
    trial = {x: (1 + x[5]*(.11*x[4] + .27*(x[0]+x[1]) + .29*x[2]*x[3]))/64
             for x in product((-1, 1), repeat=6)}
    for value in marginal(trial, (0, 1, 2, 3)).values():
        close(value, 1/16)
    law = {(a, b, c, d, e, f): (1+.11*f*e)*(1+.45*f*a)*(1+.45*f*b)*(1+.4*f*c*d)/64
           for a, b, c, d, e, f in product((-1, 1), repeat=6)}
    sites = tuple(range(4))
    close(fsum(law.values()), 1)
    u = .37

    def mask_prob(k, size):
        return (1-u)**k * u**(size-k)

    for base in ((), (4,)):
        derivative = signed_sum = total_abs = integrated = displayed = 0.
        error = 0.
        for i in sites:
            others = tuple(j for j in sites if j != i)
            for obs in subsets(others):
                gain = info(law, (i,), (5,), obs + base)
                k = len(obs)
                derivative += gain * mask_prob(k, 3) * ((3-k)/u - k/(1-u))
                integrated += gain / (4 * comb(3, k))
            for j in others:
                for obs in subsets(tuple(k for k in others if k != j)):
                    z = obs + base
                    change = info(law, (i,), (j,), z) - info(law, (i,), (j,), z+(5,))
                    signed_sum += change * mask_prob(len(obs), 2)
                    total_abs += abs(change) * mask_prob(len(obs), 2)
                    displayed += change * mask_prob(len(obs)+2, 4)
                    by_density = 0.
                    for y in marginal(law, z):
                        joint = marginal({r: v for r, v in law.items()
                                          if tuple(r[k] for k in z) == y}, (i, j, 5))
                        p = normalize(marginal(joint, (0, 1)))
                        px, py = marginal(p, (0,)), marginal(p, (1,))
                        for label in (-1, 1):
                            raw = {(a, b): v for (a, b, f), v in joint.items() if f == label}
                            q = normalize(raw)
                            qx, qy = marginal(q, (0,)), marginal(q, (1,))
                            d = div(qx, px) + div(qy, py) - div(q, p)
                            rx = {a: qx[a,] / px[a,] for a, _ in p}
                            ry = {b: qy[b,] / py[b,] for _, b in p}
                            m = {(a, b): p[a, b] * rx[a] * ry[b] for a, b in p}
                            cov = fsum((p[a, b] - px[a,]*py[b,]) * (rx[a]-1) * (ry[b]-1)
                                       for a, b in p)
                            penalty = div(q, m) - 1 + fsum(m.values())
                            assert penalty > -1e-14
                            close(d, cov - penalty)
                            by_density += fsum(raw.values()) * d
                            for a, b in p:
                                returned = q[a, b] / qy[b,] / (p[a, b] / py[b,])
                                close(q[a, b] - m[a, b], p[a, b] * ry[b] * (returned-rx[a]))
                    error = max(error, abs(change - by_density))
        close(derivative, signed_sum)
        close(integrated, info(law, sites, (5,), base))
        close(displayed, (1-u)**2 * signed_sum)
        assert error < 1e-13, error
        assert total_abs > abs(signed_sum) + .01, (total_abs, signed_sum)
        print(f"SG91 base={len(base)} signed/n={signed_sum/4:.9f} "
              f"absolute/n={total_abs/4:.9f} integral={integrated/4:.9f}")


def noisy_chain():
    # (anchor, row 1, row 2, row 3). Raw Markov chain with nonuniform gaps.
    vals = (-1, 1)
    law = {x: prod((1 + a*b*r)/2 for a, b, r in zip(x, x[1:], (.8, .49, .7))) / 2
           for x in product(vals, repeat=4)}
    q = .59
    # Independent disclosed masks versus one shared mask in the reverse chain.
    explicit = 0.
    for obs in subsets((1, 2, 3)):
        explicit += q**len(obs) * (1-q)**(3-len(obs)) * info(law, (0,), obs)
    reverse = 0.
    for j in (1, 2, 3):
        for obs in subsets(tuple(range(j+1, 4))):
            reverse += q**(1+len(obs)) * (1-q)**(3-j-len(obs)) * info(law, (0,), (j,), obs)
    close(explicit, reverse)
    shared = q * info(law, (0,), (1, 2, 3))
    assert shared < explicit < info(law, (0,), (1,))
    print(f"FU91 independent={reverse:.9f} shared={shared:.9f}")

    # Hidden refresh at row j, survival z. Others use q. Independent finite entropy
    # versus integrating the one-site symmetric divergence in the survival variable.
    def noisy(survivals):
        out = defaultdict(float)
        for x, value in law.items():
            for y in product(vals, repeat=3):
                out[x[:1]+y] += value * prod((1 + a*b*p)/2
                                             for a, b, p in zip(x[1:], y, survivals))
        return out

    def production(table, j, given):
        full = marginal(table, given + (j,))
        base = marginal(table, given)
        return fsum((v - base[key[:-1]]/2) * log(2*v/base[key[:-1]])
                    for key, v in full.items())

    target = info(noisy((q,)*3), (0,), (1, 2, 3))
    cost = 0.
    steps = 256
    for j in (1, 2, 3):
        later = tuple(range(j+1, 4))

        def price(z):
            if not z:
                return 0.
            table = noisy(tuple(z if k == j else q for k in (1, 2, 3)))
            return (production(table, j, (0,)+later) - production(table, j, later))/z

        cost += q/(3*steps) * fsum(price(q*i/steps) * (1 if i in (0, steps)
                                                       else 4 if i % 2 else 2)
                                    for i in range(steps+1))
    close(cost, target, 5e-11)
    assert cost < explicit
    print(f"CH91 hidden rate={target:.9f} integrated={cost:.9f} error<5e-11")


def heat():
    # Class densities on the unit three-sphere, with degrees 1 and 2.
    # Conditional entropy derivative from the known eigenvalues versus
    # the squared tangent score and its centered conditional version.
    nodes = 256
    t = .14
    a, b = .21*exp(-3*t), .08*exp(-8*t)
    rate = fisher = centered = mass = 0.
    for k in range(1, nodes+1):
        theta = pi*k/(nodes+1)
        z = cos(theta)
        weight = 2*sin(theta)**2/(nodes+1)
        mass += weight
        for label in (-1, 1):
            common = 1 + b*(4*z*z-1)
            f = common + label*a*2*z
            df = 8*z*b + 2*label*a
            dt = -8*(common-1) - 3*label*a*2*z
            rate -= weight * dt*log(f/common)/2
            factor = weight*(1-z*z)/2
            fisher += factor*(df*df/f - (8*z*b)**2/common)
            centered += factor*f*(df/f - 8*z*b/common)**2
    close(mass, 1)
    close(rate, fisher)
    close(rate, centered)
    assert rate > .01
    print(f"CH91 heat entropy loss={rate:.9f} centered={centered:.9f}")


def atomic():
    # Noisy replicas of a shared bit. A finite latent choice can survive.
    prob = .19
    h = -prob*log(prob) - (1-prob)*log(1-prob)
    for n in (1, 4, 16, 64):
        def mass(k):
            return (.5 * prob**k * (1-prob)**(n-k)
                    + .5 * (1-prob)**k * prob**(n-k))

        hv = -fsum(comb(n, k)*mass(k)*log(mass(k)) for k in range(n+1))
        assert 0 < hv - n*h <= log(2) + 1e-12
        if n == 64:
            assert hv - n*h > .693
    print(f"AT91 bit information n=64 {hv-n*h:.9f} ceiling={log(2):.9f}")


def multiply(x, y):
    a, b, c, d = x
    w, i, j, k = y
    return (a*w-b*i-c*j-d*k, a*i+b*w+c*k-d*j, a*j-b*k+c*w+d*i, a*k+b*j-c*i+d*w)


def winding():
    # Parity toy checks the sign and power. The finite quaternion check tests
    # the two noncommuting products in the character calculation separately.
    size = 6
    law = {x: (1 + .6*prod(x))/2**(size+1) for x in product((-1, 1), repeat=size+1)}
    gain = info(law, (0,), (size,), tuple(range(1, size)))
    assert gain > .1
    pairs = 0.
    for j in range(1, size):
        obs = tuple(k for k in range(1, size) if k != j)
        pairs += info(law, (0,), (j,), obs) - info(law, (0,), (j,), obs+(size,))
    close(pairs, -(size-1)*gain)
    p = .61
    total = fsum(p**len(o)*(1-p)**(size-len(o))*info(law, (size,), o)
                 for o in subsets(tuple(range(size))))
    close(total, p**size*gain)
    group = [tuple(sign*(i == j) for i in range(4)) for j in range(4) for sign in (-1, 1)]
    group.extend(product((-.5, .5), repeat=4))

    def loop(a, b):
        return multiply(multiply(a, group[2]), multiply(b, group[11]))

    def density(x):
        return 1 + .19*(2*x[0]) - .12*(4*x[0]**2-1)

    mistakes = 0
    for char, dim in ((lambda x: 2*x[0], 2), (lambda x: 4*x[0]**2-1, 3)):
        close(fsum(char(x)**2 for x in group), 24)
        coefficient = fsum(char(x)*density(x) for x in group)/24
        for x0, y0 in product(group[::4], group[1::3]):
            matrix = fsum(char(loop(a, y0))*char(loop(x0, b))*(density(loop(a, b))-1)
                          for a, b in product(group, repeat=2))/24**2
            close(matrix, coefficient*char(loop(x0, y0))/dim**2)
            mistakes += abs(matrix - coefficient*char(loop(y0, x0))/dim**2) > .001
    assert mistakes
    print(f"WI91 ratio={pairs/gain:.0f} character blocks=96 swapped failures={mistakes}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for test in (atomic, noisy_chain, heat, signed, winding):
        check_memory()
        test()
    check_memory()
