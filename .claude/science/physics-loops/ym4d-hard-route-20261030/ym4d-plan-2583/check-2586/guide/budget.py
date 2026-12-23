# Arithmetic for (O): kappa (K+K_tail) log2/log gamma < q(1+alpha), kappa=11/(3 pi^2).  mpmath, no fit.
from mpmath import mp, mpf, log, pi, exp, sqrt, findroot
mp.dps=30
kap=mpf(11)/(3*pi**2); f=lambda g: log(g)/(kap*log(2))
print("kappa",mp.nstr(kap,8)," 1/kappa",mp.nstr(1/kap,8)," log 5041",mp.nstr(log(5041),8)," 2log(64)+128 =",mp.nstr(2*log(64)+128,8))
for g in (mpf('1.25'),mpf('1.5'),mpf('1.75'),mpf('1.9'),mpf(2)):
    print("gamma",mp.nstr(g,4)," allowed total price per q(1+alpha):",mp.nstr(f(g),7),"  alpha needed at K=1/kappa, q=1: >",mp.nstr(1/(kap*f(g))-1,6),
          "  smallest u=log5041/(2-g):",mp.nstr(log(5041)/(2-g),7) if g<2 else "none")
g=mpf('1.5'); u=mpf(18)
print("example window u=18,gamma=1.5: (2-gamma)u =",(2-g)*u,">= log 5041:",(2-g)*u>=log(5041))
for a in ('0','0.5','0.7095','1','4/3','2'):
    al=mpf(4)/3 if a=='4/3' else mpf(a); print("  alpha",a," total price must be <",mp.nstr(f(g)*(1+al),7))
C=lambda z:(1+exp(-z))**2*exp(z)/z**2
Cu=max(C(u),C(g*u)); print("C_{u,gamma} =",mp.nstr(Cu,8))
K1=sqrt(Cu*(1+2*mpf(16)**4)); K3=sqrt(Cu*mpf(2048)/3*8*mpf(32)**4)
print("(T1): K <= ",mp.nstr(K1,6)," sqrt(C_H)   needs 1+alpha >",mp.nstr(K1/f(g),6),"sqrt(C_H)")
print("(V3): K <= ",mp.nstr(K3,6)," sqrt(C_F)   needs 1+alpha >",mp.nstr(K3/f(g),6),"sqrt(C_F)")
print("(V3) also needs C_F <",mp.nstr((f(g)*(1+mpf(4)/3)/K3)**2,5),"for alpha=4/3;  (T1) C_H <",mp.nstr((f(g)*(1+mpf(4)/3)/K1)**2,5))
for z in (18,21,27): print(" pure loss (1+s)e^{w/2}/w at w =",z,":",mp.nstr(sqrt(C(mpf(z))),6))
print("orders: exponent of D in the pointwise price at beta=D^{4/3}: J:",mpf(4)-mpf(4)/3*mpf(3)/2," Y1:",mp.nstr(4-mpf(4)/3*mpf(49)/32,8),"= 47/24 =",mp.nstr(mpf(47)/24,8))
print("orders: root mean square (Z6), |I|=O(1), at beta=D^{4/3}: first term",mp.nstr(2-(mpf(4)/3)*(2+mpf(1)/6)/2,6)," second",mp.nstr(2-(mpf(4)/3)*mpf(49)/64,6))
# where the improved power in (Y1) beats (J) if all constants were equal: (1+x)^8 e^{-49x/32} < (1+x)^2 e^{-3x/2}, x=log beta
x=findroot(lambda x: 6*log(1+x)-x/32, 1400); print("equal constants: (Y1) beats (J) only for log beta >",mp.nstr(x,6)," i.e. beta > 10^",mp.nstr(x/log(10),5))
print("if beta ~ (1/kappa) log D on the physical trajectory this is log log D >",mp.nstr(x-log(1/kap),6))
print("largest total price with alpha<4/3 (p=4), q=1: gamma=3/2:",mp.nstr(f(g)*mpf(7)/3,6),"; gamma->2:",mp.nstr(f(mpf(2))*mpf(7)/3,6))
m=32
for z in (18,21,27): 
    s=exp(-mpf(z)); print(" (N1) prefactor with m=32 at w=",z,":",mp.nstr((1+s)**(mpf(1)/m)*(s**(-mpf(1)/m)+1)/z,5),"  against the L2 prefactor",mp.nstr(sqrt(C(mpf(z))),6))
print("(R4) explicit: beta <= ",mp.nstr((32*exp(4)*192**2*8/18)**(mpf(1)/3),6),"* D^{4/3} * (1+u/D)^{1/3} at u=18")
print("trivial fallback at bounded beta: 6V(1+s)/(w sqrt s) at w=21, per D^4:",mp.nstr(48*sqrt(C(mpf(21))),6))
