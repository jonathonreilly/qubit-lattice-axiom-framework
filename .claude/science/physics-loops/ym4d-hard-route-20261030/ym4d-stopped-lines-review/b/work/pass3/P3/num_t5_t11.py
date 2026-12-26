# Recompute (from the formulas printed in review.md, own code) the T5 table, the T11 table and a few constants.
import numpy as np
from math import pi, log, exp
np.set_printoptions(linewidth=160)

# --- T1 threshold: I_n by series
def I(n,x):
    t=(x/2)**n
    for k in range(1,n+1): t/=k
    s=0.0
    for m in range(60):
        s+=t; t*=(x/2)**2/((m+1)*(m+1+n))
    return s
r=I(2,1.0)/I(1,1.0)
print("T1: r=%.6f  1/r+5r=%.4f"%(r,1/r+5*r))

# --- T5: response kernel K(x) = FT of 1/(2 cosh(omega b)), cosh omega = 1 + (1/2) sum (2-2cos k_i), on an N^3 torus
def t5(b,N):
    k=2*pi*np.fft.fftfreq(N)
    c=2-2*np.cos(k)
    s=c[:,None,None]+c[None,:,None]+c[None,None,:]
    om=np.arccosh(1+s/2)
    # zero mode: constant fields have no curvature; its value does not enter the differences
    K=np.fft.ifftn(1/(2*np.cosh(om*b))).real
    d1=np.roll(K,-1,0)-K; d2=np.roll(K,-1,1)-K
    return np.abs(d1).sum()+np.abs(d2).sum(), max(np.abs(d1).max(),np.abs(d2).max())*4*b**3
print("T5: b, row/column sum, largest entry x 4b^3")
for b in (1,2,3,4,5,6,8,12,16):
    N=max(32,8*b+8)
    N=min(N,128)
    a=t5(b,N); a2=t5(b,min(int(N*1.25)//2*2,140))
    print(b,N,"%.4f %.3f"%a," larger box: %.4f %.3f"%a2)

# --- T11: free photon Phi_2(D;b) = 15[(3/2)log(2 pi b)+6 log theta(b)] + 30 log D - 2 log 2 - 16 S(D) + S(2D)
def S(D):
    k=2*pi*np.arange(D)/D
    c=2-2*np.cos(k)
    s2=(c[:,None]+c[None,:]).ravel()
    # 4d sum of logs through the histogram of 2d values, to keep memory small
    tot=0.0
    v,m=np.unique(np.round(s2,12),return_counts=True)
    for vi,mi in zip(v,m):
        x=vi+v
        w=m.astype(float).copy()
        if vi==0:
            i=np.where(x==0)[0]; 
            x=x.copy(); x[i]=1.0
        tot+=mi*np.sum(w*np.log(x))
    return tot
def theta(b): 
    m=np.arange(-60,61); return np.exp(-2*pi**2*b*m**2).sum()
def g(b): return 15*(1.5*log(2*pi*b)+6*log(theta(b)))
Sv={}
for D in (3,4,6,8,12,16,24,32,48,64,96):
    Sv[D]=S(D)
C={}
for D in (3,4,6,8,12,16,24,32,48):
    C[D]=30*log(D)-2*log(2)-16*Sv[D]+Sv[2*D]
# extrapolate with D^-2, D^-4, D^-6
Ds=np.array([16,24,32,48],float)
A=np.vstack([Ds**0,Ds**-2,Ds**-4,Ds**-6]).T
co=np.linalg.solve(A,np.array([C[int(d)] for d in Ds]))
print("T11: constant %.4f, D^-2 coefficient %.2f"%(co[0],co[1]))
for D in (3,4,8,16,32): print("   c(%d) = %.1f"%(D,(C[D]-co[0])*D*D))
for b in (0.5,1,10): print("   Phi_2 limit at b=%g: %.2f"%(b,g(b)+co[0]))
bs=np.exp(np.linspace(log(0.02),log(5),4001)); gs=np.array([g(b) for b in bs])
i=gs.argmin(); print("   minimum over b: %.3f at b=%.4f (1/(2pi)=%.4f)"%(gs[i]+co[0],bs[i],1/(2*pi)))
kap=3*pi**2/11
print("N1: kappa=%.4f, widths %.4f %.4f %.4f ; 3kappa=%.3f ; g1=%.4f g2=%.5f g1 log3=%.4f"%(kap,pi/(2*kap),pi/(3*kap),pi/(4*kap),3*kap,1/kap,17/(3*pi**4),log(3)/kap))
print("T10: 6 pi^2 = %.3f"%(6*pi*pi))
