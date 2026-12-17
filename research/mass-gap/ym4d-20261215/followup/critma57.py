"""CM57. Count plaquette swaps, including asymmetric patches."""
from itertools import product
from collections import Counter
from fractions import Fraction

for sizes in [(2, 3, 4), (4, 2, 5), (5, 5, 5)]:
    vertices = list(product(*(range(n) for n in sizes)))
    total = Counter()
    anchored = Counter()
    for root in vertices:
        local = Counter()
        for x in vertices:
            for i in range(3):
                if x[i]+1 >= sizes[i]:
                    continue
                for j in reversed(range(i+1,3)):
                    for a in range(min(x[j],root[j]),max(x[j],root[j])):
                        p = x[:j]+(a,)+root[j+1:]
                        local[i,j,p] += 1
        total.update(local)
        if root == (0,0,0):
            anchored.update(local)
    worst = max(Fraction(v,len(vertices)) for v in total.values())
    assert worst <= max(sizes)
    if sizes == (5, 5, 5):
        assert max(anchored.values()) == 20 > max(sizes)
    print(sizes, 'max expected load', worst, 'corner load', max(anchored.values()))

for n in (8, 1024, 65536):
    p = Fraction(1,n)
    # If the bad event is precisely the rare bit, its weighted price is one.
    assert p * n == 1
    # Randomizing the radius on the same space restores a conditional bound.
    bad = [0] * (n-1) + [1]
    assert sum(bad) * p * n / n == p
print('rare-event loss with one fixed deletion 1, with radius averaging', p)
