"""Finite reversible-ring controls for CB200. No sampling or gauge data."""
from fractions import Fraction as F
from itertools import product
from math import fsum, log, prod

T = ((4,1),(1,4))
def entry(n,a,b):
    return (5**n+(1 if a==b else -1)*3**n)//2
def trace(n):
    return 5**n+3**n

# Time shortening with nonuniform, oriented adjacent-spin insertions.
def moment(n,mark,power):
    return F(sum(T[a][b]*entry(n-1,b,a)*mark[a][b]**power
                 for a,b in product(range(2),repeat=2)), trace(n))

for H,d in ((38,8),(56,14),(26,10)):
    q = H//d
    for Y in (((1,5),(2,3)),((4,1),(1,4)),((1,1),(1,1))):
        assert (moment(H,Y,1)**2/moment(d,Y,2))**(d*q)*trace(H)**d <= trace(d)**H

# Read the compact chain and its reflected copy on one circle.
period = 54
def ring(times):
    gaps = [b-a for a,b in zip(times,times[1:]+[times[0]+period])]
    assert min(gaps)>0
    return {x:F(prod(entry(g,a,b) for g,a,b in zip(gaps,x,x[1:]+x[:1])),trace(period))
            for x in product(range(2),repeat=len(times))}
def corr(l):
    return F(3**l*5**(period-l)+3**(period-l)*5**l,trace(period))

for k in range(1,6):
    R = sum(corr(i+j) for i in range(1,k+1) for j in range(1,k+1))/k**2
    raw = sum(m*F((2*sum(x)-k)**2,k*k) for x,m in ring(list(range(k))).items())
    assert corr(12)<=R<=raw
    # A wrong replacement of the inward distances by differences gives
    # the raw rather than reflected norm, even for one spin.
    assert R < raw

K,u = 5,5
P = ring([i*u for i in range(K)])
assert sum(P.values())==1
def predictor(law,i):
    rho = {}
    for x,v in law.items():
        a,b = rho.get(x[:i],(0,0))
        rho[x[:i]] = (a+(2*x[i]-1)*v,b+v)
    return {x:a/b for x,(a,b) in rho.items()}
r = [predictor(P,i) for i in range(K)]
for i in range(K):
    assert sum(v*r[i][x[:i]]**2 for x,v in P.items()) <= corr(4)

# A parity selection changes the last conditional prediction despite
# leaving every one-site marginal unchanged (use even length here).
P4 = ring([0,5,10,15])
p = sum(v for x,v in P4.items() if sum(x)%2==0)
Q = {x:v/p for x,v in P4.items() if sum(x)%2==0}
cost = 0
for i in range(4):
    assert sum(v*x[i] for x,v in Q.items())==F(1,2)
    a,b = predictor(P4,i),predictor(Q,i)
    cost += sum(v*(a[x[:i]]-b[x[:i]])**2 for x,v in Q.items())
assert 0 < cost <= 2*log(1/p)
assert all(abs(t)==1 for t in b.values()) and all(abs(t)<1 for t in a.values())

# Disjoint reflected products on the same circle. A hidden, time-constant
# label makes the variance of every average one at the two-label threshold.
pair = ring([i*u+j for i in range(K) for j in (0,1)])
def product_mean(x):
    return F(sum((2*x[2*i]-1)*(2*x[2*i+1]-1) for i in range(K)),K)
var = sum(v*(product_mean(x)-corr(1))**2 for x,v in pair.items())
assert var == (1-corr(1)**2)/K+F(K-1,K)*(corr(2)-corr(1)**2)
for count in (2,4,64):
    static = {(-1,)*count:F(1,2),(1,)*count:F(1,2)}
    assert sum(v*F(sum(x),count)**2 for x,v in static.items())==1
    assert log(1/static[(1,)*count])==log(2)
# Entropy per block, not whole-list entropy, controls exceptional frequencies.
p0=0.001
vals=[0.4,0.05,0.015,0.001]
costs=[t*log(t/p0)+(1-t)*log((1-t)/(1-p0)) for t in vals]
assert fsum(vals)*log(1/p0)<=fsum(costs)+len(vals)*log(2)
print("CB200 time shortening, axial returns, compact prefixes, pairs and static controls passed")
