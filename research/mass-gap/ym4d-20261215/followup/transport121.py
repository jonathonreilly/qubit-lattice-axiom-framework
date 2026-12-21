"""Finite self-checks for TR121. No Wilson scale or phase input."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product, permutations
from math import cos, sin


def grid(n):
    return product(range(n), repeat=4)


def runs(x):
    for bit in range(max(x).bit_length()-1, -1, -1):
        h = 1 << bit
        for i, coord in enumerate(x):
            if coord & h:
                yield i, h


def path(x):
    v = [0]*4
    edges = []
    for i, h in runs(x):
        for _ in range(h):
            edges.append((tuple(v), i))
            v[i] += 1
    assert tuple(v) == x
    return tuple(edges)


def test_tree():
    paths = {x: path(x) for x in grid(8)}
    all_edges = set()
    for x, p in paths.items():
        all_edges.update(p)
        for j, (y, _) in enumerate(p):
            assert paths[y] == p[:j]
        for b in (2, 4):
            z = tuple(t//b for t in x)
            expanded = []
            for y, i in path(z):
                v = [b*t for t in y]
                for _ in range(b):
                    expanded.append((tuple(v), i))
                    v[i] += 1
            z0 = tuple(t*b for t in z)
            assert tuple(expanded) == paths[z0] == p[:len(expanded)]
            assert all(tuple(t//b for t in y) == z for y, i in p[len(expanded):])
    assert len(all_edges)+1 == len(paths)


def test_pairing():
    sites = list(grid(2))
    route = {x: set(path(x)) for x in sites}
    dist = {(i,j): sum(abs(a-b) for a,b in zip(i,j)) for i,j in product(sites, repeat=2)}
    common = False
    for a,b,c,d in product(sites, repeat=4):
        ab = route[a] ^ route[b]
        cd = route[c] ^ route[d]
        n = len(ab ^ cd)
        p = min(dist[a,b]+dist[c,d],dist[a,c]+dist[b,d],dist[a,d]+dist[b,c])
        assert n >= p
        if n == 0 and len(ab) and len(cd):
            common = True
    assert common


def test_private():
    # Coarse grid of side four, fine cell side 32, distance scale four.
    b, L = 32, 4
    selected = set()
    coarse = set().union(*(set(path(x)) for x in grid(4)))
    for y, i in coarse:
        for d in range(L//2+1, L+1):
            x = [b*a for a in y]
            x[i] += b-d
            selected.add((tuple(x), i))
    assert len(selected) == len(coarse)*(L//2)

    def face(x,i,j):
        y, z = list(x), list(x)
        y[i] += 1
        z[j] += 1
        return {(x,i), (x,j), (tuple(y),j), (tuple(z),i)}

    def deleted(x):
        return max(min(t % b, (-t) % b) for t in x) <= 2*L

    # Check all incident faces, including those based in neighboring cells.
    for x, i in selected:
        for j in range(4):
            if i == j:
                continue
            y = list(x)
            y[j] -= 1
            for z in (x,tuple(y)):
                assert len(face(z,i,j) & selected) == 1
                assert deleted(z)

    # All descendants of a selected local edge are inside a deleted corner.
    # Enumerate the actual local tree by computing its unique parent from
    # the final set bit, processing in topological lexicographic order.
    touched = set()
    for x in grid(b):
        if not any(x):
            continue
        low = min(t & -t for t in x if t)
        i = max(j for j,t in enumerate(x) if t & low)
        y = list(x)
        y[i] -= 1
        y = tuple(y)
        if y in touched or (y,i) in selected:
            touched.add(x)
            assert deleted(x)
    assert len(touched) >= 4 * (L//2)


def test_haar():
    # S_3 Haar on the four edges of a branched tree.
    group = list(permutations(range(3)))

    def mul(x,y):
        return tuple(x[j] for j in y)

    outcomes = Counter()
    for a,b,c,d in product(group, repeat=4):
        z = mul(a,b)
        outcomes[a,z,mul(a,c),mul(z,d)] += 1
    assert len(outcomes) == len(group)**4 and max(outcomes.values()) == 1
    assert any(mul(x,y) != mul(y,x) for x,y in combinations(group,2))
    # Character bound on the annuli in the one-link estimate.
    for t in (0,1,2,8,100,10**5):
        for u in (1/8,3/16,1/4):
            theta = u / (1+t)**0.5
            for k in range(2,501):
                assert abs(sin(k*theta)/(k*sin(theta))) <= cos(theta)+1e-14


def test_powers():
    for r, cutoff in [(Fraction(0),Fraction(1,6)), (Fraction(1,2),Fraction(4,29))]:
        # M = R^r and R = m^p. At cutoff both endpoint powers agree.
        assert (2+r/2)*cutoff == 1-(4+2*r)*cutoff
        for p in (Fraction(0),cutoff/2,cutoff*99/100):
            b = ((2+r/2)*p + 1-(4+2*r)*p)/2
            assert b > p
            assert (r+2)*p + 2*(p-b) < 0
            assert (r+2)*p + b-1 < 0
            assert (4*r+8)*p + 4*(b-1) < 0
            assert (2*r+4)*p + b-1 < 0


if __name__ == '__main__':
    test_tree()
    test_pairing()
    test_private()
    test_haar()
    test_powers()
    print('TR121 tree, shared edges, private rotations, Haar and power checks pass')
