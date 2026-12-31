"""BK316. Exact finite geometry and coefficient tests. Run with Python 3."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial


def lattice(shape):
    def shift(x, i):
        return x[:i] + ((x[i] + 1) % shape[i],) + x[i + 1:]

    faces = {}
    incidence = defaultdict(set)
    for x in product(*(range(n) for n in shape)):
        for i, j in combinations(range(4), 2):
            p = (x, i, j)
            faces[p] = ((x, i), (shift(x, i), j), (shift(x, j), i), (x, j))
            for e in faces[p]:
                incidence[e].add(p)
    return faces, incidence, shift


def core_test(shape):
    faces, incidence, shift = lattice(shape)
    origin = (0,) * 4
    count = 0
    for i, j in combinations(range(4), 2):
        p = (origin, i, j)
        cores = set()
        for around in product(*(incidence[e] - {p} for e in faces[p])):
            support = {p, *around}
            assert len(support) == 5
            edges = Counter(e for q in support for e in faces[q])
            single = [e for e, m in edges.items() if m == 1]
            assert single
            # Exhaust all possible sixth faces containing the first open edge.
            for q in incidence[single[0]] - support:
                if all(m != 1 for m in (edges + Counter(faces[q])).values()):
                    cores.add(frozenset(support | {q}))
        cubes = set()
        for k in set(range(4)) - {i, j}:
            axes = {i, j, k}
            for direction in (1, -1):
                x = list(origin)
                x[k] = 0 if direction == 1 else shape[k] - 1
                x = tuple(x)
                cube = set()
                for m in axes:
                    ij = sorted(axes - {m})
                    cube.update((y, *ij) for y in (x, shift(x, m)))
                cubes.add(frozenset(cube))
        assert cores == cubes
        for core in cores:
            edges = Counter(e for q in core for e in faces[q])
            vertices = {y for x, m in edges for y in (x, shift(x, m))}
            assert set(edges.values()) == {2}
            assert len(vertices) - len(edges) - len(core) == -10
        count += len(cores)
    return Q(count, 6)


def flip_test(shape):
    faces, _, _ = lattice(shape)
    return all(sum(sum(x[:m]) for x, m in es) % 2 == 1 for es in faces.values())


def multiply(p, q):
    return [sum(p[j] * q[i-j] for j in range(i+1)) for i in range(7)]


def coefficient_test(cubes):
    # Haar moments are Catalan numbers divided by 4^n for order 2n.
    m = [Q(0)] * 7
    for n in range(4):
        m[2*n] = Q(comb(2*n, n), (n+1)*4**n*factorial(2*n))
    whole = [Q(1)] + [Q(0)] * 6
    for _ in range(6):
        whole = multiply(whole, m)
    whole[6] += cubes * Q(1, 1024)
    # Recover log coefficients by Z' = (log Z)' Z.
    log = [Q(0)]
    for n in range(1, 7):
        log.append(whole[n] - sum((j * log[j] * whole[n-j] for j in range(1, n)), Q(0))/n)
    assert log[2:6] == [Q(3,4), 0, -Q(1,64), 0]
    assert log[6] == Q(7,1536)
    k = Q(9,2)
    f = [k/n if n % 2 else Q(0) for n in range(7)]
    composed = [Q(0)] * 7
    for a in reversed(log):
        composed = multiply(composed, f)
        composed[0] += a
    assert composed[6]/k == 23*k/60-k**3/48+7*k**5/1536
    # Upper by alternating sums. The Machin formula uses atan(1/5) from below.
    g_upper = sum(Q((-1)**n, (2*n+1)**2) for n in range(9))
    pi_lower = 16*(Q(1,5)-Q(1,375))-Q(4,239)
    assert g_upper < Q(92,100) and pi_lower > Q(314,100)
    cosine = sum(Q((-1)**j, 3*(2*j+1)) for j in range(3))
    assert cosine == Q(13,45)
    ceiling = 12*(2*Q(92,100)+cosine)/Q(314,100)
    assert composed[6]/k > ceiling
    # Omitting the closed-surface term loses the strict inequality.
    assert composed[6]/k-cubes*k**5/1024 < ceiling
    print('sixth coefficient per site', log[6], 'strict margin at k=9/2', composed[6]/k-ceiling)


if __name__ == '__main__':
    for shape in ((5, 5, 5, 5), (6, 6, 6, 5)):
        measure = core_test(shape)
        assert measure == 4
    assert flip_test((6, 6, 6, 2)) and flip_test((6, 6, 6, 5))
    assert not flip_test((5, 5, 5, 5))
    coefficient_test(measure)
    print('finite cube, parity and strip coefficient checks passed')
