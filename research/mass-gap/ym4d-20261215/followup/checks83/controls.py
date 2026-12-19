"""Round 83 finite controls. Standard library only. No physical fit."""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, fsum, log, pi, sin, sqrt
from os import PRIO_PROCESS, getpriority
from resource import RUSAGE_SELF, getrusage
from sys import platform


def memory_check():
    rss = getrusage(RUSAGE_SELF).ru_maxrss
    assert rss * (1 if platform == "darwin" else 1024) < 1_500_000_000


def check_shift():
    """Eight-row transfer, with actual circle and sampler built separately."""
    states = range(3)
    t = [[6, 1, 2], [1, 5, 1], [2, 1, 4]]
    power = [None, t]
    for _ in range(7):
        power.append([[sum(t[i][k] * power[-1][k][j] for k in states)
                       for j in states] for i in states])
    z0 = sum(power[8][i][i] for i in states)
    mass = {}
    for path in product(states, repeat=8):
        value = 1
        for i in range(8):
            value *= t[path[i - 1]][path[i]]
        key = path[-1], path[0], path[2], path[4]
        mass[key] = mass.get(key, 0) + value
    assert sum(mass.values()) == z0
    dkl, ratios, wrong = [], {}, []
    for (c, x, y, z), w in mass.items():
        px = Q(sum(mass[c, x, a, z] for a in states), z0)
        yy = Q(power[3][c][y] * power[2][y][z], power[5][c][z])
        for a in states:
            sampler = Q(t[x][a] * power[3][a][z], power[4][x][z])
            p, q = Q(w, z0) * sampler, px * yy * sampler
            dkl.append(float(p) * log(float(p / q)))
            mic = t[c][x] * t[x][a]
            pair = q / mic, (p / q) * Q(power[4][x][z], power[2][x][y])
            assert ratios.setdefault((c, y, z, a), pair) == pair
            if (c, y, z, a) == (1, 2, 0, 1):
                wrong.append(q / mic * power[4][x][z])
    assert len(set(wrong)) > 1  # a missing sampler denominator would fail

    def info(j):
        terms = []
        for x, a, y in product(states, repeat=3):
            w = t[x][a] * power[j-1][a][y] * power[8-j][y][x]
            lr = power[j-1][a][y] * power[8][x][x]
            lr /= power[7][a][x] * power[j][x][y]
            terms.append(w / z0 * log(lr))
        return fsum(terms)

    shifted = info(3) - info(5)
    assert abs(fsum(dkl) - shifted) < 1e-13
    assert abs(shifted - (info(2) - info(4))) > 1e-4
    print(f"PS83 exact ratios on {len(ratios)} fibers, shifted cost {shifted:.10f}")
    print("Missing denominator and unshifted indices rejected")


def rule(n):
    # Haar integration in the first coordinate of S^3.
    return [(cos(j*pi/(n+1)), 2*sin(j*pi/(n+1))**2/(n+1))
            for j in range(1, n+1)]


def harmonics(x, count):
    # U_k and its derivative in the latitude x.
    lo, u, dlo, du = 0., 1., 0., 0.
    for _ in range(count):
        yield u, du
        lo, u, dlo, du = u, 2*x*u-lo, du, 2*u+2*x*du-dlo


def heat_control(n):
    a, b, end = .58, -.43, .06
    nodes = rule(n)
    basis = [list(harmonics(x, 32)) for x, _ in nodes]
    # P0 grad log(P0/Q0) is the gradient of this scalar.
    primitive = [(b-a)/a * log(1+a*x) for x, _ in nodes]
    coeff = [fsum(w * g * terms[k][0]
                  for (_, w), g, terms in zip(nodes, primitive, basis))
             for k in range(32)]

    def values(t):
        weights = [v*exp(-k*(k+2)*t) for k, v in enumerate(coeff)]
        kl, fi, pred = [], [], []
        for (x, w), terms in zip(nodes, basis):
            r = exp(-3*t)
            p, q = 1+b*r*x, 1+a*r*x
            v = r*(b-a)/(p*q)
            lift = fsum(c*du for c, (_, du) in zip(weights, terms)) / p
            kl.append(w*p*log(p/q))
            fi.append(w*p*(1-x*x)*v*v)
            pred.append(w*p*(1-x*x)*lift*lift)
        return fsum(kl), fsum(fi), fsum(pred)

    steps = 80
    vals = [values(i*end/steps) for i in range(steps+1)]
    assert abs(vals[0][1] - vals[0][2]) < 1e-12
    assert abs(vals[-1][1] - vals[-1][2]) > 1e-4
    areas = [end/(3*steps)*fsum((1 if j in (0, steps) else 4 if j % 2 else 2)
                                * row[i] for j, row in enumerate(vals))
             for i in (1, 2)]
    assert abs(vals[0][0] - vals[-1][0] - areas[0]) < 2e-11
    # DG83 lift with the mixed degree test x_0 + 2(x_0^2-1/4).
    def norm(t):
        return fsum(w*(1+b*exp(-3*t)*x)
                    * (exp(3*t)*x + 2*exp(8*t)*(x*x-.25))**2
                    for x, w in nodes)
    grad = fsum(w*(1+b*x)*(1-x*x)*(1+4*x)**2 for x, w in nodes)
    h = 1e-6
    assert abs((norm(h)-norm(-h))/(2*h) - 2*grad) < 1e-8
    return areas


def curve(n):
    # One revealed link determines its binary label. beta = 1, h_i = 0.
    nodes = rule(n)
    basis = [list(harmonics(x, 20)) for x, _ in nodes]
    coeff = [fsum(w*exp(x)*terms[k][0]
                  for (x, w), terms in zip(nodes, basis)) for k in range(20)]

    def quantities(s, t):
        weights = [v/coeff[0]*exp(-k*(k+2)*s) for k, v in enumerate(coeff)]
        info, fisher = [], []
        for (x, w), terms in zip(nodes, basis):
            p = fsum(c*u for c, (u, _) in zip(weights, terms))
            dp = fsum(c*du for c, (_, du) in zip(weights, terms))
            q = fsum(c*u for c, (u, _) in zip(weights[::2], terms[::2]))
            dq = fsum(c*du for c, (_, du) in zip(weights[::2], terms[::2]))
            info.append(w*p*log(p/q))
            fisher.append(w*p*(1-x*x)*(dp/p-dq/q)**2)
        return log(2)+exp(-t)*(fsum(info)-log(2)), exp(-t)*fsum(fisher)

    s, t, h = .04, .2, 1e-5
    loss = (quantities(s-h, t)[0] - quantities(s+h, t)[0])/(2*h)
    gain = (quantities(s, t+h)[0] - quantities(s, t-h)[0])/(2*h)
    f = quantities(s, t)[1]
    assert abs(loss-f) < 2e-9 and 0 < f < 72*gain
    # BN83/SQ83 one-letter separation by direct spherical weights.
    def normalizer(radius):
        return fsum(w*exp(radius*x) for x, w in nodes)
    q = [(normalizer(sqrt(2+2*x))/normalizer(1)**2, w) for x, w in nodes]
    assert abs(fsum(v*w for v, w in q) - 1) < 1e-12
    entropy = fsum(w*v*log(v) for v, w in q)
    collision = log(fsum(w*v*v for v, w in q))
    assert collision > entropy > 0
    return f, collision - entropy


if __name__ == "__main__":
    priority = getpriority(PRIO_PROCESS, 0)
    assert priority > 0
    print(f"Nice level {priority}")
    memory_check()
    check_shift()
    results = [heat_control(n) + list(curve(n)) for n in (40, 64)]
    assert max(abs(x-y) for x, y in zip(*results)) < 1e-12
    print("AR83 relative and projected areas, TR83 force, SQ83 J-I")
    print(" ".join(f"{x:.10f}" for x in results[-1]))
    memory_check()
    print("DG83 norm derivative and both quadrature orders passed")
