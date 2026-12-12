# Exact-rational search/check of the constants in gap-effkp-fable.md. Guide for choosing
# parameters; the proof statements are the Lean theorems in EffKP.lean.
from fractions import Fraction as Fr
from math import ceil
Cbar=[4,168,1428,61201,1340000,30000000,690000000,15800000000,365000000000,8400000000000]
D12=219315546593750
Bz=[24,4,360,5114,110000]; Dm=6585990
alpha=Fr(7489,7500)
def T(x):
    w=25*x*x
    assert alpha*w**3<1
    return (1+w+w*w)/(1-alpha*w**3)
def S(x): return 2*sum(Cbar[i-2]*x**(2*i) for i in range(2,12))+2*D12*x**24*T(x)
def Z(x): return 2*sum(Bz[i-3]*x**(2*i) for i in range(3,8))+2*Dm*x**16*T(x)
def H(x): return 4*x**4+712*x**8+24481*x**10+447000*x**12+4*804974*x**14+4*Dm*x**16*T(x)
def U(x): return S(x)-48*x**6
def P(x):
    u=U(x); assert 2*u<1
    return Z(x)+u*H(x)/(1-2*u)
def Eup(u): return 1+u+u*u/2+u**3/(6*(1-u/4))
def A2hi(t): return 1+t/3+t*t/24+t**3/(360*(1-t/24))
def A2lo(t): return 1+t/3+t*t/24
def A1lo(t): return 1+t/2+t*t/12+t**3/144
def A1hi(t): return 1+t/2+t*t/12+t**3/(144*(1-t/20))
def rhi(b): t=b*b/4; return b/4*A2hi(t)/A1lo(t)
def rlo(b): t=b*b/4; return b/4*A2lo(t)/A1hi(t)
def up(q,k): return Fr(ceil(q*10**k),10**k)
f=float
beta=Fr(7,10); r=rhi(beta); print('rhi(7/10)',f(r), 'rlo',f(rlo(beta)))
RU=up(r,7); print('RU',RU)
k65=Fr(1147,360)
# pure part
c1=Fr(16,10000)
x1=up(RU*Eup(k65*c1),5); print('x1',x1,f(x1))
P1=up(P(x1),9); print('P(x1)',f(P(x1)),'P1',P1,'2U',f(2*U(x1)))
assert P1<c1
m1=c1-P1; print('m1',f(m1))
# mixed part
eta=Fr(1,2000); As=Fr(1,10**6); Pi2=Fr(1,10**6)
Pc=Fr(16,10000)
chi=c1+Pc+As+Pi2
uc=2*chi+4*eta
xc=up(RU*Eup(uc),5); print('xc',xc,f(xc))
Sc=up(S(xc),6); Pcx=P(xc); print('S(xc)',f(S(xc)),'Sc',Sc,'P(xc)',f(Pcx),'2U',f(2*U(xc)))
assert Pcx<=Pc
den=1-2*Sc-2*As
Pi1=up(2*Sc/den,5); print('Pi1',Pi1,f(Pi1))
assert 2*Sc*2*As<=Pi2*den*(1-2*Sc)
q=up(xc*Eup(2*Pi1),5); print('q',q,f(5*q))
assert 5*q<1
G=up(25*q/(1-5*q),0); print('G',G)
k3=chi+eta+2*G; print('kappa3',f(k3))
Cup=11*10**14
# coth(1/4000)<=4000+1/12000 ; e^{2 eta}<= Eup(2eta)
assert 4*Eup(2*eta)*(4000+Fr(1,12000))**4<=Cup
kappa=ceil(k3+4+1); eps=Fr(1,10**22); a=eps/8
print('kappa',kappa,'eps',eps, 'C*a',f(Cup*a),'need<=',f(min(As,m1)))
assert Cup*a<=min(As,m1)
# K3 crude criterion at 4/5
b45=Fr(4,5); rl=rlo(b45); print('rlo(4/5)',f(rl), f(Fr(15,77)))
x=Fr(15,77); S2=4*(4*x**4+168*x**6); print('5q lower at 4/5', f(5*x*(1+2*S2)))
# largest beta for the crude criterion (float guide)
