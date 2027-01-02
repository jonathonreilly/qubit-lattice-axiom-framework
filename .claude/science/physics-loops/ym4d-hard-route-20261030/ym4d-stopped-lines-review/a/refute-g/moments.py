# zeroth and logarithmic moment of 2z(g^2-m), g=2J1(z)/z, m=zK1(z), from the Mellin transforms (closed Gamma formulas),
# and the a/c numbers E[b log b] for the three free angular laws  x = energy fraction, b=(1-x)/x, law 2x P dx
from math import gamma, log
def Mm(e): return 2*(2**(e+1)*gamma((e+4)/2)*gamma((e+2)/2))            # int 2 z^(1+e) z K1 dz
def Mg(e):                                                              # int 2 z^(1+e) 4 J1^2/z^2 dz, 0-neighbourhood
    lam=1-e; return 8*gamma(lam)*gamma(1+(1-lam)/2)/(2**lam*gamma((1+lam)/2)**2*gamma(1+(1+lam)/2))
for e in (0.0,): print("zeroth moments", Mm(e), Mg(e))
h=1e-4
print("log moments  ", (Mm(h)-Mm(-h))/(2*h), (Mg(h)-Mg(-h))/(2*h))
print("second log moments: difference", (Mg(h)-2*Mg(0)+Mg(-h))/h**2-(Mm(h)-2*Mm(0)+Mm(-h))/h**2)
# homogeneous laws: P(xi) even quartic, x=(1+xi)/2; scalar 30 x^2(1-x)^2, Dirac 5 x(1-x)(1-2x(1-x))*?, vector x^4+(1-x)^4 type
def law(P,n=200000):
    s0=s1=s2=0
    for i in range(n):
        x=(i+.5)/n; w=2*x*P(x)/n; b=(1-x)/x; s0+=w; s1+=w*b; s2+=w*b*log(b)
    return s0,s1/s0,s2/s0
print("scalar", law(lambda x:30*x*x*(1-x)**2), 1/3)
print("Dirac ", law(lambda x:10*x*(1-x)*(x*x+(1-x)**2)), 11/18)
print("vector", law(lambda x:2.5*(x**4+(1-x)**4)), 31/18)
