"""Exact thin-margin checks for the patch constants (row 2186)."""
from fractions import Fraction as Fr
import sys
sys.path.insert(0, '.')
from price86 import bias, A86, B86
for z in (Fr(2104, 10000), Fr(21125, 100000)):
    p = bias(z); tw = p**2 + (1 - p)**2
    print(float(z), 'p^12/B^13', float(p**12/B86**13), 'twice^12/B^26', float(tw**12/B86**26), 'ok', p**12 <= B86**13, tw**12 <= B86**26)
loss = Fr(5274, 10000); rho = Fr(687, 1000)
print('(1/2)^12/loss^13', float(Fr(1, 2)**12/loss**13), 'loss/A', float(loss/A86), 'loss rho/A^2', float(loss*rho/A86**2),
      'loss^2 rho/(AB)^2', float(loss**2*rho/(A86*B86)**2), 'rho^3/A^2', float(rho**3/A86**2), 'rho/B', float(rho/B86))
