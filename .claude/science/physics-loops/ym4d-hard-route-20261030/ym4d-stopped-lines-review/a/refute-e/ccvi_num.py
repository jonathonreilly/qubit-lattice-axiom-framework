"""Exact rational re-evaluation of (1407)-(1418) and (1425)-(1427)."""
from fractions import Fraction as F
import math
be,x,v,rho,c=F(8245,10000),F(2033,10000),F(204,1000),F(687,1000),F(564,100000)
t0=1+be**2/24
de,A,Ba=F(87025276,10**8),F(75734,10**5),F(98523,10**5)
A0=F(75733987,10**8)
s=F(74,100)
def q(z): return (z**2+z**4)/((1+z**2)*(1+z**4))
print('B_a needed at v:',float(1-q(v)*(1+de-2*de**2)),'used',float(Ba)); assert Ba>=1-q(v)*(1+de-2*de**2)
assert de**26>=s**12 and de**2<=A and A**2>=de**2*rho and A**2>=rho**3 and de>=rho
l=Ba*(v+v**3)/(1-v**4);o=2*A*v**2/(1-v**4);r0=2*v**4/(1-v**4);u0=2*l+o+r0
p,j=F(3,10),F(585,1000);y=2*p+j;pf,jf=F(30),F(58)
T=[('p+2j>=1',p+2*j-1),('y>=1',y-1),('v(p+2j)<=p',p-v*(p+2*j)),('v+v^3<=l y',l*y-v-v**3),('u0 y<=j',j-u0*y),('(2l+r0)y+2v^2<=j',j-(2*l+r0)*y-2*v**2)]
Ls=2*p+2*(2*(v+v**2+v**3)*y+2*v**4)
T.append(('2t0 L*<15/4',F(15,4)-2*t0*Ls))
f0=2*v/(1-v)
T+=[('v(1+pf+2jf)<=pf',pf-v*(1+pf+2*jf)),('f0+u0(2pf+jf)<=jf',jf-f0-u0*(2*pf+jf))]
Lf=2*pf+2*f0*(1+2*pf+jf)
T.append(('4t0 Lf<=800',800-4*t0*Lf))
T.append(('(1411): 16+16x/(v-x)<=4700',4700-16-16*x/(v-x)))
h=4*((be/4)/t0)**6;f=4*x**6;ws=h+rho*f;wu=h+f
Y=(2+F(7,10)*(1+rho))*c-F(49,10)*ws-F(77,20)*wu
gs=6*Y+144*wu+c
T.append(('g*<=17/100',F(17,100)-gs))
E=F(15,2)+F(7,5)+4*F(17,100)+2*800*F(1,10**6)+F(1,4)
T.append(('(1412)<=10',10-E)); T.append(('log 4<=7/5',F(7,5)-F(math.log(4)).limit_denominator(10**12)))
T.append(('(1413) 16*4700*1e-11<=1e-6',F(1,10**6)-16*4700*F(1,10**11)))
# (1414) with the exact price sums
Us,Ul=F(98771687,10**9),F(30388346,10**9); eta=F(1,10**6)
z=(2*(Us+Ul)+eta)/(2*s-1); mix=eta/(1-z)**2
T.append(('(1414) mixed <=1e-5',F(1,10**5)-mix))
P=F(5596875,10**9); tau=F(1,10**5); b=F(1,10**5)
T.append(('P+tau<c-b',c-b-P-tau)); T.append(('rho P+tau<=rho c',rho*c-rho*P-tau)); T.append(('a>=0: 12h+b<c',c-12*h-b))
low=1-Y+Y**2/2-Y**3/6
def rhi(b,n=4):
    b=F(b);w=b/(2*(n+2))
    for k in range(n,0,-1): w=b/(2*(k+1)+b*w)
    return w
a0=F(1,20000)
T.append(('(1415)',x*(low-a0)-rhi(be)))
e7=sum(F(1,math.factorial(i)) for i in range(8)); zz=e7**-29
T.append(('(1418) first',F(1,10**11)-30*zz/(1-16384*zz))); T.append(('(1418) second',F(1,10**6)-960*zz/(1-16384*zz)**2))
# CCVII
R=rhi(be); u=be/6
row_par=p; row_sq=(v+v**2+v**3)*y+v**4
T.append(('(1425) parallel 4t0p<=4/3',F(4,3)-4*t0*row_par)); T.append(('(1425) square start<=4/3',F(4,3)-4*t0*row_sq))
T.append(('(1422) 3u/2<=t0R',t0*R-3*u/2))
H=F(1,10**6); T.append(('12*6400H/(1-6400H)<=1/10',F(1,10)-12*6400*H/(1-6400*H)))
T.append(('log((9/5)^2)<=6/5',F(6,5)-F(2*math.log(1.8)).limit_denominator(10**12)))
E2=12*F(6,5)+F(1,10)+4*F(17,100)+F(7,5)+F(1,4); T.append(('(1427)<=17',17-E2))
T.append(('4R^6>=h',4*R**6-h)); T.append(('47-1-17==29==40-1-10',F(0) if 47-1-17==29==40-1-10 else F(-1)))
ok=True
for n,val in T:
    print('%-34s slack %.6e %s'%(n,float(val),'' if val>=0 else '<<< FAILS')); ok&=val>=0
print('L_*=%.6f  L_f=%.4f  (1411)=%.2f g*=%.6f (1412)=%.4f mix=%.4e (1427)=%.4f z=%.6f'%(Ls,Lf,16+16*x/(v-x),gs,E,mix,E2,z))
print('all satisfied:',ok)
