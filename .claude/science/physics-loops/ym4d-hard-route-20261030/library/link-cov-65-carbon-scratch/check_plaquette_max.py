import sympy as sp

c, s, lam = sp.symbols('c s lam', real=True)
P = lam**4 - 4*c*lam**3 - 6*s**2*lam**2 + 4*c*s**2*lam + s**4
# Eliminate c, s using c = (1-t^2)/(1+t^2), s = 2t/(1+t^2) or resultant with dP/dalpha
t = sp.Symbol('t', real=True)
Pt = sp.together(P.subs({c: (1 - t**2)/(1 + t**2), s: 2*t/(1 + t**2)}))
num_Pt = sp.expand(sp.numer(Pt))
disc_t = sp.factor(sp.discriminant(num_Pt, t))
print("Numerator of P(lam, t):", sp.factor(num_Pt))
print("Discriminant wrt t:", disc_t)
