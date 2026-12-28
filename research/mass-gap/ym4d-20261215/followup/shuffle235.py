"""Exact small controls for SP235. Python 3 standard library."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod


def posterior(k):
    n = len(k)
    p = list(permutations(range(n)))
    w = [prod(k[i][s[i]] for i in range(n)) for s in p]
    z = sum(w)
    return [[sum(c for s,c in zip(p,w) if s[i] == j)/z
             for j in range(n)] for i in range(n)]


def experiment(n, r, t):
    signs = list(product((-1, 1), repeat=n))
    def obs(x, y, rho):
        k = [[1+rho*a*b for b in y] for a in x]
        return posterior(k)
    def norm(a):
        return sum((v-Q(1,n))**2 for row in a for v in row)
    h = later = drop = mean = Q(0)
    for x, y in product(signs, repeat=2):
        p = prod(1+r*a*b for a,b in zip(x,y))/4**n
        a = obs(x,y,r)
        h += p*norm(a)
        mean += p*(sum(a[i][i] for i in range(n))-1)
        for z in signs:
            q = p*prod(1+t*b*c for b,c in zip(y,z))/2**n
            c = obs(x,z,r*t)
            later += q*norm(c)
            drop += q*sum((a[i][j]-c[i][j])**2
                          for i in range(n) for j in range(n))
    assert h == mean and h-later == drop
    m = max(2,1/(1-r))
    assert h >= (n-1)**2*r*r/(n*(n-1+m))
    if n == 2:
        assert h == r*r/(1+r*r)
        assert later == (r*t)**2/(1+(r*t)**2)
    print('N, r, h, later ratio:', n,r,h,float(later/h))


def units():
    # Standard quaternion units, up to sign. The product index is XOR.
    same = [a for a in product(range(4), repeat=4)
            if a[0]^a[1]^a[2]^a[3] == 0]
    assert len(same) == 64
    assert 2*Q(len(same),4) == 32 and 2*Q(len(same),4**5) == Q(1,8)
    # Actual one-site periodic Wilson crossing on central triples,
    # exp(beta)=2. The temporal integration is constant on each pair.
    x = [(1,1,1),(1,-1,1),(-1,-1,-1)]
    y = [(1,1,-1),(1,1,1),(-1,-1,-1)]
    k = [[Q(2)**(sum(a*b for a,b in zip(v,w))-3) for w in y] for v in x]
    a = posterior(k)
    scaled = [[k[i][j]*(i+1)*(j+5) for j in range(3)] for i in range(3)]
    assert a == posterior(scaled)
    assert all(sum(row)==1 for row in a+list(zip(*a)))
    assert a != [[v/sum(row) for v in row] for row in k]
    # One common label vs two independent labelings.
    assert sum(a[i][i] for i in range(3)) != 1
    print('Central Wilson crossing, scaling and coordinate counts passed.')


if __name__ == '__main__':
    units()
    for n in [2,3]:
        for r in [Q(1,2),Q(9,10),Q(1,10**6)]:
            experiment(n,r,Q(4,5))
