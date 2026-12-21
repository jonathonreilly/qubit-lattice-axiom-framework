"""Finite algebra for the observation step in round 123."""
from fractions import Fraction as Q
from math import log
from itertools import product
# Correlated row bits, redundant and independently corrupted disclosures.
def H(law, indices):
    weights = {}
    for x,p in law.items():
        key = tuple(x[i] for i in indices)
        weights[key] = weights.get(key,0)+p
    return -sum(float(p)*log(float(p)) for p in weights.values() if p)
for noise in [Q(1,4),Q(1,2),Q(1,16)]:
    law = {(x,y,a):Q(1,2)*(Q(2,3) if x==y else Q(1,3))*
            (noise if x!=a else 1-noise) for x,y,a in product(range(2),repeat=3)}
    info = H(law,[0,1])+H(law,[2])-H(law,[0,1,2])
    def error(i, positions):
        mass, num = {}, {}
        for x,p in law.items():
            z = tuple(x[j] for j in positions)
            mass[z] = mass.get(z,0)+p
            num[z] = num.get(z,0)+p*x[i]
        return sum(num[z]**2/mass[z] for z in mass)
    value = sum(error(i,list(range(i))+[2])-error(i,list(range(i))) for i in range(2))
    assert 2*value<=info+1e-12
    if noise!=Q(1,2):
        assert value>0
for b in (2,4,8):
    c = 3*b*b
    v,a,e = Q(1,4),Q(1,71),Q(1,103)
    initial = v
    for k in range(1,60):
        old = v
        v = old-(old-a-e)/c
        assert old == a+c*(old-v)+e
        assert v == a+e+(initial-a-e)*Q(c-1,c)**k
        assert v > a+(initial-a)*Q(c-1,c)**k
print("Conditional bit prices and the forced recurrence verified")
