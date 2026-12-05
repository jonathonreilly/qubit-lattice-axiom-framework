# GUIDE (floats): spectral radius of the truncated irreducible-bridge matrix; root x with rho = 1.
import sys
def load(fn):
    lam={}; cur=None; N=None
    for line in open(fn):
        p=line.split()
        if p[0]=='type': cur=int(p[1]); N=int(p[5])
        elif p[0]=='lambda': lam[(cur,int(p[1]))]=[int(x) for x in p[2:]]
    return lam,N
def rho(lam,types,x,N):
    idx={t:k for k,t in enumerate(types)}
    n=len(types)
    A=[[0.0]*n for _ in range(n)]
    for (a,b),c in lam.items():
        A[idx[a]][idx[b]]=sum(c[k]*x**(k+1) for k in range(min(N,len(c))))
    v=[1.0]*n
    for it in range(3000):
        w=[sum(A[i][j]*v[j] for j in range(n)) for i in range(n)]
        s=max(w); v=[y/s for y in w]
    return s
if __name__=="__main__":
    lam,N=load(sys.argv[1])
    types=sorted({a for a,b in lam}|{b for a,b in lam})
    for M in range(6,N+1,2):
        lo,hi=0.15,0.5
        for _ in range(50):
            mid=(lo+hi)/2
            if rho(lam,types,mid,M)>=1: hi=mid
            else: lo=mid
        print(M, "root x", hi, "mu >=", 1/hi)
