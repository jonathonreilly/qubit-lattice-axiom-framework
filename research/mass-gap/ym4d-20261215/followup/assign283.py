"""Finite tests for AS283. Exact fractions only. No Wilson samples."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import prod, factorial

def cycles(p):
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            j, length = i, 0
            while j not in seen:
                seen.add(j)
                j = p[j]
                length += 1
            yield length

def remove(p, labels):
    p = list(p)
    for i in labels:
        j = p.index(i)
        p[j], p[i] = p[i], i
    return tuple(p)

def weight(p, levels):
    return prod(sum(x**j for x in levels) for j in cycles(p))

def exact_counts(levels, n):
    z = sum(levels)
    top = max(levels)/z
    p = [x/z for x in levels]
    # Direct multiplication of geometric series in the spectral variables
    h = [Q(1)] + [Q(0)]*n
    for x in p:
        for j in range(1, n+1):
            h[j] += x*h[j-1]
    for r in range(2, n+1):
        dist = [Q(0)]*(r+1)
        preimage = {}
        for perm in permutations(range(r)):
            f = sum(i == j for i,j in enumerate(perm))
            dist[f] += weight(perm,p)
            deleted = remove(perm,(0,1))
            preimage[deleted] = preimage.get(deleted,0)+1
            assert weight(perm,levels) <= weight(deleted,levels)
        assert max(preimage.values()) <= r*r
        assert sum(dist) == factorial(r)*h[r]
        dist = [x/sum(dist) for x in dist]
        first = sum(i*x for i,x in enumerate(dist))
        second = sum(i*i*x for i,x in enumerate(dist))
        assert first == h[r-1]/h[r]
        assert 1/(top+(1-top)/r) <= first <= 1/top
        assert second-first**2 <= first
        zero = sum((-1)**j*h[r-j]/factorial(j) for j in range(r+1))/h[r]
        assert dist[0] == zero
        if len(p)>1:
            assert first > 1 and dist[0] < sum(
                Q((-1)**j,factorial(j)) for j in range(r+1))
    return first, dist[0]

def paths(ordered):
    # Positive definite, strictly positive, symmetric kernel with two
    # different block lengths. Enumerate hidden paths separately from (6).
    from sympy import Matrix, eye, kronecker_product, Rational as S
    t = Matrix([[7,2,1],[2,5,3],[1,3,6]] if ordered else
               [[6,2,2],[2,6,2],[2,2,6]])/10
    assert t.is_positive_definite and t*Matrix([1]*3) == Matrix([1]*3)
    lengths = (1,2,1)
    m = sum(lengths)
    z = (t**m).trace()
    for r in (2,3):
        tuples = list(product(range(3), repeat=r))
        signs = {p: (-1)**(r-len(list(cycles(p)))) for p in permutations(range(r))}
        out = [eye(3**r) for _ in range(3)]
        for b in lengths:
            a = kronecker_product(*([t**b]*r))
            d = a.zeros(*a.shape)
            e = d.copy()
            for p, sign in signs.items():
                order = [tuples.index(tuple(y[p[i]] for i in range(r))) for y in tuples]
                d += a[:, order]
                e += sign*a[:, order]
            d, e = d/factorial(r), e/factorial(r)
            out = [l*x for l,x in zip(out,(d,e,e.applyfunc(abs)))]
        unsigned, signed, absolute = [x.trace() for x in out]
        powers = [(t**(j*m)).trace() for j in range(r+1)]
        wd = {p:prod(powers[k] for k in cycles(p)) for p in signs}
        assert unsigned == sum(wd.values())/factorial(r)
        assert signed == sum(signs[p]*wd[p] for p in signs)/factorial(r)
        assert signed <= absolute <= unsigned
        if r == 2:
            assert 2*signed/z**2 == 1-powers[2]/z**2
            assert absolute < unsigned
            assert (signed == absolute) == ordered
            assert signed != (z**2-powers[2])  # missing normalization
        # A uniform assignment list gives the wrong no-fixed-point probability.
        nofix = lambda p: all(i!=v for i,v in enumerate(p))
        assert sum(wd[p] for p in wd if nofix(p))/sum(wd.values()) != S(
            sum(nofix(p) for p in wd),factorial(r))
    print("mixed-block factorization, sign and normalization passed")

if __name__ == "__main__":
    # The ordered example is totally positive of order two, so its
    # local signs telescope. The second kernel has a frustrated triangle.
    paths(True)
    paths(False)
    for levels in ([Q(1)], [Q(1),Q(1)], [Q(1),Q(1,20),Q(1,30)]):
        print("r=6 mean, no fixed labels", exact_counts(levels,6))
    assert Q(1)+Q(23,200)>Q(10,9)
    print("cycle, deletion and moment controls passed")

def coarse_test():
    # Group permutations along six consecutive blocks. With three fixed
    # even-time tuples the intermediate assignments can vary independently
    # but each two-block product stays prescribed on the consistency event.
    perms = list(permutations(range(3)))
    def compose(p, q):
        return tuple(q[i] for i in p)
    def total(ps):
        x = perms[0]
        for p in ps:
            x = compose(x,p)
        return x
    def inv(p):
        return tuple(p.index(i) for i in range(3))
    coarse = (perms[1],perms[2],perms[3])
    counts = {p:0 for p in perms}
    for a,b in product(perms,repeat=2):
        counts[compose(a,b)] += 1
    assert set(counts.values()) == {len(perms)}
    changed = False
    for split in product(perms,repeat=3):
        fine = [x for p,q in zip(split,coarse) for x in (p,compose(inv(p),q))]
        assert total(fine) == total(coarse)
        assert sorted(cycles(total(fine))) == sorted(cycles(total(fine[1:]+fine[:1])))
        fine[1] = perms[0]
        changed |= sorted(cycles(total(fine))) != sorted(cycles(total(coarse)))
    assert changed

if __name__ == "__main__":
    coarse_test()
    print("interval composition and anchor mutation passed")
