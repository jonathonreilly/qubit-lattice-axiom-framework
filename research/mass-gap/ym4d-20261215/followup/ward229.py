"""Exact checks for WD229, including the noncommuting term and an adverse order."""
from itertools import product
from fractions import Fraction as Q
from random import Random

# At a vertex orient eight incident links outward.
# Give each of the 24 face corners a quaternion W at the vertex.
# Rotating the endpoints left by g_i and g_j changes it to g_i W g_j^-1.
# All corners here lie in one complex plane, adequate to test prefix order.
rng = Random(229)
corners = [(i,j,rng.choice([-1,1])) for i in range(8)
           for j in range(i+1,8) if i//2 != j//2]
slope = [0]*8
for i,j,w in corners:   # W = imaginary unit times sign
    slope[i] += w
    slope[j] -= w
assert sum(slope) == 0 and max(slope) > 0
for s in (10, 100, 1000):
    # g = ((s^2-1) + 2s i)/(s^2+1). On a cut face the action
    # difference is (selected_i-selected_j)*w*2s/(s^2+1).
    def prefixes(reverse):
        order = sorted(range(8), key=lambda i:slope[i], reverse=reverse)
        for k in range(9):
            mask = set(order[:k])
            yield sum(((i in mask)-(j in mask))*w*Q(2*s, s*s+1)
                      for i,j,w in corners)
    assert max(prefixes(False)) == 0
    assert max(prefixes(True))*s*s >= s

# Signed rotations give noncommuting SO(3) adjoints of SU(2) links.
side = 3
sites = list(product(range(side),repeat=4))
D = range(4)
def shift(x,i,r):
    return tuple((v+r*(i==j))%side for j,v in enumerate(x))
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def sq(x):
    return dot(x,x)
L = {(x,i):rng.randrange(3) for x in sites for i in D}
def rotate(k,w,sign):
    r,s,t = w
    return [(r,s,t),(r,-sign*t,sign*s),(sign*t,s,-sign*r)][k]
def T(i,f,adj=False):
    out = {}
    for x in sites:
        y = shift(x,i,-1 if adj else 1)
        out[x] = rotate(L[y if adj else x,i],f[y],-1 if adj else 1)
    return out
def diff(i,f,adj=False):
    g = T(i,f,adj)
    return {x:sub(g[x],f[x]) for x in sites}
a = [{x:tuple(rng.randrange(-2,3) for _ in range(3)) for x in sites} for i in D]
grad = [[diff(i,a[j]) for j in D] for i in D]
div = [diff(i,a[i],True) for i in D]
curl2 = sum(sq(sub(grad[i][j][x],grad[j][i][x]))
            for i in D for j in D if i<j for x in sites)
div2 = sum(sum(sum(div[i][x][c] for i in D)**2 for c in range(3)) for x in sites)
grad2 = sum(sq(grad[i][j][x]) for i in D for j in D for x in sites)
comm = 0
for i,j in product(D,repeat=2):
    p = T(i,T(j,a[j],True))
    q = T(j,T(i,a[j]),True)
    comm += sum(dot(a[i][x],sub(p[x],q[x])) for x in sites)
assert comm != 0 and curl2+div2 == grad2+comm
print("prefix order and discrete Hodge terms",curl2,div2,grad2,comm)
