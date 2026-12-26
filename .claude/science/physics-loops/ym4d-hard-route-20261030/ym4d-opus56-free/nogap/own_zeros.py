# Lowest complex zero of Z(L^4;beta) for SU(2) from own mean plaquettes.
# Z(beta) = int ds exp(N_p (f(s) - beta s)), s = mean of 1 - tr U/2 per plaquette, N_p = 6 L^4.  f'(s) = polynomial (Chebyshev) fitted to the canonical means <s>(beta_i).
import numpy as np, sys, collections
def data(L):
    D=collections.defaultdict(list)
    for fn in ('scratch/pdata_pass1.txt','scratch/pdata_extra.txt','scratch/zdata.txt'):
        try: F=open(fn)
        except OSError: continue
        for l in F:
            w=l.split()
            if fn.endswith('zdata.txt'):
                if len(w)==4 and int(w[0])==L: D[float(w[1])].append((float(w[2]),float(w[3])))
            elif len(w)==7 and w[0]=='2' and 2*int(w[1])==L: D[float(w[2])].append((float(w[5]),float(w[6])))
    b=np.array(sorted(D)); u=[];e=[]
    for x in b:
        v=np.array(D[x]); w=1/v[:,1]**2; u.append((v[:,0]*w).sum()/w.sum()); e.append(w.sum()**-.5)
    return b,1-np.array(u),np.array(e)
GX=np.linspace(-8,8,321)
class Fit:
    def __init__(S,L,b,s,e,deg):
        S.N=6*L**4; S.b=b; S.s=s; S.e=e; S.deg=deg; S.c=(s.max()+s.min())/2; S.h=(s.max()-s.min())/2*1.15
        t=(s-S.c)/S.h; S.a=np.polynomial.chebyshev.chebfit(t,b,deg,w=1/e)
        for it in range(12):
            r=S.mean(S.a)-s; J=np.empty((len(b),deg+1))
            for k in range(deg+1):
                d=S.a.copy(); d[k]+=1e-5; J[:,k]=(S.mean(d)-S.mean(S.a))/1e-5
            da=np.linalg.lstsq(J/e[:,None],-r/e,rcond=None)[0]; S.a=S.a+da
            if np.abs(da).max()<1e-10: break
        S.chi2=(((S.mean(S.a)-s)/e)**2).sum(); S.dof=len(b)-deg-1
    def F(S,a,t): return np.polynomial.chebyshev.chebval(t,np.polynomial.chebyshev.chebint(a))*S.h
    def mean(S,a):
        out=[]; d=np.polynomial.chebyshev.chebder(a); I=np.polynomial.chebyshev.chebint(a)
        for b,s in zip(S.b,S.s):
            t=(s-S.c)/S.h
            for _ in range(6): t-=(np.polynomial.chebyshev.chebval(t,a)-b)/np.polynomial.chebyshev.chebval(t,d)
            w=1/np.sqrt(max(1e-12,-S.N*np.polynomial.chebyshev.chebval(t,d)*S.h)); T=t+w*GX
            E=S.N*S.h*(np.polynomial.chebyshev.chebval(T,I)-b*T); E-=E.max(); p=np.exp(E); out.append(S.c+S.h*(p*T).sum()/p.sum())
        return np.array(out)
    def Z(S,z,a=None):   # log-derivative form: returns Z normalised by the saddle value, along the horizontal contour through the complex saddle
        a=S.a if a is None else a; d=np.polynomial.chebyshev.chebder(a); I=np.polynomial.chebyshev.chebint(a)
        t=S.t0
        for _ in range(8): t=t-(np.polynomial.chebyshev.chebval(t,a)-z)/np.polynomial.chebyshev.chebval(t,d)
        S.tl=t; w=1/np.sqrt(abs(S.N*S.h*np.polynomial.chebyshev.chebval(t,d))); T=t+w*GX
        E=S.N*S.h*(np.polynomial.chebyshev.chebval(T,I)-z*T); return E
    def zeros(S):
        d=np.polynomial.chebyshev.chebder(S.a); out=[]; lo,hi=S.b[0]+.1,S.b[-1]-.1
        for re in np.arange(lo,hi+1e-9,.05):
            for im in np.arange(.04,.26,.03):
                z=complex(re,im); S.t0=(np.interp(re,S.b,S.s)-S.c)/S.h+0j; ok=False
                for _ in range(40):
                    E=S.Z(z); m=E.real.max(); q=np.exp(E-m); w=S.tl.real+0j
                    # Newton in z for the integral itself: dZ/dz = -N int s exp(...)
                    T=S.tl+(1/np.sqrt(abs(S.N*S.h*np.polynomial.chebyshev.chebval(S.tl,d))))*GX
                    f=q.sum(); fp=-(S.N*S.h*T*q).sum()
                    if not np.isfinite(f) or fp==0: break
                    dz=-f/fp; dz*=min(1,.03/abs(dz)); z+=dz
                    if not(lo-.1<z.real<hi+.1 and .02<z.imag<.4): break
                    if abs(dz)<1e-9: ok=True; break
                if ok: out.append(complex(round(z.real,5),round(z.imag,5)))
        return sorted(set(out),key=lambda z:z.imag)
def lowest(L,deg,b,s,e):
    F=Fit(L,b,s,e,deg); z=F.zeros(); return F,(z[0] if z else complex(np.nan,np.nan)),z
if __name__=='__main__':
    rng=np.random.default_rng(3)
    win={4:(1.8,2.7),6:(1.9,2.75),8:(1.95,2.8),12:(2.15,2.66)}
    for L in ([int(x) for x in sys.argv[1:]] or [4,6,8,12]):
        b,s,e=data(L); k=(b>=win[L][0]-1e-9)&(b<=win[L][1]+1e-9); b,s,e=b[k],s[k],e[k]
        for deg in (3,4,5,6,7):
            if len(b)-deg-1<1: continue
            F,z0,zz=lowest(L,deg,b,s,e); B=[]
            for _ in range(12):
                try: B.append(lowest(L,deg,b,F.mean(F.a)+rng.normal(0,e),e)[1])
                except Exception: pass
            B=np.array(B); g=np.isfinite(B.real); B=B[g]
            print('L=%2d degree %d chi2/dof %.1f/%d  lowest zero %.3f + %.4f i   bootstrap %.3f(%.3f) %.4f(%.4f) [%d of 12]'%(L,deg,F.chi2,F.dof,z0.real,z0.imag,B.real.mean(),B.real.std(),B.imag.mean(),B.imag.std(),len(B)),flush=True)
