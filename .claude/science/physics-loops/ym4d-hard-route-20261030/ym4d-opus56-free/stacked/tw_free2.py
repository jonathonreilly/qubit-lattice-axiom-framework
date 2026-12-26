# one-site box, larger beta: F' = <S>-<T'> by Metropolis, F by integration; does F/beta come down at large beta? (GUIDE)
import numpy as np
rng=np.random.default_rng(6)
def mul(a,b):
    a0,a1,a2,a3=a.T; b0,b1,b2,b3=b.T
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],1)
P=[(m,k) for m in range(4) for k in range(m+1,4)]
def act(q,eta): return sum(e*(1-2*(np.cross(q[m][:,1:],q[k][:,1:])**2).sum(1)) for (m,k),e in zip(P,eta))
def run(eta,bs,n=20000,sw=400):
    q=rng.normal(size=(4,n,4)); q/=np.linalg.norm(q,axis=2,keepdims=True); S=act(q,eta); out=[]
    for b in bs:
        st=min(1.,1.2/np.sqrt(1+b)); m=0.; c=0
        for t in range(sw):
            for l in range(4):
                w=rng.normal(size=(n,3))*st; a=np.linalg.norm(w,axis=1); h=np.concatenate([np.cos(a)[:,None],np.sin(a)[:,None]*w/a[:,None]],1)
                old=q[l].copy(); q[l]=mul(h,q[l]); S2=act(q,eta); ok=rng.random(n)<np.exp(np.minimum(0,b*(S2-S))); q[l][~ok]=old[~ok]; S=np.where(ok,S2,S)
            if t>=sw//4: m+=S.mean(); c+=1
        out.append(m/c)
    return np.array(out)
bs=np.concatenate([np.arange(0,4,.25),4*1.15**np.arange(0,24)]); e1=[1]*6; e2=[-1 if p in ((1,2),(0,3)) else 1 for p in P]
d=run(e1,bs)-run(e2,bs); F=np.concatenate([[0],np.cumsum((d[1:]+d[:-1])/2*np.diff(bs))])
for b,x,y in list(zip(bs,F,d))[4::3]: print('beta %.2f  F/beta %.4f   dF/dbeta %.4f'%(b,x/b if b else 0,y))
