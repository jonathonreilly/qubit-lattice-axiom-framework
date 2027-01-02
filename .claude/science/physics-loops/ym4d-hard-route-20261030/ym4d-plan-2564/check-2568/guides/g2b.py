# G2, second pass.  (a) one angle: 1_{L<=1} is one-dimensional here (g2-first.log), spanned by the harmonic one-form w=exp(V) dt,
# V=-2 beta cos t.  In the ground-state picture its coefficient is exp(-beta cos t), Fourier coefficients (-1)^n I_n(beta).
# H^k is applied exactly (banded recurrence) with two working precisions.  (b) two angles: which columns of g2-first.log survive.
import math, time, sys, mpmath as mp
law=lambda k,b: k+k*k/(b*math.log(2+k/b)**2)
def run(beta,ks,dps):
    mp.mp.dps=dps
    B=mp.mpf(beta); kmax=max(ks); M=int(40+2*kmax+4*math.sqrt(beta*kmax)+2.5*kmax)
    # coefficients by the power series, componentwise relative accuracy
    c=[]
    for n in range(M+1):
        t=(B/2)**n/mp.factorial(n); s=t; j=1
        while True:
            t*=(B/2)**2/(j*(n+j)); s+=t
            if t<s*mp.mpf(10)**(-dps): break
            j+=1
        c.append(s if n%2==0 else -s)
    D=[mp.mpf(n)**2/B+B/2 for n in range(M+1)]
    nrm=lambda v: v[0]**2+2*mp.fsum(x*x for x in v[1:])
    v=c; n0=nrm(v); out={}
    for k in range(1,kmax+1):
        g=lambda i: v[-i] if i<0 else (v[i] if i<=M else mp.mpf(0))   # even in n
        v=[D[n]*v[n]-(g(n-1)+g(n+1))/2-B/4*(g(n-2)+g(n+2)) for n in range(M+1)]
        if k in ks: out[k]=(mp.power(nrm(v)/n0,mp.mpf(1)/(2*k)),max(range(M+1),key=lambda n:abs(v[n])))
    return out,M
t0=time.time()
for beta in (1,4,16,64):
    ks=[1,2,4,8,16,32,64,128,256,400]
    a,M=run(beta,ks,120); b,_=run(beta,ks,200)
    print('beta %3d'%beta,' '.join('k=%d:%.3f'%(k,float(a[k][0])/law(k,beta)) for k in ks),
      ' | without log: '+' '.join('%.4f'%(float(a[k][0])/(k+k*k/beta)) for k in ks[-4:]),
      ' | precision control %.0e'%max(abs(float(a[k][0]/b[k][0]-1)) for k in ks),' peak mode %d of %d'%(a[ks[-1]][1],M),' %.0fs'%(time.time()-t0)); sys.stdout.flush()
