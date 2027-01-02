# Quick check of one number in T6: Z_2 gauge theory in 4D, 16<S>_{2^4} - <S>_{4^4} at beta = 0.45 (review: -99.2 +- 0.4). Heat bath, many replicas.
import numpy as np, time
rng=np.random.default_rng(7)
def run(L,R,beta,therm,meas,start):
    s=np.ones((R,L,L,L,L,4),np.int8) if start=="cold" else rng.choice(np.array([-1,1],np.int8),size=(R,L,L,L,L,4))
    par=np.indices((L,)*4).sum(0)%2
    sh=lambda a,m,d: np.roll(a,-d,axis=1+m)
    acc=[]
    for it in range(therm+meas):
        for m in range(4):
            for p in (0,1):
                st=np.zeros((R,)+(L,)*4,np.int8)
                for k in range(4):
                    if k==m: continue
                    a=s[...,k]; b=s[...,m]
                    st+=sh(a,m,1)*sh(b,k,1)*a
                    ak=sh(a,k,-1)
                    st+=sh(ak,m,1)*sh(b,k,-1)*ak
                pr=1/(1+np.exp(-2*beta*st.astype(np.float32)))
                new=np.where(rng.random(pr.shape,dtype=np.float32)<pr,1,-1).astype(np.int8)
                msk=par==p
                s[...,m]=np.where(msk,new,s[...,m])
        if it>=therm:
            S=0
            for m in range(4):
                for k in range(m+1,4):
                    S=S+(s[...,m]*sh(s[...,k],m,1)*sh(s[...,m],k,1)*s[...,k]).reshape(R,-1).sum(1,dtype=np.int64)
            acc.append(S)
    a=np.array(acc,float).mean(0)   # per replica
    return a.mean(),a.std(ddof=1)/np.sqrt(R)
t=time.time()
for start in ("cold","hot"):
    a,ea=run(2,512,0.45,300,1500,start)
    b,eb=run(4,96,0.45,600,1500,start)
    print(start,"start: <S>/plaq on 2^4 %.5f, on 4^4 %.5f ; 16<S>_2-<S>_4 = %.2f +- %.2f   (%.0f s)"%(a/96,b/1536,16*a-b,np.hypot(16*ea,eb),time.time()-t),flush=True)
