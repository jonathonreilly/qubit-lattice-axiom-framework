"""SP203. Geometric and algebraic diagnostics. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product
from math import prod

# Forward, backward, diagonal and time margins with nonzero word width.
for d in (2**21, 2**21+73, 10**7):
    b, w = 3, 10
    lag = d//4
    assert -2*d < -lag and -d+2*b < -lag
    for j in range(3):
        c = lag//4
        for x, t in product((-w, 0), (0, w)):
            assert x-t < c < d-2*b-w
            assert x+2*lag+t > c
            assert x-c < -(lag//16)
        # The opposite plane orientation can put the reflected copy
        # on the same side as the centered front.
        assert -2*lag < c
        lag //= 16
    assert lag > 2*w

for a in ((2,3,4), (-3,4,2), (0,2,1)):
    mu = (F(1,3), F(-1,5), F(1,2))
    assert prod(a)-prod(mu) == sum(prod(mu[:i])*(v-mu[i])*prod(a[i+1:]) for i,v in enumerate(a))
exponent = F(1)
power = F(0)
for _ in range(3):
    exponent /= 4
    power = 1+power/4
assert (power, exponent) == (F(21,16), F(1,64))
assert (1+power/2, exponent/2) == (F(53,32), F(1,128))
# Haar at a shared vertex must be integrated once, illustrated by center signs.
assert sum(a*a for a in [-1,1])/2 == 1
assert sum(a*b for a,b in product([-1,1],repeat=2))/4 == 0
def fresh(words):
    seen = set()
    out = []
    for w in words:
        out.append(sum(w.count(i)==1 and i not in seen for i in w))
        seen.update(w)
    return out
assert fresh([[0,1,2],[1,2,3]]) == [3,1]
assert fresh([[0,1,2],[2,1,0]]) == [3,0]
print("SP203 margins, telescoping, powers, shared vertex and overlap order passed")
