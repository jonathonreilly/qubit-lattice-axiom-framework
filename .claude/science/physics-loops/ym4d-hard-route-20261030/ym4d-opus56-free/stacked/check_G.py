# GUIDE check of 6.3.1 (exact identity behind Theorem G). The matrices are those of the referee's program work/referee/sideways_T0.py.
# T = 0 part of ratio_sideways.py only (sector (0,0,0)), fewer matrices, for the convergence in the cutoff; also Var_Omega(W), <|x|^2> for attack.md 7.2.
import sys, numpy as np
sys.path.insert(0,"~/ym4d-lead/opus-laptop/stacked/work/referee")
from qm_spectrum import P2, r2list, ok
def run(Nmax,om):
    st=[]
    for l1 in range(0,Nmax+1,2):
      for l2 in range(0,Nmax+1-l1,2):
        for l3 in range(0,Nmax+1-l1-l2,2):
          if not ok(l1,l2,l3): continue
          K=(Nmax-l1-l2-l3)//2
          for k1 in range(K+1):
            for k2 in range(K+1-k1):
              for k3 in range(K+1-k1-k2): st.append((k1,l1,k2,l2,k3,l3))
    idx={s:i for i,s in enumerate(st)}; n=len(st)
    H=np.zeros((n,n)); W=np.zeros((n,n)); K1=np.zeros((n,n)); W23=np.zeros((n,n)); r2v=np.zeros((n,n),np.float32)
    for a,s in enumerate(st):
        for i in range(3):
            H[a,a]+=om*(2*s[2*i]+s[2*i+1]+1.5)
            if i==0: K1[a,a]+=om*(2*s[0]+s[1]+1.5)
            for (kp,lp,v) in r2list(s[2*i],s[2*i+1]):
                if lp!=s[2*i+1]: continue
                t=list(s); t[2*i]=kp; b=idx.get(tuple(t))
                if b is not None:
                    H[b,a]-=.5*om*v; r2v[b,a]+=v/om
                    if i==0: K1[b,a]-=.5*om*v
        for q,(i,j,m) in enumerate(((0,1,2),(1,2,0),(0,2,1))):
            li,lj,L=s[2*i+1],s[2*j+1],s[2*m+1]
            for (kp,lp,v) in r2list(s[2*i],li):
                for (kq,lq,w) in r2list(s[2*j],lj):
                    t=list(s); t[2*i]=kp; t[2*i+1]=lp; t[2*j]=kq; t[2*j+1]=lq
                    b=idx.get(tuple(t))
                    if b is None: continue
                    x=v*w*(-P2(lp,lq,li,lj,L)/3+(1/3 if lp==li and lq==lj else 0))/om**2
                    W[b,a]+=x
                    if q==1: W23[b,a]+=x
    H+=W; E,U=np.linalg.eigh(H); O=U[:,0]
    # E+B = W-K = 2W-H ;  E-B = H/3-2*Q2, Q2=(K1-K/3)+(W23-W/3) = K1+W23-H/3   =>  E-B = H - 2*(K1+W23)
    WO=W@O; A=U.T@(2*WO-E[0]*O); Q=U.T@(E[0]*O-2*(K1@O+W23@O)); w=U.T@WO; e=E-E[0]
    e1=e[1:]; X0=(A+Q)/2; B0=(A-Q)/2; r2=float(O@(r2v@O)); m=(w[1:]**2/e1**3).sum()
    print("cutoff %d om %.1f dim %d E0=%.5f"%(Nmax,om,n,E[0]))
    print("   m = sum v^2/D^3 = %.6f    <|x|^2>/72 = %.6f"%(m,r2/72))
    print("   sum X0^2/D^3 = %.6f (3m = %.6f)   int u^2 C_perp du = %.6f (-2m = %.6f)"%((X0[1:]**2/e1**3).sum(),3*m,2*(X0[1:]*B0[1:]/e1**3).sum(),-2*m))
    return "   C_perp(u), u = .1 .2 .3 .5 .7 1 1.5 2 3 4 6: "+" ".join("%+.4f"%(X0[1:]*B0[1:]*np.exp(-u*e1)).sum() for u in (.1,.2,.3,.5,.7,1,1.5,2,3,4,6))
for a in sys.argv[1:]:
    N,om=a.split(","); print(run(int(N),float(om)),flush=True)
