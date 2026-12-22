"""Round 154i finite identities and adverse tests. No sampling or gap inference."""

import cmath
import math
import os
import resource
import sys
from itertools import product

PI = math.pi


def memory():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = rss if sys.platform == "darwin" else rss * 1024
    assert size < 2_000_000_000
    return size


def dot(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def scale(t, x):
    return tuple(t * a for a in x)


def diff(x, y):
    return tuple(a - b for a, b in zip(x, y, strict=True))


def norm(x):
    return math.sqrt(sum(abs(a)**2 for a in x))


def unit(x):
    return scale(1 / norm(x), x)


def cross(x, y):
    a, b, c = x
    u, v, w = y
    return b*w-c*v, c*u-a*w, a*v-b*u


def mul(x, y):
    a, b, c, d = x
    u, v, w, z = y
    return (a*u-b*v-c*w-d*z, a*v+b*u+c*z-d*w,
            a*w-b*z+c*u+d*v, a*z+b*w-c*v+d*u)


def adj(x):
    return (x[0], *scale(-1, x[1:]))


def act(x, v):
    return mul(mul(x, (0, *v)), adj(x))[1:]


def rot(t, v):
    r = norm(v)
    return (math.cos(t*r), *scale(math.sin(t*r)/r, v))


def faces():
    # ST (2) from the original ordered plaquette, without cycling the letters.
    x, y, w, link = map(unit, [(3, 1, 4, 1), (2, 7, -1, 8),
                               (1, -5, 1, 2), (4, 1, -4, 2)])
    v, u = (0.5, -0.4, 0.1), (-0.3, 0.4, 0.7)

    def face(t):
        return mul(mul(mul(mul(rot(t, v), x), y),
                       adj(mul(rot(t, u), w))), adj(link))

    h = 0.001
    a, b, c, d, e = (1 - face(j*h)[0] for j in range(-2, 3))
    measured = (-a + 16*b - 30*c + 16*d - e)/(12*h*h)
    step = diff(act(link, u), v)
    unsigned = face(0)[0] * dot(step, step)
    signed = 2 * dot(cross(v, step), face(0)[1:])
    err = abs(measured - unsigned - signed)
    adverse = abs(measured - unsigned + signed)
    assert err < 2e-8 and adverse > 0.01
    # Covariant circulation on a square, including both reverse edges.
    points = (v, u, (-0.5, 0, 0.25), (0.1, 0.2, 0.8), v)
    prefix = (1, 0, 0, 0)
    total = (0, 0, 0)
    for i, g in enumerate((x, y, adj(w), adj(link))):
        inc = diff(act(g, points[i+1]), points[i])
        total = diff(total, scale(-1, act(prefix, inc)))
        prefix = mul(prefix, g)
    curl = norm(diff(total, diff(act(prefix, v), v)))
    assert curl < 3e-15
    print("ST Hessian error, reversed sign error, circulation error", err, adverse, curl)


def transverse():
    # Periodic finite resolvent. Exclude zero transverse momentum on both sides.
    n = 6
    phases = [cmath.exp(2j*PI*i/n) for i in range(n)]
    energy = wrong = resolvent = 0.0
    v = (0, 0, 1)
    for q in product(phases, repeat=3):
        dx = tuple(x - 1 for x in q)
        omega = norm(dx)**2
        if omega < 1e-14:
            continue
        # Image sum for the inverse of (2+omega)-shift-shift* at distance 1.
        disc = math.sqrt(omega*(omega+4))
        decay = 2 / (omega + 2 + disc)
        resolvent += (decay + decay**(n-1)) / ((1-decay**n)*disc)
        # Project the nine independent transverse link/color basis sources.
        for col, j, color in product(range(3), repeat=3):
            p = int(j == col) - dx[j]*dx[col].conjugate()/omega
            a0 = tuple(p * int(i == color) for i in range(3))
            c = scale(2, cross(a0, v))
            for phase in phases:
                f = scale(phase-1, a0)
                mixed = 2 * dot(tuple(z.conjugate() for z in f), cross(v, c)).real
                den = omega + abs(phase-1)**2
                energy += (norm(c)**2 + mixed)/den
                wrong += (norm(c)**2 - mixed)/den
    energy /= n**4
    wrong /= n**4
    target = 16 * resolvent/n**3
    assert abs(energy-target) < 3e-12 and wrong > 2*target > 0
    print("ST projected energy, 16 times adjacent resolvent, reversed", energy, target, wrong)

    # OP time minimization via Schur complements with zero end values.
    beta = 19
    mass2 = target
    cost = beta
    for _ in range(512):
        cost = beta - beta**2/(beta+cost+mass2)
    line = math.sqrt(mass2*(mass2+4*beta))
    assert abs(mass2+2*cost-line) < 1e-12
    assert abs(mass2+cost-line) > 0.1
    print("OP line minimum, exact half-line omission loss", line, cost)


def endpoint():
    e = 0.0625
    d = math.exp(-1/e)
    gap = math.hypot(e, 2*d)
    lam = 1+2*d*d/(gap+e)
    # Perron tilt in counting coordinates. The orthogonal vector swaps squares.
    ratio = 2*d/(gap+e)
    escape = (ratio**2*(1-1/lam) + (1-(1-e)/lam))/(1+ratio**2)
    assert escape > e/(2*lam) and escape > 100000*d/lam
    print("AM marked norm, endpoint-square probability", d/lam, escape)

    # MC two-spin product. Compare full derivative Gram with the Walsh inverse.
    beta = 0.73
    t = math.tanh(beta)
    states = list(product((-1, 1), repeat=2))
    walsh = [[1, x*y, x, y] for x, y in states]
    eig = (1, t*t, t, t)
    g = [row[1] for row in walsh]
    v = [dot(row, (0.1, -0.5, 0.25, 0.7)) for row in walsh]

    def spectral(u, power):
        coeff = [dot(mode, u)*ev**power/4
                 for mode, ev in zip(zip(*walsh), eig, strict=True)]
        return [dot(row, coeff) for row in walsh]

    u = spectral(v, -1)
    gv = [x*y for x, y in zip(g, v, strict=True)]
    lhs = dot(gv, spectral(gv, -1))/4
    rhs = partial = 0
    paired = [0.0]*4
    for i, j in product(range(4), repeat=2):
        a, b = (x*y for x, y in zip(states[i], states[j], strict=True))
        prob = math.exp(beta*(a+b))/(4*(2*math.cosh(beta))**2)
        paired[j] += 4*prob*u[i]*g[j]
        rhs += prob*u[i]*u[j]*(a+1/beta)*(b+1/beta)
        partial += prob*u[i]*u[j]*(a*b+(a+b)/beta)
    missing = norm(diff(gv, [x*y for x, y in zip(g, spectral(v, 1), strict=True)]))
    assert norm(diff(paired, gv)) < 1e-13 and missing > 0.1
    assert rhs >= lhs and rhs > partial
    print("MC inverse, full Gram, missing inverse error", lhs, rhs, missing)


def records():
    count = 0
    for w in (2, 4, 8, 16, 32):
        def path(x, y):
            out = [(0, 0)]
            for j in range(1, w.bit_length()):
                a, b = out[-1]
                c, d = x*2**j//w, y*2**j//w
                out.extend((z, b) for z in range(a+1, c+1))
                out.extend((c, z) for z in range(b+1, d+1))
            return out
        for x, y in product(range(w), range(0, w, 2)):
            assert path(x, y) + [(x, y+1)] == path(x, y+1)
            count += 1
    # Repeated observations of the same fair bit at each time.
    # The only nonzero innovation is the first, despite four nonzero raw pairs.
    corr = 0.6
    info = sum((1+z*corr)*math.log(1+z*corr)/2 for z in (-1, 1))
    assert corr**2/8 < info < 4*corr**2/2
    print("RI dyadic neighbors, repeated-bit information, raw overcount", count, info, 4*info)


def scores():
    # DG density derivative for Y=X1 X2. The 24-cell integrates up to degree two.
    axes = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    grid = [scale(s, x) for x in axes for s in (-1, 1)]
    grid += list(product((-0.5, 0.5), repeat=4))
    a, b = (0.2, -0.1, 0.4, 0.5), (0.3, 0.2, -0.2, 0.5)
    y = unit((1, 2, 3, -3))

    def density(z):
        return sum((1+dot(a, x))*(1+dot(b, mul(adj(x), z))) for x in grid)/len(grid)

    errors, wrong = [], []
    for axis in axes[1:]:
        h = 1e-5
        direct = (density(mul(rot(h, axis[1:]), y)) -
                  density(mul(rot(-h, axis[1:]), y)))/(2*h)
        first = second = bad = 0
        for x in grid:
            z = mul(adj(x), y)
            first += dot(a, mul(axis, x))*(1+dot(b, z))
            second += (1+dot(a, x))*dot(b, mul(mul(adj(x), axis), y))
            bad += (1+dot(a, x))*dot(b, mul(axis, z))
        errors.extend(abs(direct-a0/len(grid)) for a0 in (first, second))
        wrong.append(abs(direct-bad/len(grid)))
    assert max(errors) < 1e-9 and max(wrong) > 0.01
    print("DG left scores, untransported error", max(errors), max(wrong))


def returns():
    # RH likelihood on a transfer where the measured sector misses a slow bit.
    t, u = 0.71, 0.97
    n, q = 13, 2

    def law(z, m, k, xy):
        return (1+xy*z**k)*(1+xy*z**(m-k))/(4*(1+z**m))

    def ratio(z):
        return (1+z**(2*q))*(1+z**(2*n-2*q))/(1+z**n)**2

    full = seen = 0
    for x, y in product((-1, 1), repeat=2):
        short = law(t, n, q, x*y)
        long = law(t, 2*(n-q), n-q, x*y)
        seen += short**2/long
        for a, b in product((-1, 1), repeat=2):
            full += (short*law(u, n, q, a*b))**2/(long*law(u, 2*(n-q), n-q, a*b))
    assert abs(full-ratio(t)*ratio(u)) < 2e-15 and full > seen+1e-3
    print("RH full likelihood, observed likelihood", full, seen)

    # Short positive test using actual SU(2) radial heat eigenfunctions.
    b = 0.0001
    modes = range(1, 600)
    trace = sum(math.exp(-b*(l*l-1)) for l in modes)
    # Dirichlet heat on (0,pi) conjugates back to the class kernel.
    # Test the free Gaussian against the first 599 sine waves by midpoint sums.
    n = 640
    nodes = [(j+0.5)*PI/n for j in range(n)]
    weights = [math.exp(-((j*PI/n)**2)/(4*b))/math.sqrt(4*PI*b) for j in range(25)]
    overlap = 0
    for l in modes:
        vals = [math.sin(l*x) for x in nodes]
        total = weights[0]*dot(vals, vals)
        for j, weight in enumerate(weights[1:], 1):
            total += 2*weight*dot(vals[j:], vals[:-j])
        overlap += (2*PI/n**2)*math.exp(-b*(l*l-1))*total
    target = math.sqrt(PI)/(2*math.sqrt(2*b))
    assert 0.98 < overlap/target < 1
    assert 0.99 < trace*2*math.sqrt(b/PI) < 1
    assert abs(overlap/trace-1) > 0.25
    print("RH heat, tested overlap, leading overlap", trace, overlap, target)


def conditioning():
    # OE triangular motion, using the original prefixes, with fixed connectors.
    m = 7
    fixed = [unit((i+1, -2, i-1, 2)) for i in range(m+1)]
    factors = [unit((3-i, 1, i, -3)) for i in range(m)]
    axis = unit((1, 2, -1))
    small = rot(1.3/m, axis)
    old = moved = wrong = fixed[0]
    for f, a in zip(factors, fixed[1:], strict=True):
        prefix = mul(mul(adj(old), small), old)
        old = mul(mul(old, f), a)
        moved = mul(mul(moved, mul(prefix, f)), a)
        wrong = mul(mul(wrong, mul(small, f)), a)
    desired = mul(rot(1.3, axis), old)
    errors = norm(diff(moved, desired)), norm(diff(wrong, desired))
    assert errors[0] < 3e-14 and errors[1] > 0.1
    print("OE triangular rotation, omitted conjugation errors", *errors)

    # Conditional Cauchy has the reciprocal density in its exact norm.
    k = (0.02, 1.7, 1.1, 1.18)
    f = [1 - 1/p for p in k]
    square = sum(p*x*x for p, x in zip(k, f, strict=True))/len(k)
    response = dot(diff(k, (1,)*4), f)/4
    inverse = sum(1/p for p in k)/4 - 1
    forward = dot(k, k)/4 - 1
    assert abs(response**2/square-inverse) < 1e-13 and inverse > 20*forward
    print("OE reciprocal norm squared, forward analogue", inverse, forward)


def entropy():
    # FP reference alone. Integrate the group density independently of its
    # two-angle projection and retain the absolute constant in the information.
    b = 0.001
    n = 400
    angles = [(j+0.5)*PI/n for j in range(n)]
    mass = [2*math.sin(x)**2/n for x in angles]
    weights = [math.exp(-(math.sin(x/2)**2)/b) for x in angles]
    z = dot(mass, weights)
    group = sum(p*w/z*math.log(w/z) for p, w in zip(mass, weights, strict=True) if w)
    info = worst = 0
    for i, theta in enumerate(angles):
        total = 0
        for j, phi in enumerate(angles):
            s = math.sin(theta)*math.sin(phi)
            value = (-math.expm1(-s/b))*math.exp(-math.sin((theta-phi)/2)**2/b)*b/(z*s)
            total += mass[j]*value
            if value:
                info += mass[i]*mass[j]*value*math.log(value)
        worst = max(worst, abs(total-1))
    scalar_lead = math.log(PI/b)/2 - 1.5
    group_lead = math.log(2*PI**2) - 1.5*math.log(4*PI*math.e*b)
    assert worst < 1e-12 and abs(info-scalar_lead) < 0.01
    assert abs(group-group_lead) < 0.01 and group > info + 3
    print("FP normalization, angular error, group error", worst, info-scalar_lead,
          group-group_lead)


def loads():
    worst = 0
    counts = []
    for width in (4, 8, 16, 32, 64, 128):
        margin = max(1, width//8)
        tally = {}
        for dest in product(range(-margin, width+margin), repeat=2):
            pos = [0, 0]
            for k in range(width.bit_length()):
                for axis in (0, 1):
                    sign = 1 if dest[axis] >= 0 else -1
                    end = sign*((abs(dest[axis]) << k)//width)
                    while pos[axis] != end:
                        key = (*pos, axis, sign)
                        tally[key] = tally.get(key, 0)+1
                        pos[axis] += sign
            assert tuple(pos) == dest
        counts.append(sum(tally.values()))
        value = max((1+abs(x)+abs(y))*n/width**2 for (x, y, _, _), n in tally.items())
        worst = max(worst, value)
        assert value < 8
        # No load estimate with only one power of the width near the origin.
        assert max(tally.values()) >= width**2/4
    print("WL edge occurrences and maximum weighted load", counts, worst)


def bias():
    # BC using the exact first three moments of the fundamental character
    # on the eight quaternion coordinate poles.
    p = 1e-9
    rows = []
    for bit, rec, prob in ((1, 1, p), (0, 1, (1-p)*p), (0, 0, (1-p)**2)):
        for f in (-2, 2, 0, 0, 0, 0, 0, 0):
            weight = prob*(1+(1-bit)*rec*f/4)/8
            rows.append((weight, (bit-p)/math.sqrt(p*(1-p)), rec, f))
    mass = sum(w*s for w, _, s, _ in rows)
    mean = sum(w*s*f for w, _, s, f in rows)/mass
    den = math.sqrt(sum(w*s*(f-mean)**2 for w, _, s, f in rows))
    centered = sum(w*v*s*(f-mean) for w, v, s, f in rows)/den
    haar = sum(w*v*s*f for w, v, s, f in rows)/den
    assert abs(centered+1/math.sqrt(126)) < 1e-9 and abs(haar) < 1e-9
    print("BC conditional and Haar subtractions", centered, haar)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    assert priority >= 10
    assert all(os.environ.get(name) == "1" for name in
               ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"))
    print("python, nice", sys.version.split()[0], priority)
    for check in (faces, transverse, endpoint, records, scores, returns,
                  conditioning, entropy, loads, bias):
        check()
        memory()
    print("peak bytes", memory())
