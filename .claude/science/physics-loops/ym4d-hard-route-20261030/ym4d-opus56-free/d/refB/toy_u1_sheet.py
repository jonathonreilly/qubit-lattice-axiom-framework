# U(1) analogue of Lemma 4.1: sheet S_h=K1^{1/2} m_h^2 K1^{1/2} on a circle of length w, seam holonomy alpha.
# Fourier basis k(u), u in Z/w.  K1 diag prod I_{k(u)}(beta);  m^2=prod_u sum_j I_j(beta) e^{ij a(u)} shift(k(u+1)+=j,k(u)-=j)
import cmath, sys
from math import *
def I(n,x):
    n=abs(n); s=0.0; t=(x/2)**n/factorial(n)
    for m in range(0,60):
        s+=t; t*=(x/2)**2/((m+1)*(m+1+n))
    return s
class Sheet:
    def __init__(s,w,beta,kmax,Q=0):
        s.w=w; s.b=beta; s.km=kmax
        s.states=[]
        def rec(p):
            if len(p)==w:
                if sum(p)==Q: s.states.append(tuple(p))
                return
            for k in range(-kmax,kmax+1): rec(p+[k])
        rec([])
        s.idx={st:i for i,st in enumerate(s.states)}
        s.Ik=[I(k,beta) for k in range(0,kmax+3)]
        s.sq=[sqrt(prod([s.Ik[abs(k)] for k in st])) for st in s.states]
        s.tr=[]
        for u in range(w):
            t=[]
            for j in range(-2*kmax,2*kmax+1):
                Ij=I(j,beta)
                lst=[]
                for i,st in enumerate(s.states):
                    l=list(st); l[(u+1)%w]+=j; l[u]-=j
                    q=s.idx.get(tuple(l))
                    if q is not None: lst.append((i,q))
                if lst: t.append((j,Ij,lst))
            s.tr.append(t)
    def m2(s,v,a):
        for u in range(s.w):
            o=[0j]*len(v)
            for j,Ij,lst in s.tr[u]:
                c=Ij*cmath.exp(1j*j*a[u])
                for i,q in lst: o[q]+=c*v[i]
            v=o
        return v
    def S(s,v,a):
        v=[x*y for x,y in zip(v,s.sq)]
        v=s.m2(v,a)
        return [x*y for x,y in zip(v,s.sq)]
    def top(s,a,it=400,tol=1e-15):
        v=[complex(s.sq[i]) for i in range(len(s.states))]
        lam=0
        for n in range(it):
            nv=sqrt(sum(abs(x)**2 for x in v)); v=[x/nv for x in v]
            y=s.S(v,a)
            l2=sum((x.conjugate()*z).real for x,z in zip(v,y))
            v=y
            if abs(l2-lam)<tol*abs(l2): lam=l2; break
            lam=l2
        nv=sqrt(sum(abs(x)**2 for x in v)); v=[x/nv for x in v]
        return lam,v
def ip(a,b): return sum(x.conjugate()*y for x,y in zip(a,b))
def sigma(sh,a,u,h=2e-3):
    # ||D Omega||^2 with <Omega,D Omega>=0 : from 2-2|<O(a),O(a+h)>| = h^2 sigma + O(h^4)
    ap=list(a); am=list(a); ap[u]+=h; am[u]-=h
    _,vp=sh.top(ap); _,vm=sh.top(am)
    return (2-2*abs(ip(vp,vm)))/(4*h*h)
if __name__=="__main__":
    for beta in (0.4,0.7,1.0):
        for w in (2,4):
            km=4 if w==2 else 3
            sh=Sheet(w,beta,km)
            res=[]
            for al in (0.0,0.7,1.5,2.4,pi):
                a=[0.0]*w; a[w-1]=al
                lam,_=sh.top(a)
                sg=sigma(sh,a,w-1); 
                res.append((al,lam,sg))
            # gauge covariance test: same holonomy spread over links
            a=[1.5/w]*w; lam2,_=sh.top(a); sg2=sigma(sh,a,0)
            print("beta=%.1f w=%d"%(beta,w)," ".join("al=%.1f mu1=%.6f sig=%.6f;"%r for r in res)," spread(1.5): mu1=%.6f sig=%.6f"%(lam2,sg2))
