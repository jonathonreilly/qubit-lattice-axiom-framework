"""Finite radial kernel and cost checks for IS22; no proof certification."""
import math
import numpy as np
from scipy.special import ive, roots_legendre
from scipy.linalg import eigh

def r(a):
    return (1+4*a+math.sqrt((1+4*a)**2-1))**(-1.5)

# Finite scaled character kernel quadrature, with generous fixed tail cutoff.
z,w=roots_legendre(140)
x=6*(1+z)
w=w*6
for a in (.5,1.0):
    for beta in (32,128,512):
        j=np.arange(1,math.ceil(12*math.sqrt(beta))+1)
        c=ive(j,beta)/ive(1,beta)
        s=np.sin(np.outer(x,j/math.sqrt(beta)))
        fac=np.exp(-a*beta*(1-np.cos(x/math.sqrt(beta))))*np.sqrt(w)
        M=(2/(math.pi*math.sqrt(beta)))*((fac[:,None]*s)*c**4)@(fac[:,None]*s).T
        top=eigh(M,subset_by_index=(len(x)-1,len(x)-1),eigvals_only=True)[0]
        assert top>0
        if beta==512:
            assert abs(top/r(a)-1)<.02
print("Finite-beta radial character quadrature approaches the explicit shifted true-top value: pass")

for beta in (8,32,128,512):
    j=np.arange(1,5*beta+1)
    c=ive(j,beta)/ive(1,beta)
    bound=4*np.exp(-np.where(j<=beta,j*j/(4*beta),j/4))
    assert np.all(c <= bound+1e-300)
    assert (j*j)@(c*c) < 10*beta**1.5
print("Sampled contour-envelope arithmetic and one-link trace cost: pass")

for a in (.001,.5,1,4):
    A=a/2+1/8; B=.25; d=math.sqrt(A*A-B*B/4)
    eig=B/(2*(A+d)*math.sqrt(8*(A+d)))
    assert abs(eig/r(a)-1)<1e-12
    exponent=math.log(r(2*a))-2*math.log(r(a))
    assert abs(exponent-1.5*(2*math.acosh(1+4*a)-math.acosh(1+8*a)))<1e-12
    assert exponent>0
    # Exact odd Gaussian identity via quadrature for non-tiny a.
    if a>=.5:
        xx=.9
        ker=(np.exp(-A*(xx*xx+x*x)+B*xx*x)-np.exp(-A*(xx*xx+x*x)-B*xx*x))/math.sqrt(8*math.pi)
        integral=(w*ker)@(x*np.exp(-d*x*x))
        assert abs(integral/eig/(xx*math.exp(-d*xx*xx))-1)<1e-10

assert math.log(r(1))-2*math.log(r(.5)) > 1
# Keeping the e^(2 gamma u) constants twice in a normalized ratio would be wrong.
u=20; beta=10; a=.5
lZ=lambda b:2*b*beta*u+u*math.log(r(b))
assert abs((lZ(2*a)-2*lZ(a))/u-(math.log(r(2*a))-2*math.log(r(a))))<1e-12
assert 1/(1-math.exp(-4*math.pi*.01))>5
print("Odd-Gaussian eigenfunction integral, strict replication exponent, scalar cancellation and massless control: pass")

# Geometry of the simultaneous independent missing family and exact moment cost.
import itertools
for n in (6,8):
    sites=list(itertools.product(range(n),repeat=3))
    def face(v,i,j):
        def add(v,i):
            return tuple((x+(k==i))%n for k,x in enumerate(v))
        return {(v,i),(v,j),(add(v,i),j),(add(v,j),i)}
    selected=set()
    for v in sites:
        if v[0]%2==v[1]%2==0:
            selected.update(face(v,0,1))
    missing=set()
    count=0
    for v in sites:
        if v[0]%2 and v[2]%2==0:
            edges=face(v,0,2)
            assert not edges&selected and not edges&missing
            missing.update(edges)
            count+=1
    assert count==n**3//4
# Exact independent three-group product moments and bridge density inequality.
p=np.array([.4,.6]); W=np.array([.4,2.])
single=(p@(W**2))/(p@W)**2
states=list(itertools.product(range(2),repeat=3))
pp=np.array([math.prod(p[i] for i in state) for state in states])
ww=np.array([math.prod(W[i] for i in state) for state in states])
assert abs((pp@(ww**2))/(pp@ww)**2-single**3)<1e-12
kin=np.array([.9,1.1])
q=p*kin/(p@kin)
rho=1.1/.9
assert abs(math.log((q@(W**2))/(q@W)**2)-math.log(single))<=3*math.log(rho)
print("Positive-density disjoint missing-face family, product cost and bounded bridge-law density control: pass")
