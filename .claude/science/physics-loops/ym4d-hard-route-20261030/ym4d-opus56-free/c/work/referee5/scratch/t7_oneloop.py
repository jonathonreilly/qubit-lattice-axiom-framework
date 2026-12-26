#!/usr/bin/env python3
"""Test 7: one-loop (Ricci) flow for the 'beta_T = infinity' model of Theorem 4.
 Target SU(2)^Y/SU(2), metric G_{yy'}delta_ij in a_y = phi_y^{-1} d phi_y  (|J_k|=1), S=1/2 int G a a, G(0)=(beta/4) Laplacian(Y).
 Ric_{yy'} = delta - G o P + 1/2 G (P o P) G,  P = G^+ (pseudo inverse; result independent of the zero mode), dG/dlogL=-Ric/(2 pi).
 Check: |Y|=1 factor with frozen neighbours gives the O(4) value log xi = pi*beta."""
import math, cmath
def flow(M,dim,h=2e-3):
    pts=[(a,b) for a in range(M) for b in range(M)] if dim==2 else [(a,0) for a in range(M)]
    n=len(pts); idx={p:i for i,p in enumerate(pts)}
    Mb=M if dim==2 else 1
    ks=pts
    def ft(g): return [sum(g[i]*math.cos(2*math.pi*(k[0]*p[0]/M+k[1]*p[1]/Mb)) for i,p in enumerate(pts)) for k in ks]
    def ift(gk): return [sum(gk[i]*math.cos(2*math.pi*(k[0]*p[0]/M+k[1]*p[1]/Mb)) for i,k in enumerate(ks))/n for p in pts]
    # beta=1
    g=[0.0]*n
    dirs=[(1,0),(0,1)][:dim]
    for d in dirs:
        for sg in (1,-1):
            q=((sg*d[0])%M,(sg*d[1])%Mb); g[idx[(0,0)]]+=0.25; g[idx[q]]-=0.25
    def ric(g):
        gk=ft(g); pk=[0.0]+[1/x for x in gk[1:]]; p=ift(pk)
        p2k=ft([x*x for x in p]); 
        r=[(1.0 if i==0 else 0.0)-g[i]*p[i] for i in range(n)]
        t=ift([0.5*gk[i]*p2k[i]*gk[i] for i in range(n)])
        # zero-mode shift independence was checked analytically; subtract nothing
        return [a+b for a,b in zip(r,t)]
    t=0.0; g0=ft(g); 
    while True:
        gk=ft(g); mn=min(gk[1:]); mxx=max(gk[1:])
        if mn<=1e-3*max(g0[1:]): break
        dt=h*min(1.0,mn/ (max(g0[1:])))+1e-5
        r=ric(g); g2=[a-dt/2*b/(2*math.pi) for a,b in zip(g,r)]; r=ric(g2); g=[a-dt*b/(2*math.pi) for a,b in zip(g,r)]; t+=dt
    return t,mxx/max(g0[1:])
for dim,M in ((1,2),(1,3),(1,4),(1,6),(2,2),(2,3),(2,4),(2,5)):
    t,left=flow(M,dim,h=0.02)
    print("Y=torus dim %d, M=%d: one-loop time to strong coupling log xi = %.3f * beta_M  (largest eigenvalue left: %.3f)"%(dim,M,t,left))
