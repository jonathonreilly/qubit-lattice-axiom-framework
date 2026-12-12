from fractions import Fraction as F
from math import factorial
import mpmath as mp
mp.mp.dps=40
def Aser(n,t,J=60):  # exact rational series in t=z^2/4
    return sum(F(factorial(n),factorial(j)*factorial(n+j))*t**j for j in range(J))
x=F(9,50); L=F(77,2000)
print("L check", 2*(F(3,400)+F(1,1000))+F(3,400)+F(7,500)==L)
thr=x*(1-L); print("x(1-L)=",thr, thr==F(17307,100000))
# disc
u0=F(63,100); t=u0**2/4; print("t<1/10",t<F(1,10))
A2b=1+(F(1,10)/3)/(1-F(1,10)/8); print("A2 bound",A2b, A2b==F(245,237), "true A2(u0)<=",float(Aser(2,t)), Aser(2,t)<=A2b)
A1b=1-(F(1,10)/2)/(1-F(1,10)/6); print("A1 low",A1b,A1b==F(56,59), "2-A1(u0)=",float(2-Aser(1,t)), 2-Aser(1,t)>=A1b)
p=F(63,400)*F(245,237)*F(59,56); print("disc price",p,float(p), p<F(172,1000), F(172,1000)<thr)
# slab
U=F(353,500); h=F(1,50); tU=U**2/4; print("U^2/4<1/8",tU<F(1,8))
print("A2 slab", 1+(F(1,8)/3)/(1-F(1,8)/8)==F(197,189))
w=U**2-h**2; print("w",w, w>F(249,500), w**2>F(6,25))
f=1+w/8+w**2/192; print("f(U)>2127/2000",f>F(2127,2000), (1-h**2/2)*F(2127,2000)>F(1063,1000))
ps=F(353,2000)*F(197,189)*F(1000,1063); print("slab price",ps, ps==F(69541,401814), float(ps), ps<thr, 17307*401814-69541*100000)
# monotonicity u0 f' < 1 on [h,U]
uf = U**2/4 + U**2*w/48; print("u0 f' at U", float(uf))
# numeric truth with Bessel (different data path)
def A1(z): z=mp.mpc(z); return 2*mp.besseli(1,z)/z
def A2(u): return 8*mp.besseli(2,u)/u**2   # A_n = n! (2/z)^n I_n
print("A2 series vs Bessel", float(Aser(2,tU)), float(A2(mp.mpf(353)/500)))
target=float(x)*mp.e**(-float(L))
worst=0
for k in range(2001):
    th=mp.pi*k/2000
    z=mp.mpf(63)/100*mp.e**(1j*th)
    pr=abs(z)/4*A2(abs(z))/abs(A1(z)); worst=max(worst,pr)
print("disc boundary max price", worst, "target xe^-L", target)
worst=0
for k in range(0,2001):
    v=mp.mpf(1)/50*k/2000
    xr=mp.sqrt((mp.mpf(353)/500)**2-v**2); z=mp.mpc(xr,v)
    pr=abs(z)/4*A2(abs(z))/abs(A1(z)); worst=max(worst,pr)
print("slab arc max price", worst)
# real threshold for the method
g=lambda b: b/4*A2(b)/A1(b)-target
print("real beta* =", mp.findroot(g,0.71))
print("exact real price at 7/10", 0.7/4*A2(mp.mpf(0.7))/A1(0.7), " 69/400=",69/400)
