"""Finite exact controls for CR118. These cover neither continuum matching nor Wilson."""
from fractions import Fraction as F
from math import comb

# Spectral split for a persistent biased bit. Both eigenvectors are explicit.
p, lam = F(1,100), F(3,4)
b = p + (1-p)*lam
D_hi, D_lo = p, 1
assert b <= F(4,5)+D_hi and F(4,5)*D_hi <= b
assert b <= F(1,2)+D_lo and F(1,2)*D_lo <= b
assert b > F(1,2)+D_hi  # the low-threshold projection cannot omit the second mode

# Products of paired fair signs, repeated with equality probability 3/4.
# Test at the exact threshold r > 2^8 with 128 independent species.
def split(m, k):
    q = F(comb(m,k), 2**m)
    ell = F(3**k, 2**m)
    return q, q*ell, ell
m = 128
law = [split(m, k) for k in range(m+1)]
assert sum(q for q, _, _ in law) == sum(p0 for _,p0,_ in law) == 1
z = 2**8
P = sum(p0 for _,p0,r in law if r>z)
Q = sum(q for q,_,r in law if r>z)
assert P > F(9,10) and Q < F(1,z)
assert sum(p0 for _,p0,r in law if r**-1>z) < F(1,100)
print('CR118 finite projection and paired-sign likelihood controls passed')
