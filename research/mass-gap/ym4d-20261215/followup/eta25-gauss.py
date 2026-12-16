#!/usr/bin/env python3
import numpy as np
from math import exp, sqrt

# fixed list includes exact duplicate to force singular support; temporal and spatial curls.
# f=(site,i,j) represents d_i A_j-d_j A_i.
P=[((0,0,0,0),0,1),((1,0,0,0),0,1),((0,0,0,0),1,2),
   ((0,1,0,0),2,3),((0,0,0,0),0,1)]
def expand(f):
    x,i,j=f
    xi=list(x); xi[i]+=1
    xj=list(x); xj[j]+=1
    return [(tuple(xi),j,1),(x,j,-1),(tuple(xj),i,-1),(x,i,1)]

def covariances(n):
    m=n**-2; u=n
    kval=np.fft.fftfreq(n)*n
    grids=np.meshgrid(*[2*np.pi*kval/n]*3,indexing='ij')
    a=m*m+sum(4*np.sin(g/2)**2 for g in grids)
    E=np.arccosh(1+a/2)
    den=2*np.sinh(E)
    def diffcov(x,y):
        s=abs(x[0]-y[0]); dx=np.array(x[1:])-np.array(y[1:])
        phase=np.cos(sum(g*i for g,i in zip(grids,dx)))
        base=np.exp(-E*s)/den
        # exact nonzero-image sum (s<u)
        extra=(np.exp(-E*(u-s))+np.exp(-E*(u+s)))/(den*(-np.expm1(-E*u)))
        return np.mean(phase*base),np.mean(phase*extra)
    C=np.zeros((len(P),len(P))); D=C.copy()
    # Avoid cancellation of huge zero-mode terms for curl differences by Fourier derivative
    # products, though finite n is small enough for direct pair accumulation. Here beta=1.
    for i,f in enumerate(P):
        for j,g in enumerate(P):
            for x,a,s in expand(f):
                for y,b,t in expand(g):
                    if a==b:
                        c,d=diffcov(x,y); C[i,j]+=s*t*c; D[i,j]+=s*t*d
    C=(C+C.T)/2; D=(D+D.T)/2
    v,Q=np.linalg.eigh(C); good=v>1e-8
    assert good.sum()==len(P)-1 and v[good].min()>.03
    T=Q[:,good]/np.sqrt(v[good])[None,:]
    rel=np.linalg.eigvalsh(np.eye(good.sum())+T.T@D@T)
    l=rel-1
    # stable log affinity from (1+l/2)^2/(1+l)=1+l²/(4(1+l))
    neglog=.25*np.log1p(l*l/(4*(1+l))).sum()
    h=sqrt(-2*np.expm1(-neglog))
    return h, float(abs(D).max())*n**4

vals=[]
for n in (8,12,16,24,32):
    h,d=covariances(n)
    vals.append(h*n**4)
    assert h*n**4<20 and d<20
    print(f"n={n:2d} n^4 Hellinger={h*n**4:.7f} n^4 max_cov_diff={d:.7f}")
assert vals[-1]>0 and max(vals)/min(vals)<2
print("fixed singular curvature-record Hellinger n^-4 control: pass")
