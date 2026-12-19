"""Round 75. Finite controls, not Wilson limit tests. Standard library only."""

from fractions import Fraction as R
from itertools import product
from math import cos, exp, fsum, isclose, log, pi, sin, sqrt
import os
import resource
import sys


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    assert peak < 2_000_000_000
    return peak


def close(x, y, tol=2e-11):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def sphere():
    # Midpoint quadrature on SU(2) classes. Diagonalize on characters,
    # compare to the pointwise generator before integrating the square.
    angles = [(i + 0.5) * pi / 512 for i in range(512)]
    w = [cos(z) for z in angles]
    weights = [2 * sin(z) ** 2 / len(angles) for z in angles]

    def mean(v):
        return fsum(a * b for a, b in zip(weights, v, strict=True))

    modes = [[sin((k + 1) * z) / sin(z) for z in angles] for k in range(50)]
    close(mean([x*x for x in w]), 0.25)
    for r in (0.5, 2, 6):
        raw = [exp(r*x) for x in w]
        norm = mean(raw)
        p = [a / norm for a in raw]
        coeff = [mean([a*b for a, b in zip(p, v)]) for v in modes]
        score = [-3*r*x + r*r*(1-x*x) for x in w]
        close(mean([a*b for a, b in zip(p, score)]), 0.0)
        half = mean([a*b*b/2 for a, b in zip(p, score)])
        errors = []
        for t in (0.002, 0.001, 0.0005):
            c = [a * exp(-k*(k+2)*t) for k, a in enumerate(coeff)]
            q = [fsum(a*v[i] for a, v in zip(c, modes)) for i in range(len(w))]
            close(mean(q), 1)
            assert min(q) > 0
            scaled = mean([a*log(a/b) for a, b in zip(q, p)]) / (t*t)
            errors.append(abs(scaled / half - 1))
        assert errors[-1] < 0.35 * errors[0] and errors[-1] < 0.02
        print(f"sphere r={r} KL/t^2={scaled:.8f} half-square={half:.8f}")
    for m in (4, 20, 128):
        a0 = mean([sqrt(1-x*x/m) for x in w])
        r = 1e-5/m
        assert 1/(8*m) <= 1-a0 <= 1/(4*m)
        for kind in ("heat", "marked"):
            ends = []
            for target in (0.42*r, 0.38*r):
                lo, hi = 0.0, 30.0
                for _ in range(50):
                    u = (lo+hi)/2
                    if kind == "heat":
                        a = mean([sqrt(1-exp(-6*u)*x*x/m) for x in w])
                    else:
                        a = 1-exp(-u)*(1-a0)
                    if -log(a)/2 > target:
                        lo = u
                    else:
                        hi = u
                ends.append(u)
            assert 0 < ends[0] < ends[1] < 30
            print(f"loop m={m} {kind} m*time endpoints {ends[0]:.7f} {ends[1]:.7f}")
        memory()


def circle():
    # A three-state symmetric positive, strictly diagonally dominant transfer.
    ids = range(3)
    t = [[7, 1, 2], [1, 5, 1], [2, 1, 6]]

    def mul(a, b):
        return [[sum(a[i][j]*b[j][k] for j in ids) for k in ids] for i in ids]

    def trace_power(a, n):
        v = a
        for _ in range(n-1):
            v = mul(v, a)
        return sum(v[i][i] for i in ids)

    k = mul(t, t)
    z = {n: trace_power(t, n) for n in (4, 8, 12)}
    p = {(i, j): R(k[i][j]**2, z[4]) for i, j in product(ids, repeat=2)}
    u = {(i, j, l, h): R(k[i][j]*k[j][l]*k[l][h]*k[h][i], z[8])
         for i, j, l, h in product(ids, repeat=4)}
    assert sum(p.values()) == sum(u.values()) == 1
    marginal = {a: sum(y for v, y in u.items() if v[:2] == a) for a in p}
    assert sum(marginal[a]**2/p[a] for a in p) == R(z[4]*z[12], z[8]**2)
    clean = log(z[4]**2/z[8])
    for both in (False, True):
        for eps in (R(0), R(1, 4), R(1)):
            def blurred(table):
                for pos in range(0 if both else 1, len(next(iter(table))), 1 if both else 2):
                    table = {v: (1-eps)*y + eps*sum(
                        table[v[:pos]+(i,)+v[pos+1:]] for i in ids)/3
                             for v, y in table.items()}
                return table

            q, long = blurred(p), blurred(u)
            a = {v: q[v[:2]]*q[v[2:]] for v in u}
            root = {(i, j, l, h): sqrt(y*a[i, h, l, j])
                    for (i, j, l, h), y in a.items()}
            affinity = fsum(root.values())
            kl = fsum(y*log(y/a[v]) for v, y in long.items())
            extra = fsum(y*log(y*affinity/root[v]) for v, y in long.items())
            close(kl, -log(affinity)+extra)
            assert -1e-12 <= clean-kl <= clean+log(affinity)+1e-12
            assert affinity/exp(-clean) <= sum(
                marginal[v]*(q[v]/p[v])**2 for v in p)+1e-12
            h = [[sqrt(q[i, j]) for j in ids] for i in ids]
            rho = mul(h, list(zip(*h)))
            close(affinity, trace_power(rho, 2))
            edge = {v: fsum(x for w, x in root.items() if w[:2] == v)/affinity for v in p}
            close(fsum(edge[v]**2/q[v] for v in q), trace_power(rho, 3)/affinity**2)
            if eps == 0:
                close(clean, kl)
            elif eps == 1:
                close(affinity, 1)
                if both:
                    close(kl, 0)
                else:
                    # Untouched pins retain their joint law, even at complete noise.
                    def left(table):
                        return {(i, l): sum(table[i, j, l, h] for j, h in product(ids, repeat=2))
                                for i, l in product(ids, repeat=2)}
                    short = {(i, j, l, h): p[i, j]*p[l, h]
                             for i, j, l, h in product(ids, repeat=4)}
                    marginal_u, marginal_p = left(u), left(short)
                    close(kl, fsum(y*log(y/marginal_p[v]) for v, y in marginal_u.items()))
                    assert kl > 0.01
                print(f"circle both={both} terminal KL={kl:.9f}")
            else:
                # For all four heated pins this excess vanishes at complete noise.
                assert extra > 1e-6
                print(f"circle both={both} extra KL={extra:.9f} clean={clean:.9f}")


def alternate():
    # Enumerate every path first, without using a bridge normalization.
    t = [[7, 1, 2], [1, 5, 1], [2, 1, 6]]
    mark = [[0, 2, 0], [0, 1, 3], [1, 0, 0]]
    ids = range(3)
    k = [[sum(t[i][a]*t[a][j] for a in ids) for j in ids] for i in ids]
    r4 = [[sum(k[i][a]*k[a][j] for a in ids) for j in ids] for i in ids]

    def path_weight(path):
        v = 1
        for i, j in enumerate(path):
            v *= t[path[i-1]][j]
        return v

    paths = {v: path_weight(v) for v in product(ids, repeat=8)}
    z8 = sum(paths.values())
    z4 = sum(path_weight(v) for v in product(ids, repeat=4))
    endpoints = list(product(ids, repeat=2))
    q = {(x, z): R(r4[x][z]**2, z8) for x, z in endpoints}
    mu = {x: R(r4[x][x], z4) for x in ids}
    nu = {x: sum(q[x, z] for z in ids) for x in ids}
    cost = -fsum(v*log(r4[x][z]**2/(r4[x][x]*r4[z][z])) for (x, z), v in q.items())
    keep = fsum(v*log(v/(mu[x]*mu[z])) for (x, z), v in q.items())
    close(cost+keep, log(z4*z4/z8))
    psi = [1.0]*3
    for _ in range(100):
        v = [sum(t[i][j]*psi[j] for j in ids) for i in ids]
        top = max(v)
        psi = [x/top for x in v]
    marginal = fsum(nu[i]*log(nu[i]/mu[i]) for i in ids)
    transition = fsum(p*log(p*top**4*psi[x]/(nu[x]*r4[x][z]*psi[z]))
                      for (x, z), p in q.items())
    drop = log(z4*top**4/z8)
    close(cost/2+marginal+transition, drop)
    assert min(cost, marginal, transition) > 0

    def odd(v, j):
        def one(y, a):
            return R(sum(mark[y][l]*t[l][a] for l in ids), t[y][a])
        return one(v[j], v[j-1])-one(v[j], v[j+1])

    pred = {(x, z): R(sum(k[z][i]*(mark[i][j]-mark[j][i])*k[j][x]
                            for i, j in endpoints), r4[x][z]) for x, z in endpoints}
    observed = dict.fromkeys(endpoints, R())
    opposite = R()
    for v, weight in paths.items():
        a, b = odd(v, 2), odd(v, 6)
        observed[v[0], v[4]] += weight*a
        opposite -= weight*a*b
    assert all(observed[key]/z8 == q[key]*pred[key] for key in endpoints)
    assert opposite/z8 == sum(q[key]*pred[key]**2 for key in endpoints) > 0

    def entropy(*js):
        bins = {}
        for v, wt in paths.items():
            label = tuple(v[j] for j in js)
            bins[label] = bins.get(label, 0)+wt
        return -fsum(w/z8*log(w/z8) for w in bins.values())

    info = {j: 2*entropy(0)-entropy(0, j) for j in range(1, 5)}
    step = {j: entropy(0, 1)+entropy(0, j)-entropy(0)-entropy(0, 1, j)
            for j in range(2, 8)}
    for j in range(2, 5):
        close(info[j-1]-info[j], step[j]-step[9-j])
    assert cost/2 >= info[2]-info[4] >= step[3]-step[4] > 0
    print(f"6561 paths, alternating cost={cost:.9f} drop={drop:.9f}")
    print(f"opposite odd covariance with reversed sign={opposite/z8}, exact")


def strip():
    # Three central signs, two reflected halves, exterior selecting a second law.
    rows = list(product(range(2), repeat=3))
    arcs = range(3)
    groups = ((0, 2), (1,))

    def weight(x, a, env):
        return 1 + (2*a + 5*x[0] + x[1]*x[2] + (a+1)*x[2] + env*(x[1]+a)) % 7

    def total(x, env):
        return sum(weight(x, a, env) for a in arcs)

    def row_law(env):
        z = sum(total(x, env)**2 for x in rows)
        return {x: R(total(x, env)**2, z) for x in rows}

    def half(x, a, env):
        return R(weight(x, a, env), total(x, env))

    q = row_law(0)
    kernel = {}
    for x, a, c in product(rows, arcs, arcs):
        def s(b, d):
            value = R()
            for group in groups:
                ys = [y for y in rows if all(x[i] == y[i] for i in range(3) if i not in group)]
                value += sum(R(weight(y, b, 0)*weight(y, d, 0),
                               weight(x, b, 0)*weight(x, d, 0)) for y in ys)/len(ys)-1
            return value

        kernel[x, a, c] = sum(half(x, b, 0)*half(x, d, 0) *
                              (s(a, c)-s(a, d)-s(b, c)+s(b, d))
                              for b, d in product(arcs, repeat=2))
    assert sum(q[x]*half(x, a, 0)*half(x, c, 0)*v
               for (x, a, c), v in kernel.items()) == 0
    for eps in (R(0), R(1, 5), R(1)):
        lhs, rhs = R(), R()
        for env, x, y in product(range(2), rows, rows):
            mass = row_law(env)[x]/2
            for i in range(3):
                mass *= eps/2 + (1-eps)*(x[i] == y[i])
            if not mass:
                continue
            lhs += mass * sum(half(x, a, env)*half(x, c, env)*kernel[y, a, c]
                              for a, c in product(arcs, repeat=2))
            for group in groups:
                for z in rows:
                    if any(y[i] != z[i] for i in range(3) if i not in group):
                        continue
                    pred = sum(half(x, a, env)*R(weight(z, a, 0), weight(y, a, 0))
                               for a in arcs)
                    ratio = R(total(z, 0), total(y, 0))
                    assert ratio**2 == q[z]/q[y]
                    rhs += mass*(pred-ratio)**2/2**len(group)
        assert 0 < lhs == rhs
        print(f"strip replacement={eps} exact centered cross and error={lhs}")


def masks():
    # Exhaust the two mask stages on five dependent bits.
    sites = frozenset(range(5))
    rows = list(product(range(2), repeat=5))
    raw = [1+(7*x[0]*x[2]+3*x[1]+x[3]*x[4]+5*sum(x)) % 11 for x in rows]
    subsets = [frozenset(i for i in sites if x[i]) for x in rows]
    h = {}
    for subset in subsets:
        bins = {}
        for x, wt in zip(rows, raw):
            v = tuple(x[i] for i in sorted(subset))
            bins[v] = bins.get(v, 0)+wt
        h[subset] = -fsum(w/sum(raw)*log(w/sum(raw)) for w in bins.values())

    def cost(d):
        return fsum(h[(sites-d) | {i}]-h[sites-d]-h[sites]+h[sites-{i}] for i in d)

    def prob(d, p):
        v = 1
        for i in sites:
            v *= p[i] if i in d else 1-p[i]
        return v

    q = [1, 0.8, 0.65, 0.3, 0.12]
    first = final = 0
    for d in subsets:
        known = sites-d
        dual = h[sites]-h[known]-fsum(h[sites]-h[sites-{i}] for i in d)
        chain = 0
        for i in sorted(d):
            chain += h[known | {i}]-h[known]-h[sites]+h[sites-{i}]
            known = known | {i}
        close(chain, dual)
        thinned = fsum(cost(e) for e in subsets if e <= d)/2**len(d)
        assert -1e-12 <= thinned <= dual+1e-12
        first += dual*prob(d, q)
        final += thinned*prob(d, q)
    close(final, fsum(cost(d)*prob(d, [v/2 for v in q]) for d in subsets))
    print(f"32 masks, mean dual={first:.9f} after reveal={final:.9f}")


if __name__ == "__main__":
    if not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) < 1:
        raise RuntimeError("Use positive nice priority and enable assertions")
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[key] == "1"
    for test in (sphere, circle, alternate, strip, masks):
        test()
        memory()
    print("All finite controls passed")
    print(f"Peak resident bytes {memory()}", file=sys.stderr)
