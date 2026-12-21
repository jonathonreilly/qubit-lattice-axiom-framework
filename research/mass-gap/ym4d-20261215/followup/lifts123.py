"""Finite entropy and transfer diagnostics for TL123. Standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, log1p, isclose, prod, pi, sqrt

# A translated two-bit record on a three-axis torus. Compute all
# entropies by marginal histograms, one law for both axis orders.
side = 4
shifts = list(product(range(side), repeat=3))
def field(t):
    i, x, y = (j % side for j in t)
    return ((i*x + 3*y + i*i + x*y*y) % 5 < 2,
            (x*x + x*y + i + y*i) % 7 < 4)

def h(axes):
    sites = list(product(*(range(0, side, axes.get(a, side)) for a in 'ixy')))
    def observation(t):
        return tuple(field(tuple(x+y for x, y in zip(s, t))) for s in sites)
    weights = Counter(observation(t) for t in shifts)
    return fsum(v*log(len(shifts)/v) for v in weights.values()) / (len(shifts)*len(sites))

def cost(base, a, p):
    # Price only the measured chain increments by their maximum,
    # without using the endpoint entropy difference to predict it.
    sites = list(product(*(range(0, side, base.get(j, side)) for j in 'ixy')))
    def subset(indices):
        def observe(t):
            return tuple(field(tuple(x+y+(k*p if b == a else 0)
                    for b,x,y in zip('ixy',s,t))) for s in sites for k in indices)
        counts = Counter(observe(t) for t in shifts)
        return fsum(v*log(len(shifts)/v) for v in counts.values()) / len(shifts)
    increments = [subset([j])+subset(range(j))-subset(range(j+1))
                  for j in range(1,side//p)]
    loss = h(base)-h({**base, a:p})
    assert isclose(loss*len(sites)*(side//p),sum(increments),abs_tol=1e-11)
    price = max(increments)
    assert -1e-11 <= loss <= price/len(sites)+1e-11
    return price

paid = 0
for a,b,c,p,u in [('x','y','i',1,2),('x','i','y',2,4)]:
    B = max(cost({a:u,c:u},b,p), cost({c:u,b:p},a,p))
    gap = h({a:u,c:u})-h({a:p,b:p})
    price = B*((u/side)**2+(p/side)*(u/side))
    assert gap <= price+1e-11
    paid += price
total = h({})-h({'x':1,'y':1})
assert 0 < total <= paid + 1e-11
# Correlated repetitions are a negative control for division by copies.
copies = [(a,)*8 for a in (0,1)]
Hjoint = log(len(set(copies)))
assert Hjoint/8 < log(2)/2
assert isclose(log(2)-Hjoint/8,7*log(2)/8)
print('entropy difference and measured cost',round(total,7),round(paid,7))

# Conditional on a fair sign h, each coin has mean 3h/5.
# Compare private posterior draws with a reused one at the same prefix.
sgn = (-1,1)
def likelihood(prefix, state):
    return prod((1+Q(3,5)*state*j)/2 for j in prefix)
for k in range(6):
    expected = Q(0)
    for seq in product(sgn,repeat=k):
        w = [likelihood(seq,i)/2 for i in sgn]
        prob = sum(w)
        expected += prob*(1/prob)
        posterior = [v/prob for v in w]
        m = sum(q*i for q,i in zip(posterior,sgn))
        separate = sum(posterior[i]*posterior[j]*sgn[i]*sgn[j] for i,j in product(range(2),repeat=2))
        reused = sum(q*i*i for q,i in zip(posterior,sgn))
        assert separate == m*m < reused
    assert expected == 2**k
print('private and reused posterior draws distinguished')

# Dyadic positive-transfer control. Here p is measured in physical units.
def bound(S,u):
    def term(l):
        r = 2.**(-l)
        n = int(S**2 * 2**(-1.5*l))
        corr = (exp(-r*u)+exp(-r*(S-u)))/(1+exp(-r*S))
        info = n*((1+corr)*log1p(corr)+(1-corr)*log1p(-corr))/2
        heat = n*log1p(exp(-2*r*u))
        return info, heat
    info,heat = zip(*(term(l) for l in range(int(.75*log(S,2))+1)))
    return min(2*fsum(info),4*fsum(heat))
def ladder(e):
    S = 2**e
    d = 2**int(log(e,2))
    lags = [d]
    while lags[-1] < S//64:
        lags.append(2*lags[-1])
    def H(u):
        return S//(64*u)
    B = [bound(S,u) for u in lags]
    many = fsum(v/H(w)**2 for v,w in zip(B,lags[1:]))
    two = min(B[0]/H(u)**2+v for u,v in zip(lags[:-1],B))
    return many/S, two/S
values = [ladder(e) for e in (16,24,32,40)]
print('dyadic and best single intermediate price / S',values)
assert values[-1][0]<values[0][0] and values[-1][1]>values[0][1]
for S in (256,4096,65536):
    # S^3 independent massive binary modes, unit energy.
    assert .99*S**2 < S**3*log1p(1/S) < S**2
    assert S**3*log1p(exp(-log(S)**2)) < .001
    # Last light level, zero-deleted massless modes and a slow neutral sign.
    assert exp(-2**(-int(.75*log(S,2)))) > .97
    # Zero-deleted binary modes in a cube comparably small in each axis.
    width = int(S/(12*log(S)))
    e_max = 2*pi*sqrt(3)*width/S
    assert e_max*log(S) < 1
    massless = width**3*log1p(exp(-e_max*log(S)))
    assert massless > width**3*log1p(exp(-1))
    assert 1+exp(-1/(4*S)) > 1.999
    for p in (Q(1,10**8),Q(1,S)):
        centered = (-p,1-p)
        assert sum(w*v*v for w,v in zip((1-p,p),centered)) == p*(1-p)
print('thermal prices and slow-overlap examples exercised')

# Enumerate every ladder of short lengths, including non-doubling ones.
# The monotone B is independent of the ladder. Spikes deliberately check
# that the cost of the first rung cannot be dropped.
for terminal in (7,9,12):
    s = 64*terminal
    for d in (2,3):
        for power in (0,2,8):
            B = {p:Q(1,p**power) for p in range(d,terminal)}
            Qsum = (d*d*B[d]+sum(p*B[p] for p in B))/s**2
            def price(seq):
                return sum(B[p]/(terminal//u)**2 for p,u in zip(seq,seq[1:]))
            options = ([d]+[p for p,x in zip(range(d+1,terminal),bits) if x]+[terminal]
                       for bits in product((0,1),repeat=terminal-d-1))
            best = min(price(a) for a in options)
            doubled = [d]
            while doubled[-1]<terminal:
                doubled.append(min(2*doubled[-1],terminal))
            assert 2048*Qsum <= best <= price(doubled) <= 262144*Qsum
        assert price([d,terminal]) > price([d+1,terminal])
print('weighted sum versus all small ladders exercised')
