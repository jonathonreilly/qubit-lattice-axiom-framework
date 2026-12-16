"""Finite geometry / transfer checks (not proof of the continuum estimates)."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, log
import random

def step(x,a):
    y=list(x); y[abs(a)-1]+=1 if a>0 else -1; return tuple(y)
def edge(x,y):
    return tuple(sorted((x,y)))
def path_edges(word):
    x=(0,)*4; e=set()
    for a in word:
        y=step(x,a); k=edge(x,y)
        if k in e:e.remove(k)
        else:e.add(k)
        x=y
    return e,x
def fill(word):
    old,end=path_edges(word); assert end==(0,)*4
    w=list(word); boundary=set(); swaps=0
    for i in range(len(w)):
        for j in range(len(w)-1):
            if abs(w[j])>abs(w[j+1]):
                x=path_edges(w[:j])[1]; a,b=w[j:j+2]
                y=step(x,a); z=step(x,b); xy=step(y,b)
                assert xy==step(z,a)
                boundary^={edge(x,y),edge(y,xy),edge(x,z),edge(z,xy)}
                w[j:j+2]=[b,a]; swaps+=1
    assert path_edges(w)[0]==set()
    assert boundary==old and swaps<=len(word)**2
rng=random.Random(20261216)
for L in range(2,17):
    for _ in range(15):
        u=[rng.choice((-4,-3,-2,-1,1,2,3,4)) for _ in range(L)]
        w=u+[-a for a in u]; rng.shuffle(w); fill(w)
print("Local word-fill boundary identity:",15*15,"closed words")

# A graph consisting of a contractible square and a disjoint winding cycle:
# the only even edge subsets are 0, the two cycles, or both.
count=ties=0
for n in (4,5):
  C0=frozenset(range(4)); C1=frozenset(range(4,4+n))
  words=[frozenset(),C0,C1,C0|C1]; classes=[0,0,1,1]
  for c,cl in zip(words,classes):
    for mask in range(1<<(4+n)):
      E=frozenset(i for i in range(4+n) if (mask>>i)&1); hat=c^E
      best=min(len(hat^w) for w in words)
      minimizers=[(w,j) for w,j in zip(words,classes) if len(hat^w)==best]
      if len({j for w,j in minimizers})>1:ties+=1
      for w,j in minimizers:
          for gamma in (C0,C1):
              if gamma <= (w^c):
                  assert 2*len(gamma&E)>=len(gamma)
          if j!=cl:
              assert C1 <= w^c and 2*len(C1&E)>=n
          count+=1
assert ties>0
print("Minimum-weight connected-component half-error test:",count,"minimizers,",ties,"mixed-class ties")

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def ident(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def power(a,k):
    o=ident(len(a))
    for _ in range(k):o=mm(o,a)
    return o
def tr(a):return sum(a[i][i] for i in range(len(a)))
def hs(a):return sum(x*x for row in a for x in row)
# symmetric, nonnegative, strictly diagonal dominant stochastic hence PSD
t=[[F(7,8),F(1,16),F(1,16)],[F(1,16),F(7,8),F(1,16)],[F(1,16),F(1,16),F(7,8)]]
labels=[0,0,1]
d=[[x if labels[i]==labels[j] else F(0) for j,x in enumerate(row)] for i,row in enumerate(t)]
r=F(15,16); staterr=sum(t[i][j]/3 for i,j in product(range(3),repeat=2) if labels[i]!=labels[j])
assert r>=1-staterr
for u in range(4,13):
    z=tr(power(t,u)); z0=tr(power(d,u)); tp=power(t,u-1)
    err=sum(t[i][j]*tp[j][i] for i,j in product(range(3),repeat=2) if labels[i]!=labels[j])/z
    assert 1-u*err <= z0/z <= 1
    assert 1-u*err <= z0/(z*r**u) <= (1-staterr)**(-u)
    if u%2==0:
        a,b=power(t,u//2),power(d,u//2)
        delta=[[x-y for x,y in zip(ar,br)] for ar,br in zip(a,b)]
        assert hs(delta)<=z-z0
print("Exact finite trace, stationary top and HS pinching:",9,"periods")

# Distances: sources up to 2K+4 with boundary enlargement < 4K+10.
for K in range(4,12):
    assert 2*(2*K+5)<8*K+20
print("Source-separation margins and growing-K exponent accounting: pass")
