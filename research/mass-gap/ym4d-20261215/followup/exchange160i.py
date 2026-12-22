"""Finite tests of the assembly and cut of round 160i. Run with check160i's limits."""
from fractions import Fraction as F
import itertools as it
import math

from check160i import edges, free, monitor, move, np, square


def response(shape):
    # Use all faces, including pinned boundary ones, for the first solve.
    vertices = list(it.product(*(range(1, n) for n in shape)))
    all_edges = list(edges(shape))
    index = {e: i for i, e in enumerate(all_edges)}
    interior = [index[e] for e in all_edges if free(shape, e)]
    boundary = [index[e] for e in all_edges if not free(shape, e)]
    d = np.zeros((len(all_edges), len(vertices)))
    for k, (i, x) in enumerate(all_edges):
        for p, sign in [(x, -1), (move(x, i), 1)]:
            if p in vertices:
                d[k, vertices.index(p)] = sign
    curl = []
    for i, j in it.combinations(range(4), 2):
        for x in it.product(*(range(n+(k not in (i, j))) for k, n in enumerate(shape))):
            row = np.zeros(len(all_edges))
            for e, sign in zip(square(i, j, x), (1, 1, -1, -1)):
                row[index[e]] = sign
            curl.append(row)
    curl = np.array(curl)
    ci, cb = curl[:, interior], curl[:, boundary]
    gradient = d[interior]
    assert not np.any(gradient.T@ci.T)
    pin = np.sin(np.arange(len(boundary))*1.23)
    # Minimum Euclidean norm chooses interior co-closure.
    trial = np.linalg.lstsq(ci, -cb@pin, rcond=None)[0]
    lap = ci.T@ci + gradient@gradient.T
    v = np.linalg.solve(lap, trial)
    skin = np.any(cb != 0, axis=1)
    lhs = np.linalg.norm(trial)**2
    rhs = -np.dot(cb@pin, ci@v)
    assert abs(lhs-rhs) < 1.e-9 and lhs > 0.01
    assert np.linalg.norm(gradient.T@trial) < 1.e-10
    assert np.linalg.norm(ci.T@ci@v-trial) < 1.e-10
    assert np.linalg.norm(lap@v+trial) > 0.2
    ratio = np.linalg.norm((ci@v)[skin])/(math.sqrt(min(shape))*np.linalg.norm(trial))
    print("MT", shape, "response residual", abs(lhs-rhs), "scaled trace", ratio)
    monitor()


def adaptive():
    # Adversarial failures at corners, near the boundary, and across scales.
    top, n = 4, 11
    levels = [1, 2, 4]
    chosen, failed, counts = set(), set(), {}
    space = list(it.product(range(n+1), repeat=4))
    for x in space:
        for l in reversed(levels):
            c = tuple(l*(j//l) for j in x)
            if l > 1 and (sum(c)//l+len(set(c))) % 3 != 1:
                failed.add((l, c))
                continue
            chosen.add((l, c))
            counts[l] = counts.get(l, 0)+1
            if l < top:
                p = tuple(2*l*(j//(2*l)) for j in x)
                assert (2*l, p) in failed
            assert max(abs(j-k) for j, k in zip(x, c)) < l
            break
    assert sum(counts.values()) == len(space) and min(counts.values()) > 0
    print("MG dyadic witnesses, vertices by scale", len(chosen), counts)


def wall_count(n, l, belt, extra=False):
    # Count the links in the four-cube strictly above radius n, at most n+l.
    # For a subcube of radius k, a wall condition uses a fixed transverse
    # coordinate on a grid plane. Each link has three such coordinates.
    assert n % l == 0
    j = n+l//2
    def number(k):
        planes = 2*n//l+1+2*int(extra and k >= j)
        return 4*2*k*((2*k+1)**3-(2*k+1-planes)**3)
    return number(j+belt+1)-number(j-belt-1)


def belt_check():
    # Includes a one-step enlargement. An inserted middle wall must fail
    # the same asymptotic ratio test.
    table = []
    for l in [40, 80, 160, 320, 640]:
        n = 10*l
        good = wall_count(n, l, 2)/n**3
        bad = wall_count(n, l, 2, True)/n**3
        table.append((good, bad))
    assert table[-1][0] < table[0][0]/14
    assert table[-1][1] > table[0][1]/4
    print("XC counts / n^3, retained grid vs extra cut", table[0], table[-1])


def powers():
    m, l, w, q = map(lambda v: F(v, 100), [49, 30, 28, 9])
    baseline = min(4*F(38, 100), F(992, 1000)+m)
    assert baseline > F(148, 100)
    sampled = F(148, 100)
    exceptional = 1+m-q
    good4 = min(1+l+q, sampled)
    assert exceptional > good4
    good2 = min(sampled/2, good4-2*l)
    assert (exceptional-4*l+good4)/2 > good2
    prices = [w-l, 1+w-good4, 1-w-good2]
    assert max(prices) == -F(2, 100)
    # Substituting the unrefined fourth-to-second bound breaks the estimate.
    assert 1-w-good4/2 > 0
    print("XC taper powers", prices, "without the response", 1-w-good4/2)


def reset():
    # Each old interior can pick its own overlapping cap. Integrate only once.
    # F0[z][y][x] is the unnormalized weight at uniform y,x.
    f0 = [[[4, 7], [6, 18]], [[3, 8], [1, 11]]]
    f1 = [[2, 5], [4, 9]]
    outside = [3, 11]
    mass0 = mass1 = charged = 0
    for z, b in enumerate(outside):
        mass1 += F(b*sum(f1[z]), 2)
        for y in range(2):
            total = F(sum(f0[z][y]), 2)
            for x, v in enumerate(f0[z][y]):
                mass0 += F(b*v, 4)
                new = (x*y+z) % 2
                ratio = F(f1[z][new], 1)/total
                charged += F(b*v, 4)*ratio/2
    assert charged <= mass1 < 2*charged
    print("XC cap lower, true ratio, omitted mass factor",
          charged/mass0, mass1/mass0, 2*charged/mass0)


if __name__ == "__main__":
    adaptive()
    for dims in [(3, 3, 3, 3), (3, 4, 3, 5), (4, 4, 4, 4)]:
        response(dims)
    belt_check()
    powers()
    reset()
    print("Exchange tests passed, peak bytes", monitor())
