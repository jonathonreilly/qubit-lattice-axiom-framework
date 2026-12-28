"""RD236 finite identities and perturbations. Run with python3 return236.py."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

I = range(3)
psi = [F(j, 3) for j in (1, 2, 2)]
pi = [z*z for z in psi]
# Orthogonal centered directions with squared norms 8 and 8/9.
f, g = [8,-1,-1], [0,1,-1]
lam = F(5,7)
def kernel(t,x,y):
    return 1 + F(f[x]*f[y],8*2**t) + F(9*g[x]*g[y],8*3**t)
def tau(t):
    return F(1,4**t)+F(1,9**t)
T = [[lam*psi[x]*psi[y]*kernel(1,x,y) for y in I] for x in I]
assert all(z>0 for row in T for z in row)
@lru_cache(None)
def arc(t,x,y):
    if t == 1:
        return T[x][y]
    return sum(arc(t//2,x,z)*arc(t-t//2,z,y) for z in I)
def scores(a):
    s = sum(t*t for t in a)
    x,y = a[0]-a[2],a[1]-a[3]
    u,v = (x*x+y*y)/s,(x-y)**2/s
    assert 0<=u<=1 and 0<=v<=2*u
    return u,v

def check(b,m,l):
    R = 2*m+2*l
    Z = sum(arc(2*b,x,x) for x in I)
    assert Z == lam**(2*b)*(1+tau(b))
    index = list(product(range(2),repeat=2))
    total = [F(0)]*8
    for w in product(I,repeat=4):
        X,Y = w[:2],w[2:]
        a = [kernel(b,X[i],Y[j]) for i,j in index]
        u,v = scores(a)
        anchor = [arc(b,X[i],Y[j])*arc(b+R,X[1-i],Y[1-j]) for i,j in index]
        U,V = scores(anchor)
        assert (U,V) == scores([a[2*i+j]*kernel(b+R,X[1-i],Y[1-j]) for i,j in index])
        prob = pi[X[0]]*pi[X[1]]*pi[Y[0]]*pi[Y[1]]*kernel(2*m,*Y)
        tilted = prob*sum(x*x for x in a)/(4*(1+tau(b)))
        pinned = F(0)
        for i,j in index:
            antipodes = arc(b,X[i],Y[j])**2/Z
            bridge = (arc(2*m,Y[j],Y[1-j])*arc(R,Y[1-j],X[1-i])*
                      arc(R,X[1-i],Y[j])/arc(2*m+2*R,Y[j],Y[j]))
            pinned += antipodes*bridge/4
        vals = (tilted,pinned,tilted*u,tilted*v,pinned*U,pinned*V,prob*u,
                pinned*scores([arc(b,X[i],Y[j]) for i,j in index])[0])
        total = [p+q for p,q in zip(total,vals)]
    t,p,u,v,U,V,wrong_law,wrong_anchor = total
    assert t==p==1
    assert u==tau(b)/(1+tau(b))
    assert v==(tau(b)-tau(b+m))/(1+tau(b))
    assert wrong_law != u and wrong_anchor != U
    M = max([F(2)]+[max(kernel(m,x,y),1/kernel(m,x,y)) for x,y in product(I,repeat=2)])
    e = M*tau(l)
    assert e <= F(1,20)
    low = (1-e)**2*(1-3*e)**2/(1+e)**3
    high = (1+e)**2*(1+3*e)**2/(1-e)**3
    assert low*u<=U<=high*u and low*v<=V<=high*v
    if b%m == 0 and b>=2*m:
        r = tau(b+m)/tau(b)
        assert F(1,4**m)**(b//m) <= tau(b) <= M*r**(b//m-1)
    print("b=%d m=%d ell=%d u=%.8g loss fraction=%.8g pinned=%.8g" %
          (b,m,l,float(u),float(v/u),float(V/U)))

for test in [(1,1,5),(6,2,6),(19,1,19)]:
    check(*test)
print("Exact identities, multiplicative bounds and perturbed controls passed.")
