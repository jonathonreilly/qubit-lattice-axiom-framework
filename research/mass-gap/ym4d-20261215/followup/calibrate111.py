"""Finite controls for CQ111. No Wilson sampling or continuum verification."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import exp, log, sin, pi

# Haar in the SU(2) class angle. The normalized negative hemisphere is half.
def haar(t):
    return (t - sin(2*t)/2)/pi
assert abs(haar(pi)-haar(pi/2)-.5) < 1e-14
# At beta=log(m)/4, worst conditional private-edge gate.
for m in (64, 128, 256, 512):
    n = (m//4)**4
    assert n * log(1-.5*m**(-3)) <= -n*.5*m**(-3)
print("gate hemisphere and separated-edge upper verified")

for k in (9, 16, 24, 40):
    delta = 10**(-k)
    eps = min(2**(-20), delta/100)/2
    assert delta-(2+delta)*eps > delta/2
    assert exp(-15*log(2)-1)*(1-exp(-1)) > 2**(-20)
    L = log(2/delta)/4
    C = 4/L
    assert exp(-4*5/C) < delta/2 < delta < exp(-4.25*3/C)
    # A static direction has zero response, as does an infinite energy mode.
    assert all(u-u*u == 0 for u in [0,1])
    assert exp(-4*3/C)-exp(-8*3/C)>delta
print("phase-ball margin and four witness windows verified")

count=0
for tail in combinations_with_replacement(range(9),5):
    x=[Q(1)]+[Q(i,8) for i in reversed(tail)]
    T=sum(x)
    y,z=x[1:3]
    purity=sum(u*u for u in x)/(T*T)
    tau=sum(x[2:])
    e=max(Q(0), Q(1,2)-purity)
    assert tau*tau+2*(1+y-z)*tau <= (1-y)**2+2*e*T*T
    for threshold in [Q(1,4), Q(1,2), Q(3,4)]:
        ranks=sum(u>=threshold for u in x)
        assert ranks <= 2+tau/threshold
    count+=1
print("spectral tails and three band counts on",count,"exact lists")
for S in [16,64,256,1024]:
    x=exp(-log(S)/S**2)
    assert (1+x*x)/(1+x)**2 >= .5
    assert exp(-1/S)>.9
print("slow doublet passes purity alone and defeats long isolation")
