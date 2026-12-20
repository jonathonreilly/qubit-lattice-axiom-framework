"""Scale and path multiplicity tests for RH108a, Python 3, no path samples."""
from fractions import Fraction as Q
from collections import Counter
for p in (2,3,16,1000):
    alpha=Q(1,p)
    a0=alpha/2
    k,lam,gam=alpha/32,Q(1,2),alpha/4
    q=10+2*gam
    sig=a0/(8*q)
    assert 2*k<gam<alpha*(lam-k)
    assert 4*sig*q/a0<1 and sig*(4+gam)<1
    assert 3*k*sig<1+sig*(2*k-gam)<1
    assert 0<1-q*sig<1
    print("alpha",alpha,"loss exponent",1+sig*(2*k-gam),"tail exponent",1-q*sig)
for m in (2,3,9,21):
    uses=Counter()
    bridges=Counter()
    for i in range(2):
        for x in range(m):
            for y in range(m+1):
                for z in range(m):
                    key=(i,x,y,z)
                    bridges[key]+=1
                    for h in range(z+1,m+1):
                        uses[key]+=1
    assert max(uses.values())==m
    assert max(bridges.values())==1
    assert sum(uses.values())==m*m*(m+1)**2
    print("side",m,"vertical faces",len(uses),"strip max",max(uses.values()))
