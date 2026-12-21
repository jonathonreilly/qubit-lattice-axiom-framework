"""WM141. Exact controls of finite identities, independent of Wilson asymptotics."""

from fractions import Fraction as F
from itertools import product


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def tr(a):
    return sum(row[i] for i, row in enumerate(a))


def diag(x, y):
    return [[x, 0], [0, y]]


def power(a, n):
    p = diag(1, 1)
    for _ in range(n):
        p = mm(p, a)
    return p


def spectral():
    # The coordinate and eigenbasis computations use different matrices.
    r = F(3, 4)
    p = [[(1+r)/2, (1-r)/2], [(1-r)/2, (1+r)/2]]
    s, w = 36, 2
    a = [[2, -3], [7, 1]]
    adj = list(zip(*a))
    h = [[1, 1], [1, -1]]
    b = [[F(x, 2) for x in row] for row in mm(mm(h, a), h)]
    z = tr(power(p, s))
    assert z == 1+r**s

    def corr(t):
        left = mm(power(p, s-t-w), adj)
        right = mm(power(p, t-w), a)
        return tr(mm(left, right))/z

    def q(t, step):
        return corr(t)-2*corr(t+step)+corr(t+2*step)

    indices = list(product(range(2), repeat=2))
    for t in range(4, 16):
        for step in range(1, 8):
            assert q(t, step) == sum(
                r**(i*(s-t-w)+j*(t-w))*b[j][i]**2
                * (1-r**((j-i)*step))**2 for i, j in indices)/z
            assert 0 <= q(t, step) <= q(t, step+1)
            assert q(t, step)**2 <= q(t-1, step)*q(t+1, step)
    # A normalized real linear combination is controlled by the trace of the Gram.
    for x, y in product(range(-3, 4), repeat=2):
        for u, v in product(range(-2, 3), repeat=2):
            assert (x*u+y*v)**2 <= (x*x+y*y)*(u*u+v*v)
    return q(8, 8) > 0


def trains():
    # For the symmetric two-state chain the spin flips are independent
    # before conditioning their product to equal one around the circle.
    d, n, s = 2, 16, 96
    phase = [(F(1, 3), F(1, 2)), (F(2, 3), F(3, 4))]
    assert sum(w for w, _ in phase) == 1
    average = second = 0
    for weight, r in phase:
        spin = diag(1, -1)
        p = [[(1+r)/2, (1-r)/2], [(1-r)/2, (1+r)/2]]
        z = tr(power(p, s))

        def evaluate(times):
            times = sorted(t % s for t in times)
            b = diag(1, 1)
            for a, c in zip(times, times[1:]+[times[0]+s]):
                b = mm(mm(b, spin), power(p, c-a))
            return tr(b)/z

        left = [(1, [-d, 0, n]), (-1, [-2*d, 0, n])]
        right = [(1, [n+d]), (-1, [n+2*d])]
        reflect = lambda terms: [
            (w, [2*n+d-t for t in times]) for w, times in terms]

        def join(x, y):
            return sum(i*j*evaluate(u+v) for i, u in x for j, v in y)

        signal = join(left, right)
        six = join(left, reflect(left))
        q = join(reflect(right), right)
        assert all(len(set(u+v)) == 6 for _, u in left
                   for _, v in reflect(left))
        assert q == sum(a*(r**(k*d)+r**(s-k*d))
                        for k, a in [(1, 1), (2, -2), (3, 1)])/z
        assert 0 < signal**2 <= six*q
        # The sign product is a monomial in independent flips.
        contrast = r**d-r**(2*d)
        assert signal == (contrast**2+r**(s-4*d)*(1-r**d)**2)/z
        average += weight*contrast
        second += weight*contrast**2
    assert second > average**2 > 0
    return second


def signs():
    # The charge traces in the eight-leader alternative.
    parity = lambda a, b: (-1)**((a & b).bit_count())
    p = F(1, 4096)
    mass = [1]+[1-p]*7
    twisted = [sum(parity(a, b)*mass[b] for b in range(8)) for a in range(8)]
    assert twisted == [8-7*p]+[p]*7
    for a in range(1, 8):
        assert any(a & ~(1 << j) for j in (0, 1))
    # Diagonal Cauchy with an arbitrarily large off-diagonal entry.
    r = [F(7, 8), F(2, 3), F(1, 2)]
    s, w = 20, 5
    b = [[1, 3, -4], [5, -1, 0], [10**7, 0, 2]]
    for flip in product([-1, 1], repeat=3):
        lhs = sum(flip[i]*r[i]**(s-w)*b[i][i] for i in range(3))**2
        rhs = sum(x**s for x in r)*sum(
            r[i]**(s-2*w)*sum(y*y for y in b[i]) for i in range(3))
        assert lhs <= rhs
    # Without the other reflection, a diagonal insertion can read charge.
    # At twist 1 its signed trace is the entire ordinary partition.
    marked = [parity(1, b) for b in range(8)]
    bad = sum(parity(1, b)*mass[b]*marked[b] for b in range(8))/sum(mass)
    assert bad == 1 and bad**2 > p/sum(mass)
    return twisted[1]


def rates():
    assert 7*F(1, 316)/(1-8*F(1, 316)) == F(1, 44)
    assert F(314, 100)*(1+F(1, 64)) < F(32, 10)
    assert 8*F(1, 5000) == F(1, 625)
    x = F(3771, 1000)
    assert F(3767, 1000)*(1+F(1, 1024)) < x
    for q in [44, 500, 5000]:
        u = F(1, 8+7*q)
        assert 7*u/(1-8*u) == F(1, q)
    term = total = F(1)
    for i in range(1, 40):
        term = term*x/i
        total += term
    assert total + term*(x/40)/(1-x/41) < 44
    for t in range(4, 20):
        # With y=exp(x), (y-1)^2 y^{-(T-1)} for negative E.
        for y in [F(21, 20), F(3, 2), F(2), F(10)]:
            assert (y-1)**2/y**(t-1) <= F(4, (t-3)**2)
    r, delta = F(1, 2), F(1, 2**40)
    assert r*(1-r)**2 == F(1, 8)
    for j in range(3, 14):
        x = 1-F(1, 2**j)
        for wait in [0, 1, 7, 21, 100]:
            after = delta*x**(2*wait)
            before = r**(2*wait)
            ratio = (r*r*before+x*x*after)/(before+after)
            assert r*r < ratio < x*x
        assert after > 10**8*before
    return 'passed'


if __name__ == "__main__":
    print("spectral", spectral(), "phase second moment", trains(),
          "twist", signs(), "rates", rates())
