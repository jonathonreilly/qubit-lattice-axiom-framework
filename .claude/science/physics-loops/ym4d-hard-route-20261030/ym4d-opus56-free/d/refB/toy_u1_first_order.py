# Test of the coefficient in (4.3),(4.4),(4.6),(4.8): 1 - top(X)/mu^E = eps*w*E*s_w + o(eps w) for the U(1) analogue.
# Same truncated flux basis |k|<=km for sheet and slice; m^2 := A^dagger A, A=prod_plaquettes exp((beta/2)cos) truncated.
import sys,time,cmath
from math import *
from toy_u1_sheet import I
def ratios(y,N):
    r=0.0; rr={}
    for nu in range(N+200,0,-1):
        r=1.0/(2*nu/y+r); rr[nu-1]=r
    c=[1.0]
    for n in range(1,N): c.append(c[-1]*rr[n-1])
    return c
def configs(w,km):
    out=[]
    def rec(p,s):
        if len(p)==w:
            if s==0: out.append(tuple(p))
            return
        for k in range(-km,km+1): rec(p+(k,),s+k)
    rec((),0); return out
def lanczos(op,v,m):
    nn=sqrt(sum(abs(x)**2 for x in v)); v=[x/nn for x in v]; V=[v]; al=[];be=[]
    for s in range(m):
        y=op(V[-1]); a=sum((x.conjugate()*z).real for x,z in zip(V[-1],y)); al.append(a)
        for o in V:
            c=sum(x.conjugate()*z for x,z in zip(o,y)); y=[z-c*x for x,z in zip(o,y)]
        b=sqrt(sum(abs(x)**2 for x in y))
        if b<1e-14: break
        be.append(b); V.append([x/b for x in y])
    n=len(al)
    def count(x):
        k=0;d=1.0
        for i in range(n):
            d=al[i]-x-(be[i-1]**2/d if i else 0.0)
            if d==0: d=1e-300
            if d>0: k+=1
        return k   # number of eigenvalues > x
    hi=max(al)+2*max(be+[0]); lo=min(al)-2*max(be+[0])
    for _ in range(200):
        mid=(lo+hi)/2
        if count(mid)>=1: lo=mid
        else: hi=mid
    lam=(lo+hi)/2
    # eigenvector by recursion
    z=[1.0]
    for i in range(n-1):
        z.append(((lam-al[i])*z[i]-(be[i-1]*z[i-1] if i else 0.0))/be[i])
    nn=sqrt(sum(t*t for t in z)); z=[t/nn for t in z]
    vec=[0.0]*len(v)
    for t,o in zip(z,V): vec=[a+t*b for a,b in zip(vec,o)]
    return lam,vec
class SheetT:
    def __init__(s,w,beta,km):
        s.w=w; s.st=configs(w,km); s.ix={t:i for i,t in enumerate(s.st)}
        Ik=[I(k,beta) for k in range(km+1)]
        s.sq=[sqrt(prod(Ik[abs(k)] for k in t)) for t in s.st]
        s.tr=[]
        for u in range(w):
            t=[]
            for j in range(-2*km,2*km+1):
                src=[];dst=[]
                for i,k in enumerate(s.st):
                    l=list(k); l[(u+1)%w]+=j; l[u]-=j
                    q=s.ix.get(tuple(l))
                    if q is not None: src.append(i);dst.append(q)
                if src: t.append((j,I(j,beta/2),src,dst))
            s.tr.append(t)
    def half(s,v,a,rev):
        for u in (range(s.w-1,-1,-1) if rev else range(s.w)):
            o=[0j]*len(v)
            for j,Ij,src,dst in s.tr[u]:
                c=Ij*cmath.exp(1j*j*a[u])
                for i,q in zip(src,dst): o[q]+=c*v[i]
            v=o
        return v
    def S(s,v,a):
        v=[x*y for x,y in zip(v,s.sq)]
        v=s.half(v,a,False); v=s.half(v,a,True)
        return [x*y for x,y in zip(v,s.sq)]
    def top(s,a,m=60):
        v=[complex(x) for x in s.sq]; lam=0.0
        for it in range(m):
            nn=sqrt(sum(abs(x)**2 for x in v)); v=[x/nn for x in v]
            y=s.S(v,a); l2=sum((x.conjugate()*z).real for x,z in zip(v,y)); v=y
            if abs(l2-lam)<1e-16*abs(l2) and it>25: break
            lam=l2
        nn=sqrt(sum(abs(x)**2 for x in v)); v=[x/nn for x in v]
        return l2,v
def sig(sh,a,u,h):
    ap=list(a);am=list(a);ap[u]+=h;am[u]-=h
    _,x=sh.top(ap);_,y=sh.top(am)
    return (2-2*abs(sum(p.conjugate()*q for p,q in zip(x,y))))/(4*h*h)
def slice_top(w,beta,eps,km,amax,m=14):
    ks=configs(w,km); N=amax+4*w*km+5; c=ratios(1/eps,N)
    st=[]
    for k0 in ks:
        for k1 in ks:
            for a in range(-amax,amax+1):
                n=[a]
                for u in range(1,w): n.append(n[-1]+k1[u]-k0[u])
                st.append((tuple(n),k0,k1))
    ix={t:i for i,t in enumerate(st)}
    Ik=[I(k,beta) for k in range(km+1)]
    sq=[]
    for n,k0,k1 in st:
        p=1.0
        for u in range(w): p*=c[abs(n[u])]**2*Ik[abs(k0[u])]*Ik[abs(k1[u])]
        sq.append(sqrt(p))
    tr=[]
    for e in (0,1):
        for u in range(w):
            t=[]
            for j in range(-2*km,2*km+1):
                src=[];dst=[]
                for i,(n,k0,k1) in enumerate(st):
                    k=list(k1 if e else k0); k[(u+1)%w]+=j; k[u]-=j
                    if abs(k[u])>km or abs(k[(u+1)%w])>km: continue
                    nn=list(n); nn[u]+=(-j if e else j)
                    q=ix.get((tuple(nn),k0 if e else tuple(k),tuple(k) if e else k1))
                    if q is not None: src.append(i);dst.append(q)
                if src: t.append((I(j,beta/2),src,dst))
            tr.append(t)
    def ap(v,seq):
        for t in seq:
            o=[0.0]*len(v)
            for Ij,src,dst in t:
                for i,q in zip(src,dst): o[q]+=Ij*v[i]
            v=o
        return v
    # order: within each edge u=0..w-1 then reversed, edges independent
    fwd=tr; bwd=tr[::-1]
    def X(v):
        v=[a*b for a,b in zip(v,sq)]
        v=ap(v,fwd); v=ap(v,bwd)
        return [a*b for a,b in zip(v,sq)]
    zero=tuple([0]*w)
    v=[s if n==zero else 0.0 for s,(n,k0,k1) in zip(sq,st)]
    lam,_=lanczos(X,v,m)
    return len(st),lam
if __name__=="__main__":
    w=int(sys.argv[1]);beta=float(sys.argv[2]);km=int(sys.argv[3]);amax=int(sys.argv[4])
    sh=SheetT(w,beta,km)
    mus=[]
    for t in range(8):
        a=[0.0]*w;a[0]=2*pi*t/8; mus.append(sh.top(a)[0])
    mu0=max(mus); mean=sum(m*m for m in mus)/8/mu0**2
    s0=sig(sh,[0.0]*w,0,0.02); a=[0.0]*w;a[0]=pi; s1=sig(sh,a,0,0.02)
    print("w=%d beta=%g km=%d: mu(0)=%.9f 1-mu(pi)/mu(0)=%.3e s(0)=%.5e s(pi)=%.5e  <1-mu^2/mubar^2>=%.3e"%(w,beta,km,mu0,1-min(mus)/mu0,s0,s1,1-mean))
    for e in sys.argv[5:]:
        eps=float(e);t=time.time(); ns,lam=slice_top(w,beta,eps,km,amax)
        # v_eps = E phi^2 for U(1)
        num=den=0.0
        for i in range(20000):
            ph=-pi+2*pi*(i+0.5)/20000; r=exp((cos(ph)-1)/eps); num+=r*ph*ph; den+=r
        veps=num/den
        lhs=1-lam/mu0**2-(1-mean)
        print("  eps=%g states=%d %.0fs: [1-top/mubar^2 - holonomy mean]/(v_eps w E s_w)=%.4f   (raw 1-top=%.4e, eps w E s_w=%.4e)"%(eps,ns,time.time()-t,lhs/(veps*w*2*s0),1-lam/mu0**2,eps*w*2*s0))
