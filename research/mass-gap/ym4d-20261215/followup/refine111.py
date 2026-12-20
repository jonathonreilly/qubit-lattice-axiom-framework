"""RL111 finite exponent and buffer checks. No Wilson data."""
from fractions import Fraction as Q
from math import exp, log
k=32
radius=Q(17,16)
beta=Q(25,4)
ward=2+radius-beta/2
annulus=2-radius+k*(1-radius)
assert max(ward,annulus)<0
assert 2+radius-6/2>0  # crude error would fail at beta=m^6
print("Ward power",ward,"annular power",annulus)
p=Q(2,5)
assert 4*(3+2*p)<16
assert (4+Q(30,128))*(3+2*p)>16
assert Q(1,8)-Q(15,128)==Q(1,128)
print("shifted comparison", (4+Q(30,128))*(3+2*p), "unshifted",4*(3+2*p))
assert max(beta,3+beta/4)<11*(1-p)<3+beta<17*(1-p)
print("annulus",max(beta,3+beta/4),"pressure",11*(1-p),"raw wall",3+beta,"larger side",17*(1-p))
for d in [1e-7,1e-12,1e-32,1e-128]:
    L=log(2/d)/4
    C=4/L
    E=(3+2*p)/C
    assert exp(-(4+30/128)*E)<d/2<exp(-4*E)
    assert exp(-4.25*3/C)>d
print("four fixed-delay threshold comparisons passed")
