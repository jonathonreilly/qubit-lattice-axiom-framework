# final scalar conditions of result B, from the table MT CCIV.5 and (1386),(1387),(1403),(1414),(1415)
from math import exp
b0=1649/2000; x=0.2033; s=0.74; rho=0.687; c=0.00564
Us,Cs,Js,Ul,Cl,Z,Dp,Mp,D,M=.09878,.01674,.03343,.03040,.000542,.00389,.00401,.00859,.00544,.01224; Jl=Cl
U=Us+Ul;J=Js+Jl;lam=2*s-1;b=(M-D)/lam;B=(D+2*J*b)/(lam-2*U);bp=Mp-Dp;Bp=(Dp+2*Js*bp+2*Ul*B+2*Jl*b)/(1-2*Us)
P=Z+Us*Bp+Cs*bp+Ul*B+Cl*b; print("P = %.7f, P + 1e-5 = %.7f < c - 1e-5 = %.5f ; for (1404) c - x^14 = %.7f"%(P,P+1e-5,c-1e-5,c-x**14))
h=4*(b0/(4+b0**2/6))**6; f=4*x**6; ws=h+rho*f; wu=h+f; Y=(2+.7*(1+rho))*c-4.9*ws-3.85*wu
def I(n,z):
    t=1.0
    for k in range(1,n+1): t*=z/2/k
    q=t
    for k in range(1,60): t*=(z/2)**2/(k*(k+n)); q+=t
    return q
r=I(2,b0)/I(1,b0); print("Y = %.7f ; r1(0.8245) = %.7f < x(1-Y+Y^2/2-Y^3/6-a0) = %.7f"%(Y,r,x*(1-Y+Y*Y/2-Y**3/6-1/20000)))
print("c-b > 12h:",c-1e-5>12*h,"  rho >= 2 t0/3:",rho>=2*(1+b0*b0/24)/3)
