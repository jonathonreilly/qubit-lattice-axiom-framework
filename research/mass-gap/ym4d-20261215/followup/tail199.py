"""Finite checks for TL199. No Wilson data or estimated constants."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb, exp, log

# Exact two-point coefficients and a planted larger noise parameter.
for d in [2, 3, 5, 13, 36, 101]:
    for k in range(d+1):
        assert comb(2*d, 2*k) <= comb(d, k)*(2*d-1)**k
    x = F(1, 100*d)
    def moment(rho2):
        return sum(comb(2*d, 2*k)*(rho2*x*x)**k for k in range(d+1))
    assert moment(F(1, 2*d-1)) <= (1+x*x)**d
    assert moment(F(1, 2*d-2)) > (1+x*x)**d

# Even when d is far beyond the number of signs, only w/z enters.
for k in [6, 11, 17]:
    c = exp(-k*k)
    theta = 1/(2*k)
    for d in [2, 10**6, 10**100]:
        w = c**0.5/d
        z = w**(1-theta)*(2*d-1)**(-theta)
        assert w/z <= (2*c**0.5)**theta*(1+1e-12)
        assert z <= 2*c**((1-theta)/2)/d
        # Losing the d in the log-probability price breaks uniformity.
        assert (c/d)/w <= 1.00001*c**0.5
        if d == 10**100:
            assert c/w > 1

# Local change of reference and both sides of the truncated moment.
getcontext().prec = 360
one = D(1)
def law(a, b):
    return (a, b, one-a-b)

def divergences(P, ref):
    r = [(p/g).ln() for p, g in zip(P, ref)]
    return (sum(p*z for p, z in zip(P, r)),
            sum(p*p/g for p, g in zip(P, ref)).ln(), r)

for V in (D(64), D(256), D(1024)):
    for t in (V/4, V/2):
        P = law((-t).exp(), (-10*V).exp())
        actual = law((-V).exp(), (-19*V).exp())
        other = law((-V*D('1.2')).exp(), (-20*V).exp())
        b, _, _ = divergences(P, other)
        _, a, _ = divergences(P, actual)
        # The small KL alone does not bound order two uniformly.
        assert a <= V and (t != V/4 or a > V/3)
        B = max(b, (-V).exp())
        lam = (V/B).ln()
        om = min(one/2, B/2)
        ref = [(one-om)*x + om*y for x, y in zip(other, actual)]
        kl, renyi2, R = divergences(P, ref)
        A = D(4)
        assert kl <= 2*B and renyi2 <= a+(one/om).ln() <= A*V
        assert min(R) < 0 < 2*A*V < max(R)
        rplus = sum(p*max(z, D(0)) for p, z in zip(P, R))
        assert rplus <= 3*V*(-lam/2).exp()
        d = 1+int((8*A*V/lam).to_integral_value(rounding="ROUND_CEILING"))
        eta = one/(d-1)
        assert eta <= one/4 and d*lam <= (8*A+4)*V
        terms = [p*(eta*z).exp() for p, z in zip(P, R)]
        tail = sum(u for u, z in zip(terms, R) if z > 2*A*V)
        assert 0 < tail <= (-A*V/2).exp()
        assert sum(terms)-tail <= 1+eta*(lam/4).exp()*rplus
        assert sum(terms).ln()/eta <= 3*V*(-lam/4).exp()+(-A*V/2).exp()/eta
print("TL199 even moments, vanishing parameter and likelihood truncation passed")
