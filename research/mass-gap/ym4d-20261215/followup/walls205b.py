"""Exact ring checks of walls205b.md. Finite stress tests, not continuum input."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt, isclose, log

B=4

def law(k,twist):
    return {s: prod_weights(s,k,twist) for s in product((-1,1),repeat=2*B)}

def prod_weights(s,k,twist):
    w=1
    for i,x in enumerate(s):
        flip=-1 if twist and (i+1)%B==0 else 1
        w*=k if s[(i+1)%len(s)]==flip*x else 1
    return w

def check(k,twist):
    states=law(k,twist)
    parent={():states}
    total=sum(states.values())
    assert total==(k+1)**(2*B)+(k-1)**(2*B)
    y0=y=sqrt(total)
    logs=0
    for i in range(B):
        child={}
        avg=0
        for z,t in parent.items():
            w=sum(t.values())
            p=Q(sum(a for s,a in t.items() if s[i]==1),w)
            assert p==Q(sum(a for s,a in t.items() if s[i+B]==1),w)
            both={}
            for x in (-1,1):
                sub={s:a for s,a in t.items() if x==s[i]==s[i+B]}
                child[z+(x,)]=sub
                both[x]=Q(sum(sub.values()),w)
            v=both[1]-p*p
            assert both[-1]==(1-p)**2+v
            rho=v/(p*(1-p))
            assert rho==both[1]/p-(p-both[1])/(1-p)
            g=sqrt(both[1])+sqrt(both[-1])
            assert abs(g-1)<=abs(rho)+1e-13
            assert 2*(g-1)<=rho-rho**2/(1+sqrt(2))**2+1e-13
            if i: assert rho==0
            else: first=(rho,g)
            avg+=sqrt(w)/y*g
        parent=child
        ynew=sum(sqrt(sum(t.values())) for t in parent.values())
        assert isclose(avg,ynew/y)
        logs+=2*log(avg)
        y=ynew
    assert isclose(y,(k+1)**B+(-1 if twist else 1)*(k-1)**B)
    assert isclose(logs,2*log(y/y0))
    return first

(rp,gp),(rm,gm)=check(3,False),check(3,True)
assert rp==-rm>0 and (gp+gm)/2<1
# Ising chain with row-sum influence q below 1/4.
k=Q(5,4)
q=(k*k-1)/(k*k+1)
assert q<Q(1,4)
rho,g=check(k,False)
assert abs(rho)<=q**B/(1-q)
assert abs(log((1+rho)/(1-rho)))<=4*q**B/(1-q)
# Replacing a repeated prefix by independent prefixes spoils the second moment.
assert (rp**2+rm**2)/2>((rp+rm)/2)**2
print("Period telescope, repeated conditionals, relative tail and opposite signs passed.",rp,rm)
