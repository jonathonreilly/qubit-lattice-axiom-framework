"""VA315. Exact tests for the thermal cut, graph, and a false independent-edge rule."""
from fractions import Fraction as F
from math import comb
from itertools import product

# Extremum for the angle test and the graph threshold.
assert 2 * F(1,16) / (1+F(1,16))**2 == F(32,289) < F(7,32)
assert 15*F(1,16) < 1
assert F(19,22)**2 < F(3,4)
assert F(3,22)**2 * F(7,4)**7 < 1
assert 1+F(7,4)**8 < 89
assert F(1,89)**12 + F(88,89)**12 < F(7,8)
for tau in (F(1,7), F(1,2), F(7,10)):
    p = tau**8 / (1 + tau**8)
    q = 1 - p
    a = tau*q
    y = p/a
    D = 1/a
    assert y*(D-y)**7 == 1
    assert D**2 * (p*p+q*q*tau*tau) == 1+y*y
    assert y < (D-y)**-3
    # Perturbing the range to tau=1 fails by the balanced cut.
    assert 2*p*q < F(1,2)

# Verify the assignment identity in every row pair from the actual weighted pins.
idx = range(3)
K = [[F(1+3*int(i==j),6) for j in idx] for i in idx]
K2 = [[sum(K[i][z]*K[z][j] for z in idx) for j in idx] for i in idx]
D = sum(K2[i][i] for i in idx)
nu = [K2[i][i]/D for i in idx]
assert D==F(3,2) and nu==[F(1,3)]*3
alpha = 0
for i,j in product(idx,repeat=2):
    accept = 0
    for z,w in product(idx,repeat=2):
        W = K[i][w]*K[j][z]/(K[i][z]*K[j][w])
        U = 2*W/(1+W**2)
        assert U >= F(32,257)
        if i==j:
            assert U == 1
        accept += K[i][z]**2*K[j][w]**2*U/(K2[i][i]*K2[j][j])
    assert accept == K2[i][j]**2/(K2[i][i]*K2[j][j])
    assert accept >= F(1,4)
    alpha += nu[i]*nu[j]*accept
assert alpha==F(1,2) and F(1,4)*(D-F(1,4))**7>1
k=12
bad=3*sum(comb(k,j)*F(2**(k-j),3**k)*F(225,257)**(j*(k-j)) for j in range(1,k))
assert bad < F(1,8)
assert F(1,16)<F(32,289)

# Rare collapsing reset. Common pins retain the split, per-edge redraw misses it.
for N in (10**4, 10**40):
    s=F(1,N**2)
    r=1-F(1,N)
    p=(s+r*(1-s))/(1+r)
    q=1-p
    cross2=(1-r)**2*s*(1-s)/((1+r)**2*p*q)
    assert p**k+q**k+2*comb(k,2)*p*q*cross2 < F(1,1000)
    assert cross2<F(1,16) and p*q>F(32,289)
    assert (1+r*r)/(1+r)**2 >= F(1,2)
    assert 2*s*(1-s)<F(1,100)
false_bad=sum(comb(k,j)*F(1,2)**(j*(k-j)) for j in range(1,k//2+1))
assert false_bad<F(1,8)

# Filling a stride block first is necessary for the deterministic shift bound.
ell, P = 16, 64
A = P//4
wt = [F(0)]*P
for i,j in product(range(A),range(A+1)):
    wt[P//2-A+i+j] += F(1,A*(A+1))
assert sum(wt)==1 and wt==wt[::-1]
raw = [wt[i//ell] if i%ell==0 else 0 for i in range(P*ell)]
fill = [wt[i//ell]/ell for i in range(P*ell)]
def shift_cost(weights,d):
    return sum(abs(x-weights[i-d]) for i,x in enumerate(weights))
assert shift_cost(raw,1)==2
for d in range(1,ell+1):
    assert shift_cost(fill,d)<=F(2*d,(A+1)*ell)
print("VA315 exact checks passed")
