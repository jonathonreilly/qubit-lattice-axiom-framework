"""Small finite and Gaussian checks for TN51. No fitted or measured data."""
from fractions import Fraction as R
from itertools import product
from math import erf, log, sqrt

states = (-1, 1)
# Two signs sharing the same gauge. Inverting both is a symmetry.
space = list(product(states, repeat=2))
pairs = list(product(space, repeat=2))
weight = {x: R(1 if x[0] == x[1] else 2) for x in space}
raw = {(x, z): weight[x]*weight[z]*R(2)**sum(a*b for a, b in zip(x, z))
       for x, z in pairs}
q = {v: raw[v]/sum(raw.values()) for v in pairs}
pi = {x: sum(q[x, z] for z in space) for x in space}
inv = lambda x: tuple(-a for a in x)
p = {(x, z): q[x, z]/pi[x] for x, z in pairs}
K = {1: {(x, z): (p[x, z]+p[x, inv(z)])/(2*pi[z]) for x, z in pairs}}
for i in range(2, 10):
    K[i] = {(x, z): sum(p[x, y]*K[i-1][y, z] for y in space)
            for x, z in pairs}
B = {i: sum(pi[x]*M[x, x] for x in space) for i, M in K.items()}
s = 1
j = 2*s+1
Q = {(x, z, y): q[x, z]*K[s][x, y]*K[s][z, y]*pi[y]/B[j]
     for x, z in pairs for y in space}
assert sum(Q.values()) == 1
for x,z in pairs:
    assert sum(Q[x,z,y] for y in space) == q[x,z]*K[2*s][x,z]/B[j]
for y in space:
    m = sum(Q[x,z,y] for x,z in pairs)
    assert sum(Q[x,z,y] for x,z in pairs if x[0] == 1) == m/2
# Conditional independence at the true terminal noise, evaluated at W=0.
cond = {(x,z): q[x,z]*R(2)**(-sum((a+b)**2 for a,b in zip(x,z))//2)
        for x,z in pairs}
for x,y,z,w in product(space, repeat=4):
    assert cond[x,z]*cond[y,w] == cond[x,w]*cond[y,z]
assert any(q[x,z]*q[y,w] != q[x,w]*q[y,z]
           for x,y,z,w in product(space,repeat=4))
I = {i: sum(float(pi[x]*pi[y]*M[x,y])*log(M[x,y]) for x,y in pairs)
     for i,M in K.items()}
for t in range(1,5):
    # Max over all events in (8), using its positive part.
    pos = sum(q[v]*max(0,1-K[2*t][v]) for v in pairs)
    assert float(pos) <= 2*(I[t]-I[t+1])+1e-13
print("projected heat", B[j], "free gauge bit independent, raw iid substitution rejected")

# Gaussian equality in the channel estimate to first order at weak signal.
tau, a = .5, 7.
for r in [1e-2,1e-4,1e-6]:
    # Var(Z)=a, Var(Z | Y)=a-r, A=a+tau.
    J = lambda t: log((a+t)/(a-r+t))/2
    ratio = ((a+tau)/(1-tau))*(J(tau)-J(1))/J(1)
    assert 0.999999 <= ratio < 1+r
assert abs(ratio-1)<1e-6
print("Gaussian channel ratio %.7f" % ratio)

# Exact log moments for a linear decoder of a scalar Gaussian. Two endpoints
# attain the distance coefficient in (5) up to the two log(2) terms.
d, variance, k = 20., .5, 20.
Phi = lambda x: .5*(1+erf(x/sqrt(2)))
cost = .5*k*k*variance + log(2*Phi(k*sqrt(variance)))
assert k*d <= 2*cost+d*d/(4*variance)
assert k*d > 2*cost+d*d/(8*variance)
print("midpoint cost %.6f; halving the distance charge fails" % (2*cost+d*d/(4*variance)))

# The order of the raw labels on the very slow sign matters.
for eta in [R(1,2),R(1,100000)]:
    h=1-R(1,10**9)
    rare=eta+(1-eta)*h
    thermal=rare**3/(1+h**3)
    assert thermal>R(49,100)
    independent=2*eta*(1-eta)
    print("rare %.6f thermal %.6f distinct %.6f reused 0" %
          (eta, thermal, independent))

# Infimal convolution with nonuniform costs. Test every active minimizer.
x = list(range(-4, 5))
A = {u: 4*u for u in x}
D = {u: 2+(u % 3) for u in x}
for u,v in product(x,repeat=2):
    assert abs(A[u]-A[v])<=D[u]+D[v]+(u-v)**2
for u in x:
    prices = {v: A[v]+D[v]+2*(u-v)**2 for v in x}
    H = min(prices.values())
    assert abs(H-A[u])<=D[u]
    for v in x:
        if prices[v]==H:
            assert (4*(u-v))**2<=32*D[u]
# The mark selected at a state must be charged at that state.
assert any(abs(A[u]-A[v])>(u-v)**2 for u,v in product(x,repeat=2))
print("quadratic envelope and active slopes pass, zero loss rejected")
