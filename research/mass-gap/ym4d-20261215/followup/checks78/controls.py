"""Round 78 deterministic finite checks. No Wilson simulation or limit inference."""

from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, fsum, log, sqrt


def close(x, y, tol=2e-12):
    assert abs(x-y) <= tol, (x, y)


def entropy(rows, keys):
    dist = defaultdict(float)
    for values, mass in rows:
        dist[tuple(values[k] for k in keys)] += mass
    return -fsum(p*log(p) for p in dist.values() if p)


def info(rows, x, y, z=()):
    return (entropy(rows, x+z) + entropy(rows, y+z)
            - entropy(rows, x+y+z) - entropy(rows, z))


def subsets(sites):
    for n in range(len(sites)+1):
        yield from combinations(sites, n)


def integral(a, b, p):
    # Direct polynomial integral of u^a (1-u)^b between 0 and p.
    return fsum((-1)**k * comb(b, k) * p**(a+k+1)/(a+k+1)
                for k in range(b+1))


def priority():
    # Six biased correlated starting bits and a parity-sensitive distant label.
    sites = tuple(range(6))
    rows = []
    for bits in product(range(2), repeat=6):
        mass = 1 + 2*sum(bits[i] == bits[i-1] for i in sites)
        label = (0.86 if sum(bits[:4]) % 2 else 0.19) + 0.04*bits[5]
        rows.extend([(bits+(0,), mass*(1-label)), (bits+(1,), mass*label)])
    total = fsum(w for _, w in rows)
    rows = [(x, w/total) for x, w in rows]
    gains = {s: info(rows, s, (6,)) for s in subsets(sites)}
    for p in (0.07, 0.33, 0.92, 1.0):
        direct = fsum(gains[s]*p**len(s)*(1-p)**(6-len(s))
                      for s in subsets(sites))
        ordered = 0.0
        for i in sites:
            for s in subsets(tuple(k for k in sites if k != i)):
                ordered += info(rows, (i,), (6,), s)*integral(len(s), 5-len(s), p)
        close(direct, ordered)
    # The remote record can be less useful than the omitted local context.
    twins = [((0, 0, 0), .25), ((0, 0, 1), .25),
             ((1, 1, 0), .25), ((1, 1, 1), .25)]
    diff = entropy(twins, (0, 1))-entropy(twins, (1,))
    diff -= entropy(twins, (0, 2))-entropy(twins, (2,))
    close(diff, -log(2))
    print(f"WD78/MR78 priority integrals 4/4, signed local difference {diff:.9f}")


def kernels():
    # Reversible, strictly diagonally dominant. Its two-class projection
    # is not Markov. Time powers use matrix multiplication on whole states.
    k = [[.65, .30, .05], [.30, .62, .08], [.05, .08, .87]]
    full, small = range(3), range(2)
    classes = ((0,), (1, 2))
    pi = [len(s)/3 for s in classes]
    powers = [[[float(i == j) for j in full] for i in full]]
    for _ in range(10):
        prev = powers[-1]
        powers.append([[fsum(prev[i][a]*k[a][j] for a in full)
                        for j in full] for i in full])

    def mh(t, a, h):
        return fsum(powers[t][x][h] for x in classes[a])/pi[a]

    def tloc(t, a, b):
        return fsum(mh(t, a, h) for h in classes[b])/len(classes[b])

    for j in (3, 4, 6):
        abc = []
        for a, b, c in product(small, small, full):
            prob = fsum(powers[2][x][y]*powers[j-2][y][c]/3
                        for x, y in product(classes[a], classes[b]))
            abc.append(((a, b, c), prob))
        defect = info(abc, (0,), (2,), (1,))
        assert defect > 1e-7
        cap = 1.7

        def trunc(a, b):
            return fsum(mh(1, a, h)*mh(1, b, h)/3 for h in full
                        if max(mh(1, a, h), mh(1, b, h)) <= cap)

        delta = fsum(pi[a]*mh(1, a, h)/3 for a, h in product(small, full)
                     if mh(1, a, h) > cap)
        assert 0 < delta < 1
        kl = true = true_root = mark = mark_root = loss = 0.0
        for (a, b, c), prob in abc:
            ab, ac, bc = tloc(2, a, b), mh(j, a, c), mh(j-2, b, c)
            rp = pi[a]*pi[b]*ab*bc/3
            kl += prob*log(prob/rp)
            omega = trunc(a, b)/ab
            loss += prob*(1-omega)
            mark += rp*omega*ac
            true += prob*log(1+omega*ac)
            keep = float(ab <= 1.25)
            mark_root += rp*keep*sqrt(ac)
            true_root += prob*log(1+keep*sqrt(ac))
        close(kl, defect)
        assert 0 < loss <= 2*delta + 1e-13
        assert true <= kl + log(1+mark) + 1e-13
        assert true_root <= kl + log(1+mark_root) + 1e-13

        def trace(n):
            return fsum(pi[a]*pi[b]*trunc(a, b)*tloc(n, b, a)
                        for a, b in product(small, repeat=2))

        close(mark, trace(2*j-2))
        assert abs(mark-trace(2*j-3)) > 1e-7
        # The centered local space is one dimensional.
        op2 = fsum(pi[a]*tloc(2*j-4, a, a) for a in small)-1
        assert mark_root <= 1+sqrt(1.25*op2)+1e-13
        print(f"TR78/MR78 j={j} conditional cost {defect:.9f}, "
              f"trace {mark:.9f}, wrong power error {abs(mark-trace(2*j-3)):.9f}")

    # Whole separating state x and extra future reading y at distance 4.
    # Compare conditional variance to a diagonal event on two copies.
    var = shared = ordinary = 0.0
    for x, y, a in product(full, full, small):
        joint = powers[4][x][y]/3
        cond = fsum(k[x][z]*powers[3][z][y] for z in classes[a])/powers[4][x][y]
        base = fsum(k[x][z] for z in classes[a])
        var += joint*(cond-base)**2
        shared += joint*cond**2
        ordinary += joint*base**2
    close(var, shared-ordinary)
    assert var > 1e-5
    # If y and a new y' were drawn independently at x the gain would vanish.
    print(f"QJ78 shared-label excess {shared-ordinary:.9f}, independent gain 0")

    # Test reflection at an intervening plane and averaging on a common record.
    t = 4
    discrepancy = cost = 0.0
    for y, x, a in product(full, full, small):
        # Given the center x and the future state y two steps later.
        pre = fsum(k[z][x] for z in classes[a])
        post = fsum(k[x][z]*k[z][y] for z in classes[a])/powers[2][x][y]
        common = fsum(k[x][z] for z in classes[a])
        close(pre, common)
        mass = powers[2][x][y]/3
        discrepancy += mass*(pre-post)**2/pi[a]
        cost += mass*post*log(post/common)
    projected = fsum(pi[a]*(mh(3, a, y)-mh(1, a, y))**2/3
                     for a, y in product(small, full))
    assert 0 < projected <= discrepancy <= 2*cost/min(pi)
    print(f"PW78 shift cost {projected:.9f}, before projection {discrepancy:.9f}")
    for a in small:
        f = [[mh(1+2*n, a, y) for y in full] for n in range(t)]
        lhs = fsum((fsum(row[y] for row in f)/t-1)**2 for y in full)/3
        rhs = fsum(tloc(2*abs(i-h), a, a)-1 for i, h in product(range(t), repeat=2))/t**2
        assert 0 < lhs < rhs
    print("PW78 averaged density below raw return for both classes")


def costs():
    # QJ78 (4)-(5): a noisy parity correlation within a product reference.
    for bias in (.2, .75):
        rows = [(x, (1+bias*(-1)**sum(x))/8) for x in product(range(2), repeat=3)]
        cost = 3*log(2)-entropy(rows, (0, 1, 2))
        marginal = sum(log(2)-entropy(rows, (i,)) for i in range(3))
        rest = sum(log(2)-entropy(rows, (0, 1, 2))
                   + entropy(rows, tuple(j for j in range(3) if i != j)) for i in range(3))
        close(marginal, 0)
        close(rest, 3*cost)
        assert cost > 0
    print("QJ78 conditioning on every other patch overcharges parity by factor 3")

    rows = []
    for y, t, w in product(range(2), repeat=3):
        prob = .5*(.78 if t == y else .22)*(.84 if w == t else .16)
        rows.append(((y, t, w), prob))
    left, right = info(rows, (0,), (2,)), info(rows, (0,), (1,), (2,))
    alpha = 2*.16
    close(left+right, info(rows, (0,), (1,)))
    assert 0 < left <= (1-alpha)*right/alpha
    print(f"QJ78 missing-site information {left:.9f}, upper {(1-alpha)*right/alpha:.9f}")


def cycles():
    # Enumerate the actual nearest neighbor edges and prune leaves.
    dirs = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    zero = (0, 0, 0)
    neighbors = [u for u in product(range(-1, 2), repeat=3) if u != zero]
    counts = Counter()
    for a, b in combinations(neighbors, 2):
        graph = defaultdict(set)
        for v in (zero, a, b):
            for direction in dirs:
                w = tuple(x+y for x, y in zip(v, direction))
                graph[v].add(w)
                graph[w].add(v)
        while leaves := [x for x in graph if len(graph[x]) <= 1]:
            x = leaves[0]
            for y in graph.pop(x):
                graph[y].remove(x)
        assert all(len(row) == 2 for row in graph.values())
        counts[len(graph)] += 1
    assert counts == {0: 313, 4: 9, 6: 3}
    print(f"ER78/CY78 pruned cycles {sorted(counts.items())}")

    # Binary analogue of the 2 by 1 rectangle control. Six boundary
    # links, five distinct bases because two outgoing links meet at one.
    rows = []
    for edges in product(range(2), repeat=6):
        for y in range(2):
            rows.append((edges+(y,), (1+.5*(-1)**(sum(edges)+y))/128))
    bases = ((0, 1), (2,), (3,), (4,), (5,))
    vals = {}
    for mask in subsets(tuple(range(5))):
        slots = tuple(i for s in mask for i in bases[s])
        vals[mask] = info(rows, slots, (6,))
        if len(mask) < 5:
            close(vals[mask], 0)
    full = vals[tuple(range(5))]
    assert full > 0
    for p in (.2, .5, .9):
        mean = fsum(v*p**len(s)*(1-p)**(5-len(s)) for s, v in vals.items())
        close(mean, p**5*full)
    print(f"CY78 rectangle label full information {full:.9f}, logarithmic slope 5")


if __name__ == "__main__":
    priority()
    kernels()
    costs()
    cycles()
