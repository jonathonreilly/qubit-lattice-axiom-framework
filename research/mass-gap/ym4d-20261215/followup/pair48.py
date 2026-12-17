"""PM48. Exact rational controls of signs, thinned marks and both endpoints."""
from fractions import Fraction as F
from itertools import product

def test(pi, f, lam, mu, cut, zero, sharp=False):
    I=range(len(pi))
    pairs=list(product(I,repeat=2))
    assert sum(pi)==1 and sum(p*x for p,x in zip(pi,f))==0
    assert 0<=mu<lam<1
    def dot(a,b): return sum(p*x*y for p,x,y in zip(pi,a,b))
    def mul(M,g): return [sum(pi[j]*M[i,j]*g[j] for j in I) for i in I]
    S={(i,j):mu*(i==j)/pi[i]+1-mu+(lam-mu)*f[i]*f[j]/dot(f,f) for i,j in pairs}
    assert min(S.values())>0 and mul(S,[1]*len(pi))==[1]*len(pi)
    assert mul(S,f)==[lam*x for x in f]
    vals=[F(1),lam]+[mu]*(len(pi)-2)
    H=sum(x*x for x in vals)
    purity=sum(x**4 for x in vals)/H**2
    c3=sum(x**6 for x in vals)/H**3
    D=sum(x*x*(1-x*x) for x in vals)
    delta=1-lam*lam
    J={(i,j):pi[i]*pi[j]*S[i,j]**2/H for i,j in pairs}
    assert sum(J.values())==1
    sign=[int(x>0) if x!=0 else zero for x in f]
    marks={}; costs={}; m=lam*lam/H
    for a in range(2):
        g=[abs(f[i]) if sign[i]==a else F(0) for i in I]
        n=dot(g,g); u=mul(S,g)
        e=[x-lam*y for x,y in zip(u,g)]; se=mul(S,e)
        assert min(e)>=0 and dot(e,e)<=delta*n
        assert dot(se,se)<=delta*(D+delta)*n
        M={(i,j):min(F(1),2*lam*g[i]*g[j]/(n*S[i,j])) for i,j in pairs}
        mass=sum(M[k]*J[k] for k in pairs)
        assert mass>=m
        for i,j in pairs:
            marks[a,(i,j)]=M[i,j]*m/mass
            costs[a,(i,j)]=u[i]*u[j]/n
    label={(i,j): sign[i] if sign[i]==sign[j] else
           1-int(costs[1,(i,j)]<costs[0,(i,j)]) for i,j in pairs}
    prob=err=EW=Q=q=F(0)
    for A,B in product(pairs,repeat=2):
        x,y=A; u,v=B
        W=S[x,v]*S[u,y]/(S[x,y]*S[u,v])
        p=J[A]*J[B]
        EW+=p*W
        Q+=p*max(0,1-W/cut)
        q+=p*int(W<cut)
        if label[A]!=label[B]:
            event=1-(1-marks[label[A],A])*(1-marks[label[B],B])
            prob+=p*event
            err+=p*event*W
    price=sum(pi[i]*pi[j]*S[i,j]*costs[1-label[i,j],(i,j)] for i,j in pairs)
    assert prob==2*m*(1-m) and EW==purity and Q<=q
    assert err<=4*lam*price/H**2 and Q>=prob-err/cut
    # 3+2*sqrt(2)<6
    assert price**2<=36*delta**2*(D+delta)
    if sharp:
        assert q<2*(purity-c3)
        assert 100*cut**2*D < delta**2 < 400*cut**2*D
        assert lam**2 > 0
        # Half-power of S has negative opposite entry. Square both sides
        # using the exact square root of mu supplied by a square denominator.
        from math import isqrt
        b=isqrt(mu.denominator)
        assert b*b*mu==1 and lam>(1-pi[2]+pi[2]/b)**2
    return int(Q<q), int(Q<2*(purity-c3))

if __name__=='__main__':
    count=smaller=passes=0
    for b in (4,9,16,25,100,10000):
        rho=F(1,b**4)
        pi=((1-rho)/2,(1-rho)/2,rho)
        for zero in (0,1):
            for cut in (rho/2,rho*b/8,F(1,5)):
                a,c=test(pi,[F(1),-1,0],1-rho,F(1,b),cut,zero,
                         cut==rho*b/8 and b>=9)
                count+=1; smaller+=a; passes+=c
        for cut in (rho/8,rho**3,F(1,7)):
            a,c=test((1-rho,rho),[rho,rho-1],1-rho,F(0),cut,0)
            count+=1; smaller+=a; passes+=c
        test((F(1,4),)*4,[F(-2),-1,1,2],F(1,2),F(1,4),1/F(b),0)
    print("rare and zero-sign cases",count,"strict hinge gains",smaller,"strict upper passes",passes)
    print("four-state mixed labels verified; sharp PSD controls fail half-power positivity")
