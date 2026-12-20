"""TC113. Exact small-dimensional controls. Uses the Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

def pure_kernel(g, h, x):
    gg, hh, gh = [sum(a*b for a,b in zip(u,v)) for u,v in ((g,g),(h,h),(g,h))]
    assert gh == 0
    # Positive semidefinite half-circle kernel with eigenvalues 1,x.
    return [[F(a*b,gg)+x*F(c*d,hh) for b,d in zip(g,h)] for a,c in zip(g,h)]

def purity(m, a, d):
    # Partial trace, two sites per row. Sets encoded by two-bit masks.
    n = isqrt(len(m))
    assert n*n == len(m)
    L, R = {}, {}
    for i,j in product(range(len(m)), repeat=2):
        v = divmod(i,n)+divmod(j,n)
        use = a+4*d
        l,r = tuple(v[k] for k in range(4) if use>>k & 1), tuple(v[k] for k in range(4) if not(use>>k & 1))
        L.setdefault(l,{})[r] = m[i][j]
        R[r] = 1
    return sum(sum(x[k]*y[k] for k in R)**2 for x,y in product(L.values(), repeat=2))

def swap(m,a,d):
    n = isqrt(len(m))
    pairs = list(product(range(len(m)),repeat=2))
    def turn(p,a):
        x,y = p
        u,v = x//n,x%n
        w,z = y//n,y%n
        if a&1: u,w = w,u
        if a&2: v,z = z,v
        return n*u+v,n*w+z
    return sum(m[i][j]*m[k][l]*m[p][r]*m[q][s]
               for (i,k),(j,l) in product(pairs, repeat=2)
               for (p,q),(r,s) in [(turn((i,k),a),turn((j,l),d))])

def check(m, x, full=False):
    assert min(map(min,m))>0
    q = {(a,d):purity(m,a,d) for a,d in product(range(4), repeat=2)}
    for (a,d),z in q.items():
        assert z==q[d,a]==q[3-a,3-d]
        if full: assert z==swap(m,a,d)
    p = (1+x**4)/(1+x*x)**2
    assert q[0,0] == (1+x*x)**2 and q[0,3] == q[0,0]*p
    def odds(a,b,d,e):
        z,w,y,r = q[a,d],q[b,d],q[a,e],q[b,e]
        # Covariance determinant for unbalanced fugacities 2,3.
        t=z+2*w+3*y+6*r
        assert 6*r/t-(2*w+6*r)*(3*y+6*r)/t**2==6*(z*r-w*y)/t**2
        return z*r/(w*y)
    raw, paired = [],[]
    for (a,b),(d,e) in product(((0,1),(1,3)),repeat=2):
        raw.append(odds(a,b,d,e))
        paired.append(raw[-1]*odds(a,b,3-e,3-d))
    def multiply(vals):
        z=1
        for v in vals: z*=v
        return z
    assert multiply(raw)==p**-2 and multiply(paired)==p**-4
    return p,raw,paired

g,h=[2,1,1,2],[1,-2,-2,1]
for x in (F(0),F(1,128),F(1,17),F(1,3)):
    p,raw,paired=check(pure_kernel(g,h,x),x,True)
    assert all(r==1/p for r in paired)
    if x==0: assert all(r==1 for r in raw)
    else: assert raw[0]>1 and raw[1]<1
print("Two bits: all 16 contractions coincide for each of four rational kernels.")
print("Opposite signs before reversal. Every paired exponential equals 1/P.")
# The leading coefficient follows by differentiating the partial purity at zero.
G=[[2,1],[1,2]]
mix=sum(G[i][j]*G[k][j]*G[k][l]*h[2*i+l] for i,j,k,l in product(range(2),repeat=4))
assert mix==-24 and 4*F(mix,82)**2==F(576,1681)
# Vector h is the residual from projecting e_(0,1) onto g.
g=[60,1,1,1,1,1,1,1,40]
norm=sum(v*v for v in g)
h=[norm*(i==1)-v for i,v in enumerate(g)]
x=F(1,64)
p,raw,paired=check(pure_kernel(g,h,x),x)
assert paired[1]<1
print("Two trits: strictly negative reversed-average off-diagonal at x=1/64.")
print("Independent product and slow sign limits are analytical controls.")
# The sparse limiting template in section 4 before the strict-positivity perturbation.
# Integer g has normalized Schmidt probabilities 1/2,1/8,1/8,1/8,1/8,0.
n=6
g=[(2 if i==0 else int(i<5))*(i==j) for i,j in product(range(n),repeat=2)]
h=[int(i==0 and j==5) for i,j in product(range(n),repeat=2)]
x=F(1,2)
m=pure_kernel(g,h,x)
q=F(1,4)+F(4,64)
for mask,even,odd in [(0,q+x**3+x**4,x**3),(1,q*q+x**4+x**4,x**4)]:
    a=purity(m,1,mask)
    b=purity(m,1,3-mask)
    assert (a+b)/2==even and (a-b)/2==odd
print("Six symbols: both sector formulas match direct partial traces.")
