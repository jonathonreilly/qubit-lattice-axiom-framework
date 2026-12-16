"""Finite algebra checks for physical16. No seed or field estimate is tested."""
from itertools import product
from fractions import Fraction as Q
from collections import deque

for length in range(8, 66, 2):
    h = length // 2
    for a,b in product(range(-5, 6), repeat=2):
        # (h,-h), (L,L) generate the same lattice as (h,-h),(0,2L).
        t, x = h*a + length*b, -h*a + length*b
        assert t % h == 0 and (x+t) % (2*length) == 0
        assert ((a+2*b)*h, -(a+2*b)*h+2*length*b) == (t,x)
    assert (h+h, -h+h) == (length,0)  # shifted second gluing
    for b in range(length//8+1):
        assert Q(length-2*b,4) + Q(3,4)*Q(length-2*b,3) == h-b
        assert Q(length-2*b,3) >= Q(length,4)
        assert Q(length-2*b,2) + Q(3*length,2) == 2*length-b

def move(g, i):
    z = list(g)
    if i == 0:
        z[0] *= -1
    else:
        z[0], z[i] = z[i], z[0]
    return tuple(z)

start = (1,2,3,4)
d = {start: 0}
queue = deque([start])
while queue:
    g = queue.popleft()
    for i in range(4):
        y = move(g,i)
        assert move(y,i) == g
        if y not in d:
            d[y] = d[g]+1
            queue.append(y)
assert len(d) == 24*16
for x in [Q(j,10) for j in range(10)]:
    for w in range(2,12,2):
        # Odd subsequence costs at most the full odd geometric series.
        assert x**(3*w)/(1-x**(4*w)) <= 1/(1-x**w)
print("periods, trace exponents, odd subsums pass")
print("signed permutations", len(d), "maximum shortest length", max(d.values()))
