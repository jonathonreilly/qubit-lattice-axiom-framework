"""PR49. Integer checks on a cyclic sign transfer and the two-position fibers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod


def circle(n):
    # One-step ratio 1/2 on each bit, stationary product of fair signs.
    def shift(a, h):
        return ((a << h) & (2**n - 1)) | (a >> (n-h))

    def signs(a):
        return tuple(1 - 2*((a >> i) & 1) for i in range(n))

    def mark(a):
        t = signs(a) * 2
        return [t[i]-2*t[i+1]+t[i+2] for i in range(n)]  # times 4

    marks = [mark(a) for a in range(2**n)]
    assert all(sum(g) == 0 for g in marks)
    # Direct sum over one field pair. At each shift take a power inside
    # the field expectation. Independent replicated fields give a power
    # of the first moment instead.
    nodes = range(n)
    nums = {r:[0]*n for r in (1,2,4)}
    total = 0
    for a, ga in enumerate(marks):
        for b, gb in enumerate(marks):
            w = 3**(n-(a^b).bit_count())
            total += w
            for z in nodes:
                c = sum(ga[i]*gb[(i+z)%n] for i in nodes)
                for r in nums:
                    nums[r][z] += w*c**r
    assert total == 8**n
    moments = {r:[F(x,total*(16*n)**r) for x in nums[r]] for r in nums}
    assert sum(moments[1]) == 0
    for r in (2,4):
        # Separate computation in the Walsh basis. Each monomial is indexed
        # by its support, multiplication by symmetric difference.
        diag, later, separated = 0, 0, 0
        for X in combinations_with_replacement(nodes, r):
            count = factorial(r)//prod(factorial(k) for k in Counter(X).values())
            v = {0:1}
            for x in X:
                new = Counter()
                for support,c in v.items():
                    for t,b in enumerate((1,-2,1)):
                        new[support ^ (1 << ((x+t)%n))] += c*b
                v = new
            for a,ca in v.items():
                q = count * ca * sum(v.get(shift(a,z),0) for z in nodes)
                diag += q
                val = q * 2**(n-a.bit_count())
                later += val
                if len(set(X)) == r:
                    separated += val
        scale = (16*n)**r*n
        norm = F(diag,scale)
        s = F(later,scale*2**n)
        good = F(separated,scale*2**n)
        assert 0 < good <= s <= norm
        assert s == sum(moments[r])/n
        assert all(moments[r][z] >= moments[1][z]**r for z in nodes)
        iid = sum(x**r for x in moments[1])/n
        assert 0 < iid < s
        print('ring', n, 'r',r, 'projected norm', norm, 'return',s,
              'distinct part',good,'independent fields',iid)


def fibers(n):
    def dist(a):
        return min(a % n, -a % n)
    forms = (lambda d,z:d, lambda d,z:z, lambda d,z:z+d, lambda d,z:z-d)
    for d,z in product(range(n), repeat=2):
        u = (0,d,z,d+z)
        nearest = [min(dist(a-b) for j,b in enumerate(u) if j!=i) for i,a in enumerate(u)]
        A = min(dist(d),dist(z),dist(z+d))
        B = min(dist(d),dist(z),dist(z-d))
        assert nearest == [A,B,B,A]
    sizes = []
    for i,j in product((0,1,2),(0,1,3)):
        if i == j:
            continue
        freq = Counter((forms[i](d,z)%n, forms[j](d,z)%n)
                       for d,z in product(range(n),repeat=2))
        assert set(freq.values()) == {2 if (i,j)==(2,3) and n%2==0 else 1}
        sizes.append(max(freq.values()))
    print('side', n, 'seven mixed fiber maxima', sizes)


if __name__ == '__main__':
    circle(7)
    circle(8)
    for side in (7,8,18,31,64,96):
        fibers(side)
