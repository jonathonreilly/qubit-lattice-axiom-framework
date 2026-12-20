"""Finite entropy identities for RT102. Exact arithmetic in bits."""
from fractions import Fraction as Q
from itertools import product


def rank(vectors):
    spans = {0}
    for v in vectors:
        spans |= {x ^ v for x in spans}
    return len(spans).bit_length() - 1


def average(rows, q, fn):
    n = len(rows)
    return sum(q**sum(mask)*(1-q)**(n-sum(mask))*fn(
        [r for r, seen in zip(rows, mask) if seen])
        for mask in product((0, 1), repeat=n))


def cost(rows, q, W):
    return average(rows, q, lambda S: rank(S+W)-rank(S))


def gain_at(rows, t, W):
    # Sum information of each next reading, excluding its own flag.
    def gain(e, S):
        return rank(S+[e])-rank(S)-rank(S+W+[e])+rank(S+W)
    return sum(average(rows[:i]+rows[i+1:], t, lambda S: gain(e,S))
               for i,e in enumerate(rows))


def restore_direct(rows, q, r, W):
    # Each coordinate is old, restored, or never disclosed.
    total = Q(0)
    for flags in product((0,1,2), repeat=len(rows)):
        old = [x for x,v in zip(rows, flags) if v==0]
        end = [x for x,v in zip(rows, flags) if v!=2]
        mass = q**flags.count(0)*(r-q)**flags.count(1)*(1-r)**flags.count(2)
        total += mass*(rank(old+W)-rank(old)-rank(end+W)+rank(end))
    return total


for rows,W in [([1,2,3,4],[1,6]), ([1,1,1,1],[1]), ([1,2,4,8],[15])]:
    q,r = Q(1,5),Q(4,5)
    # Simpson integrates the degree-three polynomial exactly.
    price = (r-q)*(gain_at(rows,q,W)+4*gain_at(rows,(r+q)/2,W)
                   +gain_at(rows,r,W))/6
    direct = restore_direct(rows,q,r,W)
    assert price == direct == cost(rows,q,W)-cost(rows,r,W)
    assert 0 < price <= len(rows)*(r-q)
    assert price != (r-q)*gain_at(rows,1,W)
    print("Restoration gain", rows, W, direct)

for side in [2,3,4]:
    size = side**3
    # One common fair bit and one independent bit per site.
    # Each bit is copied at every time. A cap repeats the same bit array.
    q = Q(1,3)
    assert cost([1]*size if size<=8 else [1]*8,q,[1])==(1-q)**min(8,size)
    shared = (1-q)**size
    independent = size*(1-q)
    assert shared < 1 < independent
    assert rank([1]*size)==1
    # For the independent array the cap is the identity on all bits.
    # Each revealed row increases the rank by one, all remaining
    # degrees can be read on the cap.
    assert independent+size*q == size
    print("Conditional cap gains", side, shared, independent)

# Piecewise constant decreasing profiles, including plateaus.
a = (6, 6, 5, 5, 3, 2)
b = (5, 3, 3, 2, 2, 0)
n = len(a)
direct = sum(Q((1 if i==j else 2)*max(a[j]-b[i],0), 2*n*n)
             for i in range(n) for j in range(i,n))
layers = sum(Q((sum(x>y for x in a)-sum(x>y for x in b))**2,2*n*n)
             for y in range(max(a)))
assert direct == layers >= Q((sum(a)-sum(b))**2,2*n*n*max(a))
assert direct != sum(Q(max(a[j]-b[i],0),n*n)
                     for i in range(n) for j in range(i+1,n))
print("Triangle and layer integrals",direct)
