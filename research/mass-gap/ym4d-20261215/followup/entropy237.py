"""CE237. Exact finite controls, no numerical Wilson input."""
from fractions import Fraction as F
from itertools import product

I = range(2)
triples = list(product(I,repeat=3))
def prob(w):
    d = sum(w.values())
    return {k:F(x,d) for k,x in w.items()}

# common separator, two independent copies conditional on it
mu = prob({(b,x,y):(b+1)*(1+2*(x==b))*(1+2*(y==b))
           for b,x,y in triples})
q = prob({(b,x,y):p for (b,x,y),p in mu.items() if x==1 or y==b})
left = {(b,x):sum(q.get((b,x,y),0) for y in I) for b,x in product(I,repeat=2)}
sep = {b:sum(left[b,x] for x in I) for b in I}
star = {(b,x,y):left[b,x]*left[b,y]/sep[b] for b,x,y in triples}
assert sum(star.values())==1
assert sum(left[b,x]*left[b,y] for b,x,y in triples)!=1
for b,x in left:
    assert sum(star[b,x,y] for y in I)==left[b,x]
for a,c in product(range(-2,3),repeat=2):
    f = (a,c)
    assert sum(star[b,x,y]*f[x]*f[y] for b,x,y in triples)==sum(
        sum(left[b,x]*f[x] for x in I)**2/sep[b] for b in I)

# Relative entropies checked by exponentiating after clearing denominators.
from math import lcm
scale = lcm(*(v.denominator for v in list(q.values())+list(star.values())))
def expD(p):
    z = F(1)
    for key,v in p.items():
        z *= (v/mu[key])**int(v*scale)
    return z
assert expD(star)<=expD(q)**2

# Optimal binary assignment with biased bit and exact direct/crossed laws.
def score(p,r):
    w = (p,1-p)
    j = {(x,y):w[x]*(r*(x==y)+(1-r)*w[y]) for x,y in product(I,repeat=2)}
    return sum(abs(j[x,y]*j[h,k]-j[x,k]*j[h,y])
               for x,h,y,k in product(I,repeat=4))/2
for p in [F(1,2),F(1,10**9)]:
    for r in [F(1,3),1-F(1,10**6),F(1)]:
        assert score(p,r)==2*p*(1-p)*r
        assert score(p,r)!=r

for t in range(2,10):
    c = F(1,4)
    err = c**(2*t)/(16*t)
    z = [F(1),2*c]
    for j in range(1,t):
        z.append((z[-1]**2-8*err)/z[-2])
        assert z[-1]>=c**(j+1)
assert (2*c)**2-8*F(1,16)<0
print('CE237 finite joining, entropy, assignment and error checks passed')
