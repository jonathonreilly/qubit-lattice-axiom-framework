"""Rational controls for the closed-cycle tilt. Run python3 cycle222.py."""
from fractions import Fraction as Q
from itertools import product
from math import prod, fsum, isclose

omega = (Q(3,5), Q(4,5))
s = Q(3,8)
def P(l,i,j):
    return s**l*(i==j)+(1-s**l)*omega[j]**2

def K(l,i,j):
    return P(l,i,j)*omega[i]/omega[j]

for b,R in ((2,3),(3,2),(3,3),(4,2)):
    u,N=b-1,b*R
    trace = sum(P(N,i,i) for i in range(2))
    tilted, raw, full, weights = [], [], [], []
    for x in product(range(2),repeat=N):
        def ratio(t,T):
            z=x[(t+b)%N]
            return T(b,x[t],z) / T(u,x[(t+1)%N],z)
        p=prod(P(1,x[t-1],x[t]) for t in range(N))/trace
        assert p==prod(K(1,x[t-1],x[t]) for t in range(N))/trace
        weights.append(p)
        t1=[prod(ratio(t,P) for t in range(j,N,b)) for j in range(b)]
        t2=[prod(ratio(t,K) for t in range(j,N,b)) for j in range(b)]
        assert prod(t1)==prod(t2)
        tilted.append(t1)
        raw.append(t2)
        full.append(prod(t1))
    assert sum(weights)==1
    for j in range(b):
        fixed=sum(p*t[j] for p,t in zip(weights,tilted))
        wrong=sum(p*t[j] for p,t in zip(weights,raw))
        assert fixed==1 and wrong!=1
    def mean(theta):
        return fsum(float(p)*float(r)**theta for p,r in zip(weights,full))
    diagonal=mean(R**(-.5)/b)
    extremal=mean(1/b)
    assert 0<extremal<=1 and 0<diagonal<=1
    root= float(trace)**(1/N)
    assert isclose(fsum(float(p)*(float(r)/root**N)**(1/b) for p,r in zip(weights,full)),
               extremal * float(trace)**(-1/b))
    print('b,R, raw individual residue, corrected individual residue, full at 1/b, full diagonal',
          b,R,float(wrong),float(fixed),extremal,diagonal)

from math import log, sqrt, sinh, exp

# A two-bit row. One predecessor, a middle row and a terminal pin.
idx = range(4)
pi = [Q(j, 10) for j in range(1,5)]
def M(n,i,j):
    return s**n*(i == j)+(1-s**n)*pi[j]

def pin(l,r,x,y,z):
    return M(l,x,y)*M(r,y,z)/M(l+r,x,z)

for N in (5,8,12):
    trace = sum(M(N,i,i) for i in idx)
    h = [None]+[sum(float(M(v,i,j)*M(N-v,j,i)/trace)*log(M(v,i,j))
                      for i,j in product(idx,repeat=2)) for v in range(1,N+1)]
    d = [None]+[h[i]-h[i+1] for i in range(1,N)]
    assert d[-1] >= -1e-14
    for u in range(1,N-1):
        b = u+1
        I = E = 0
        for x,z in product(idx,repeat=2):
            p = M(b,x,z)*M(N-b,z,x)/trace
            f = [pin(1,u,x,y,z) for y in idx]
            g = [pin(1,N-1,x,y,x) for y in idx]
            assert sum(f) == sum(g) == 1
            I += float(p)*sum(float(a)*log(a/c) for a,c in zip(f,g))
            for groups in (([0,1],[2,3]),):
                fp = [sum(f[i] for i in gr) for gr in groups]
                gp = [sum(g[i] for i in gr) for gr in groups]
                E += float(p)*(1-sum(sqrt(a*c) for a,c in zip(fp,gp)))
                for j,gr in enumerate(groups):
                    E += float(p*fp[j])*(1-sum(sqrt(f[i]*g[i]/(fp[j]*gp[j])) for i in gr))
        assert isclose(I,d[u]-d[N-1],abs_tol=3e-14)
        assert 2*E <= I+2e-14
        for r in range(1,N-u):
            assert h[u]-h[u+r]+h[N]-h[N-r] <= r*I+5e-14
        double = 0.
        for x,y,z,v in product(idx,repeat=4):
            p = M(1,x,y)*M(u,y,z)*M(1,z,v)*M(N-u-2,v,x)/trace
            double += float(p)*log(M(u,y,z)*M(u+2,x,v)/(M(b,x,z)*M(b,y,v)))
        assert double >= -1e-14 and abs(double-d[u]+d[u+1]) < 5e-14
        w=.8/u
        def corr(l):
            return (exp(-w*l)+exp(-w*(N-l)))/(1+exp(-w*N))
        partial=(corr(u)-corr(1)*corr(b))**2/((1-corr(1)**2)*(1-corr(b)**2))
        assert isclose(partial,sinh(w)*sinh((N-b)*w)/(sinh(b*w)*sinh((N-1)*w)))
        assert partial <= 1/b
print("Conditional information, one-link affinity, and pinned oscillator identities OK")
