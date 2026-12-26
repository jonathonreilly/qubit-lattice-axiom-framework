# kappa of single characters: 1 - chi_j/d_j = c2 phi^2/2 (1 - kappa phi^2/12 + ...), chi_j = sin(n phi)/sin(phi), n = 2j+1. Claim: kappa_j = (3 n^2 - 7)/5.
import sympy as sp
p,n=sp.symbols('p n',positive=True)
f=1-sp.sin(n*p)/(n*sp.sin(p)); s=sp.series(f,p,0,6).removeO(); a=sp.simplify(s.coeff(p,2)); b=sp.simplify(s.coeff(p,4))
k=sp.simplify(-b/a*12); print('c2/2 =',sp.factor(a),' kappa_j =',sp.factor(k),' n=2:',k.subs(n,2),' n=3:',k.subs(n,3))
r=sp.symbols('r'); print('mixed action: kappa(r) =',sp.simplify((1*1+ (sp.Rational(8,3)*r)*4)/(1+sp.Rational(8,3)*r)), [ (x,sp.simplify(((1+sp.Rational(32,3)*x)/(1+sp.Rational(8,3)*x)))) for x in (sp.Rational(-1,4),sp.Rational(-3,10),sp.Rational(-1,10))])
c=sp.cos(p); s=sp.series((1-c)+sp.Rational(4,3)*r*(1-c**2),p,0,6).removeO(); print(sp.factor(s.coeff(p,2)),sp.factor(s.coeff(p,4)))
