import itertools, sys, random
sys.path.insert(0, '.')
from geom import *
def endpoints(l): return {l[0], add(l[0], l[1])}
def patch(v):
    cs = [colour(v, i) for i in range(4)]
    i, j = [k for k in range(4) if cs[k] in SEL]
    P = []
    for si in (0, -1):
        for sj in (0, -1):
            c = add(add(v, i, si), j, sj)
            P.append((c, min(i, j), max(i, j)))
    return (i, j), P
for v in itertools.product(range(-2, 3), repeat=4):
    (i, j), P = patch(v)
    # each plaquette's selected sides meet at v
    for p in P:
        ss = [s for s in sides(p) if selected(s)]
        assert len(ss) == 2 and all(v in endpoints(s) for s in ss)
    # mark = 8 perimeter links, all complementary
    from collections import Counter
    m = Counter()
    for p in P:
        for s in comp_sides(p): m[s] += 1
    odd = [s for s, c in m.items() if c % 2]
    assert len(odd) == 8 and all(not selected(s) for s in odd)
    assert all(v not in endpoints(s) for s in odd)
# pivot injectivity: generic form with distinct coefficients; highest midpoint of B_v
coef = (1.0, 1.37, 1.91, 2.53)
for perm in itertools.permutations(range(4)):
    cf = [coef[perm[k]] for k in range(4)]
    seen = {}
    for v in itertools.product(range(-3, 4), repeat=4):
        (i, j), P = patch(v)
        from collections import Counter
        m = Counter()
        for p in P:
            for s in comp_sides(p): m[s] += 1
        odd = [s for s, c in m.items() if c % 2]
        mid = lambda s: sum(cf[k]*(s[0][k] + (0.5 if k == s[1] else 0)) for k in range(4))
        top = max(odd, key=mid)
        hi, lo = (i, j) if cf[i] > cf[j] else (j, i)
        assert top == (add(v, hi), lo), (v, top)
        assert top not in seen, (v, seen.get(top))
        seen[top] = v
print('patch structure and pivot injectivity ok')
