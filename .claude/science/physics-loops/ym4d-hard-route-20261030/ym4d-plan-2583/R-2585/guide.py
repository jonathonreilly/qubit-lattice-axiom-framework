"""Registered singlet guide. Basis sin(n theta), n=1 through N."""
import os, resource
priority=os.getpriority(os.PRIO_PROCESS,0)
print("inherited nice", priority, flush=True)
if priority < 1: raise RuntimeError("need positive nice")
import numpy as np
from scipy.special import ive,logsumexp
from scipy.optimize import brentq
def guide(N,D,shape):
    theta=np.pi*np.arange(1,N+1)/(N+1)
    trans=np.sqrt(2/(N+1))*np.sin(theta[:,None]*np.arange(1,N+1))
    cost={'free':np.zeros(N),'one':(6/D)**2*(1-np.cos(theta)),
          'two':np.sin(theta)**2}[shape]
    def measure(beta,full=False):
        j=ive(np.arange(N+2),beta)
        jprime=(j[:-2]+j[2:])/2
        kernel=j[1:-1]/j[1]
        deriv=(jprime-jprime[0]*kernel)/j[1]
        basis=np.exp(-beta*cost[:,None]/2)*trans
        T=(basis*kernel)@basis.T
        vals,vec=np.linalg.eigh((T+T.T)/2)
        vals=vals[::-1]
        vec=vec[:,::-1]
        pos=vals>0
        x=-D*np.log(vals[pos]/vals[0])
        w=-logsumexp(-x[1:])
        if not full: return w-21
        cut=(x<=16*np.log(D))
        vec=vec[:,pos][:,cut]
        el=D*(deriv@((basis.T@vec)**2))/vals[pos][cut]
        ma=-D*(cost@(vec**2))
        e=el[1:]-el[0]
        m=ma[1:]-ma[0]
        sep=np.abs(e)+np.abs(m)
        wt=np.exp(w-x[cut][1:])
        v=np.sqrt(wt@(e+m)**2)/w
        va=np.sqrt(wt@sep**2)/w
        rat=np.max(beta*sep/x[cut][1:])
        return np.array([beta,w,len(e),v,va,va/v,rat,e[0],m[0]])
    lo=0.01
    while measure(lo)>0 and lo<200:
        lo*=1.25
    if lo>=200: raise RuntimeError("no bracket")
    root=brentq(measure,lo/1.25,lo,xtol=1e-13)
    return measure(root,True)
print("N D shape beta w count signedCost absCost loss maxBetaAbsOverX e1 m1")
for shape in ['free','one','two']:
    for D in [12,24,48,96]:
        rows=[]
        for N in [40,80]:
            a=guide(N,D,shape)
            print(N,D,shape,*("%.11g"%y for y in a))
            rows.append(a)
        print("test",shape,D,"unstable",bool(max(abs(rows[1]-rows[0]))>1.e-4),
              "overInvKappa", bool(a[4]>3*np.pi**2/11), "over2x", bool(a[6]>2),
              "lossAboveTwo",bool(a[5]>2))
print("peak rss bytes (Darwin)",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
