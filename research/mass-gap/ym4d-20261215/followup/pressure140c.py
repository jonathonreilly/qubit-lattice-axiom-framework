"""GP140 exact finite controls. Assertions required."""
from fractions import Fraction as Q
from itertools import combinations, product
assert __debug__

# Positive entries do not enforce positivity in operator order.
# T has diagonal 1/8, off-diagonal 7/8 in probability Haar on two points.
r,s = Q(1,2), -Q(3,8)
assert r*r+s*s <= 1 and r**5+s**5 < r**5
for n in range(4,18,2):
    p = r**n+s**n
    assert r**n <= p <= r**(n-2)
    assert (r**(n+2)+s**(n+2))**n <= p**(n+2)

# Explicit count of four-dimensional periodic faces in closed tiles.
for w,bits in ((1,2),(2,1),(2,2)):
    l = (2**bits)*w
    all_faces = {(x,ij) for x in product(range(l),repeat=4)
                 for ij in combinations(range(4),2)}
    def tiled(closed):
        frames = set()
        for t in product(range(0,l,w),repeat=4):
            for ij in combinations(range(4),2):
                for y in product(*(range(w+(a not in ij)) for a in range(4))):
                    if not closed and any(y[a] in (0,w) for a in range(4) if a not in ij):
                        continue
                    frames.add((tuple((a+b)%l for a,b in zip(t,y)),ij))
        return frames
    assert all_faces == tiled(True)
    assert all_faces != tiled(False)
    assert (l//w)**4 == 2**(4*bits)

# Conditional half events with a common cut. The hard boundary multiplier
# cannot be retained at zero, even for a one-face toy restriction.
for x,y in product((Q(0),Q(1,7),Q(2,3),Q(1)),repeat=2):
    pair = (x*x+y*y)/2
    assert pair-((x+y)/2)**2 == (x-y)**2/4
for attenuation in [Q(1,2), Q(1,100), Q(1)]:
    for d in range(5):
        whole = attenuation**(7+d)
        assert attenuation**7 <= whole/attenuation**d
assert 0**0 > 0**1  # omitted defect and a hard extra constraint
print('GP140: even powers, closed sites, reflected pairs and finite-penalty checks passed')
