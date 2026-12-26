# referee Y: (B.28): Cov(f(x),f(x')) >= rho^2 f_2^2, f(x)=min(1,|x|^2), x in R^3 with covariance sig2, and f_2 >= c for sig2 in a compact interval
import math
def f2(sig2,n=20000):
    # f_2 = E[f (|X|^2-3)]/sqrt 6, X standard in R^3, f=min(1,sig2 r^2)
    h=12.0/n; a=b=0.0
    for i in range(n):
        r=(i+.5)*h; w=math.sqrt(2/math.pi)*r*r*math.exp(-r*r/2)*h
        F=min(1.0,sig2*r*r); a+=w*F; b+=w*F*(r*r-3)/math.sqrt(6)
    return a,b
def cov(sig2,rho,n=400):
    # radial/angle quadrature of E f(x) f(x'), x' = rho x + sqrt(1-rho^2) z: |x'|^2 noncentral chi^2, density of r' given r known in closed form (3 dim)
    m,_=f2(sig2,4000); tot=0.; H=10.0/n; s=math.sqrt(1-rho*rho)
    for i in range(n):
        r=(i+.5)*H; w=math.sqrt(2/math.pi)*r*r*math.exp(-r*r/2)*H; F=min(1.,sig2*r*r); mu=rho*r
        g=0.
        for j in range(n):
            t=(j+.5)*H
            if mu>1e-9: d=t/(mu*s*math.sqrt(2*math.pi))*(math.exp(-(t-mu)**2/(2*s*s))-math.exp(-(t+mu)**2/(2*s*s)))
            else: d=math.sqrt(2/math.pi)*t*t/s**3*math.exp(-t*t/(2*s*s))
            g+=d*H*min(1.,sig2*t*t)
        tot+=w*F*g
    return tot-m*m
for sig2 in (0.1,0.25,0.5,1.0,2.5):
    m,b=f2(sig2)
    print('sig2=%.2f phi_1=%.5f f_2=%.5f'%(sig2,m,b),' '.join('rho=%.2f: cov/(rho^2 f2^2)=%.4f'%(r,cov(sig2,r)/(r*r*b*b)) for r in (0.1,0.3,0.6)))
