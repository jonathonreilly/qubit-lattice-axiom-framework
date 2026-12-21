"""RP123. Finite comparisons only, no Wilson or asymptotic estimate."""
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, exp, log
from cmath import exp as phase


def medians():
    # The tail event is at least h//2+1 samples in the bottom quarter.
    # Integrate max(a,1-a) against the symmetric order-statistic density.
    for h in range(1, 32, 2):
        r = h // 2
        miss = sum(Q(comb(h, j) * 3 ** (h-j), 4**h) for j in range(r+1, h+1))
        assert 2 * miss <= 2 * exp(-h / 8)
        mean = 2 * h * comb(h-1, r) * sum(
            (-1)**j * comb(r, j) * (1-Q(1, 2**(r+j+2))) / (r+j+2)
            for j in range(r+1))
        assert mean == Q(3, 4) if h == 1 else mean < Q(3, 4)


def bridge(T, denom, good):
    # Positive symmetric matrix with eigenvalues 1 and 1/2.
    # Enumerate a true periodic law, including the final crossing.
    L, j = 12, 3
    states = tuple(product((0, 1), repeat=L))

    def weight(x):
        w = 1
        for i in range(L):
            w *= T[x[i-1]][x[i]]
        return w
    weights = list(map(weight, states))
    Z = sum(weights)
    assert Q(Z, denom**L) == 1 + Q(1, 2**L)
    p = Q(sum(w*x[0] for x,w in zip(states, weights)), Z)

    def compress(values, key):
        acc = {}
        for value, x, w in zip(values, states, weights):
            k = key(x)
            mass, total = acc.get(k, (0, 0))
            acc[k] = (mass+w, total+w*value)
        means = {k: Q(total, mass) for k,(mass,total) in acc.items()}
        return [means[key(x)] for x in states]

    def dot(a, b):
        return sum(w*u*v for w,u,v in zip(weights, a, b))/Z

    def proj(values, l):
        return compress(values, lambda x: x[l:L-l+1])

    def K(values):
        # Single random conditional update, a positive local redraw.
        out = [Q(0)]*len(states)
        for k in range(L):
            av = compress(values, lambda x: x[:k]+x[k+1:])
            out = [a+b/L for a,b in zip(out,av)]
        return out

    W = [x[0]-p for x in states]
    fj = proj(W, j)
    assert fj == compress(W, lambda x: (x[j], x[-j]))
    f5, f6 = proj(W, 5), proj(W, 6)
    k1 = K(fj)
    k2 = K(k1)  # B_2
    assert proj(k1, 5) == f5 and proj(k2, 6) == f6
    assert dot(fj, fj) >= dot(k1, k1) >= dot(f5, f5) >= dot(f6, f6) > 0
    assert proj([Q(0)]*len(states), 5) != f5  # global independent redraw
    v = dot(f6, f6)
    cond = {x[6]: float(p+y) for x,y in zip(states, f6)}
    information = 0
    for b, mass in enumerate((1-p, p)):
        z = cond[b]
        information += float(mass) * (z*log(z/float(p)) + (1-z)*log((1-z)/float(1-p)))
    assert log(Z/denom**L) <= information <= float(v/(p*(1-p)))
    assert (Q(1, 4) <= p <= Q(3, 4)) == good
    if good:
        assert information <= 6*float(v)
    else:
        assert information <= log(2)


def products():
    # Two nonidentical pins, conditional values and weights.
    pins = ((0.6, ((-1, 0.3), (2, 0.7))), (0.4, ((-16, 0.2), (16, 0.8))))
    a = sum(q*sum(r*s*(x-y)**2/2 for x,r in law for y,s in law) for q,law in pins)
    bs = [(q, abs(sum(r*phase(1j*x/32) for x,r in law))**2) for q,law in pins]
    b = sum(q*x for q,x in bs)
    assert a/2048 <= 1-b <= a/1024
    triples = [(q*r*s, x-y) for q,law in pins for x,r in law for y,s in law]
    read = sum(r*s*t*(1-cos((x+y+z)/32))
               for r,x in triples for s,y in triples for t,z in triples)
    assert abs(read-(1-b**3)) < 1e-12
    assert abs(read-sum(q*(1-x**3) for q,x in bs)) > 1e-4  # reused pins
    for D in (500, 5000, 50000):
        p = 1/D
        var = p*(1-p)
        one = 2*var*(1-cos(1/32))
        assert 1-(1-one)**D >= D*var/4096
        assert 2*var*(1-cos(D/32)) <= 4/D
        # Reset chain thermal eigenvalue ignores stationary rarity.
        r = Q(D-1, D)
        for w in (Q(1, 2), Q(1, D**5)):
            T00, T11 = 1-(1-r)*w, 1-(1-r)*(1-w)
            assert T00+T11 == 1+r and T00*T11-(1-r)**2*w*(1-w) == r


if __name__ == '__main__':
    medians()
    bridge(((9, 2), (2, 6)), 10, False)
    bridge(((41, 12), (12, 34)), 50, True)
    products()
    print("RP123 median, thermal, projection and phase controls passed.")
