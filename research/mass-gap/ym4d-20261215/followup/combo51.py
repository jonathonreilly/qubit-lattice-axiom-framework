"""CW51 finite algebra only. Run with Python 3. No field simulation."""
from fractions import Fraction as Q
from math import log, sqrt

# Model two orientations of an absolute change in a reversible chain.
# Four tilted arcs are separated by gaps. Compare a short-circle
# Hilbert-Schmidt norm estimate with the actual long trace.
def mm(a,b):
    return [[sum((a[i][k]*b[k][j] for k in range(2)),Q(0))
             for j in range(2)] for i in range(2)]
def pw(a,k):
    v=[[Q(1),Q(0)],[Q(0),Q(1)]]
    for _ in range(k):
        v=mm(a,v)
    return v
def tr(a):
    return a[0][0]+a[1][1]
def transpose(a):
    return [list(x) for x in zip(*a)]
def test_trace():
    R=[[Q(7,8),Q(1,8)],[Q(1,8),Q(7,8)]]
    n,b=8,4
    tilt=7
    s=pw(R,2)
    f=[[1,tilt],[tilt,1]]
    def arc(p):
        return mm([[s[i][j]*f[i][j]**p for j in range(2)]
                   for i in range(2)],pw(R,n-2))
    V=arc(1)
    hs=tr(mm(V,transpose(V)))
    bound=tr(mm(arc(2),pw(R,n)))
    assert hs <= bound
    long=tr(pw(mm(V,pw(R,n)),b))
    z=tr(pw(R,n))
    assert long*long <= z*z*hs**b <= z*z*bound**b
    # Replacing all other norms by one loses the repeated charges.
    assert long*long > z*z*bound
    print("squared HS, short trace, long trace",*(round(float(x),5)
                                                  for x in (hs,bound,long)))
def test_scales():
    for l in [10,30,60]:
        L=2**(5*l)
        T=5*l
        for g in [0,1,2]:
            G=max(T,2**(g*l))
            for m in [2**(l//2),2**(3*l)]:
                j=m*T
                u=2*((j+2*G-1)//(2*G))
                h=Q(u,m)
                assert Q(T,G)<=h<=Q(T,G)+Q(2,m)
                lam2=min(L*G,2**(6*l))
                assert lam2<=L*G
                w2=Q(L*L*lam2,G*G)/(h*h)
                assert w2<=Q(L*L*lam2,T*T)
                # T = log_2 L. Use that log in U.
                U2=w2*h*T/L
                assert U2<=L*L
                if G==2**l and m==2**(3*l):
                    assert U2==L*L
                if G==2**(2*l) and m==2**(l//2):
                    assert U2 < L*L//4
        # At polynomial heat the larger tilt breaks the O(G) budget.
        assert 2**(6*l)>L*T
    print("tilt and mesh cases",18)
    # All exponents use units of 1/100. At G=L^.50 the refinement
    # costs t_*^2 G/G' instead of (G/Lambda)^2 on the same mesh.
    for gamma in range(1,60):
        lam=min((100+gamma)/2,60)
        t=max((gamma-100)/2,(5*gamma-300)/2)
        gp=lam+t
        assert t<0 and 0<gp<=gamma
        assert 2*t+gamma-gp <= 2*(gamma-lam)
        if gamma==50:
            assert (2*t+gamma-gp,2*(gamma-lam))==(-35,-20)
    # Splitting at t=L^(-1/4) maximizes t T0^3 at L^2.
    for a in range(501):
        t=-Q(a,100)
        T=min(t+1,(1-t)*Q(3,5))
        assert t+3*T<=2 and 3*t+5*T<=3
    print("refined price at G=L^.50","L^(-.35) vs L^(-.20)")
def test_price():
    # Price by the true later normalized heat. Multiplicity matters.
    L,h,eps=2**15,Q(1,2),0.5
    delta=eps*float(h)*log(L)/(2*L)
    ys=[float(h)/L/5]*8 + [1.1*float(h)/L]*4+[.95*delta]*8
    M=1+sum((1-y)**(L/(2*float(h))) for y in ys)
    assert len(ys)<=M*L**(eps/3)
    assert sum(y<float(h)/L for y in ys)<=2*M
    assert sum((1-y)**(L/(2*float(h))) for y in set(ys))<M-1
    print("nodes, distinct, M",len(ys),len(set(ys)),round(M,6))
    for r in [8,32,128]:
        omega=log(r)
        delta=float(h)*omega/L
        assert (1-delta)**(-L/(2*float(h)))<=r**.6
    # Geometric decay is charged only on the complementary energies.
    for J in [3,101,511]:
        N=L
        rho=(1-float(J)/L)
        close=1+2*sum(rho**k for k in range(1,N))
        assert J*close<=3*L
        assert J*(L//2)>L
    print("relative cuts and momentum sums",3)
def test_periods():
    N=14
    z=1-Q(1,2**32)
    probs=[Q(3,4)*Q(1,4)**i for i in range(N)]
    assert sum(probs)+Q(1,4)**N==1
    assert sum(p*2**i for i,p in enumerate(probs))+Q(3,2)*Q(1,2)**N==Q(3,2)
    off=sum(p*(1-z**(2**i)) for i,p in enumerate(probs))
    assert Q(3,4)<=off/(1-z)<=Q(3,2)
    assert off < 1 and 2*sum(probs)-off > 1
    print("truncated off-diagonal / splitting",round(float(off/(1-z)),6))
    for L in [2**15,2**30,2**60]:
        W=L*sqrt(L/log(L))
        assert L/log(L)<L/sqrt(log(L))<L<W<L*L
    print("intermediate slow sign rejected by displacement, not by heat")
if __name__=='__main__':
    test_trace()
    test_scales()
    test_price()
    test_periods()
