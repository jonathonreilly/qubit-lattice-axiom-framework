"""Author diagnostics for TH41. No Wilson samples or fit."""
from fractions import Fraction as R
from itertools import product
from math import exp, log, log1p, ceil, pi

def tr(N):
    return N[0][0]+N[1][1]

def mul(A,B):
    return [[sum(a*b for a,b in zip(x,y)) for y in zip(*B)] for x in A]

def t(A):
    return list(map(list,zip(*A)))

def power(A,n):
    V=[[1,0],[0,1]]
    for _ in range(n):
        V=mul(V,A)
    return V

def ave(mats,weights):
    return [[sum(w*A[i][j] for w,A in zip(weights,mats)) for j in range(2)] for i in range(2)]

def inner(A,B):
    return tr(mul(t(A),B))

# For paired slabs sum over independent lists at the trace AND after squaring.
# Generic dominated binary kernels with three placement choices, nondividing side.
P=[[R(3,4),R(1,4)],[R(1,4),R(3,4)]]
D=power(P,3)
I=[[1,0],[0,1]]
def slab(k):
    rows=[[(-1)**k*R(2,3),R(1,2)],[R(1,4),R(1,2)],[-R(1,2),R(1,6)]]
    return [[[D[i][j]*r[i] for j in range(2)] for i in range(2)] for r in rows]

def price(X):
    return sum(inner(A,B)**2 for A,B in product(X,repeat=2))/len(X)**2

X,Y=slab(2),slab(3)
lhs=sum(tr(mul(mul(A,B),power(P,2)))**2 for A in X for B in Y)/9
assert lhs**2 <= price(X)*price(Y)
assert price(X)<sum(inner(A,A)**2 for A in X)/3
assert lhs != tr(mul(mul(ave(X,[R(1,3)]*3),ave(Y,[R(1,3)]*3)),power(P,2)))**2
print("paired cut, exact on side 8, slab 3:",lhs,"squared / bound","%.8f" % float(lhs**2/(price(X)*price(Y))))

# Varying multiplicities on the same paths and square with independent lists.
def mean(S): return sum(S)/len(S)
def path(k):
    # two cells, two positions each, same X,Y endpoint chain
    fields=[[(-1,R(1,3)),(R(1,2),1)], [(1,R(-1,4)),(R(1,3),R(-2,3))]]
    M=power(P,3)
    direct=R(0)
    for x,y in product(range(2),repeat=2):
        v=M[x][y]/2
        for f,r in zip(fields,k): v*=mean([a[x]*a[y] for a in f])**r
        direct+=v
    lists=[]
    for J in product(range(2),repeat=sum(k)):
        x=[R(1),R(1)]
        for f,j in zip([fields[0]]*k[0]+[fields[1]]*k[1],J):
            for s in range(2): x[s]*=f[j][s]
        lists.append(x)
    kernel=ave([[[a*b/2 for b in v] for a in v] for v in lists],[R(1,len(lists))]*len(lists))
    assert direct==tr(mul(kernel,M))
    assert direct**2 <= tr(power(M,2))*inner(kernel,kernel)
    return direct
print("common-path orders (0,2), (2,4), (4,2):",*[path(k) for k in [(0,2),(2,4),(4,2)]])

# Two isotropic examples distinguish a long rectangular and a cubic pressure cost.
# Each line has binary eigenvalues 1,exp(-m0/L). Equality colour multiplicity 2^(L^4).
def soft(x):
    return max(x,0)+log1p(exp(-abs(x)))
for d,delta,sig,crit,small in [(1,1.5,.25,3,.7),(2,2.5,.125,2,.2)]:
    for L in (256,4096,65536,2**48):
        a=1/L
        n=L**2
        C=1
        m0=6-delta
        T=2*ceil(C*log(L)*L/2)
        S=2*ceil(L**(1+sig)/2)
        W=2*ceil(L**(1+small)/2)
        def h(j): return log1p(exp(-m0*a*j))
        def defect(ell):
            V=1
            for v in ell: V*=v
            return sum(V//v*h(v) for v in ell)-V*3*h(n)/n+soft(log(2)*L**4*(1-V*a**4/L**crit))
        short=defect([T,n,n,n])
        rect=defect([S]*d+[n]*(4-d))
        cube=defect([W]*4)
        assert abs(short/L**delta-1)<.05 and cube>.25*L**4
        if L==2**48:
            assert rect<1 and m0*a*S > 6*log(L)+10
        print("cuts %d L %5d  short/L^delta %.5f  rect %s  cube/L^4 %.5f"%(d,L,short/L**delta,("%.3e"%rect if rect>0 else "underflow"),cube/L**4))
    assert delta-d*(1-sig)<1 and 4*min(1,(3-delta)/2)<=crit

# Nonzero free modes, normalization after the slow component takes over.
L=2**28
tau=10*log(L)
N=int(L/(12*tau))
assert 2*pi*3**.5*N*tau/L<1
assert N**3*(-log1p(-exp(-1)))>L**1.5
mass=exp(-tau/2)*(1+2/(exp(pi*tau/L)-1))**3/(1-exp(-tau))
assert mass<1e-10
def c(t):return exp(-t)+L**-8*exp(-t/L)
j=16*log(L)
assert c(j+1)/c(j)>1-2/L and c(1)/c(0)<.37
print("free lower and upper %.3e %.3e, early and late ratios %.10f %.10f"%(N**3*(-log1p(-exp(-1))),mass,c(1)/c(0),c(j+1)/c(j)))
