"""Exact binary product check for PO209b (2). Run with Python 3."""
from fractions import Fraction as Q
from math import prod

# Each sign x_i has an independent noisy observation z_i, E[x_i|z_i]=rho_i z_i.
rho = [Q(9,10),Q(4,5),Q(9,10),Q(-9,10),Q(1,3)]
floor = 1-max(map(abs,rho))
indices = range(len(rho))
masks = range(1<<len(rho))
def weight(mask, center=False):
    return prod((1-rho[i]**2 if center else rho[i]**2)
                for i in indices if mask & (1<<i))
# For a Walsh character S, conditional ANOVA T keeps x_i-rho_i z_i on T
# and averages to rho_i z_i on S\T. Distinct S are orthogonal on integration.
for bad in masks:
    for support in masks:
        lhs = floor if support and not support & ~bad else 0
        rhs = sum(weight(t,True)*weight(support ^ t) for t in masks
                  if t and not t & ~(bad & support))
        assert rhs == weight(support & ~bad)*(1-weight(support & bad))
        assert lhs <= rhs
assert weight(13,True)<floor
print("PO209b: all 1024 support pairs pass, diagonal-only lower fails")
