"""Exact exponent checks for the stronger two-Ward frequency budget."""
from fractions import Fraction as F
r=F(2,3); d=F(1,9)
# Both residual pieces and second error are same power at this dyadic radius.
assert -r==r/2-1==2*r-2==-F(2,3)
# The frequency average balances the local moment error with the quadratic Gaussian modulus.
assert -F(2,3)+4*d==-2*d==-F(2,9)
assert 4*d+(4-8)*(r-d)<-2*d
assert -4*r<-2*d
for eta,b in [(F(1,12),F(1,5)),(F(1,10),F(1,6)),(F(0),F(1,4))]:
    assert eta<F(1,9) and b<F(1,3)-eta
    assert 2*eta-F(2,9)<0 and 2*eta+2*b-F(2,3)<0
print('Two-Ward residual, cutoff, Gaussian modulus and shrinking-window exponent budgets match.')
