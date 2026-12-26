# NOTE: the complex scan steps over the thin boundary curve; superseded by mk3.py. The real-beta table (sigma, C) is used.
# SU(2) Migdal-Kadanoff recursion, D=4, scale factor 2 (exact on a hierarchical lattice; flows to strong coupling for all real beta).
# F(theta)=sum_n n c_n sin(n t)/sin t ; step: c_n -> [ <F^4>_n / <F^4>_1 ]^4.  sigma(beta) = lim 4^(-k) (-log c_2 - (4/3) log 4)
import numpy as np, math
N=1024; t=(np.arange(N)+0.5)*np.pi/N; nmax=160; n=np.arange(1,nmax+1)
Smat=np.sin(np.outer(t,n))           # N x nmax
st=np.sin(t)
def coef(F):                         # normalized <F>_n = int F chi_n / n
    a=(2.0/N)*(Smat.T@(F*st))        # (2/pi) int F sin t sin nt dt
    return a/n
def run(beta,kmax=60):
    F=np.exp(beta*(np.cos(t)-1)); L=None
    for k in range(kmax):
        G=F/np.max(np.abs(F)); G=G**4 if k>=0 else G
        a=coef(G)
        if a[0]==0: return None,k,None
        c=(a/a[0])**4
        x=abs(c[1])
        if x<1e-10 and np.all(np.abs(c[2:])<1e-6):
            # strong coupling reached: Re sigma
            return 'conf',k,(-math.log(x)-(4/3)*math.log(4))/4**(k+1)
        if not np.isfinite(x) or np.max(np.abs(c))>1e6: return 'other',k,None
        F=(Smat@(n*c))/st
        if not np.all(np.isfinite(F)): return 'other',k,None
    return 'undecided',kmax,None
bs=np.arange(1.0,7.01,0.5); s=[]
for b in bs: s.append(run(b)[2])
s=np.array(s); 
print('real beta: sigma(beta), C = -(1/2) dlog sigma/dbeta')
C=-0.5*np.gradient(np.log(s),bs)
for b,x,cc in zip(bs,s,C): print('  %.1f  %.4e  %.4f   pi/(4C)=%.3f  pi/(3C)=%.3f  pi/(2C)=%.3f'%(b,x,cc,math.pi/4/cc,math.pi/3/cc,math.pi/2/cc))
print('complex beta: first Im beta at which the flow leaves the confining basin')
for b in np.arange(2.0,7.01,0.5):
    y=0; found=None
    for y in np.arange(0.01,1.5,0.01):
        r=run(b+1j*y)
        if r[0]!='conf': found=(y,r[0],r[1]); break
        # Re sigma must stay positive
    i=int(round((b-1.0)/0.5)); print('  Re beta=%.1f  Im beta_c=%s   pi/(4C)=%.3f'%(b,found,math.pi/4/C[i]))
