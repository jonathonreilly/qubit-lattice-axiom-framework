"""Finite odd-slab variance and even-lag checks."""
from fractions import Fraction as Q
from itertools import product

for w,N,x in product((1,2,4,11),(2,5,10),(Q(0),Q(1,5),Q(7,8),Q(1))):
    y=x**w
    weighted=sum((1-Q(k,N))*y**(k-1) for k in range(1,N))
    # G0-Gw on a stationary unit mode telescopes to G0-GNw.
    assert 2*(1-y)-2*(1-y)**2*weighted == 2*(1-y**N)/N
    if y<1:
        assert (1-y)**2/(1-y)==1-y
    assert sum(x**(h-w)-x**h for h in range(w,w+N))<=w
    signs=[1]*N+[-1]*N
    for h in range(2*N):
        charge=sum(signs[j]*signs[j+h] for j in range(2*N-h))
        assert (2 if h else 1)*abs(charge)<=4*N
print("odd-slab telescoping identity and even-lag error passed")
