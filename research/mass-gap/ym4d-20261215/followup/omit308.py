"""Exact finite challenges for OM308. Use python3 omit308.py."""
from fractions import Fraction as F
from itertools import product
from math import factorial
a=[F(1,4**j*factorial(j)*factorial(j+1)) for j in range(35)]
ratios=[(i+1)*a[i+1]/a[i] for i in range(34)]
assert all(ratios[i]==F(1,4*(i+2)) for i in range(len(ratios)))
for x in [1,7,24]:
    weights=[v*x**i for i,v in enumerate(a[:-1])]
    assert sum(u*v*(i-j)*(ratios[i]-ratios[j]) for i,u in enumerate(weights)
              for j,v in enumerate(weights))<0

K=[[9,3,1],[3,5,2],[1,2,50]]
I=range(2)
D=max(F(K[i][j]*K[k][l],K[i][l]*K[k][j])
      for i,j,k,l in product(I,repeat=4))
mass=sum(K[i][j] for i,j in product(I,repeat=2))
m=[sum(K[i][j] for j in I) for i in I]
assert all(K[i][j]*mass*D>=m[i]*m[j] for i,j in product(I,repeat=2))
assert any(K[i][j]*mass<m[i]*m[j] for i,j in product(I,repeat=2))
for vals in product(range(-2,3),repeat=2):
    total=sum(m[i]*m[j]*(vals[i]-vals[j])**2 for i,j in product(I,repeat=2))
    pair=sum(K[i][j]*(vals[i]-vals[j])**2 for i,j in product(I,repeat=2))
    assert total<=D*mass*pair

# Rare pinned history. Reusing one Bernoulli answer, and resampling
# the entire history, both yield the wrong moment.
p=F(1,10**7)
for copies in (2,4,8):
    truth=p*F(1,2)**copies
    assert (p/2)**copies < truth < p/2
    assert truth/p==F(1,2)**copies
for M in (1,2,7,32):
    for x in [F(i,16) for i in range(17)]:
        assert x**(2*M)*(1-x*x) <= min(F(1,M+1),(1-x**(2*M))/M)
print("OM308 coefficients, kept pairs, replicated histories and spectral bounds passed")
