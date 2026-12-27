"""Finite controls for DI222. Python 3 with assertions. No trajectory data."""
from fractions import Fraction as Q
from itertools import product
from math import log, exp, cosh, comb

# A nonuniform reversible chain with a retention contribution.
pi = [Q(1, 6), Q(1, 3), Q(1, 2)]
z = Q(3, 5)
states = range(3)
def step(t, i, j):
    return z**t * (i == j) + (1-z**t) * pi[j]

def info(t):
    return sum(float(pi[i]*step(t, i, j))*log(step(t, i, j)/pi[j])
               for i, j in product(states, repeat=2))

for u in range(1, 12):
    diff = info(u) - info(u+1)
    read = sum(float(pi[x]*step(1,x,y)*step(u,y,w)) *
               log(step(u,y,w)/step(u+1,x,w))
               for x,y,w in product(states, repeat=3))
    assert abs(read-diff) < 3e-15
    assert diff > info(u+1)-info(u+2) > 0
    # Omitting the y marginal factor on the individual y,w reading fails.
    assert step(u,0,1)/pi[1] != step(u,0,1)

# Two private coins on each arm, same prefix. Rational averaging.
marks = ((Q(1,3),-Q(1,2),Q(3,4)), (-Q(1,4),Q(1,2),Q(2,3)))
signs = list(product((-1,1), repeat=2))
def prob(y,s):
    a = Q(1)
    for k,v in enumerate(s):
        a *= (1 + v*marks[k][y])/2
    return a

def pred(x,h):
    p = [step(1,x,y)*prob(y,h) for y in states]
    return sum(p[y]*marks[len(h)][y] for y in states)/sum(p)

def residual(x,y,s):
    return [s[i]-pred(x,s[:i]) for i in range(2)]

D = {(x,y):[sum(prob(y,s)*residual(x,y,s)[i] for s in signs)
             for i in range(2)] for x,y in product(states, repeat=2)}
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

for u in (1,3,8):
    b = c = Q(0)
    for x,y,w,v in product(states, repeat=4):
        p = pi[x]*step(1,x,y)*step(u,y,w)*step(1,w,v)
        b += p * dot(D[x,y],D[v,w])
        c += p * sum(prob(y,s)*prob(w,t)*dot(
            residual(x,y,s),residual(v,w,t)) for s,t in product(signs, repeat=2))
    assert b == c and b > 0
    assert float(b*b) <= 4*(info(u)-info(u+1))
# Shared coins can generate a return with a zero field word.
assert sum(Q(s[0]*s[0],4) for s in signs) == 1
assert sum(Q(s[0]*t[0],16) for s,t in product(signs,repeat=2)) == 0

# Subset cost for Bernoulli activation, and the false common-label bound.
n, t, a = 8, .14, .7
iid = sum(comb(n,k)*t**k*cosh(a)**k for k in range(n+1))
common = sum(comb(n,k)*t**k*cosh(k*a) for k in range(n+1))
bound = (1+t*exp(a*a/2))**n
assert iid < bound < common

# A shell at u*omega=1. The adjacent change is polynomial.
for u in (1,8,64,512):
    h = log((1-exp(-2*(1+1/u)))/(1-exp(-2)))/2
    assert 1/(exp(4)-1) <= h*u <= 1/(exp(2)-1)
print("DI222: lag difference, two ordered residuals, private coins, subset cost and massless shell OK")
