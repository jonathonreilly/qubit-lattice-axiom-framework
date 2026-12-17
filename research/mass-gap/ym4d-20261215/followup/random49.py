"""RD49. Small exact mixtures. These distributions have finite second moment."""
from fractions import Fraction as F
from itertools import permutations, combinations, product
from math import comb, factorial, prod
from collections import Counter


def mask(M,k):
    b = M//k
    counts = Counter()
    for order in permutations(range(M)):
        parts = [order[i*b:(i+1)*b] for i in range(k)]
        for draw in product(*parts):
            counts[tuple(sorted(draw))] += 1
    assert len(counts)==comb(M,k)
    assert set(counts.values()) == {factorial(M)*b**k//comb(M,k)}
    # Under a reference fair coin the density ratio is 0 or 2.
    total = F(0)
    for state in product((0,2), repeat=M):
        r = F(sum(prod(state[i] for i in A) for A in counts),len(counts))
        total += r*r
    total /= 2**M
    second = sum(F(comb(k,s)*comb(M-k,k-s)*2**s,comb(M,k))
                 for s in range(k+1))
    assert total==second<=F(b+1,b)**k<=2**k
    print(M,k,'mixture second',total,'block bound',F(b+1,b)**k,'fixed',2**k)


if __name__=='__main__':
    for M,k in [(4,1),(6,2),(7,3),(6,6)]:
        mask(M,k)
    p=1+F(1,8192)
    assert 64*3*p*(p-1)<F(1,12)
    assert 32*3*p*(p-1)<F(1,2)
    for b in [2,4,16,128]:
        assert 1+F(b-1,b)==2-F(1,b)
        print('block',b,'growing raw second',b,'average second',2-F(1,b))
