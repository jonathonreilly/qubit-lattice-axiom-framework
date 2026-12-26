# checks of referee 1: item 2 (counterexample to Theorem 3 as worded), item 11 (charges), item 14 (two-form from photons)
import math, itertools
from collections import Counter
from fractions import Fraction
# --- item 2: q = na^2 + .3 na nb + 1.2 nb^2, t = prefactor; sectors (na,nb) mod 2: a=(1,0), b=(0,1), c=(1,1), 0
def W(q,t,cls,N=40):
    return sum(math.exp(-t*(q[0]*a*a+q[1]*a*b+q[2]*b*b)) for a in range(-N,N+1) for b in range(-N,N+1) if (a%2,b%2)==cls)
q=(1.0,.3,1.2)
for t in (.02,.05,.1,.3,1,3):
    w={c:W(q,t,c) for c in ((0,0),(1,0),(0,1),(1,1))}
    # one direction: untwisted sum over e for given m, and the twisted sum
    print('t=%.2f'%t,' W_0-W_a (m=0,k=1) %.3e'%(w[0,0]-w[1,0]),' W_b-W_c (m=1,k=1) %.3e'%(w[0,1]-w[1,1]))
# --- item 11
for ch in ((1,5,-7,-8,9),(1,1,5,11,-9,-9)):
    print(ch,'sum',sum(ch),'cubes',sum(c**3 for c in ch),'pairs with zero charge',[p for p in itertools.combinations(ch,2) if sum(p)==0],'a =',62+5.5*len(ch))
# --- item 14: count local operators made of n photons with n_d derivatives, Lorentz spin (j1,j2), on shell
# single particle: f+ : dim 2+k, spin (1+k/2, k/2); f-: spin (k/2, 1+k/2).  bosons.
def states(maxdim):
    L=[]
    for k in range(0,maxdim-1):
        for (j1,j2) in ((2+k,k),(k,2+k)):      # doubled spins
            for m1 in range(-j1,j1+1,2):
                for m2 in range(-j2,j2+1,2):
                    L.append((2+k,m1,m2))
    return L
def multi(n,dim):
    S=states(dim-2*(n-1))
    # symmetric n-fold product by plethysm (cycle index), characters as Counters of (dim,m1,m2)
    p1=Counter(S)
    def power(c,k): return Counter({(d*k,a*k,b*k):v for (d,a,b),v in c.items()})
    def mul(x,y):
        r=Counter()
        for (d,a,b),v in x.items():
            for (e,f,g),w in y.items():
                if d+e<=dim: r[(d+e,a+f,b+g)]+=v*w
        return r
    h=[Counter({(0,0,0):Fraction(1)})]
    for m in range(1,n+1):
        tot=Counter()
        for k in range(1,m+1):
            for key,v in mul(power(p1,k),h[m-k]).items(): tot[key]+=v
        h.append(Counter({k_:Fraction(v)/m for k_,v in tot.items()}))
    return h[n]
def mult(ch,dim,j1,j2):
    g=lambda a,b: ch.get((dim,a,b),0)
    return g(j1,j2)-g(j1+2,j2)-g(j1,j2+2)+g(j1+2,j2+2)
for n in (2,3,4):
    out=[]
    for dim in range(2*n,2*n+5):
        c=multi(n,dim)
        out.append((dim,'(1,0): %d'%mult(c,dim,2,0),'(0,0): %d'%mult(c,dim,0,0)))
    print(n,'photons',out)
