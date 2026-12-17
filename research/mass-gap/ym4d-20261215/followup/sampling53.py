"""SP53. Exact finite controls. No field simulation or conditional sampler."""
from fractions import Fraction as Q
from math import comb


def powers(m):
    # Expand U_{m-1}(t) explicitly, square, and replace t^2 by x.
    n = m - 1
    u = {n-2*h: (-1)**h * comb(n-h, h) * 2**(n-2*h)
         for h in range(n//2+1)}
    a = [Q(0)] * m
    for i, b in u.items():
        for j, c in u.items():
            assert (i+j) % 2 == 0
            a[(i+j)//2] += Q(b*c, m*m)
    return a


def triangle(m, x):
    # Average the cosines for the m^2 ordered pairs of reflection powers.
    t = 2*x-1
    prev, cur, total = Q(1), t, Q(m)
    for gap in range(1, m):
        total += 2*(m-gap)*cur
        prev, cur = cur, 2*t*cur-prev
    return total/(m*m)


def endpoint():
    # A conditional space with W a fair sign and E[Y | W]=W/3.
    # Enumerate both components of X, fixing W=+1 by symmetry.
    prob = {y-z: Q(0) for y in (-1, 1) for z in (-1, 1)}
    for y in (-1, 1):
        for z in (-1, 1):
            prob[y-z] += Q(3+y, 12)
    assert sum(prob.values()) == 1
    separate = sum(a*b*p*q for a, p in prob.items() for b, q in prob.items())
    copied = sum(a*a*p for a, p in prob.items())
    assert separate == Q(1, 9) and copied > separate
    print("zero-step endpoint mean, independent and copied:", separate, copied)
    return separate


def check():
    signal = endpoint()
    # Z agrees with W with probability 3/4. The redraw through Z has
    # probability 5/8 of retaining the sign, hence eigenvalue 1/4.
    stay = Q(3, 4)**2 + Q(1, 4)**2
    pell, next_pell = 1, 2
    for m in range(1, 21):
        a = powers(m)
        cost = sum(map(abs, a))
        assert cost == Q(pell*pell, m*m)
        assert sum(a) == 1
        assert sum(i*c for i, c in enumerate(a)) == Q(m*m-1, 3)
        for x in (Q(0), Q(1, 11), Q(4, 5), Q(1)):
            assert sum(c*x**i for i, c in enumerate(a)) == triangle(m, x)
        same, estimate, weight2 = Q(1), Q(0), Q(0)
        for c in a:
            if c:
                p, weight = abs(c)/cost, (cost if c > 0 else -cost)
                estimate += p*weight*(2*same-1)*signal
                weight2 += p*weight**2
            same = stay*same + (1-stay)*(1-same)
        assert estimate == signal*triangle(m, 2*stay-1)
        assert weight2 == cost**2 <= 81**(m-1)
        if m in (1, 4, 8, 16):
            print("m", m, "power weight norm", cost, "conditional mean", estimate)
        pell, next_pell = next_pell, 2*next_pell+pell


if __name__ == "__main__":
    check()

# Finite harmonic check on a dyadic log-precision grid.
for top in (8,32,64):
    weights=[Q(1,2**i) for i in range(top)]
    batches=[(1+i)*2**(i//2) for i in range(top)]
    cost=sum(w*b*b for w,b in zip(weights,batches))
    reciprocal=sum(1/(w*b*b) for w,b in zip(weights,batches))
    assert cost*reciprocal>=top**2 and reciprocal<4
    print("log bins, cost second moment, reciprocal",top,float(cost),float(reciprocal))
