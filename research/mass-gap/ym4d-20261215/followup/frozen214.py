"""FR214. Exhaustive small-grid and exact label controls, Python 3."""
from itertools import product, permutations
from collections import deque
from fractions import Fraction as F


def cross(sites, n, horiz=False, corners=False):
    q = deque(x for x in sites if x[int(horiz)]==0)
    seen = set(q)
    while q:
        p = q.popleft()
        if p[int(horiz)]==n-1:
            return True
        for dx,dy in product((-1,0,1),repeat=2):
            if not corners and dx*dy: continue
            x = (p[0]+dx,p[1]+dy)
            if x in sites and x not in seen:
                q.append(x)
                seen.add(x)
    return False


for n in (2,3):
    pts = list(product(range(n), repeat=2))
    for bits in product((0,1),repeat=n*n):
        good = {x for x,b in zip(pts,bits) if b}
        bad = set(pts)-good
        assert cross(good,n) != cross(bad,n,horiz=True,corners=True)
# Requiring only side contacts on the dual fails.
assert not cross({(0,0),(1,1)},2,horiz=True)
assert not cross({(0,1),(1,0)},2)

for n in range(2,6):
    perms = list(permutations(range(n)))
    # Any ordering sigma maps a centered direction into the distinguished space.
    v = [2*i+1-n for i in range(n)]
    def d(s):
        return v[s[0]]-v[s[1]]
    vsq = F(sum(d(s)**2 for s in perms), 2*len(perms))
    assert vsq == F(sum(x*x for x in v),n-1)
    err = F(1,19)
    transposed = lambda s: tuple(reversed(s))
    crossval = F(sum(d(s)*d(transposed(s)) for s in perms),2*len(perms))
    assert (1-err)*vsq+err*crossval >= (1-2*err)*vsq
    for ref in perms:
        free = [perms[0]] + [ref]*5
        decoded = tuple(next(j for j in range(n) if sum(p[i]==j for p in free)>3)
                        for i in range(n))
        assert decoded == ref
print("grid duality, permutation contrasts and majority passed")
