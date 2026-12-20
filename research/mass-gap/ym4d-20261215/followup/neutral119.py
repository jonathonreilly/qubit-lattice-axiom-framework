"""Exact controls for NZ119. Python 3, standard library."""
from fractions import Fraction as Q
from itertools import product

def dot(u, v):
    return sum(a*b for a, b in zip(u, v))

def distance(u, v):
    return sum((a-b)**2 for a, b in zip(u, v))

def projector(u, r):
    return [a*b/r if r else Q(0) for a, b in product(u, repeat=2)]

def projective():
    radii = [Q(0), Q(1, 2), Q(1), Q(3)]
    directions = [(Q(1), Q(0)), (Q(3, 5), Q(4, 5)), (Q(-1), Q(0)),
                  (Q(12, 13), Q(-5, 13))]
    rejects = False
    for r, s, a, b in product(radii, radii, directions, directions):
        u, v = [r*x for x in a], [s*x for x in b]
        lhs = distance(projector(u, r), projector(v, s)) + (r-s)**2
        assert 2*distance(u, v)-lhs == 2*r*s*(1-dot(a, b))**2
        rejects |= lhs > distance(u, v)
    assert rejects

def sectors():
    # A lazy six-cycle. The order-two seam translates by three.
    def apply(f):
        return [(2*f[j]+f[(j+1)%6]+f[(j-1)%6])/4 for j in range(6)]
    data = [(1, [1]*6), (Q(3,4), [2,1,-1,-2,-1,1]),
            (Q(3,4), [0,1,1,0,-1,-1]), (Q(1,4), [2,-1,-1,2,-1,-1]),
            (Q(1,4), [0,1,-1,0,1,-1]), (0, [1,-1]*3)]
    odd, even = [], []
    for j, (lam, arr) in enumerate(data):
        f = list(map(Q, arr))
        assert apply(f) == [lam*x for x in f]
        assert all(dot(f, v) == 0 for _, v in data[:j])
        sign = 1 if f[:3] == f[3:] else -1
        assert f[:3] == [sign*x for x in f[3:]]
        (odd if sign < 0 else even).append(lam)
    for t in range(1, 9):
        gap = 1-even[1]**t
        for k in (2, 3):
            assert 2*sum(1-x**t for x in odd[:k]) >= (k-1)*gap
    assert odd[1] > 1-(1-even[1])/2  # strengthened quarter fails
    # Three independent persistent signs, each its own seam.
    q = 1-Q(1, 64**2)
    levels = [q**sum(mask) for mask in product((0,1), repeat=3)]
    assert sum(x**64 for x in levels) > 7 and levels[0] == 1
    # Without the even half-shift a persistent sign can cancel the top.
    assert 1-q**32 < Q(1, 100)

def insertion():
    # Independent binary links with transition (1+z*x*y)/2.
    z, n = Q(1, 4), 4
    signs = (-1, 1)
    mask = (1 << n)-1
    for a, b in product(signs, repeat=2):
        weights = [(1+z*a*x)*(1+z*x*b) for x in signs]
        mean = sum(x*w for x, w in zip(signs, weights))/sum(weights)
        assert mean == z*(a+b)/(1+z*z*a*b)
    eps = (2*z/(1+z*z))**n
    # In the Walsh basis, the product of all links complements the label.
    for i in range(mask+1):
        j = mask ^ i
        assert z**i.bit_count()*z**j.bit_count() == z**n <= eps
        assert mask ^ j == i
    assert z**0 > eps  # a one-sided operator has norm one
    # Also test the exact two neighbors, against every endpoint pair.
    words = list(product(signs, repeat=n))
    def trans(a,b):
        val = Q(1)
        for x,y in zip(a,b):
            val *= (1+z*x*y)/2
        return val
    def phi(word):
        val = 1
        for x in word:
            val *= x
        return val
    probs = [[trans(x,y) for y in words] for x in words]
    for u,v in product(range(len(words)), repeat=2):
        joint = [x*y for x,y in zip(probs[u], probs[v])]
        numerator = sum(phi(w)*p for p,w in zip(joint, words))
        assert abs(numerator) <= eps*sum(joint)
        assert (abs(numerator) == eps*sum(joint)) == (u == v)

def localized_squares():
    for bits in product((-1,1),repeat=9):
        def pad(k):
            return Q(bits[k]) if 0<=k<len(bits) else Q(0)
        def avg(k,n):
            return sum(pad(k+j) for j in range(n))/n
        mass = Q(0)
        for n in (1,2,4):
            delta = sum((avg(k,n)-avg(k+n,n))**2 for k in range(-8,10))
            drop = sum(avg(k,n)**2-avg(k,2*n)**2 for k in range(-8,10))
            assert delta == 4*drop
            mass += sum((avg(k-n//2,n)-avg(k-n//2+n,n))**2 for k in range(5))
        assert mass <= 4*len(bits)

if __name__ == "__main__":
    localized_squares()
    projective()
    sectors()
    insertion()
    print("NZ119 projective bound, six-cycle charges local dyadic squares and binary loop insertion pass")
