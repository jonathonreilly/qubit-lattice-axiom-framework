"""PF54, PX54. Finite algebra and uncertified quadratures."""
from fractions import Fraction as Q
from math import sqrt, pi, sin, cos, exp, fsum

c = 6 - sqrt(26)
kappa = 5 / sqrt(26)
worst = worst2 = bad = -10
for i in range(501):
    G = i/100
    v = min(G,1)
    k = v if G<=3 else G/sqrt(1+G*G)
    lo, hi = 10, -10
    for j in range(1001):
        t = (j-500)/500
        r = sqrt(max(0,1+G*G+2*G*t))
        d = 1+G-r
        worst = max(worst, k*(1-t)/2-d,d-c+k*t-k*t*t/4)
        bad = max(bad, d-c+k*t)  # omit the quadratic correction
        lo = min(lo,r-kappa*v*t+kappa*((v*t)**2+1-v*v)/4)
        hi = max(hi,r-2*kappa*v*t/3)
    worst2 = max(worst2,hi-lo-c+2*kappa/3)
assert worst < 1e-12 and worst2 < 1e-12 and bad > 0.05
print("PF54 (3) and (6), worst excess below 1e-12. Omitting quadratic fails by more than .05")
a = Q(94,100)/6-Q(13,100)/Q(39,10)-1/Q(39,10)**2
assert a>Q(1,20) and Q(1,20)**2/12>Q(1,10000)
assert Q(1,20)**2/12<Q(1,1000)  # advertised rounding alone cannot buy .001
assert Q(4994,1000)*Q(1,10)**2 > 16-Q(3994,1000)**2
assert (1-Q(19+13,100)**2)>Q(94,100)**2
print("PX54 projected gradient lower check",a,"gain from .05",Q(1,20)**2/12)
# Aligned sign example. Z(s) = 2 I_1(s)/s by positive series.
def Z(t):
    term = out = 1.
    for i in range(1,2000):
        term *= (t*t/4)/(i*(i+1))
        out += term
        if term < out*1.e-17:
            return out
    raise ArithmeticError
def belt(b,n):
    def f(v):
        return exp(b*(4*v-16))*Z(b*sqrt(26+10*v))**2
    theta = [(i+.5)*pi/n for i in range(n)]
    full = 2*fsum(sin(t)**2*f(cos(t)) for t in theta)/n
    v = [(2*(i+.5)/n-1)/b for i in range(n)]
    energy = 4*b*fsum((1-t*t)**1.5*f(t) for t in v)/(pi*n*full)
    return energy*exp((16-2*sqrt(26))*b)/b**2.5
for b in (8,16,32):
    x,y = belt(b,512),belt(b,2048)
    assert abs(x-y)<.05
    print("beta, scaled belt energy, grid change", b, round(y,4),round(abs(x-y),4))
