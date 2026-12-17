"""HS51 finite identities. Probability weights are rational, logs floating point.
The binary port tests the entropy accounting, not a Wilson realization.
"""
from fractions import Fraction as Q
from itertools import product
from math import log, exp, isclose

def check_ports():
    a,b=Q(19,20),Q(9,10)
    x=(a*b)**2
    s,k=1,2
    N=s+k
    h=lambda t:log(1+float(x**t))
    rates=[a,b,b,a]*k
    C=1+x**(2*N)
    def col(t,i,y):
        return 1+x**t*i*y
    mass=Q(0)
    tilt=Q(0)
    joint=[{} for _ in range(len(rates)+1)]
    edges=[{} for _ in rates]
    ref=[{} for _ in rates]
    for bits in product([-1,1],repeat=len(rates)+2):
        z,y=bits[:-1],bits[-1]
        p=Q(1,4)
        for i,t in enumerate(rates):
            p*=(1+t*z[i]*z[i+1])/2
        m=p*col(N,z[0],y)*col(s,z[-1],y)/C
        mass+=p
        tilt+=m
        for i,zi in enumerate(z):
            key=(zi,y)
            joint[i][key]=joint[i].get(key,0)+m
            if i<len(rates):
                key=(zi,z[i+1],y)
                ref[i][key]=ref[i].get(key,0)+p
                edges[i][key]=edges[i].get(key,0)+m
    assert mass==tilt==1
    for i in range(0,4*k+1,4):
        assert joint[i][1,1]+joint[i][1,-1]==Q(1,2)
    assert joint[0][1,1]==col(N,1,1)**2/(4*C)
    assert x!=a*a   # reusing the first intermediate state
    def ent(i):
        return sum(float(t)*log(4*float(t)) for t in joint[i].values())
    rem=[x**s]*(len(rates)+1)
    for i in reversed(range(len(rates))):
        rem[i]=rem[i+1]*rates[i]
    def lnf(i):
        return sum(float(t)*log(float(1+rem[i]*z*y))
                   for (z,y),t in joint[i].items())
    q=2.
    cost=0.
    bmax=0.
    r=3.
    for i in range(len(rates)):
        joint_kl=sum(float(t)*log(float(t/ref[i][u])) for u,t in edges[i].items())
        assert isclose(joint_kl,ent(i)+lnf(i+1)-lnf(i),abs_tol=1e-12)
        p=q
        if i%4 in [1,2]:
            p=1+(q-1)/r
            j=i if i%4==1 else i+1
            charge=ent(j)   # reveal the whole binary input as label
            bmax=max(bmax,charge)
        else:
            charge=0.
        alpha=1/p-1/q
        cost+=alpha*charge
        assert joint_kl+alpha*charge+1e-12>=ent(i)*(1-1/q)+ent(i+1)/p
        q=p
    theta=2/(1+r**(2*k))
    assert h(2*N)<=theta*h(2*s)+2*cost+1e-12
    assert h(2*N)<=theta*h(2*s)+(1-theta)*bmax+1e-12
    assert h(2*N)>theta*h(2*s)
    print("binary theta, heat, charged upper, dropped-label upper",
          *(round(t,7) for t in (theta,h(2*N),theta*h(2*s)+2*cost,theta*h(2*s))))

def more():
    for n in [3,7,134]:
        x=Q(n-1,n)
        variance=2*x/(1-x)
        norm=2*x*x/(1+x)
        assert norm==variance*(x-norm)
        assert norm>x*x
    for j in range(2,35):
        for i in range(1,101):
            x=Q(i,100)
            assert j*(1-x)*x**(2*j)<=1-x**j
    x=Q(1,2)
    assert 4*(1-x)>1-x**4
    print("Gaussian equality cases",3,"smoothed loss cases",33*100)
    for n in [8,64,512]:
        # Evaluate the long product via logarithms.
        t=(round(n*8*log(n))-2)*log(1+1/n)
        assert 2*exp(-t)*n**6<1
    print("charging one common component over a growing path: OK")
if __name__=="__main__":
    check_ports()
    more()
