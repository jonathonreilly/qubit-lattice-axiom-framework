"""Exact binary posterior control for the cut-exchange bound."""
from fractions import Fraction as Q
from itertools import product

for r in (Q(1),Q(5,3),Q(12)):
    t = (r-1)/(r+1)
    for n in range(1,8):
        total, correlation = Q(0),Q(0)
        for word in product((-1,1),repeat=n+1):
            w = Q(1,2)
            for x,y in zip(word,word[1:]):
                w *= (r if x==y else 1)/(1+r)
            total += w
            correlation += w*word[0]*word[-1]
        assert total==1 and correlation==t**n
        if r>1:
            assert correlation>t**(n+1)
        # An even observable retains its constant component at every length.
        assert total>t**n
print("Binary exchange contraction and failed extra-step and even-channel controls passed")

from math import pi, sin, tanh, log
for side in (6, 8):
    for axis in range(3):
        for parity in (0,1):
            used = set()
            for start in product(range(side),repeat=3):
                if start[axis] % 2 != parity:
                    continue
                target = list(start)
                target[axis] = (target[axis]+1)%side
                assert start not in used and tuple(target) not in used
                used.update((start,tuple(target)))
            assert len(used) == side**3
n = 4096
mean = sum(4*sin(pi*(i+.5)/n/2)*sin(pi*(i+.5)/n)**2 for i in range(n))/n
assert abs(mean-64/(15*pi)) < 1.e-12
assert abs(mean-2) > .5
for ds in ((.1,.2,1.9),(.03,1.8,2),(.5,.5,.5)):
    assert sum(log(tanh(z)) for z in ds) <= 3*log(tanh(sum(ds)/3))+1.e-14
print("Spatial matchings, Haar mean and concavity passed")
