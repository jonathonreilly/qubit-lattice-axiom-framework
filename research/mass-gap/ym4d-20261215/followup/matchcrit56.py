"""Exact illustrative controls for the MA56 hostile reading. No Wilson law sampled."""
from fractions import Fraction as Q
# Take U=(a x^2+2c xz+b z^2)/2 and observe z. For f=exp(i(x+h z))
# all following scores divide out the nonzero conditional mean Pf.
# x+c z/a is conditionally centered Gaussian of variance 1/a.
# Tilted first two moments are i/a and 1/a-1/a^2.
a,b,c,h=Q(3,2),Q(9,4),Q(2,5),Q(5,7)
assert a*b>c*c
# P(f S_v)=i Pf for v the x unit vector.
# u is z, Wu=(h,0), so the second fiber derivative in MA56 should be
# -(h-c/a)Pf. Check both Hessian signs.
m2=1/a-1/a**2
pair=h*a*a*m2
conditional_covariance=c*a*m2
predicted=-(h-c/a)
actual=pair-a*h+c-conditional_covariance
assert actual==predicted
assert actual+2*a*h!=predicted and actual-2*c!=predicted
print("conditional derivative",actual)
# Color-invariant quadratic in a sum of independent standard vectors X+t Z.
# Conditional on Z, the centered value is t^2 (|Z|^2-3), so its norm ratio
# is t^2/(1+t^2). A linear color costs only a first power of t.
for j in [10,100,1000,10000]:
    t=Q(1,j)
    print(j,"color quadratic projection normalized by t^2",float(1/(1+t*t)))
    p=t*t
    # B is a static Bernoulli variable with P(B=1)=p. The centered
    # j(B-p) has no uniformly integrable square even though its Gram converges.
    assert j*j*p*(1-p)==1-p
    assert p*(j*(1-p))**2==(1-p)**2
    print(j,"unscaled variance, scaled Gram, scaled rare tail",float(p*(1-p)),float(1-p),float((1-p)**2))
    # j copies of a plaquette followed by a distinct leg. Derivative j at
    # identity forces 4*C*h >= j^2, violating every fixed C for large j.
    length=4*j+1
    assert length<=j*j
    print(j,"repeated-loop necessary C",float(Q(j*j,4*length)))
    survival=(1-p)**(5*j)
    assert 1-5*j*p<=survival<=1
    print(j,"reversible scaled Gram at delay 5",float((1-p)*survival))
