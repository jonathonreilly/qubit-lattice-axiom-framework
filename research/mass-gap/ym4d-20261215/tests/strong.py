"""Finite controls. The proof of the all-kappa inequality is analytic."""
import sympy as S
from math import comb, factorial
from fractions import Fraction as Q

k = S.Symbol("k")
# Uniform S^3 first-coordinate even moments are Catalan / 4^j.
z = sum(S.Rational(comb(2*j,j),(j+1)*4**j*factorial(2*j))*k**(2*j)
        for j in range(8))
r = S.series(S.diff(z,k)/z, k, 0, 13).removeO()
assert S.expand(r/k-(1-S.series(S.diff(z,k,2)/z,k,0,12).removeO())/3)==0
v=S.diff(r,k)
assert v.subs(k,0)==S.Rational(1,4)
assert S.expand(r/k-v).coeff(k,2)>0
assert S.expand(v-r/k).coeff(k,2)<0
for n in range(2,10):
    neighbors=set()
    site=(0,)*4
    def move(x,d,s):
        return tuple((a+s*(i==d))%n for i,a in enumerate(x))
    for d in [1,2,3]:
        for base in [site,move(site,d,-1)]:
            neighbors.update([(base,d),(move(base,0,1),d)])
        neighbors.update([(move(site,d,1),0),(move(site,d,-1),0)])
    assert (len(neighbors)==18)==(n>=3)
assert 18*Q(1,18)==1
print("Sphere moment coefficients, variance sign and link counts passed.")

# Differentiate the two quotient integrands before pairing x=c+t and x=c-t.
# g=s(t) denotes the sign of x-c, fixed away from zero during differentiation.
a0, a, t, x, cp, u, D = S.symbols("a0 a t x cp u D", real=True)
r = x - cp*(a-a0)
def term(g):
    num = S.exp(a*x)*g*S.sinh(u*r)
    den = S.exp(a*x)*S.cosh(u*r)
    derivative = S.diff(num,a)-D*S.diff(den,a)
    # Subtract c times numerator-minus-D-denominator (here recentered at c=0).
    # Remove the derivative of cosh via the crossing identity.
    integrand = derivative - D*cp*u*S.exp(a*x)*S.sinh(u*r)
    return S.simplify((integrand/S.exp(a*x)).subs({a:a0, x:g*t}))
bracket = t*S.sinh(u*t) - (D*t + u*cp)*S.cosh(u*t)
for sign in (-1, 1):
    assert S.simplify(term(sign) - sign*bracket) == 0
    assert S.simplify(term(sign) - sign*(bracket+2*u*cp*S.cosh(u*t))) != 0

def atan_sum(d, count):
    return sum(Q((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(count))

pi_lo,pi_hi=Q(31415926,10**7),Q(31415927,10**7)
assert pi_lo < 16*atan_sum(5,8)-4*atan_sum(239,9)
assert pi_hi > 16*atan_sum(5,9)-4*atan_sum(239,8)
def q_interval(beta):
    # The even terms have a common factor pi, kept outside the recurrence.
    moments = [Q(1,4),Q(1,3)]
    for j in range(8):
        moments.append(moments[j]*Q(j+1,j+4))
        assert beta**2/Q((j+1)*(j+2)) < Q(1,2)
    z=[m*beta**j/factorial(j) for j,m in enumerate(moments)]
    num,den=sum(z[1:8:2]),sum(z[0:8:2])
    return 18*num/(pi_hi*(den+2*z[8])),18*(num+2*z[9])/(pi_lo*den)

assert q_interval(Q(1310307,10**7))[1] < 1-Q(5,10**7)
assert q_interval(Q(1310308,10**7))[0] > 1+Q(2,10**7)
print("TV derivative and sign control passed. Rational threshold enclosure passed.")

# Enumerate oriented links in each incident plaquette in Z^4.
from collections import Counter
from itertools import product
for d in range(4):
    moves=Counter()
    for j in range(4):
        if j==d: continue
        for sign in [-1,1]:
            moves[d!=0, 2*sign*(j==0)] += 1
            for end in [0,1]:
                moves[j!=0, (2*end-1)*(d==0)+sign*(j==0)] += 1
    if not d:
        assert moves == {(False,0):6,(True,-1):6,(True,1):6}
    else:
        assert moves == {(True,0):12,(True,-2):1,(True,2):1,
                         (False,-1):2,(False,1):2}
h,z=S.symbols('h z')
expr=(1-6*h)*(1-(12+2*z)*h)-48*h*h*(1+z)/2
assert S.expand(expr-(1-18*h+48*h*h-(2*h+12*h*h)*z))==0
assert expr.subs({h:S.Rational(1,18),z:1})==0
print("Temporal walk counts and spectral crossing passed.")
