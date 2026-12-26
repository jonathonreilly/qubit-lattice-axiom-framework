#!/usr/bin/env python3
"""Test 9: the two logarithmic bounds behind Prop. B.3 (iv) for ONE Whitney square of side j (a_q=1, one group (m,+)):
   ||T_q||_HS^2 <= C(1+log j),   sum_{p,p'} min(|f_p|_oo^2 |df_p'|^2, |f_p'|_oo^2 |df_p|^2) <= C(1+log j),  lambda_q >= (1/2) log j.
 T(e,l)=sum_p u_p(e) conj u_p(l) is evaluated through the kernel K(d)=sum_p |p|^{-3} e^{i kappa_p.d} (no Gram matrix needed).
 phi = (chi+g*theta)/2, chi=1 on 9/8 q, supp in 5/4 q ; theta supp in 9/8 q ; |p| = maximum norm, 1<=|p|<=j, p_1>0 ; kappa_p=2 pi p/(16 j)."""
import math, random, time
rng=random.Random(3); t0=time.time(); pi=math.pi
def sm(x):
    if x<=0: return 0.0
    if x>=1: return 1.0
    a=math.exp(-1/x); b=math.exp(-1/(1-x)); return a/(a+b)
def plate(t,i,o): t=abs(t); return 1-sm((t-i)/(o-i))
def run(j,g,nsample=None):
    R=j//8+1; lo=-R; hi=j+R; n=hi-lo+1
    f1=[plate((lo+i-j/2)/j,0.5625,0.625) for i in range(n)]; f2=[plate((lo+i-j/2)/j,0.5,0.5625) for i in range(n)]
    ph=[[0.5*(f1[a]*f1[b]+g*f2[a]*f2[b]) for b in range(n)] for a in range(n)]
    D=n+1; k0=2*pi/(16*j)
    # K(d1,d2)=sum_{p1=1..j} e^{i k0 p1 d1} sum_{|p2|<=j} max^-3 cos(k0 p2 d2)
    inner=[[sum((1 if p2==0 else 2)*max(p1,p2)**-3*math.cos(k0*p2*d2) for p2 in range(0,j+1)) for d2 in range(D+1)] for p1 in range(1,j+1)]
    Kre=[[0.0]*(D+1) for _ in range(D+1)]; Kim=[[0.0]*(D+1) for _ in range(D+1)]
    for d1 in range(D+1):
        c=[math.cos(k0*p1*d1) for p1 in range(1,j+1)]; s=[math.sin(k0*p1*d1) for p1 in range(1,j+1)]
        for d2 in range(D+1):
            Kre[d1][d2]=sum(c[i]*inner[i][d2] for i in range(j)); Kim[d1][d2]=sum(s[i]*inner[i][d2] for i in range(j))
    def K(a,b):
        if a>=0: return Kre[a][abs(b)],Kim[a][abs(b)]
        return Kre[-a][abs(b)],-Kim[-a][abs(b)]
    E=[]
    for a in range(n):
        for b in range(n):
            for (c,d) in ((a+1,b),(a,b+1)):
                if c<n and d<n and (ph[a][b]!=0 or ph[c][d]!=0): E.append((a,b,c,d,ph[a][b],ph[c][d]))
    def tee(x):
        a,b,c,d,fx,fy=x; r1=Kre[0][0]; r2,i2=K(c-a,d-b); return (fx*fx+fy*fy)*r1-2*fx*fy*r2
    def row(x):
        a,b,c,d,fx,fy=x; t=0.0
        for (a2,b2,c2,d2,gx,gy) in E:
            r1,i1=K(c-c2,d-d2); r2,i2=K(c-a2,d-b2); r3,i3=K(a-c2,b-d2); r4,i4=K(a-a2,b-b2)
            re=fy*gy*r1-fy*gx*r2-fx*gy*r3+fx*gx*r4; im=fy*gy*i1-fy*gx*i2-fx*gy*i3+fx*gx*i4
            t+=re*re+im*im
        return t
    if nsample is None:
        hs=sum(row(x) for x in E); err=0.0
    else:   # importance sampling, probability ~ T(e,e)
        w=[tee(x) for x in E]; W=sum(w); S=rng.choices(range(len(E)),weights=w,k=nsample)
        acc=[row(E[i])*W/w[i] for i in S]; hs=sum(acc)/len(acc); err=math.sqrt(sum((x-hs)**2 for x in acc))/len(acc)
    # pair sum
    A=[0.0,0.0];B=[0.0,0.0]; mx=max(max(r) for r in ph)**2
    for (a,b,c,d,fx,fy) in E:
        q=0 if c>a else 1; A[q]+=fx*fx+fy*fy; B[q]+=fx*fy
    rows=[]
    for p1 in range(1,j+1):
        for p2 in range(-j,j+1):
            w=max(p1,abs(p2))**-3; F=w*mx; df=w*(A[0]-2*B[0]*math.cos(k0*p1)+A[1]-2*B[1]*math.cos(k0*p2)); rows.append((df/F,F))
    rows.sort(); tot=sum(F for _,F in rows); ps=0.0; cum=0.0   # sum_{p,p'} F F' min(r,r')
    for r,F in rows:
        ps+=F*F*r+2*F*r*(tot-cum-F); cum+=F
    lam=j*sum(max(p1,abs(p2))**-3*math.sin(k0*p1) for p1 in range(1,j+1) for p2 in range(-j,j+1))
    return len(E),hs,err,ps,lam
prev=None
for j,ns in ((8,None),(16,None),(32,None),(32,400),(64,300),(128,120),(256,40)):
    ne,hs,err,ps,lam=run(j,0.8,ns); L=1+math.log(j)
    print("j=%3d edges=%6d  |T|^2=%8.4f(%.4f)  |T|^2/(1+log j)=%.4f   pair sum/(1+log j)=%.4f   lambda_q/log j=%.4f (>=0.5)%s   %.0fs"%(
        j,ne,hs,err,hs/L,ps/L,lam/math.log(j),"" if prev is None else "   increments per doubling: %.4f , %.4f"%(hs-prev[0],ps-prev[1]),time.time()-t0),flush=True)
    prev=(hs,ps)
