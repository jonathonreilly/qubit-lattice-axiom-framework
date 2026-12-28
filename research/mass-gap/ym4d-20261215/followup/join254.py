"""JC254 exact incidence and two-sign checks. Python 3 standard library."""
from fractions import Fraction as F
from itertools import product


def geometry(s):
    sites = list(product(range(s), repeat=3))

    def step(x, a):
        return x[:a]+((x[a]+1) % s,)+x[a+1:]

    def square(x, a, b):
        return {(x,a), (step(x,a),b), (step(x,b),a), (x,b)}

    seeds = {(x,0) for x in sites if x[0] != s-1}
    seeds.add(((s-1,0,0),0))
    seeds |= {(x,1) for x in sites if x[0] == 0 and x[1] != s-1}
    seeds.add(((0,s-1,0),1))
    seeds |= {(x,2) for x in sites if x[:2] == (0,0)}
    assert len(seeds) == s**3+2
    faces = [((0,y,z),1,2) for y in range(s-1) for z in range(s)]
    faces += [((0,s-1,z),1,2) for z in range(s-1)]
    faces += [(x,0,a) for x in sites if x[0] < s-1 for a in (1,2)]
    faces += [((s-1,y,0),0,1) for y in range(s-1)]
    faces += [((s-1,y,z),0,2) for y in range(s) for z in range(s-1)]
    assert len(faces) == len(set(faces))
    learned = seeds.copy()
    for f in faces:
        unknown = square(*f)-learned
        assert len(unknown) == 1
        learned |= unknown
    assert len(learned) == 3*s**3
    assert len(square((0,s-1,0),1,2)-(seeds-{((0,s-1,0),1)})) >= 2
    print("side, seeds, recovered", s, len(seeds), len(faces))


def signs():
    for r in (F(0), F(2,3), F(17,18), F(1)):
        for n in (3, 8):
            sep = joined = common = 0
            for x, y, u, v in product((-1,1), repeat=4):
                d = (x-u)**2
                a = ((x-y)**2+(u-v)**2)/2
                b = ((u-y)**2+(x-v)**2)/2
                assert a+b >= d/2 and b <= 2*a+2*d
                open_weight = (1+r**(n-1)*x*y)*(1+r**(n-1)*u*v)/16
                p = open_weight*(1+r*x*y)*(1+r*u*v)
                q = open_weight*(1+r*u*y)*(1+r*x*v)
                sep += p
                joined += q
                if x == y == u == v == 1:
                    assert p == q
                    common += p
            assert sep == (1+r**n)**2 and joined == 1+r**(2*n)
            assert common/sep >= F(1,64)
            assert (sep == joined) == (r == 0)
    print("seam inequalities, two closures and static support passed")


if __name__ == "__main__":
    for size in (3, 5, 8):
        geometry(size)
    signs()
