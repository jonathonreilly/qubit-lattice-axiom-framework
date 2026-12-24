# sup_s rho2(0,s]/(c_uv s) in free massive theories (mass 1) and E[b log b] of the three free angular laws
from math import sqrt,log,pi
def simpson(f,a,b,n=20000):
    h=(b-a)/n; s=f(a)+f(b)
    for i in range(1,n): s+=f(a+i*h)*(4 if i%2 else 2)
    return s*h/3
dens={'scalar':(1,lambda r:(1-4*r)**2.5),'Dirac':(6,lambda r:6*(1-4*r)**1.5*(1+8*r/3)),'Proca':(13,lambda r:sqrt(1-4*r)*(13+56*r+48*r*r))}
for n,(c,f) in dens.items():
    best=(0,0); bestd=(0,0); acc=0; s0=4.0
    # substitution s=4 cosh^2 y
    from math import cosh,sinh
    y=0; h=0.0005; last=0
    def F(y): 
        s=4*cosh(y)**2; r=1/s
        if r>=0.25: return 0.0
        return f(r)*8*cosh(y)*sinh(y)
    while y<9:
        acc+=h/6*(F(y)+4*F(y+h/2)+F(y+h)); y+=h
        s=4*cosh(y)**2
        q=acc/(c*s); d=f(1/s)/c
        if q>best[0]: best=(q,s)
        if d>bestd[0]: bestd=(d,s)
    print(n,'sup rho2(0,s]/(c_uv s) = %.5f at s=%.1f ; sup density/c_uv = %.5f at s=%.1f'%(best+bestd))
# angular laws: two-particle state, fraction x; b=|y|^2/lambda^2 ; particle 1: energy x at distance (1-x)r, lambda^2=x(1-x)r^2 -> b1=(1-x)/x w.p. x ; b2=x/(1-x) w.p. 1-x
def Eblogb(w):
    N=400000; s=t=0
    for i in range(N):
        x=(i+0.5)/N; W=w(x); s+=W
        t+=W*(x*((1-x)/x)*log((1-x)/x)+(1-x)*(x/(1-x))*log(x/(1-x)))
    return t/s
print('E[b log b] scalar %.6f (1/3)  Dirac %.6f (11/18=%.6f)  Maxwell %.6f (31/18=%.6f)'%(Eblogb(lambda x:(x*(1-x))**2),Eblogb(lambda x:(1-2*x*(1-x))*x*(1-x)),11/18,Eblogb(lambda x:x**4+(1-x)**4),31/18)) # weight at fixed lambda
