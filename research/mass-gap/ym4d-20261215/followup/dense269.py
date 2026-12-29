"""DE269. Exact two-sided conditional split for a biased reversible bit."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict

p, r = F(1,7), F(4,5)
pi = (1-p,p)
bits = (0,1)
def step(i,j,t=1):
    return r**t * (i==j) + (1-r**t)*pi[j]

def rows(i,j):
    return [step(i,x)*step(x,j)/step(i,j,2) for x in bits]

def mass(i,j):
    # Reference on the entire alphabet is fair, so half the infimum is min.
    return min(rows(i,j))

def split(i,j,x,b):
    return mass(i,j)/2 if b else rows(i,j)[x] - mass(i,j)/2

def emission(j):
    out = defaultdict(F)
    for i,x,b in product(bits, repeat=3):
        k = -1 if b else x
        out[k,x] += step(j,i,2)*split(i,j,x,b)
    assert sum(out.values()) == 1
    assert out[-1,0] == out[-1,1]
    return out

for i,j in product(bits,repeat=2):
    assert sum(rows(i,j)) == 1
    assert all(sum(split(i,j,x,b) for b in bits) == rows(i,j)[x] for x in bits)
    assert split(i,j,0,1) == split(i,j,1,1) > 0
# An independent coin no longer screens the erased value from the pins.
assert rows(0,0)[1] != rows(1,1)[1]
chan = [emission(j) for j in bits]
assert chan[0][-1,0] != chan[1][-1,0]  # the mask itself conveys information
avg = defaultdict(F)
for j in bits:
    for (k,x),a in chan[j].items():
        avg[k] += pi[j]*a
assert avg[-1]/(4*p*(1-p)) <= 1-r*r
for d in (3,4,9,22):
    joint = defaultdict(F)
    for i,j in product(bits,repeat=2):
        for (k,x),a in chan[i].items():
            for (l,y),b in chan[j].items():
                joint[k,l] += pi[i]*step(i,j,d-2)*a*b
    assert sum(joint.values()) == 1
    for x,y in product(bits,repeat=2):
        def fill(k,i):
            return F(1,2) if k == -1 else int(k==i)
        assert sum(a*fill(k,x)*fill(l,y) for (k,l),a in joint.items()) == pi[x]*step(x,y,d)
    heat = sum(a*a/(avg[k]*avg[l]) for (k,l),a in joint.items())
    assert 1+r**(2*d) < heat < 1+r**(2*d-4)
    print(d, float(1+r**(2*d)), float(heat), float(1+r**(2*d-4)))
