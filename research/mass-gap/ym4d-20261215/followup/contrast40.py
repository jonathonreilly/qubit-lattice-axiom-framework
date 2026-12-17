"""Finite controls for BC40. Standard library, no Wilson simulation."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log

# Finite-support exterior differences on Z^4, with ordered increasing axes.
def shift(x,i,t):
    return tuple(y+t*(i==j) for j,y in enumerate(x))

def diff(a, adj=False, wrong=False):
    out = defaultdict(int)
    for (x,I), value in a.items():
        for i in range(4):
            if (i in I) != adj:
                continue
            J = tuple(j for j in I if j!=i) if adj else tuple(sorted(I+(i,)))
            sign = (-1)**sum(j<i for j in I)
            out[x,J] -= sign*value
            out[shift(x,i,1 if adj and not wrong else -1),J] += sign*value
    return {k:v for k,v in out.items() if v}

def inner(a,b):
    return sum(x*b.get(k,0) for k,x in a.items())

zero = (0,)*4
h = {(zero,(1,)):2, (shift(zero,0,1),(3,)):3}
ell = {(shift(zero,2,-1),(0,1,2)):1, (shift(zero,2,1),(0,1,3)):2}
dh, dl = diff(h), diff(ell,adj=True)
assert not diff(dh) and not diff(dl,adj=True) and inner(dh,dl)==0
bad = diff(ell,adj=True,wrong=True)
assert inner(dh,bad)!=0
print("compact form norm^2 / orthogonal pairing / wrong adjoint",
      inner(dh,dh),inner(dh,dl),inner(dh,bad))

# The unobserved errors can cancel before projection and fail to cancel
# afterwards. Reveal a bit between indices 2i and 2i+1.
signs = (-1,1)
def uniform(xs):
    return F(sum(xs),len(xs))

def projected(bit_count):
    trials = list(product(signs,repeat=bit_count))
    totals = [0]*len(trials)
    for i in range(2*bit_count):
        seen = (i+1)//2
        def variable(w):
            return 1 + (-1)**i*w[i//2]
        groups = defaultdict(list)
        for w in trials:
            groups[w[:seen]].append(variable(w))
        for j,w in enumerate(trials):
            totals[j] += uniform(groups[w[:seen]])-1
    assert all(sum(1+(-1)**i*w[i//2] for i in range(2*bit_count))==2*bit_count
               for w in trials)
    var = uniform([(v/(2*bit_count))**2 for v in totals])
    assert var==F(1,4*bit_count) and var>0
    return var
print("projection variances for 1,2,4,8 hidden bits",
      *(projected(k) for k in (1,2,4,8)))

# A shared latent color affects both strings. The independent null must
# use the actual two marginals, separately integrated over that color.
def p(z,i,j):
    return (1+(i+j)*(F(1,8)+F(z,16))+i*j*F(1,4))/4

def m(z,i):
    return sum(p(z,i,j) for j in signs)

def multiply(values):
    out=F(1)
    for v in values:
        out *= v
    return out

def joint(s,t):
    return uniform([multiply(p(z,i,j) for i,j in zip(s,t)) for z in signs])

def marginal(s):
    return uniform([multiply(m(z,i) for i in s) for z in signs])

n=4
words=list(product(signs,repeat=n))
assert all(sum(joint(s,t) for t in words)==marginal(s) for s in words)
assert sum(marginal(s) for s in words)==1
obs=words[0]
independent=marginal(obs)**2
wrong_shared=uniform([multiply(m(z,i) for i in obs)**2 for z in signs])
wrong_sites=marginal(obs[:1])**(2*n)
assert len({independent,wrong_shared,wrong_sites})==3
for s,t in product(words,repeat=2):
    prod=F(1)
    for k in range(n):
        a,b=s[:k],t[:k]
        pred=joint(s[:k+1],t[:k+1])/joint(a,b)
        left=marginal(s[:k+1])/marginal(a)
        right=marginal(t[:k+1])/marginal(b)
        assert min(pred,left,right)>=F(1,16)
        prod *= pred/(left*right)
    assert prod==joint(s,t)/(marginal(s)*marginal(t))
print("true product / shared-color null / iid-site null",
      independent,wrong_shared,wrong_sites)

# IID correlated fair pairs and the exact likelihood threshold.
n=2048
I=0.75*log(1.5)+0.25*log(0.5)
keep=[j for j in range(n+1) if j*log(1.5)+(n-j)*log(0.5)>n*I/2]
a=F(sum(comb(n,j)*3**j for j in keep),4**n)
b=F(sum(comb(n,j) for j in keep),2**n)
assert a>F(999,1000) and b<exp(-n*I/2)
print("iid events P(miss), Q(hit) %.4g %.4g"%(1-a,b))
for n in (8,64,256):
    mass=0.5+2.**(-n-1)
    mean=mass*log(0.5+2**(n-1))+(1-mass)*log(0.5)
    assert mean>0.2*n and 1-mass>0.49
    # Copying the same fair pair to every site keeps information fixed.
    assert I/n < I
print("mixture at N=256, mean log ratio / N and negative probability",
      "%.6f %.6f"%(mean/n,1-mass))

# Independent conditional paths through two random endpoints. A common
# placement list is required, whereas the paths themselves are distinct.
points=range(3)
def mark(x,z,i):
    return (F(x),F(3*x+z,4),F(x+z,2))[i]
r=4
lists=list(product(points,repeat=r))
def retained(X):
    return len(set(X))>1
discarded=F(sum(not retained(X) for X in lists),len(lists))
def vector(x,X):
    return uniform([multiply(mark(x,z,i) for i in X) for z in signs])
def score(x,y):
    H=[uniform([mark(x,z,i)*mark(y,w,i) for i in points])
       for z,w in product(signs,repeat=2)]
    S=uniform(H)
    total=uniform([vector(x,X)*vector(y,X) for X in lists])
    Y=uniform([vector(x,X)*vector(y,X)*retained(X) for X in lists])
    assert total==uniform([v**r for v in H])
    assert Y>=abs(S)**r-discarded
    wrong=multiply(uniform([vector(a,X)*retained(X) for X in lists])
                   for a in (x,y))
    assert wrong!=Y
    return S,Y,uniform([v**(2*r) for v in H])
scores={(x,y):score(x,y) for x,y in product(signs,repeat=2)}
s2=uniform([v[1]**2 for v in scores.values()])
h2=uniform([v[2] for v in scores.values()])
assert s2<=h2
mass=lambda x,y:(1+F(3,5)*x*y)/4
cu=sum(mass(x,y)*v[0] for (x,y),v in scores.items())
assert cu>0 and sum(mass(x,y) for (x,y),v in scores.items() if v[0]>cu/2)>=cu/2
print("shared-list score, P0 square / raw even moment",s2,h2)
