"""SW58. Exact swaps of two interiors, unrelated exterior weights."""
from fractions import Fraction as Q
from itertools import product
from math import log, exp, expm1
K = [[Q(1,2), Q(1,3), Q(2,3)], [Q(2,7), Q(1,9), Q(9,10)]]
outer = [[2,7], [11,3]]
for e in (Q(1,100),Q(1,10**9)):
    inner = [[e,4*e,3*e],[1,3,7]]
    def raw(a,u,y,z):
        return inner[a][z]*outer[u][y]*K[y][z]
    def part(a,u):
        return sum(raw(a,u,y,z) for y,z in product(range(2),range(3)))
    target=part(1,0)*part(0,1)/(part(0,0)*part(1,1))
    total=swapped=miss=Q(0)
    average=0.
    for y,z,b,c in product(range(2),range(3),range(2),range(3)):
        w=raw(0,0,y,z)*raw(1,1,b,c)/(part(0,0)*part(1,1))
        cross=K[y][c]*K[b][z]
        ratio=cross/(K[y][z]*K[b][c])
        total+=w
        swapped+=w*ratio
        miss+=w*cross
        average+=float(w)*log(ratio)
    assert total==1 and swapped==target and miss!=target and target!=1
    assert average<log(target)
    print('weight',e,'swap',target,'log and Jensen %.7f %.7f'%(log(target),average))
for m in (100,10000):
    p=1/m
    for g in (1/m,1.):
        rho=exp(-g)
        D=1+rho*(1-p)/p
        assert (D-1)*p/(1-p)>=rho-1.e-12
        assert D/(-expm1(-g))<4*m*m
        print('m',m,'g',g,'conditional return %.7f'%rho)
