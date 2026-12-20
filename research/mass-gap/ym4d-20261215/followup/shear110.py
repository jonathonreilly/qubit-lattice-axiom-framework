"""SH110. Finite checks of the identities and failure control, no sampling."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import comb, cos, log, pi, sin

# Cyclic finite grid with a shared pair of inputs, a positive density
# on each input, and all joint frequencies of the two output sums.
n = 9
index = range(n)
angles = [2*pi*(j+.5)/n for j in index]
def law(a, b, c):
    v = [sin(x/2)**a*exp(b*cos(x)+c*sin(x)).real for x in angles]
    return [u/sum(v) for u in v]
laws = [law(2, 2, -1), law(1, -3, 1), law(0, 1, 3), law(2, 0, 1)]
roots = [exp(2j*pi*k/n) for k in index]
def ft(p, k):
    return sum(p[j]*roots[(k*j) % n] for j in index)
table = [[0.]*n for _ in index]
for a,b,c,d in product(index, repeat=4):
    u,v = (a+c+d) % n, (b+c-d) % n
    table[u][v] += laws[0][a]*laws[1][b]*laws[2][c]*laws[3][d]
bound = 0.
dependence = 0.
for i,j in product(index, repeat=2):
    direct = sum(table[u][v]*roots[(i*u+j*v) % n]
                 for u,v in product(index, repeat=2))
    formula = (ft(laws[0],i)*ft(laws[1],j)*
               ft(laws[2],i+j)*ft(laws[3],i-j))
    assert abs(direct-formula) < 1.e-13
    if i or j:
        bound += abs(formula)
    wrong = (ft(laws[0],i)*ft(laws[1],j)*ft(laws[2],i)*
             ft(laws[2],j)*ft(laws[3],i)*ft(laws[3],-j))
    dependence = max(dependence,abs(wrong-formula))
assert dependence > .001
assert max(abs(n*n*t-1) for row in table for t in row) <= bound+1.e-12
print("shared input Fourier coefficients verified", n*n)
print("largest error if the shared inputs are redrawn", format(dependence,".8f"))

# Check the antichain estimate at unequal, repeated and signed weights.
for s in range(1,14):
    atoms = {}
    for signs in product((-1,1),repeat=s):
        k = sum(x*(-1)**j*(1+j%4) for j,x in enumerate(signs))
        atoms[k] = atoms.get(k,0)+1
    assert max(atoms.values()) <= min(2**(s-1),comb(s,s//2))
print("sign sum atom checks through support",s)

# An exact frozen entrance with unequal prior and bridge probabilities.
# Finite table close to uniform. Every split follows the restarted q.
Z = range(4)
W = [F(x,17) for x in (1,3,5,8)]
L = 23
delta = F(1,100)
def probs(z):
    return [F(2000+((z*i+4*z)%L)-11,2000*L) for i in range(L)]
ref = probs(7)
bridge = [probs(z+1) for z in Z]
for v in [ref]+bridge:
    assert sum(v)==1 and max(abs(p*L-1) for p in v)<=delta
def dot(a,b):
    return sum(W[z]*a[z]*b[z] for z in Z)
def sub(a,b):
    return [x-y for x,y in zip(a,b)]
one = [F(1)]*len(Z)
def sq(a):
    return dot(a,a)
def mass(E):
    return sum(ref[i] for i in E)
def ratios(E):
    return [sum(bridge[z][i] for i in E)/mass(E) for z in Z]
def potential(E):
    return sq(sub(ratios(E),one))
def tree(E):
    if len(E)==1:
        return potential(E),F(0),0.
    k = max(1,len(E)//3)
    children = [E[:k],E[k:]]
    r = ratios(E)
    weights = [W[z]*r[z]**2/sq(r) for z in Z]
    assert sum(weights)==1
    gain = -potential(E)
    variance = qtotal = leaves = cost = F(0)
    loss = 0.
    for b,child in enumerate(children):
        p = mass(child)/mass(E)
        rc = ratios(child)
        d = sub(rc,r)
        pz = [p*rc[z]/r[z] for z in Z]
        q = sum(weights[z]*pz[z] for z in Z)
        assert q==p*(1+dot(r,d)/sq(r))
        assert q*q*sq(r) <= p*p*sq(rc)  # likelihood telescopes
        qtotal += q
        gain += q*potential(child)
        variance += p*sq(d)
        h = sum(weights[z]*(pz[z]-p)**2 for z in Z)
        assert h==p*p*sq(d)/sq(r)
        if b==0:
            local = h/(p*(1-p))
        else:
            assert local==h/(p*(1-p))
        v,c,g = tree(child)
        leaves += q*v
        cost += q*c
        loss += float(q)*(log(sq(rc)/sq(r))+g)
    assert qtotal==1 and 2*gain>=variance==sq(r)*local
    return leaves,cost+local,loss
leaves,cost,loss = tree(list(range(L)))
assert cost/3 <= leaves <= 9*delta**2
assert 0 <= loss <= float(2*cost)
print("likelihood inequality verified at every child")
print("expected terminal potential",format(float(leaves),".10g"))
print("sum of normalized biases",format(float(cost),".10g"))
print("expected log decrease",format(loss,".10g"))

# A uniform common shift hides the only nonconstant direction of a
# positive rank-two transfer. Integrate all input values exactly.
m = 8
counts = [[[0]*m for _ in range(m)] for _ in range(m)]
for a,b,c in product(range(m),repeat=3):
    counts[a][(a+c)%m][(b-c)%m] += 1
assert all(t==1 for row in counts for col in row for t in col)
def sign(a):
    return 1 if a<m//2 else -1
lam = F(9999,10000)
def kernel(a,b,power):
    return 1+lam**power*sign(a)*sign(b)
for a,b in product(range(m),repeat=2):
    assert sum(kernel(a,c,1)*kernel(c,b,3) for c in range(m))/m == kernel(a,b,4)
def trace(power):
    return sum(kernel(a,a,power) for a in range(m))/m
purity = trace(8)/trace(4)**2
assert purity==(1+lam**8)/(1+lam**4)**2
print("uniform outputs at every first input, full purity",format(float(purity),".10f"))
