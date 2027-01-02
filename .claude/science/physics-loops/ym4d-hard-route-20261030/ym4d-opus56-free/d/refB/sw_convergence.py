# (i) is s_w - s_{2w} exponentially small?  (ii) overlap G^{(w)}(g)=<Omega_1,Omega_g>^2 for w,2w,4w.  U(1) analogue, |k|<=1.
import toy_u1_first_order as F
from math import *
for beta in (0.3,0.6,0.9):
    row=[]
    for w in (2,4,8):
        sh=F.SheetT(w,beta,1)
        z=[0.0]*w; mu,v0=sh.top(z); s=F.sig(sh,z,0,0.02)
        G=[]
        for al in (1.0,2.0,pi):
            a=[0.0]*w; a[0]=al; _,v=sh.top(a); G.append(abs(sum(x.conjugate()*y for x,y in zip(v0,v)))**2)
        a=[0.0]*w; a[0]=pi; mp,_=sh.top(a)
        row.append((w,s,1-mp/mu,G))
    print("beta=%.1f"%beta)
    for (w,s,d,G) in row: print("   w=%d s_w=%.6e  1-mu(pi)/mu(0)=%.2e  1-G(1.0,2.0,pi)=%s"%(w,s,d," ".join("%.5e"%(1-g) for g in G)))
    print("   |s_4-s_2|/s_4=%.2e  |s_8-s_4|/s_8=%.2e"%(abs(row[1][1]-row[0][1])/row[1][1],abs(row[2][1]-row[1][1])/row[2][1]))
# sizes of the constants chosen in Prop 4.4
def eta(K,v): return sum(exp(-0.14*K*l*(l+2)) for l in range(0,60))**v-1
for d in (3,4):
    r=d-2; v=2**r; E=r*2**r
    lo,hi=1.0,200.0
    for _ in range(100):
        m=(lo+hi)/2
        if 2**d*log1p(eta(m,v))<=1/8000: hi=m
        else: lo=m
    print("d=%d: K=%.2f  N_0/C_B=%.3g  c_0=1/(1012K)=%.2e"%(d,hi,8000*2**(r+3)*hi*E,1/(1012*hi)))
