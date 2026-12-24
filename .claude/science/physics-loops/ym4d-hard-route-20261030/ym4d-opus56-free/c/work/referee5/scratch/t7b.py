import math,time
def flow(M,frac=0.01):
    pts=[(a,b) for a in range(M) for b in range(M)]; n=M*M; idx={p:i for i,p in enumerate(pts)}
    cosm=[[math.cos(2*math.pi*(k[0]*p[0]+k[1]*p[1])/M) for p in pts] for k in pts]
    ft=lambda g:[sum(c*x for c,x in zip(r,g)) for r in cosm]
    ift=lambda gk:[sum(cosm[j][i]*gk[j] for j in range(n))/n for i in range(n)]
    g=[0.0]*n
    for d in ((1,0),(0,1)):
        for sg in (1,-1):
            g[0]+=0.25; g[idx[((sg*d[0])%M,(sg*d[1])%M)]]-=0.25
    gk=ft(g); g0=max(gk[1:])
    def ric(gk):
        g=ift(gk); p=ift([0.0]+[1/x for x in gk[1:]]); p2k=ft([x*x for x in p])
        r=ft([(1.0 if i==0 else 0.0)-g[i]*p[i] for i in range(n)])
        return [0.0]+[r[i]+0.5*gk[i]*gk[i]*p2k[i] for i in range(1,n)]
    t=0.0
    while max(gk[1:])>0.02*g0:
        r=ric(gk); dt=frac*min(gk[i]/abs(r[i]) for i in range(1,n) if r[i]!=0)*2*math.pi
        h=[a-dt/2*b/(2*math.pi) for a,b in zip(gk,r)]; r=ric(h); gk=[a-dt*b/(2*math.pi) for a,b in zip(gk,r)]; t+=dt
        if min(gk[1:])<=0: break
    return t,max(gk[1:])/g0
t0=time.time()
for M in (2,3,4,5,6,8):
    t,l=flow(M,0.02 if M<6 else 0.04)
    print("M=%d: log xi / beta_M (one loop) = %.3f  (max eigenvalue left %.3f of initial)  %.0fs"%(M,t,l,time.time()-t0),flush=True)
