"""SS136 finite self-tests. No Wilson asymptotic data."""
from fractions import Fraction as Q
from itertools import product
from math import comb, sqrt, exp, pi


def intervals():
    """Verify (5) against direct chronological exponents path by path."""
    h, D = 2, 35
    count, broken = 0, 0
    for n in range(2, 8):
        for i in range(n-1):
            for sides in product((0, 1), repeat=n-2):
                base = list(range(-i, 0)) + [0] + list(range(1, n-1-i))
                labels = list(sides[:i]) + [0] + list(sides[i:])
                for z in (5, -5):
                    c = [D*b+s*z for b, s in zip(base, labels)]
                    c.insert(i+(z>0), z)
                    assert min(v-u for u,v in zip(c,c[1:])) > 2*h
                    for j in range(n-1):
                        raw = 2*h + c[j] - c[j+1]
                        correction = 0
                        if j != i:
                            k = j - (j>i)
                            correction = D + z*(labels[k+1]-labels[k])
                        # The formal marked centers are all zero except B at z.
                        target = [0]*n
                        target[i+(z>0)] = z
                        want = 2*h+target[j]-target[j+1]
                        assert raw + correction == want
                        if j != i and raw + D != want:
                            broken += 1
                        count += 1
    assert broken
    return count, broken


def bernstein():
    # The binomial second moment and the cost of unsigned expansion.
    for d in (3,5,9,17):
        coeff = [Q(0)]*(d+1)
        cost = Q(0)
        for j in range(d+1):
            v = Q(j,d)**2 * comb(d,j)
            for k in range(d-j+1):
                term = v*comb(d-j,k)
                coeff[j+k] += (-1)**k*term
                cost += term
        assert cost <= 3**d
        assert coeff[1:3] == [Q(1,d), 1-Q(1,d)]
        assert not any(coeff[:1]+coeff[3:])
        assert coeff[2] != 1


def velocity():
    # Rational mass and momenta. Degenerate shell at threshold is excluded.
    for a in (0.5,1,3):
        for p in (-5,0,8):
            def energy(r):
                return sqrt(a*a+(p/2-r)**2)+sqrt(a*a+(p/2+r)**2)
            last = sqrt(4*a*a+p*p)
            for r in (.01,1,4):
                k, l = p/2-r, p/2+r
                assert k/sqrt(a*a+k*k) < l/sqrt(a*a+l*l)
                assert energy(r) > last
                last = energy(r)
    # No shell selection: a second energy leaves a nonzero derivative.
    assert abs((sqrt(4+2**2)-sqrt(1+2**2))*0.5) > .1
    # Hidden gapless species can be invisible to the marked massive one.
    for k in range(3,20):
        assert min(1,1/k) == 1/k < 1
        assert exp(-1/k) > exp(-1)


def barrier():
    # log(cosh(x)/cosh(2x)) <= log(2)-x. Exercise the two scales.
    from math import log
    for b in (1,4):
        for d in (10**5,10**6):
            a = pi/(4*b)
            assert 50*log(1+d)+log(2)-a*d/4 < -500
            assert 50*log(1+d)-10*log(d)>0  # fixed power cannot pay raw cost


if __name__ == "__main__":
    count, broken = intervals()
    bernstein()
    velocity()
    barrier()
    print("chronological exponents",count,"wrong frozen spectator offsets",broken)
    print("binomial, shell, hidden species and harmonic barrier controls passed")
