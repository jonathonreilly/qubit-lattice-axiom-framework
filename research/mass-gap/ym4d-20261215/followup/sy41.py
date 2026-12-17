"""SY41 author diagnostics, standard library only. No Wilson data."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, exp, log, log1p, sqrt

# One common field of M fair bits. Public draws with replacement and
# independent signs of conditional means half the selected bits.
# A Walsh product vanishes unless the chosen multiplicities are even.
def parity(M, m):
    ways = Counter({0: 1})
    result = F(1)
    for k in range(1, m + 1):
        new = Counter()
        for count, mass in ways.items():
            if count:
                new[count - 1] += count * mass
            new[count + 1] += (M - count) * mass
        ways = new
        assert sum(ways.values()) == M**k
        result += F(comb(m, k) * ways[0], (4*M)**k)
    return result

# Second derivation from two independent fields with one public list.
# i is the Hamming distance of the fields.
def replicas(M, m):
    return F(sum(comb(M, i) * (5*M - 2*i)**m for i in range(M+1)),
             2**M * (4*M)**m)

for M, m in [(16, 4), (64, 14), (256, 64), (1024, 180)]:
    Z = parity(M, m)
    assert Z == replicas(M, m)
    assert Z >= 1 + F(m*(m-1), 32*M)
    assert log(Z) <= m*m/(32*M)  # log(1+x) <= x, log cosh t <= t^2/2
    print("field M=%d m=%d  log collision=%.7g  per sign=%.7g" %
          (M, m, log(Z), log(Z)/m))

# The r=1 Walsh majorant can grow without bound. Its logarithm per
# sign still falls. Work in logs, retaining even tiny terms.
def logadd(x, y):
    return max(x, y) + log1p(exp(-abs(x-y)))

def logprice(M, m, r, C):
    logchoose = total = 0.
    for k in range(1, m+1):
        logchoose += log((m-k+1)/k)
        total = logadd(total, logchoose - k*log(4) + r*k/2*log(C*k/M))
    A = exp(1)*max(C,sqrt(C))*m/(4*sqrt(M))
    assert total <= .5*log(2)+A*A
    return total

for j in (4, 8, 16, 32):
    M, m = j**4, j**3
    one, two = [logprice(M, m, r, 4) for r in (1,2)]
    assert 0 < two < one
    print("one axis M=%d m=%d  log majorant=%.7g  per sign=%.7g" %
          (M, m, one, one/m))

# Joint pairs of coordinates lose the distinction between parity cosets.
grid = list(product((0,1), repeat=3))
pairs = list(combinations(range(3), 2))
def key(X):
    return tuple(tuple(sorted((p[i],p[j]) for p in X)) for i,j in pairs)
A, B = [[p for p in grid if sum(p)%2 == s] for s in [0,1]]
assert not set(A).intersection(B) and key(A) == key(B)
counts = Counter(key(X) for X in product(grid, repeat=4))
collision = F(sum(c*c for c in counts.values()), len(grid)**8)
assert collision >= F(1,len(counts)) >= F(1,comb(4+4-1,3)**3)
print("disjoint lists share pair histograms, exact match probability", collision)

# m=M^(5/2), three alphabets of size M^2, binomial upper bound
# on the number of histograms even at maximal order k=m.
for j in (10, 16, 24, 32):
    M, m = 2**j, 2**(5*j//2)
    b = M*M-1
    low = log(1.25) - 1.5*b/m*(1+log1p(m/b))
    print("joint pairs M=2^%d  log majorant/m >= %.7g" % (j, max(0.,low)))
assert low > .22

# Compare thresholds only on common power hypotheses. The two-cut
# inequality can be strict. Neither branch dominates for one cut.
signs = {1:set(), 2:set()}
for d, i, j, k in product([1,2], range(1,8), range(24), range(8)):
    sig, delta, theta = (F(x,8) for x in (i,j,k))
    eta = max(theta, delta-d*(1-sig))
    if eta >= 1:
        continue
    old, new = (3-d)*(1-eta), 1+d*(1-sig)-delta
    signs[d].add((new>old) - (new<old))
assert signs == {1:{-1,0,1}, 2:{0,1}}
print("edge difference signs for one and two cuts", sorted(signs[1]), sorted(signs[2]))
