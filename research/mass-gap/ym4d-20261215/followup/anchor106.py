"""AF106 finite checks. The discrete comparison uses its own tree normalizer."""
from fractions import Fraction as F
from itertools import product
from math import cos, sin, pi

states = [(1,)+z for z in product((-1,1), repeat=5)]
pairs = [(i,j) for i in range(6) for j in range(i) if i//2 != j//2]
sp = {v:sum(1-v[i]*v[j] for i,j in pairs) for v in states}
B = ((1+F(1,8**162))/2)**5
D = sum(F(1,8**(81*sp[v])) for v in states)/32
assert D <= B
law = []
count = 0
for w in ((1,)*6,(1,-1,-1,1,-1,1)):
    for g in (-1,1):
        A = {v:sp[v]+2*sum(1-g*x*y for x,y in zip(v,w)) for v in states}
        for u,v in product(states,repeat=2):
            assert A[v] <= 49*(sp[v]+A[u])
            count += 1
        H = sum(F(1,8**(81*(sp[u]+A[u]))) for u in states)/32
        l = {v:H*F(8**A[v],8**(81*sp[v]))/(2*B) for v in states}
        assert max(l.values()) <= F(1,2)
        mass = {v:l[v]/8**A[v] for v in states}
        law.append([m/sum(mass.values()) for m in mass.values()])
assert all(x==law[0] for x in law)
print("discrete cube pairs",count,"fixed-anchor laws",len(law))
# Noncentral anchor exp(i t) at identity walls, other five raw links fixed.
# Trial u all identity. v_i=exp(-it) off anchor, v_1=1.
# S(v)=4h, A(gv)=6h and A(gu)=12h. Omitting g changes this derivative.
for j in range(29):
    t = (j+1)*pi/30
    h = 1-cos(t)
    V = 81*(4*h+12*h)-6*h
    assert V >= 32*16*h
    grad = (81*16-6)*sin(t)
    assert grad*grad <= 2*(81*16-6)*V+1e-8
    assert abs(grad-(81*4-6)*sin(t)) > 1
print("moving anchor derivative and fixed-anchor adverse",29)
