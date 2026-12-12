"""Row 2060 (engine screen), eq. (3) -> (5): V0/N on its own geometry (time extent n, periodic n^3,
free time ends with half weights, middle-half window).  Claimed: V0/N = c_H/(12 pi^2) log n + O(1)."""
import numpy as np, slabk
cH=8.0
def V0overN(n):
    keys,mult=slabk.reduced_kgrid(n)
    tot=0.0
    I=np.arange(n//4,3*n//4)
    for a in range(0,len(keys),4000):
        J=keys[a:a+4000]; m=mult[a:a+4000]
        k=2*np.pi*J/n
        kh2=4*np.sin(k/2)**2
        lam=kh2.sum(1)
        nz=lam>1e-12
        J=J[nz]; m=m[nz]; k=k[nz]; kh2=kh2[nz]; lam=lam[nz]
        K=len(J)
        w=np.ones(n+1); w[0]=w[n]=0.5
        A=np.zeros((K,n+1,n+1))
        idx=np.arange(n+1)
        A[:,idx,idx]=lam[:,None]*w[None,:]
        A[:,idx[:-1],idx[:-1]]+=1; A[:,idx[1:],idx[1:]]+=1
        A[:,idx[:-1],idx[1:]]-=1; A[:,idx[1:],idx[:-1]]-=1
        G=np.linalg.inv(A)
        At=(G[:,I,I]+2*G[:,I,I+1]+G[:,I+1,I+1])/4
        wgt=np.cos(k[:,0]/2)**2*(1-kh2[:,0]/lam)/lam
        tot+=(m*wgt*At.sum(1)).sum()
    return cH/n*tot/n**3
prev=None
for n in (8,16,32,64):
    v=V0overN(n)
    s="" if prev is None else "  slope per log n = %.6f"%((v-prev)/np.log(2))
    print("n=%3d V0/N=%.8f%s"%(n,v,s)); prev=v
print("claimed slope c_H/(12 pi^2) = %.6f ; g1 = %.6f ; ratio = 2/11 = %.6f"%(cH/(12*np.pi**2),11*cH/(24*np.pi**2),2/11))
