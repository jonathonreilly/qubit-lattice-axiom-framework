"""Heatbath guide on pair polynomials, modulo constants. Only a guide."""
import os, resource
priority=os.getpriority(os.PRIO_PROCESS,0)
if priority<1: raise RuntimeError("positive niceness required")
print("inherited nice",priority)
import numpy as np
def guide(D):
    n=D//16
    ell=D//8
    w=21
    s=np.exp(-w)
    r=np.exp(-w/D)
    mean=(r+r**(D-1))/(1+s)
    score=(w/D)*r/(1-r*r)*D/ell
    c=np.zeros((D,D))
    c[np.arange(ell),np.arange(1,ell+1)]=score
    i,j=np.indices((D,D))
    d=(j-i)%D
    inside=np.where(j>=i, np.minimum(j,ell)-np.minimum(i,ell),
                    ell-np.minimum(i,ell)+np.minimum(j,ell))
    def corr(k):
        return (r**k+r**(D-k))/(1+s)
    cov=score*(inside*(corr(d-1)-mean*corr(d))+
               (ell-inside)*(corr(d+1)-mean*corr(d)))
    def one_axis(C,color):
        out=C.copy()
        out[color::2]=0
        out[1-color::2]+=r/(1+r*r)*(np.roll(C,1,0)[1-color::2]+
                                     np.roll(C,-1,0)[1-color::2])
        return out
    def X(C):
        out=-C
        for color in (0,1):
            out=out+one_axis(one_axis(C,color).T,color).T
        np.fill_diagonal(out,0)
        return out
    base=np.convolve(np.ones(n)/n,np.ones(n)/n)
    weights=np.convolve(base,base)
    weights=np.convolve(weights,weights)
    start=len(weights)//2
    coeff=weights[start:].copy()
    coeff[1:]*=2
    t0=c
    v0=np.sum(t0*cov)
    t1=X(t0)
    terms=[v0,np.sum(t1*cov)]
    for k in range(2,len(coeff)):
        t0,t1=t1,2*X(t1)-t0
        terms.append(np.sum(t1*cov))
    def cost(v): return (1+s)*np.sqrt(v)/(w*np.sqrt(s))
    rate=cost(np.dot(terms,coeff))
    print("D",D,"n",n,"beta",-np.log(w/D),"raw",cost(v0),"filtered",rate,
          "overcharge",bool(rate>3*np.pi**2/11),"under",bool(rate<1-1e-5))
for D in [96,192,384]: guide(D)
print("peak rss bytes (Darwin)",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
