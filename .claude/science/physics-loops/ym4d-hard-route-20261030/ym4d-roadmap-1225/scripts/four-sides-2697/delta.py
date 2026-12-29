import numpy as np, math
def Lam(M):
    s=4*np.sin(np.pi*np.arange(M)/M)**2; a=np.sort((s[:,None]+s[None,:]).ravel()); u,c=np.unique(np.round(a,12),return_counts=True); tot=0.0
    for x,m in zip(u,c):
        v=u+x; ok=v>1e-11; tot+=m*(c[ok]*np.log(v[ok])).sum()
    return tot
L={}
def G(M):
    for m in (M,2*M):
        if m not in L: L[m]=Lam(m)
    return 16*L[M]-L[2*M]-30*math.log(M)
g={M:G(M) for M in (2,3,4,6,8,9,12,16,18,24,32)}
for K in (2,3,4,6,8):
    print("K=%d n=%d"%(K,K*K),[(N,round(g[N]-g[K*N],3)) for N in (2,3,4,6,8,12,16) if K*N in g])
print({M:round(g[M]-g[32],4) for M in g})
