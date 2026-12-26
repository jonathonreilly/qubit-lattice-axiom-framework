"""RC214. Exact diagnostics for the reference law and the shape obstruction."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod


def signs(n):
    return list(product((-1, 1), repeat=n))


def check_heat(n, r):
    # Three bonds, two interior sign rows. List = pair of their sign sums.
    rows = signs(n)
    tagged = {(x,y): defaultdict(F) for x,y in signs(2)}
    ref, true, cross, unstd = [defaultdict(F) for _ in range(4)]
    for a in rows:
        for b in rows:
            B = sum(a),sum(b)
            p = prod((1+r*u*v)/4 for u,v in zip(a,b))
            true[B] += p
            ref[B] += p/(1+r*a[0]*b[0])
            cross[B] += p*(a[0]-a[1])*(b[0]-b[1])/2
            unstd[B] += p*p
            for x,y in signs(2):
                tagged[x,y][B] += p*(1+r*x*a[0])*(1+r*y*b[0])/(1+r**3*x*y)
    assert sum(ref.values()) == sum(true.values()) == 1
    assert all(sum(v.values()) == 1 for v in tagged.values())
    assert any(true[B] != ref[B] for B in true)
    sig2 = max(sum((v[B]-ref[B])**2/ref[B] for B in ref) for v in tagged.values())
    assert r*r*sum(cross.values()) == r**3
    h2 = 0
    for (u,v),p in true.items():
        vs = [F(n*n-w*w,n*(n-1)) for w in (u,v)]
        # Each fixed list has uniform conditional marginals by permutation symmetry.
        one = (cross[u,v]/p)**2/prod(vs) if all(vs) else F(0)
        blocks = [sum(sum(a)==w for a in rows) for w in (u,v)]
        full = unstd[u,v]*prod(blocks)/p**2-1
        assert 0 <= (n-1)*one <= full and one <= 1
        h2 += ref[u,v]*one
    assert r**6 <= (1+sig2)*F(n,n-1)**2*h2
    print("N, r, centered heat, standard under replacement", n, r, r**6, h2)


for n in (2, 3, 4):
    for r in (F(2,5),F(999,1000)):
        check_heat(n,r)

# If all d coordinates have opposite signs aligned straight in the two rows,
# disclosing the complete shape raises the conditional one-step correlation.
r = F(1,2)
a,b = (1+r)**2,(1-r)**2
k = (a-b)/(a+b)
assert k == 2*r/(1+r*r)
for d in (2, 4, 8):
    full = (a**d-b**d)/(a**d+b**d)
    assert full > k
    print("revealed shape", d, full, "coordinate lists only", k)

# Independent pairwise choices would not be a valid assignment.
p = F(2,3)
assert p*p+(1-p)**2 < 1
print("checks passed")
