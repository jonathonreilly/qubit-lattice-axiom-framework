"""Finite controls for RS277. Exact arithmetic on a ring and integer boxes."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict


def ring():
    """A positive nearest-neighbor ring, transfer eigenvalues 4 and 2."""
    n = 12
    spins = tuple(product((-1, 1), repeat=n))
    wt = {x: 3 ** sum(a == b for a, b in zip(x, x[1:] + x[:1])) for x in spins}
    Z = sum(wt.values())
    assert Z == 4**n + 2**n

    def prob(indices):
        return F(sum(w for x, w in wt.items() if all(x[i] > 0 for i in indices)), Z)

    p = prob((1,))
    for indices in [(1, 3), (1, 3, 5, 7)]:
        assert prob(indices) >= p**2
        p = prob(indices)
    # Reflection with a flipped sign would fail already on one copy.
    assert prob((1,)) - prob((1, 3)) < prob((1,))**2

    # Three alternating redraws whose last one updates the origin.
    # At x[-1]=x[1]=1 the weights on +,- are 9,1. Opposites give a tie.
    # Consequently the new conditional mean is 2/5 times the neighbor sum.
    row = {0: F(1)}
    for _ in range(3):
        row2 = defaultdict(F)
        for i, v in row.items():
            for j in (i - 1, i + 1):
                row2[j] += F(2, 5) * v
        row = row2
    assert row == {-3: F(8, 125), -1: F(24, 125), 1: F(24, 125), 3: F(8, 125)}
    values = {x: sum(c * x[i] for i, c in row.items()) for x in spins}
    errors = []
    for d in range(4):
        mass, sums = defaultdict(int), defaultdict(F)
        for x, v in values.items():
            a = x[:d+1] + x[n-d:]
            mass[a] += wt[x]
            sums[a] += wt[x] * v
        residual = sum(wt[x] * v*v for x, v in values.items())
        residual -= sum(sums[a]**2 / mass[a] for a in mass)
        error = residual / Z
        R = F(1)
        for j in range(d+1):
            R *= F(3-j, 4+j)
        assert 0 <= error <= R / (1-R)
        errors.append(error)
    assert errors[2] > 0 == errors[3]  # Exact locality one step early fails.

    # D_z is a two-site difference of [0,1] readings. Its translated
    # sum is zero. The progression has pitch 4 and length 3.
    def score(y):
        delta = [y[i]-y[(i+2) % n] for i in range(n)]
        assert sum(delta) == 0
        return F(sum(sum(delta[j::4])**2 for j in range(4)), 4*36)

    mean = sum(w * score(x) for x, w in wt.items()) / Z
    # Separate calculation from the transfer eigenvalues.
    def rho(t):
        return F(4**(n-t) * 2**t + 2**(n-t) * 4**t, Z)
    diag = (1 - rho(2))/2
    off = (2*rho(4)-rho(2)-rho(6))/4
    assert off < 0 and mean == (diag + 2*off)/3 < F(1, 3)
    start = (1, 1, -1, -1)*3
    # One random parity redraw followed by the score. The updated
    # spins on this start are independent fair signs.
    values = []
    for parity in (0, 1):
        for choices in product((-1, 1), repeat=6):
            y = list(start)
            y[parity::2] = choices
            values.append(score(y))
    conditional = sum(values)/len(values)
    assert conditional == F(7,12) > F(1,4) > mean
    # Jensen uses the symmetrized mean profile x/2. A global redraw
    # instead returns the ordinary score at every starting point.
    assert score(start)/4 == F(1,4)
    assert sum(w * (score(x)-mean) for x,w in wt.items()) == 0
    # Tilt fields 1 and 3 to the four translates of the periodic start.
    # With 2 and 4 ordinary the four-field score is a genuine square.
    orbit = {start[i:] + start[:i] for i in range(n)}
    assert len(orbit) == 4 and all(score(x) == 1 for x in orbit)
    assert sum(wt[x] for x in orbit) == 4 * 3**6
    assert (1-mean)**2 > F(9,16)
    # Tilting both members of a difference instead gives zero.
    assert (1-1) * (1-mean) == 0


def doubling():
    P = 2**18
    epsilon = F(1,64)
    for J in range(15):
        loss = F(0)
        for k in range(J+1):
            r = epsilon * P * F(4**k, 2**J)
            d = -(-r.numerator // r.denominator)
            assert (r / (epsilon*P / 2**J))**2 == 16**k
            side = 2**k
            inside = 0
            for u in range(side):
                c = P*u + P//2
                inside += min(c, P * side - c) > (P//8 + d)
                assert (2*side - 1 - u) % 2 != u % 2
            lost = 1 - F(inside, side)**4
            assert lost <= F(32*d, P*side)
            loss += lost
        assert loss <= 64*(epsilon + F(1,P))
    # The example n=m^(5/4), b=1 lies within the multiscale range but
    # exceeds the one-shot exponent test.
    for j in range(1,11):
        m, n = 2**(4*j), 2**(5*j)
        assert n**3 < m**4 and n**5 > m**6
        assert (m**2 // n) < (n // m)**4


def controls():
    for l in (2, 5, 100):
        # A rare hidden two-state component with stationary mass 1/l.
        p = F(1,l)
        for eigen in (F(0), F(l,l+1), F(1)):
            a, b = p*(1-eigen), (1-p)*(1-eigen)
            assert (1-p)*a == p*b
            assert 1-a-b == eigen
        # Visible bit rate log(2) and an unseen static or slow component.
        assert F(1,2) < F(l,l+1) < F(1)
    # One-input sensitivity of a rare event. The mean absolute change
    # between independent starts tends to zero but flipping to a fixed
    # exceptional point still costs one at every ordinary start.
    assert 2*p*(1-p) < F(1,40) and 1-p > F(9,10)


if __name__ == "__main__":
    ring()
    doubling()
    controls()
    print("RS277 finite ring, projection, reflection, scale and hidden-bit controls passed")
