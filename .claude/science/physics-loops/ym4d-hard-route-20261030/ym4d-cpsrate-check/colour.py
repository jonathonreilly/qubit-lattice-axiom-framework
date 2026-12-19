"""Check the Neon colouring properties used in row 2160 on 4^4 and 6x4x4x8 tori,
and the connectivity of plaquettes through non-blue links after contracting red groups."""
import itertools
J = {0: 0, 1: 2, 2: 3, 3: 1}
def colour(z, i):
    c = i
    for j in range(4):
        if z[j] % 2: c ^= J[i ^ j]
    return c
for L in [(4, 4, 4, 4), (6, 4, 4, 8)]:
    sites = list(itertools.product(*[range(n) for n in L]))
    def sh(z, i, s=1):
        w = list(z); w[i] = (w[i] + s) % L[i]; return tuple(w)
    for z in sites:
        assert sorted(colour(z, i) for i in range(4)) == [0, 1, 2, 3]
        for i in range(4):
            assert colour(z, i) == colour(sh(z, i, -1), i)  # incoming on same axis, same colour
    plaq = []
    for z in sites:
        for i, j in itertools.combinations(range(4), 2):
            lk = [(z, i), (sh(z, i), j), (sh(z, j), i), (z, j)]
            assert sorted(colour(*l) for l in lk) == [0, 1, 2, 3]
            plaq.append(lk)
    V = len(sites)
    for red, blue in itertools.permutations(range(4), 2):
        # red groups: faces grouped by their red link
        par = {}
        def find(x):
            while par.setdefault(x, x) != x: x = par[x]
            return x
        for k, lk in enumerate(plaq):
            r = [l for l in lk if colour(*l) == red][0]
            par[find(('f', k))] = find(('r', r))
        groups = {find(('f', k)) for k in range(len(plaq))}
        assert len(groups) == V
        # merge through links of the other two colours
        for k, lk in enumerate(plaq):
            for l in lk:
                if colour(*l) not in (red, blue):
                    par[find(('f', k))] = find(('o', l))
        assert len({find(('f', k)) for k in range(len(plaq))}) == 1, (L, red, blue)
    print(f"torus {L}: colouring properties ok; for all 12 (red,blue) choices the V={V} red groups connect through the other two colours")
