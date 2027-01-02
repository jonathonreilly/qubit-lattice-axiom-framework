# same check as mk_drop.py for the two-dimensional O(4) model: n = b in both operations. Spins are SU(2) elements.
import numpy as np
def run(n,beta,steps,M=4000,J=400):
    th=(np.arange(M)+0.5)*np.pi/M
    meas=(2/np.pi)*np.sin(th)**2*(np.pi/M)
    d=np.arange(1,J+1)
    chi=np.sin(np.outer(d,th))/np.sin(th)
    logw=beta*(np.cos(th)-1); B=[]
    for k in range(steps+1):
        w=np.exp(n*(logw-logw.max()))
        c=(chi*meas*w).sum(1)/d; c=c/c[0]
        up=np.where(c>1e-16,c,0.0)**n
        B.append(1.5/(-np.log(up[1])))
        neww=((d*up)[:,None]*chi).sum(0)
        neww=np.maximum(neww,1e-300)
        logw=np.log(neww); logw-=logw.max()
    return np.array(B)
for b in (2,3,4):
    B=run(b,20.,10)
    print("b",b,"B:",np.round(B,3),"drops:",np.round(-np.diff(B),4),"claim",round((1-1/b)/3,4))
