"""Finite controls for local9. No continuum or Wilson inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

# For a symmetric two-state chain E sigma_j sigma_k = rho^|j-k|.
# Compare the sorted-four-index expansion with the tilted path recursion.
rho=F(1,3)
for K in [1,2,3,6,12,24]:
    state={(s,s):F(1,2) for s in (-1,1)}
    for _ in range(K-1):
        new=Counter()
        for (s,v),p in state.items():
            for z in (-1,1):
                new[z,v+z]+=p*(1+s*z*rho)/2
        state=new
    moment=sum(p*v**4 for (_,v),p in state.items())
    coeff=Counter()
    for indices in product(range(K),repeat=4):
        i,j,k,l=sorted(indices)
        coeff[(j-i)+(l-k)]+=1
    assert moment==sum(c*rho**gap for gap,c in coeff.items())
    assert moment<=24*K*K
print("Fourth moment by paths and ordered spacings passed")

for K in (1,2,5,9):
    total=F(0)
    for indices in product(range(K),repeat=4):
        occ=Counter(indices)
        slots=sorted(occ)
        for joins in product([0,1],repeat=len(slots)-1):
            group=occ[slots[0]]
            weight=F(1)
            for j,join in enumerate(joins):
                if join:
                    group+=occ[slots[j+1]]
                    weight*=rho**(slots[j+1]-slots[j])
                else:
                    if group==1:
                        weight=F(0)
                    group=occ[slots[j+1]]
            if group>1:
                total+=weight
    assert total<=24*8*8*K*K
print("Ties and all neutral cut patterns passed")

# Product chain on three binary center coordinates and one neutral spin.
# Slow charged modes survive, but a center-invariant spin only sees rho.
L=64
r=F(999,1000)
M0=1+rho**L
M=(1+r**L)**3*M0
assert M>7 and M<=8*M0
for b in (1,3,8):
    ring=(rho**b+rho**(L-b))/M0
    assert abs(ring-rho**b)<=rho**(L-b)
    # Full path segment TV, obtained by summing over its endpoints.
    tv=sum(abs((1+i*j*rho**b)*(1+i*j*rho**(L-b))/M0
               -(1+i*j*rho**b)) for i,j in product([-1,1],repeat=2))/8
    assert tv<=rho**(L-b)
print("Neutral path comparison with three slow charged bits passed")
for b,k in product([0,1,2,7,29,90],[0,1,2,11,200]):
    for i in range(101):
        x=F(i,100)
        assert x**b*(1-x**k)<=F(k,b+1)
print("Positive-buffer rounding inequality passed")
