"""Exact shifted-grid counts and power checks for SR40. Python 3."""
from fractions import Fraction as Q
from itertools import product

def side(x, offset, n):
    # Side containing x and its forward neighbors, capped by a parent 2n.
    return max(2 * ((i + k + 1) & -(i + k + 1)) for i, k in zip(x, offset))

def seams(n):
    # Average over all shifts via the exact maximum distribution.
    points = range(n)
    second = sum(side((0,)*4, u, n)**2 for u in product(points, repeat=4))
    assert second <= 32*n**5
    # A seam transverse to the face array runs along the whole plane.
    bad = [side((i,j,0,0), (0,0,n-1,0), n) for i, j in product(points, repeat=2)]
    assert set(bad) == {2*n} and sum(x*x for x in bad) == 4*n**4
    print("side", n, "E scale^2 / n", Q(second,n**5), "pinned / n", 4*n)

def margins(a):
    # v=lambda^a. Powers relative to sqrt(v), or to v^(-3/2) for one row.
    d = {"res":3*a-Q(7,4), "coeff":3*a-2, "path":2*a-1,
         "curl":3*a/2-1, "merge":2*a-1}
    m = {k:v-a/2 for k,v in d.items()}
    m.update(rowres=5*a/2-Q(7,4), row=3*a/2-1)
    return m

for n in [4,8,16]:
    seams(n)
for a in [Q(1,2),Q(2,3)]:
    m = margins(a)
    assert max(m.values()) <= 0
    print(a, "relative powers", " ".join(f"{k}={v}" for k,v in m.items()))
assert margins(Q(7,10))["merge"] > 0
assert 3*Q(2,3)/2-Q(1,2)-Q(2,3)/2 > 0  # Hessian without curl
assert 4 - 3*Q(4,3) == 0 and 4-Q(11,4)*Q(4,3) > 0
print("Rejections: bigger surface, Hessian without curl, old scale at 4/3")
