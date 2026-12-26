# Exact-rational check of every constant used in gap-effkp-fable.md (guide; Lean file is the proof record).
from fractions import Fraction as Fr
from math import ceil
exec(open('cert.py').read().split("f=float")[0])
f=float
def up(q,k): return Fr(ceil(q*10**k),10**k)
beta=Fr(7,10); RU=Fr(1715331,10**7); assert rhi(beta)<=RU
k65=Fr(1147,360)
c1=Fr(16,10000); x1=Fr(17241,10**5)
assert RU*Eup(k65*c1)<=x1
P1=Fr(1465,10**6); assert P(x1)<=P1 and 2*U(x1)<1
m1=c1-P1
eta=Fr(1,5000); As=Fr(1,10**6); Pi2=Fr(1,10**6); Pc=Fr(16,10000)
chi=c1+Pc+As+Pi2; uc=2*chi+8*eta
xc=up(RU*Eup(uc),5); print('xc',xc)
Sc=up(S(xc),6); print('Sc',Sc, f(P(xc)), f(2*U(xc)))
assert P(xc)<=Pc and 2*U(xc)<1
den=1-2*Sc-2*As
Pi1=up(2*Sc/den,5); print('Pi1',Pi1)
assert 2*Sc*2*As<=Pi2*den*(1-2*Sc)
q=up(xc*Eup(2*Pi1),5); print('q',q,f(5*q)); assert 5*q<1
G=up(25*q/(1-5*q),0); print('G',G)
k3=chi+2*eta+2*G; print('k3',f(k3))
Cup=41*10**15
assert 4*Eup(2*eta)*(10000+Fr(1,30000))**4<=Cup
kappa=ceil(k3+5); eps=Fr(1,10**22); a=eps/8
print('kappa',kappa,'C*a',f(Cup*a), f(min(As,m1)))
assert Cup*a<=min(As,m1) and kappa>=k3+4+a
# Prop A at 4/5
b0=Fr(816009490,10**9); b1=Fr(4,5)
sig=rhi(b1)/rlo(b0); SG=up(sig,6); print('sigma',f(sig),SG)
c=Fr(45458565,10**10); x=Fr(20065024,10**8); bb=x**14
t0=1+b0*b0/24; R=(b0/4)/t0; h=4*R**6
rate=c-bb-12*h; print('rate',f(rate), 'h',f(h))
delta=Fr(10,17)*(1-SG); RBB=12*(c-bb)
mKP=(1-SG**6)*rate; print('mKP',f(mKP),'delta',f(delta))
Aa=Fr(2,10**5)
Th=Aa*(1+2*RBB/(Fr(2718,1000)*(bb+delta)))
print('Theta bound',f(Th)); assert Th<=mKP and Aa<=(bb+delta)/2
theta=b0-b1; print('theta',f(theta))
