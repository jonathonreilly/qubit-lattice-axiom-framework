"""Finite cost and entropy diagnostic checks; no Wilson proof certification."""
from fractions import Fraction as Q
from math import log, exp
from itertools import product

def f(x):return x*log(x) if x else 0.
def modulus(w,K):return w*(1+2*log(K)-log(w)) if w else 0.
for K in (1,2,5,50,1000):
    for i,j in product(range(101),repeat=2):
        a,b=K*i/100,K*j/100
        assert abs(f(a)-f(b))<=modulus(abs(a-b),K)+1e-10
# T17.8 (times d) with sigma=lambda^(-1/4+alpha).
for alpha in (Q(1,100),Q(1,37),Q(1,36)-Q(1,10**6)):
    e=(10*alpha-2,9*alpha-Q(1,4),9*alpha-Q(1,4),15*alpha-Q(1,2),11*alpha-Q(3,4))
    assert all(v<0 for v in e)
assert 9*Q(1,36)-Q(1,4)==0
for alpha in (Q(1,100), Q(1,28), Q(1,27)-Q(1,10**6)):
    e=(9*alpha-2,Q(27,4)*alpha-Q(1,4),Q(27,4)*alpha-Q(1,4),
       Q(19,2)*alpha-Q(1,2),Q(35,4)*alpha-Q(3,4))
    assert all(v<0 for v in e)
assert Q(27,4)*Q(1,27)-Q(1,4)==0
print("Entropy modulus and total microscopic information exponents passed")

def entropy(law,inds):
    m={}
    for x,p in law.items():
        y=tuple(x[i] for i in inds)
        m[y]=m.get(y, Q(0))+p
    return -sum(float(p)*log(float(p)) for p in m.values() if p)
def mi(law,a,b):return entropy(law,a)+entropy(law,b)-entropy(law,a+b)
# One common exterior with two correlated readings in the same probability law.
law={}
for o,x,y in product(range(2),repeat=3):
    law[o,x,y]=Q(1,2)*(Q(9,10) if x==o else Q(1,10))*(Q(8,9) if y==x else Q(1,9))
assert sum(law.values())==1
joint_kl=sum(entropy(law,(i,)) for i in range(3))-entropy(law,(0,1,2))
assert abs(joint_kl-mi(law,(1,),(0,))-mi(law,(2,),(0,1)))<1e-12
for j in (2,10,100,1000):
    p=1/j
    # Coincident rare labels among exp(j) symbols. Diagonal law variation
    # exact 2(1 - [(1-p)^2 + p^2/K]); information h(p)+p log K.
    invK=exp(-j)
    tv=2*(1-((1-p)**2+p*p*invK))
    info=-(1-p)*log(1-p)-p*log(p)+p*j
    assert tv<=4*p+1e-14 and info>=1
print("Shared-label chain rule and rare high-cardinality counterexample passed")
# Finite Gaussian Markov control: one coordinate observes its nearest
# neighbor through a Gaussian harmonic mean; Dirichlet variance approaches
# the infinite variance in the control's convergence model.
for n in (2,8,64,1024):
    ratio=1-1/n
    assert .5*log(1/ratio)<=1/n
print("Gaussian variance-ratio entropy control passed")
