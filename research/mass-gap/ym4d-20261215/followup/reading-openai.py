"""Finite algebra diagnostics for reading-openai.md. No continuum inputs."""
from itertools import product, combinations
from fractions import Fraction as Q

def rank(rows):
    piv = {}
    for x in rows:
        while x:
            k = x.bit_length() - 1
            if k not in piv:
                piv[k] = x
                break
            x ^= piv[k]
    return len(piv)

def cut(n, L, j):
    shape = (L,n,n,n)
    def shift(x,i):
        y = list(x)
        y[i] = (x[i]+1) % shape[i]
        return tuple(y)
    def edge(x,i):
        t,a,b,c=x
        return 1 << (4*(((t*n+a)*n+b)*n+c)+i)
    left,right=[],[]
    for x in product(*map(range,shape)):
        for a,b in combinations(range(4),2):
            r=edge(x,a)^edge(shift(x,a),b)^edge(shift(x,b),a)^edge(x,b)
            in_s = x[0]<2*j if a==0 else 0<x[0]<2*j
            (left if in_s else right).append(r)
    r,s,t=rank(left),rank(right),rank(left+right)
    assert (r,s,t)==((6*j+2)*n**3-2,(3*(L-2*j)+2)*n**3-2,3*L*n**3-3)
    assert r+s-t==4*n**3-1
    return r+s-t

print([cut(n,L,j) for n,L,j in [(3,6,1),(3,6,2),(4,8,2),(8,4,1)]])
# Three binary faces with c1+c2+c3=0. The cut isolates c3.
for r in (1,3,100):
    p={(x,y,x^y):r**(x+y+(x^y)) for x,y in product(range(2),repeat=2)}
    total=sum(p.values())
    q=[Q(sum(t for k,t in p.items() if k[-1]==z),total) for z in (0,1)]
    assert q==[Q(1+r*r,1+3*r*r), Q(2*r*r,1+3*r*r)]
    assert len([v for v in q if v])==2
    assert (sum(v*v for v in q)==Q(1,2))==(r==1)
print('Cut dimension and weighted parity controls passed.')
# Exact check of the multiplicative bound and variance split on a
# binary Markov chain with nonuniform input and asymmetric kernels.
prior = [Q(1,3),Q(2,3)]
kernels = [[[Q(9,10),Q(1,10)], [Q(1,5),Q(4,5)]],
           [[Q(3,4),Q(1,4)], [Q(1,8),Q(7,8)]]]
def var(p,g):
    return sum(t*x*x for t,x in zip(p,g))-sum(t*x for t,x in zip(p,g))**2
def step(p,g,K):
    q=[sum(t*r[i] for t,r in zip(p,K)) for i in (0,1)]
    h=[sum(t*x*r[i] for t,x,r in zip(p,g,K))/q[i] for i in (0,1)]
    d=sum(t*r[i]*(x-h[i])**2 for t,x,r in zip(p,g,K) for i in (0,1))
    # Squared second singular value in dimension two by determinant.
    rho2=p[0]*p[1]*(K[0][0]-K[1][0])**2/(q[0]*q[1])
    assert var(p,g)==d+var(q,h)
    assert var(q,h)==rho2*var(p,g)
    return q,h,d,rho2
g=[Q(-2,5),Q(3,5)]
p,h=prior,g
d,r2=Q(0),Q(1)
for K in kernels:
    p,h,c,r=step(p,h,K)
    d+=c
    r2*=r
assert var(prior,g)==d/(1-r2)
print('Conditional variance and binary contraction product passed.')

