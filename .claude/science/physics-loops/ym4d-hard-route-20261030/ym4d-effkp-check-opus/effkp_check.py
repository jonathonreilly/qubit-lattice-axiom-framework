from fractions import Fraction as Fr
import math
beta=Fr(816009490,10**9); x=Fr(20065024,10**8); c=Fr(45458565,10**10)
t0=1+beta**2/24; rho=2*t0/3; h=4*((beta/4)/t0)**6; f=4*x**6
ws=h+rho*f; wu=h+f
Y=(2+Fr(7,10)*(1+rho))*c-Fr(49,10)*ws-Fr(77,20)*wu
b=x**14
print("Y",float(Y),"rho",float(rho),"h",float(h),"f",float(f))
print("coef sel (1+rho)c-7ws-wu/2",float((1+rho)*c-7*ws-wu/2),"coef unsel 2c-7.5wu",float(2*c-Fr(15,2)*wu))
print("6Y+144wu+c",float(6*Y+144*wu+c))
print("c-b-12h",float(c-b-12*h))
t=1-Fr(26315,10**6)/(Fr(1607,1000)+1/(1-rho))
print("t",float(t),"48x t^-20",float(48*x/t**20),"5xt",float(5*x*t))
from math import factorial
def I(n,z):
    return sum(Fr(z/2)**(2*k+n)/(factorial(k)*factorial(k+n)) for k in range(40))
def r(z): return I(2,z)/I(1,z)
eY=math.exp(float(Y))
for z,v in [(Fr(7,10),Fr(87,500)),(Fr(4,5),Fr(197,1000)),(beta,x)]:
    rz=float(r(z))
    hi=z/(4+z**2/(6+z**2/8))
    print("beta",float(z),"r",rz,"hi",float(hi),"r e^Y",rz*eY,"v",float(v),"ok",rz*eY<=float(v))
for v,A,B in [(Fr(87,500),65,500),(Fr(197,1000),631,42100)]:
    print("A",float(48*v/(1-5*v)),A,"B",float(48*v/(1-5*v)**2),B)
# eta at kappa=4(A+2)+100, eps=1/2
for A,B in [(65,500),(631,42100),(6000,3000000)]:
    kap=4*(A+2)+100; u=math.exp(4*(A+2)-kap)
    eta=1280*(1+4*B)*0.5*u/(1-16384*u)**2
    print("kappa",kap,"eta",eta)
