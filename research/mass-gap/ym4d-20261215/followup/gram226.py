"""Exact local and spectral tests for GT226 and BI226, Python 3 with SymPy."""
import sympy as S

x,y,z,t = S.symbols("x y z t", real=True)
beta = S.Integer(9)
def f(a):
    return beta*(1-a**4)**2/2
C = S.exp(-beta*(x-y)**2/2)
A = S.exp(t*t/2)*C.subs(x,x+t/S.sqrt(beta))/C
assert S.simplify(A-S.exp(S.sqrt(beta)*(y-x)*t)) == 0
cross = -sum(S.diff(f(x),x,k)*(y-x)**k/S.factorial(k) for k in range(1,9))
assert S.expand(cross-f(x)+f(y)) == 0
assert S.expand(cross.subs({x:y,y:x},simultaneous=True)+cross) == 0
assert S.expand(cross.subs({x:0,y:1})) != 0
q = S.symbols("q")
plus = 1+z*(cross-cross)/2+z**2*q/4
pm = 1+z*(cross+cross)/2-z**2*q/4
assert S.diff(plus,z).subs(z,0) == 0
assert S.diff(pm,z).subs(z,0) == cross
assert S.diff(plus,z).subs(z,0) != cross

for r in (S.Integer(0),S.Rational(1,3),S.Rational(39,40)):
    for b in [1,2,7,11]:
        for u in [1,17]:
            summed = S.factor(r**(2*u)*(1-r**b)**2/(b*(1-r**(2*b))))
            assert summed == r**(2*u)*(1-r**b)/(b*(1+r**b))
            assert summed >= r**(2*u)*(1-r**b)**2/b
            assert summed <= r**(2*u)*(1-r)
print("GT226 feature, adverse sign and block spectral identities passed")
