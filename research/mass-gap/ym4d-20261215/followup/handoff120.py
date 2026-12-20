"""Round 120. Small rational controls, no Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import log

def power(r,n,i,j):
    return (1+i*j*r**n)/2

for r in [F(1,3), F(7,8), F(63,64)]:
    s=(-1,1)
    L=8
    Z=1+r**L
    short=1+r
    total=bound=second=F(0)
    for u,v in product(s,repeat=2):
        joint=[]
        for y in s:
            mass=power(r,1,u,y)*power(r,1,y,v)*power(r,L-2,v,u)/Z
            upper=power(r,1,y,y)*power(r,1,u,u)*power(r,L-2,v,u)/Z
            assert upper>=mass
            if u==v==y:
                assert power(r,2,y,y)**2*power(r,L-2,v,u)/Z < mass
            total+=mass
            bound+=upper
            joint.append(mass)
        second+=(joint[0]-joint[1])**2/sum(joint)
    assert total==1 and bound==short**2/Z
    assert float(second)<=4*log(short)-2*log(Z)
    weights={}
    for z in product(s,repeat=L):
        w=1/Z
        for i in range(L):
            w*=power(r,1,z[i-1],z[i])
        weights[z]=w
    def project(f,parity):
        norm={}
        vals={}
        for z,w in weights.items():
            a=z[parity::2]
            norm[a]=norm.get(a,0)+w
            vals[a]=vals.get(a,0)+w*f[z]
        return {z:vals[z[parity::2]]/norm[z[parity::2]] for z in weights}
    f={z:z[4] for z in weights}
    def corr(f):
        return sum(w*z[0]*f[z] for z,w in weights.items())
    initial=corr(f)
    f=project(project(project(f,1),0),1)
    assert corr(f)==initial
    f=project(project(f,0),1)
    assert corr(f)!=initial  # reached the origin

    weights={(u,v):(1+r*u*v)/4 for u,v in product(s,repeat=2)}
    f={z:z[0] for z in weights}
    for n in range(1,9):
        for _ in range(2):
            f=project(project(project(f,1),0),1)
        assert corr(f)==r**(4*n+2)
        assert corr(f)!=r**(4*n+1)
    assert sum(weights[z]*z[0] for z in weights)==0
print("Round 120: product mass, shifted partitions, finite propagation and frozen pair pass")
