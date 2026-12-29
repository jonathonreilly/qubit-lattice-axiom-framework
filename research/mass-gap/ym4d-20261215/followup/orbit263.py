"""OR263. Exact rational drift bound, Fourier counts and negative controls."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, isqrt


def log_lower(y):
    assert 1 <= y <= 2
    z = (y-1)/(y+1)
    return 2*sum(z**j/j for j in range(1, 12, 2))


@lru_cache(None)
def cost(x, d):
    """Lower bound x log(d/x) on the small-mass interval."""
    if not x:
        return F(0)
    y, k = d/x, 0
    while y >= 2:
        k += 1
        y /= 2
    return x*(log_lower(y)+k*log_lower(F(2)))


def certificate():
    g, f = F(7, 25), F(23, 100)
    h = F(1, 4000)
    worst = F(-1)
    rows = 0
    for i in range(701):
        for j in range(max(0, 78-i), 701-i):
            e, o = i*h, j*h
            E, O = e+h, o+h
            t, u = e+o, min(700*h, E+O)
            v = E*E+O*O/6
            sl = max(0, -f+11*e-3*O-11*v*(1+u)/2)
            sh = max(0, -f+11*E-o/3)
            if t-t*t/2+t**3/3-t**4/4-v/2+g*sl*sl/8 > F(1401, 10000):
                continue
            rows += 1
            for b in (g*sl, g*sh):
                H = 4+11*b*(1+u)
                A = 1/(1+u)+7*b/(1+v/2)-H*E
                B = 1/(1+u)-b-H*O/6
                assert min(A, B) > F(1, 2)
                D = (3*(u-u*u/2+u**3/3)
                     +b*(b/g+f-7*e+O+11*v*(1+u)/2+F(49, 20)*u*u)
                     -A*cost(e, 1)-B*cost(o, 6))
                worst = max(D, worst)
    return rows, worst


def characters():
    # For a fixed reading, a subset using the time axis gives one
    # of seven nontrivial spatial characters. Count their signs directly.
    for w, expected in enumerate((11, -F(1, 3), -F(7, 3), -3)):
        labels = [x for x in product(range(2), repeat=3) if sum(x) == w]
        counts = []
        for a in product(range(2), repeat=3):
            if not sum(a):
                continue
            signs = [(-1)**sum(i*j for i, j in zip(a, x)) for x in labels]
            counts.append((sum(a), F(sum(signs), len(labels))))
        assert sum(q for _, q in counts) == (7 if w == 0 else -1)
        by_size = [next(q for k, q in counts if k == j) for j in (1, 2, 3)]
        assert sum(n*q for n, q in zip((6, 4, 1), by_size)) == expected
        assert len(labels)*2**w == (1, 6, 12, 8)[w]


def controls():
    x, eps = F(1, 9), F(1, 10**7)
    assert (x-x*x/2+x**3/3+11*x*eps/4
            +F(7, 200)*(11*x-F(23, 100))**2 < F(1399, 10000))
    assert (1+x*x)/(1+x)**2 == F(41, 50)
    # Cube barrier, coefficient split in (5), and the Taylor remainder.
    r, g, f = F(7, 40), F(7, 25), F(23, 100)
    assert F(14, 100)+11*eps/4 < F(140001, 10**6) < r-r*r
    assert 7/(1+r)-7*(1+r)*r > 0
    for floor_o, lambda_max, max_x in [
        (0, F(476, 1000), F(3, 100)),
        (F(6, 100), F(342, 1000), r/2),
    ]:
        assert g*(11*r-8*floor_o-f)+eps < lambda_max
        assert 1/(1+r)-lambda_max-(1+7*(1+r)*lambda_max)*max_x > F(1, 10)
    assert 2/(1-r) < F(49, 20)
    assert 1+11*(1+r)*r < 4
    assert 4*(-F(12, 10000)+12*eps) < -F(1, 1000)
    # With no shift derivative, one scalar and an isolated nonzero
    # doublet both reverse the scalar comparison at these masses.
    for mass, count in [(F(1, 10), 1), (F(3, 25), 2)]:
        a = F(3)
        assert sum(a**k/factorial(k) for k in range(12)) > count/mass
        # Exact unshifted drift, bounding the entropy from above.
        lower = (3*log_lower(1+mass)-a*mass/(1+mass)
                 +4*mass*cost(mass, count)/(count+mass*mass))
        assert lower > 0
    # Even massless Gaussian. Sum the two-oscillator contributions.
    # At z<=8 the Taylor tail after degree 32 is at most the degree
    # 33 term times 1/(1-z/34). Use rational upper bounds on pi and sqrt.
    q, q2 = 0, 0
    for r, size in enumerate((0, 6, 12, 8, 6, 24)):
        if not r:
            continue
        assert size == sum(sum(y*y for y in a) == r
                           for a in product(range(-2, 3), repeat=3))
        z = F(22, 7)*F(1+isqrt(10**8*r), 10**4)
        assert z < 8
        upper = sum(z**j/factorial(j) for j in range(33))
        upper += z**33/factorial(33)/(1-z/34)
        q += size/upper
        q2 += size/upper**2
    assert (q*q+q2)/2 > F(23, 200) > F(1, 9)


if __name__ == "__main__":
    characters()
    controls()
    print("character counts, scalar perturbations and Gaussian refusal passed")
    cells, bound = certificate()
    print("cells", cells, "upper rounded up in millionths", -((-bound*10**6)//1))
    assert cells == 163926 and bound < -F(12, 10000)
