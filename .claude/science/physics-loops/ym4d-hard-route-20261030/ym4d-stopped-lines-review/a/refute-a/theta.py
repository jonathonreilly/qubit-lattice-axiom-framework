# test (1979)-(1981) exactly on the theta graph (2 vertices, 3 edges): gauge invariant functions = triads, products = squared 9j symbols
import sys, math
sys.path.insert(0,'.')
from functools import lru_cache
from fractions import Fraction as Fr
from scal import r as rb
fac=[1]
for i in range(1,200): fac.append(fac[-1]*i)
def tri(a,b,c): # labels twice spins
    return abs(a-b)<=c<=a+b and (a+b+c)%2==0
@lru_cache(None)
def delta(a,b,c):
    return Fr(fac[(a+b-c)//2]*fac[(a-b+c)//2]*fac[(-a+b+c)//2],fac[(a+b+c)//2+1])
@lru_cache(None)
def sixj(a,b,c,d,e,f): # {a b c; d e f} twice spins, float
    if not(tri(a,b,c) and tri(a,e,f) and tri(d,b,f) and tri(d,e,c)): return 0.0
    pre=math.sqrt(delta(a,b,c)*delta(a,e,f)*delta(d,b,f)*delta(d,e,c))
    tmin=max(a+b+c,a+e+f,d+b+f,d+e+c)//2; tmax=min(a+b+d+e,b+c+e+f,a+c+d+f)//2
    s=Fr(0)
    for t in range(tmin,tmax+1):
        s+=Fr((-1)**t*fac[t+1],fac[t-(a+b+c)//2]*fac[t-(a+e+f)//2]*fac[t-(d+b+f)//2]*fac[t-(d+e+c)//2]*fac[(a+b+d+e)//2-t]*fac[(b+c+e+f)//2-t]*fac[(a+c+d+f)//2-t])
    return pre*float(s)
@lru_cache(None)
def ninej(a,b,c,d,e,f,g,h,i):
    if not(tri(a,b,c) and tri(d,e,f) and tri(g,h,i) and tri(a,d,g) and tri(b,e,h) and tri(c,f,i)): return 0.0
    s=0.0
    lo=max(abs(a-i),abs(d-h),abs(b-f)); hi=min(a+i,d+h,b+f)
    for x in range(lo,hi+1):
        if (x-a-i)%2: continue
        s+=(-1)**x*(x+1)*sixj(a,b,c,f,i,x)*sixj(d,e,f,b,x,h)*sixj(g,h,i,x,a,d)
    return s
def triads(par,L):
    out=[]
    for a in range(par[0],L+1,2):
        for b in range(par[1],L+1,2):
            for c in range(par[2],L+1,2):
                if tri(a,b,c): out.append((a,b,c))
    return out
def coef(n,m,k):
    v=1.0
    for x in n+m+k: v*=(x+1)
    j=ninej(n[0],n[1],n[2],m[0],m[1],m[2],k[0],k[1],k[2])
    return math.sqrt(v)*j*j
def lam(par1,par2,r,L):
    N=[n for n in triads(par1,L)]; M=[m for m in triads(par2,L)]
    park=tuple((x+y)%2 for x,y in zip(par1,par2)); K=triads(park,2*L)
    vecs=[]
    for n in N:
        for m in M:
            w=1.0
            for x in n+m: w*=r[x]
            if w<1e-16: continue
            v={}
            for i,k in enumerate(K):
                if all(tri(n[e],m[e],k[e]) for e in range(3)):
                    c=coef(n,m,k)
                    if c: v[i]=c*math.sqrt(w)
            vecs.append(v)
    # power iteration for sum |v><v|
    x=[1.0]*len(K)
    x=[1.0/(1+i) for i in range(len(K))]
    l=0
    for it in range(200):
        y=[0.0]*len(K)
        for v in vecs:
            s=sum(c*x[i] for i,c in v.items())
            for i,c in v.items(): y[i]+=s*c
        nn=math.sqrt(sum(t*t for t in y)); x=[t/nn for t in y]
        if abs(nn-l)<1e-14*nn: break
        l=nn
    return l
def p(I,J,r):
    best=0
    for k in range(0,40):
        s=0
        for i in I:
            for j in J:
                if abs(i-j)<=k<=i+j and (i+j-k)%2==0: s+=(i+1)*(j+1)/(k+1)*r[i]*r[j]
        best=max(best,s)
    return best
if __name__=="__main__":
    # normalisation check: sum_k coef^2 = int |F_n F_m|^2 for n=m=(1,1,0): F=chi_1(U)
    print("check chi1*chi1 -> 1+chi2:",[round(coef((1,1,0),(1,1,0),k),6) for k in ((0,0,0),(2,2,0),(2,2,2))])
    for name,x,L in (("b=.85",'0.85',4),("b=3.4",'3.4',5)):
        r=[float(rb(n,x)) for n in range(0,40)]
        odd=[i for i in range(1,L+1,2)]; ev=[i for i in range(2,L+1,2)]
        u=r[1]; r2=r[2]
        poo,poe,pee=p(odd,odd,r),p(odd,ev,r),p(ev,ev,r)
        # case A: a=b'={1,2}; c empty, B={1,2}
        lA=lam((1,1,0),(1,1,0),r,L); RA=u*u*poo*(1+pee)
        # case B: a={1,2}, b'={1,3}; c={2,3}, B={1}
        lB=lam((1,1,0),(1,0,1),r,L); RB=u*u*(u+poe)**2
        # (1980) with T={1}, R={2,3}, for case A labels all: sup r r on T=u^2, p(I_2)=poo, p(I_3)=p(even incl 0)
        ev0=[0]+ev; p00=p(ev0,ev0,r); R80=u*u*poo*p00
        ev0odd=p(odd,ev0,r); R80B=u*u*ev0odd**2
        print(name,"A: lambda_max=%.6e bound(1981)=%.6e bound(1980)=%.6e"%(lA,RA,R80)," B: lambda=%.6e bound(1981)=%.6e (1980)=%.6e"%(lB,RB,R80B), "OK" if lA<=RA and lB<=RB and lA<=R80 and lB<=R80B else "VIOLATION")
