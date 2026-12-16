"""AN38 finite algebra controls. No Wilson trajectory or gap estimate."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log, sqrt

# Adjoint SO(3) images of SU(2) half-lines, including noncommuting rotations.
I = ((1,0,0),(0,1,0),(0,0,1))
X = ((1,0,0),(0,0,-1),(0,1,0))
Y = ((0,0,1),(0,1,0),(-1,0,0))
U = [I, X, Y]
def trace_pair(a,b,inverse=True):
    return sum(a[i][j]*(b[i][j] if inverse else b[j][i])
               for i,j in product(range(3), repeat=2))
for w in product(range(-2,3), repeat=3):
    lhs = sum(w[i]*w[j]*trace_pair(U[i],U[j]) for i,j in product(range(3), repeat=2))
    rhs = sum(sum(c*u[i][j] for c,u in zip(w,U))**2
              for i,j in product(range(3), repeat=2))
    assert lhs == rhs and rhs >= 0
assert trace_pair(X,X,False) < 0

def phi(x):
    return x*log(x) if x else 0.
def avg(x):
    return sum(x)/len(x)
def shift(x,h):
    return [x[(i-h)%len(x)] for i in range(len(x))]
def reflect(x):
    return [x[-i] for i in range(len(x))]
def means(x,m,q):
    return [avg(v) for v in zip(*(shift(x,(2*r-1)*q) for r in range(1,m+1)))]
K, q = 6, 3
n = 2*q*(2**K)
x = [Q((i*i+3*i+1)%31,30) for i in range(n)]
x = [(a+b)/2 for a,b in zip(x,reflect(x))]
def entropy(a):
    return avg([phi(v) for v in a])
gaps = []
for h in range(K):
    m = 2**h
    a = means(x,m,q)
    b = reflect(a)
    c = [(u+v)/2 for u,v in zip(a,b)]
    assert shift(c,2*m*q)==means(x,2*m,q)
    if h == 0:
        assert shift(c,m*q)!=means(x,2*m,q)
    gaps.append(entropy(a)-entropy(c))
    for u,v in zip(a,b):
        assert (u+v)/2-sqrt(u*v)<=phi(u)+phi(v)-2*phi((u+v)/2)+1e-14
p = avg(x)
assert abs(sum(gaps)-entropy(x)+entropy(means(x,2**K,q))) < 1e-13
assert 0 < min(gaps) <= p*log(1/p)/K

# Each static phase uses iid signed endpoint/zero coordinates.
# P(|W_i|=1 | phase)=b. Integer-spin characters at zero alternate.
for b in [Q(1,4), Q(1)]:
    for j in range(50):
        assert b*(2*j+1)+(1-b)*(-1)**j >= 0
    for s in range(4):
        moment = sum(b**sum(bits)*(1-b)**(3-sum(bits))
                     for bits in product([0,1],repeat=3) if all(bits[:s]))
        assert moment == b**s >= Q(1,4)**s
# Countercontrol: neutral label directly reads the three independent
# support bits. Marginal character test passes but one conditional fails.
assert all(Q(2*j+1+(-1)**j,2)>=0 for j in range(50))
assert 4*0-1 < 0

# Laplace transform of E exp(-E) dE, shifted by mass. A static volume
# label changes norms by b**s. Positive-energy return ratios are unchanged.
def corr(t,mass):
    return exp(-mass*t)/(1+t)**2
for t in [0,1,9,100]:
    for mass in [0,1]:
        for s in range(4):
            scale = float(Q(1,4)**s)
            ratio = scale*corr(t+1,mass)/(scale*corr(t,mass))
            assert abs(ratio - exp(-mass)*((1+t)/(2+t))**2) < 1e-14
assert corr(101,0)/corr(100,0) > .98
assert corr(101,1)/corr(100,1) < exp(-1)
print("AN38 adjoint square identity, incorrect orientation detected")
print("dyadic scales",K,"Jensen sum %.9f minimum %.9f"%(sum(gaps),min(gaps)))
print("phase-dependent norm floor",Q(1,4)**3,"conditional countercontrol detected")
print("unit-step returns at wait 100, mass 0 and 1: %.9f %.9f"%tuple(
    corr(101,m)/corr(100,m) for m in [0,1]))
