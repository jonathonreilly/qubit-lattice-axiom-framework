# own recomputation of the scalar steps of the proof of A (no input from the Lean files)
from math import exp,log,sqrt
def I(n,x):
    s=t=1.0
    for k in range(1,n+1): t*=x/2/k
    s=t
    for k in range(1,200):
        t*=(x/2)**2/(k*(k+n)); s+=t
        if t<1e-20*s: break
    return s
b=0.85
Phi=lambda x:2*I(1,x)/x
r=lambda n,x=b:I(n+1,x)/I(1,x)
u=r(1); print("u=%.8f r2=%.7f r3=%.7f r4=%.7f Phi(.85)=%.7f Phi(1.7)=%.7f r1(1.7)=%.7f r2(1.7)=%.7f"%(u,r(2),r(3),r(4),Phi(b),Phi(2*b),r(1,1.7),r(2,1.7)))
# (1972),(1975),(1989),(1991)
B,h=1.40747,1.09307
def C(i,D,T):
    a=(B**i-1)/(B**i+1); P=(B**i+1)/(2*h**(2*i)); d=D*((1+a)/2)**3; z=((a**3+d)/(1+d))**(1/3)
    return 1.008**i*P**81*(1+d)**27*T(z),z,a,d
for D1,D2,Y in ((0.063,0.13,5.2),(0.04023,0.0821,2.9)):
    T=lambda z:1+0.188*(z/0.415)**6
    c1=C(1,D1,T); c2=C(2,D2,T); print("Y3=%.1f: roots %.6f<=%.5f %.6f<=%.5f  E U1<=%.4f (z=%.5f)  E U1^2<=%.4f (z=%.5f)"%(Y,Y**(1/27),1+D1,Y**(2/27),1+D2,c1[0],c1[1],c2[0],c2[1]))
c0=C(1,0.04023,lambda z:1); a11=(c0[2]+c0[3])/(1+c0[3]); print("constant coefficient %.4f, square coefficient %.4f, restricted norm %.4f, half sum %.4f (printed 7.9)"%(c0[0],c0[0]*a11,sqrt(71.7-2.28**2-81*0.40**2),0.5*(sqrt(71.7)+sqrt(71.7-2.28**2-81*0.40**2))))
# (1982)
for U in (u,0.2064):
    m=81*0.20637**4*0.395**2
    parts=[27*U**6*(1.02**2+8*0.044**2),81*U**8*(1.125**2+80*0.207**2)-m*m,648*U**8*(0.243**2+2*0.08**2+6*0.044**2),648*U**10*(1.02**2+2*0.47**2+15*0.22**2+36*0.044**2)]
    print("(1982) u=%.6f: mean %.6f, Var(K_L) <= %.7f (printed 0.003317)"%(U,m,sum(parts)),["%.6f"%p for p in parts])
# (1987) error
s,g,h1=0.0079,0.0109,0.037; t=3*g*g+h1**3; print("(1987) error for one square %.5f (printed 0.0176)"%(2*s*sqrt(1.087)+t*(2+0.413)))
# (1995)
U=0.2064; l3,l4,l5=0.000024,0.000831,0.02881
print("(1995): %.7f (printed 0.000219)"%(2.31*(0.000082+8*(27*U**6*l3+81*U**8*l4+324*U**10*l5))))
# (2012)
V=0.003317+0.000219+0.000312+0.000892+7.9*sqrt(211e-9); print("(2012): Var(K') < %.7f, square of .0915 = %.7f, S < %.6f"%(V,0.0915**2,(sqrt(V)+0.00069)**2/1.0228**2))
# (2015) and monotone Y
a,l2=0.20637,(81*0.20637**4*0.395**2)**2; d8=U**8/(1-(b/6)**8); d9=U**9/(1-(b/6)**9)
print("(2015) at theta=1: %.5f >= 0.395 ; at 0.8: %.5f >= %.5f"%((2*a-2*d8)/(1+d9)-0.0176,(1.6*a-2*d8)/(1+d9)-0.0176,0.395*0.8**1.5))
Bs=0.003317+0.000219+0.000312+0.000892+0.003629
f=lambda x:((sqrt(x**6*(Bs+l2)-l2*x**14)+0.00069*x**3)/(1+0.0228*x**7))**2
print("S bound along theta 0.8,0.85,..,1:",["%.5f"%f(0.8+0.05*i) for i in range(5)],"monotone:",all(f(0.8+0.001*i)<f(0.801+0.001*i) for i in range(200)))
