# Exact checks for the limit N -> infinity in Theorem E (sympy, no numerics except the last line)
import sympy as sp
w=sp.symbols('w',positive=True); C,s=sp.cosh(w),sp.sinh(w)
# angular constant: (1/2pi^2) * ( - int_{S^3} Y0 log(sin chi) ) with sin^2 Y0 = -(9/4)s^2 + 8 s^4 - 6 s^6
psi=lambda k: sp.digamma(sp.Rational(2*k+1,2))-sp.digamma(k+1)
b=lambda k: sp.gamma(sp.Rational(2*k+1,2))/sp.gamma(k+1)*sp.sqrt(sp.pi)
I=lambda k: b(k)*psi(k)/2
mean=sp.simplify(-sp.Rational(9,4)*b(1)+8*b(2)-6*b(3)); logm=sp.simplify(sp.expand_func(-sp.Rational(9,4)*I(1)+8*I(2)-6*I(3)))
print("mean of Y0 over S^3:",mean,"   int sin^2 Y0 log sin =",sp.nsimplify(sp.simplify(logm)),"  so the change of regularisation is",sp.simplify(-(2/sp.pi)*logm))
# phi-integrals
T1=w**2*(w**2/4*(2*C**2-2*C+1)/s**5-sp.Rational(9,4)*C/s**3+sp.Rational(3,2)*w*(2*C**2+1)/s**4-w**2/2*C*(2*C**2+3)/s**5)
T2=-sp.Rational(1,4)*w**4*(s/w-1)*(2*C**2+1)/s**5
F=sp.Rational(3,4)*w**4/s**4+w**4/(2*s**2)-sp.Rational(3,4)*w**3*C/s**3
print("T1 - T2 - F' =",sp.simplify((T1-T2-sp.diff(F,w)).rewrite(sp.exp)), "  F(0+) =",sp.limit(F,w,0))
import mpmath as mp
P=lambda w,x: 1/(mp.cosh(w)-mp.cos(x))
for ww in (.3,1.,2.5):
    num=mp.quad(lambda x: P(ww,x)**2/4*(2*ww**2*mp.cosh(ww/2)**2*mp.sin(x/2)**2*P(ww,x)**2-4*(mp.mpf(3)/4-ww/2*mp.sinh(ww)*P(ww,x))**2),[-mp.pi,0,mp.pi])*2/mp.pi*ww**2
    print(ww,num,sp.N(T1.subs(w,ww)))
print("K_infinity =",mp.quad(lambda x: -mp.mpf(1)/4*x**4*(mp.sinh(x)/x-1)*(2*mp.cosh(x)**2+1)/mp.sinh(x)**5,[0,1,5,40]))
