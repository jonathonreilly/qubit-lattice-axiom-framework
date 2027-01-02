"""Guide only.  W2 refined (criterion of ward.py unchanged: 1e-5), and the curl constant by two routes.
W4 position space: C(t) = -sum_{i<j} <W^E_ij(t e0) W^E_ij(0)> by differencing the Wick contraction 2 tr[tau K tau K]:  t^10 C / p = 72 to 1e-3.
W5 spectral side: the same Maxwell stress has <T12 T12>(t)=2p t^-8, spin-two density c ds.  Fix c from it, then predict Y0/p from (4): must be 72.
"""
import math
from ward import K,TAU,shell,mul
for nr,nt in ((60,48),(120,48),(240,48)):
    print("W2 nr=%d  F_0/p = %.9f"%(nr,shell(0.15,0.45,nr,nt)))
def TT(a,b,c,d,x):
    k=K(x)                       # K(x) maps between insertions; <F^tF(x) F^t'F(0)> = 2 tr[t K t' K^T]
    A=mul(TAU[a,b],k); B=mul(TAU[c,d],[list(r) for r in zip(*k)])
    return 2*sum(A[i][j]*B[j][i] for i in range(6) for j in range(6))
def G(i,j,w): return TT(0,i,0,j,(1.0,w[1],w[2],w[3]))
def d2(i,j,a,b,h=2e-3):
    def g(x,y):
        w=[0]*5; w[a]+=x; w[b]+=y; return G(i,j,w)
    if a==b: return (g(h,0)-2*g(0,0)+g(-h,0))/h**2
    return (g(h,h)-g(h,-h)-g(-h,h)+g(-h,-h))/(4*h*h)
Cval=0.0
for i,j in ((1,2),(1,3),(2,3)):
    # W=d_i T_0j - d_j T_0i in both slots; opposite slot derivative = - derivative of difference
    ww=-(d2(j,j,i,i)-d2(j,i,i,j)-d2(i,j,j,i)+d2(i,i,j,j))
    Cval+=-ww
print("W4 Y_0/p (position space) = %.5f"%Cval)
print("   <T12T12>(1)/p = %.6f"%TT(1,2,1,2,(1.0,0,0,0)))
g=math.gamma
mom=lambda mu,nu: 2**(mu-2)*g((mu-nu)/2)*g((mu+nu)/2)     # int z^(mu-1) K_nu
t12=2*(mom(7,1)+2*mom(6,2)+4/3*mom(5,3)); curl=60*mom(7,3)
print("W5 int side: <T12T12>=%g*pi*c, curl=%g*pi*c, so Y_0/p = %.6f"%(t12,curl,2*curl/t12))
