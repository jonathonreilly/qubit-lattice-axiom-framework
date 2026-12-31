"""RW305. Finite controls of the moment test and the square-root split."""
from fractions import Fraction as Q
from math import exp

assert Q(1,4) == Q(1,5)+Q(4,5)/16
assert Q(1,2) > Q(1,5)+Q(4,5)/4 == Q(2,5)
assert Q(1,12)-Q(5,36) == Q(-1,18)
# F=I/sqrt(2). Squared Hilbert-Schmidt norm after using FF* without a root.
assert 2*Q(1,2)**2 < 1 == 2*Q(1,2)
p, u = .21512987125, .45818586
def deficit(v):
    return 1+v**(-p)-2*(2/(1+v))**p
assert deficit(u) > deficit(u+.001) > 0
for m in (10,100,1000):
    # Ratio on the squared signal after a wait of m physical units.
    w, slow = m**-3, 1/m
    ratio = ((1-w)*exp(-2*(m+1))+w*exp(-2*(m+1)*slow))/(
             (1-w)*exp(-2*m)+w*exp(-2*m*slow))
    assert ratio > .8 and ratio > exp(-2)
print("RW305 controls passed", round(deficit(u), 6))
