import math, sys
sys.path.insert(0, '(SSD)/Mac Storage/Work/Codex/ym4d/opus-free-d/work/refA')
from phiG import P, phiG, omega
# (1) even M in [4, M_0) not reached by Theorem 2 as written (Step 4 needs 2 Phi_G(M) <= 1/50), any omega>0
print("(1) M_0 forced by Step 4 (2 Phi_G<=1/50, omega->0) and even M >= 4 missed:")
for n in (2,3,4,6,8,12):
    M0=next(M for M in range(1,400) if 2*phiG(n,M)<=0.02)
    print("   n=%2d  M_0>=%3d   missed even M: %s"%(n,M0,[m for m in range(4,M0,2)]))
# (2) repair: single cross-section M4, long M3=L:  lambda_2/lambda_1 <= (e^{P_3(L,M4)}-1)^{1/L}
print("(2) repair, Gaussian limit: -(1/L) log(e^{P_3(L,M4)}-1) for M4<M_0; compare omega_n")
for n in (2,3,4):
    M0=next(M for M in range(1,400) if 2*phiG(n,M)<=0.02)
    for L in (10*n,40*n,160*n):
        r=min(-math.log(math.expm1(2*P(n,L,m)))/L for m in range(1,M0))
        print("   n=%d L=%3d  worst rate over all 1<=M4<%d with 2P_G in place of P: %.4f   omega_n=%.4f   n*rate=%.3f"%(n,L,M0,r,omega(n),n*r))
# (3) continuum limit of Phi_G(n; m n)
def PhiC(m):
    # units s=1; k1=2pi(j+e1/2), k2 likewise, k4=2pi j/M; P(L,M)=sum 2 log((1+x)/(1-x)), x=exp(-L|k|)
    def Pc(L,M):
        s=0.0; R=40.0/L
        for e1,e2 in ((0,1),(1,0),(1,1)):
            J=int(R/(2*math.pi))+2
            for a in range(-J,J+1):
                for b in range(-J,J+1):
                    q=(2*math.pi*(a+e1/2))**2+(2*math.pi*(b+e2/2))**2
                    if q>R*R: continue
                    K=int(R*M/(2*math.pi))+2
                    for c in range(-K,K+1):
                        k=math.sqrt(q+(2*math.pi*c/M)**2); x=math.exp(-L*k)
                        s+=2*(math.log1p(x)-math.log1p(-x))
        return s
    return 2*Pc(m,m)+Pc(m,2*m)
print("(3) continuum values Phi_G: m=2 %.5f  m=3 %.6f  m=4 %.7f  m=5 %.3e"%(PhiC(2),PhiC(3),PhiC(4),PhiC(5)))
print("    threshold for Prop. 5 at m=4: 1/50 - Phi_G = %.6f (author's 0.019 is below this: %s)"%(0.02-PhiC(4),0.019<0.02-PhiC(4)))
print("    least integer m with continuum Phi_G < 1/50:",next(m for m in range(1,9) if PhiC(m)<0.02), "; log(50/13)=%.4f"%math.log(50/13))
print("(4) n*omega_n for n=2..6:",[round(n*omega(n),4) for n in range(2,7)]," so an absolute c, e.g. 2.6, serves (A1-all) for all n>=2")
