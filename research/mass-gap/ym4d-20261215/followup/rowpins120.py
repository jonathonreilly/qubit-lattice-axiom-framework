"""RP120 finite guards for the power and layer-variance identities."""
from fractions import Fraction as Q
from itertools import product

for b in range(1,22):
    for n in range(31):
        r=Q(n,30)
        assert r**(2*(b//2)+1)*(1-r) <= (1-r**(2*b))/(2*b)

# Given the physical row, transports in different layers are independent.
def var(law):
    mean = sum(p*x for p,x in law)
    return sum(p*(x-mean)**2 for p,x in law)


b=4
for row in (1,2,5):
    marginals=[]
    for i in range(b):
        p=Q(row+i, row+i+3)
        marginals.append([(p, i+row),(1-p,-row)])
    law=[]
    for state in product(*marginals):
        weight=Q(1)
        for p,x in state:
            weight*=p
        law.append((weight,Q(sum(x for p,x in state),b)))
    assert var(law)==sum(map(var,marginals))/b**2

# Sharing one fair sign among layers would invalidate the identity.
common=[(Q(1,2),-1),(Q(1,2),1)]
assert var(common)>var(common)/b
print("RP120 powers, independent layer residual and shared-sign failure pass")
