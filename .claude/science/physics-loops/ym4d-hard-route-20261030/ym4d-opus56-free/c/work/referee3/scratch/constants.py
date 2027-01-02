# explicit check of the numerical constants in Lemma A.6 and A.6
import math
# Lemma A.6: sum_{k>=k0} 4^k 8^{-(k+1)} with k0=ceil(d/N-1)  versus (1/2) 2^{-d/N}
bad=0
for N in (2,3,5,8):
    for d in range(4*N+1,20*N):
        k0=math.ceil(d/N-1); s=sum(4.0**k*8.0**-(k+1) for k in range(k0,k0+200))
        if s>0.5*2**(-d/N)*(1+1e-12): bad+=1
print("Lemma A.6 geometric sum violations:",bad)
# A.6: geometry of Lambda in T_n for n=10Nj
bad=0
for N in range(2,40):
    for j in range(1,12):
        n=10*N*j; l=n//4
        lam={(a,b) for a in range(-l,l+2) for b in range(-l,l+1)} if n<=120 else None
        ok=(2*l+2<n) and (l>=2.5*N*j-1) and (8*l+6<=3*n) and (l+2<=n-l) and (n%(5*N)==0) and n%2==0 and 2.0**(-l/N)<=2*2.0**(-2.5*j)*(1+1e-12)
        if lam is not None:
            cnt=0;mind=10**9
            for (a,b) in lam:
                for (c,d) in ((a+1,b),(a-1,b),(a,b+1),(a,b-1)):
                    if (c,d) not in lam:
                        cnt+=1
                        for m in (n,2*n):
                            dist=lambda u,v:max(min(u%m,(-u)%m),min(v%m,(-v)%m))
                            mind=min(mind,dist(a,b),dist(c,d))
            ok=ok and cnt==8*l+6 and mind>=l
        if not ok: bad+=1
print("A.6 geometry violations:",bad)
# final choice of j with C=10: bound 8n^2*b*2*b*3n*384*2*2^{-2.5j} <= 2^{-10}
worst=0
for lN in [math.log(2)+k*0.7 for k in range(400)]:
    for be in (0.01,0.1,0.5,1,3,10,100,1e4):
        j=math.ceil(10*(1+lN+math.log(1+be)))
        lb=math.log(8*2*3*384*2)+2*math.log(be)+3*(math.log(10)+lN+math.log(j))-2.5*j*math.log(2)
        worst=max(worst,lb+10*math.log(2)) if worst else lb+10*math.log(2)
print("max over (N,beta) of log(bound*2^10) with j=ceil(10(1+logN+log(1+beta))): %.2f (must be <=0)"%worst)
