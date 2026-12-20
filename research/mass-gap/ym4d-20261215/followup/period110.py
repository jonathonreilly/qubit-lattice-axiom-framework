"""Finite arithmetic controls for CP110. Python standard library, no Wilson MC."""
from itertools import product
from math import cos, exp, log, log1p, pi, sin, sqrt, tanh
from random import Random


def check_close(x, y, tol=3e-11):
    assert abs(x - y) <= tol * (1 + abs(x) + abs(y)), (x, y)


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def psi(t, x):
    return log1p(t * (x - 1))/t


def finite_history(seed):
    """Rational transfer data, floating-point evaluation of logarithms."""
    rng = Random(seed)
    dims = (2, 3, 2)
    words = list(product(*(range(d) for d in dims)))
    d = len(words)
    # T is symmetric strictly positive definite and entrywise positive.
    arr = [[rng.randint(1, 4) for _ in words] for _ in words]
    tr = multiply(arr, list(zip(*arr)))
    for i in range(d):
        tr[i][i] += 20 + rng.randrange(150)
    short = multiply(tr, tr)
    short = multiply(short, short)
    z = trace(short)
    z2 = trace(multiply(short, short))
    nu = [short[i][i]/z for i in range(d)]
    pair = [[y*y/z2 for y in row] for row in short]
    delta = log(z*z/z2)
    path = [[0]*d for _ in range(4)]
    ts = (.5, .75, .99, 1.)
    upper = total = guard = localized = 0.
    least, largest = 1., 0.
    for depth, m in enumerate(dims):
        for v in sorted({w[:depth] for w in words}):
            ids = [i for i, w in enumerate(words) if w[:depth] == v]
            bins = [[i for i in ids if words[i][depth] == a] for a in range(m)]
            prior = sum(nu[i] for i in ids)
            mass = sum(pair[i][j] for i in ids for j in ids)
            p = [sum(nu[i] for i in group)/prior for group in bins]
            table = [[sum(pair[i][j] for i in a for j in b)/mass
                      for b in bins] for a in bins]
            q = list(map(sum, table))
            f = [table[a][a]/q[a] for a in range(m)]
            tau = sum(f)
            assert tau >= 1-1e-12
            if m == 2:
                check_close(tau-1, table[0][0]/q[0] - table[1][0]/q[1])
            loss = sum(p[i] * log(table[i][i]/p[i]**2) for i in range(m))
            alt = sum(p[i]*log(f[i]/p[i]) - p[i]*log(p[i]/q[i]) for i in range(m))
            check_close(loss, alt)
            root = 2*log(sum(sqrt(table[i][i]) for i in range(m)))
            assert loss <= root+1e-12 and root <= log(tau)+1e-12
            total += prior*loss
            upper += prior*log(tau)
            guard += prior*psi(.5, tau)
            # Omit one bin but pay its positive log read.
            localized += prior*(sum(f[a]-p[a] for a in range(m-1))
                                + p[-1]*max(0, log(f[-1]/p[-1])))
            for i in ids:
                j = words[i][depth]
                for r, t in enumerate(ts):
                    path[r][i] += psi(t, f[j]/p[j])+psi(t, q[j]/p[j])
            least = min(least, loss)
            largest = max(largest, max(abs(a-b) for a,b in zip(p,q)))
    check_close(total, delta)
    for i in range(d):
        check_close(path[-1][i], delta)
        assert all(path[r][i] >= path[r+1][i]-1e-12 for r in range(3))
    means = [sum(x*y for x,y in zip(row, nu)) for row in path]
    assert max(means) <= guard+1e-12
    assert delta <= min(localized, upper)+1e-12
    return delta, upper, means[0], largest


def geometric(w):
    """Sum the first, second and cost series, allowing exponential tails."""
    x = 1-w
    mean = second = cost = partial = 0.
    power = 1.
    for j in range(1, int(55/w)+1):
        age = 1/sqrt(j)
        cost += power*age
        power *= x
        mean += power/j
        second += power*(2*partial+age)/j
        partial += age
    check_close(mean, -log(w))
    assert mean**2 <= second+1e-11
    assert sqrt(w)*second <= 4*sqrt(pi)
    assert sqrt(w)*cost <= 1+sqrt(pi)
    return mean, cost*sqrt(w), second*sqrt(w)


def check_radial(beta):
    """Midpoint quadrature of the radial Haar integral, noncertified."""
    n = 50000
    def integral(k):
        return (2/n)*sum(sin((j+.5)*pi/n)**2 *
                          exp(-k*beta*(1-cos((j+.5)*pi/n))) for j in range(n))
    check_close(integral(0), 1)
    b = 1/integral(6)
    m = integral(.5)/integral(1.)
    lhs = sqrt(b)*integral(.5)/sqrt(integral(1.))
    rhs = sqrt(b*m*integral(.5))
    check_close(lhs, rhs)
    # p proportional to exp(-H), g proportional to exp(-H/4).
    # f constant b in this envelope-only check.
    assert b >= 1/integral(.25)
    return b/beta**1.5, m, lhs


def seed_check(beta):
    """Angular character means and a truncated aligned product, floating test."""
    r = 6*beta
    grid = [pi*(j+.5)/4096 for j in range(4096)]
    weights = [sin(y)**2*exp(-r*(1-cos(y))) for y in grid]
    mass = sum(weights)
    lo, hi = .25/sqrt(1+r), .5/sqrt(1+r)
    annulus = sum(w for y,w in zip(grid,weights) if lo <= y <= hi)/mass
    assert annulus > .01
    means = []
    for d in range(2, 49):
        coeff = sum(w*sin(d*y)/(d*sin(y)) for y,w in zip(grid,weights))/mass
        assert abs(coeff) < 1-.0001*min(d*d/beta, 1.)
        means.append((d, abs(coeff)))
    def partial(n):
        return sum(d*d*m**n for d,m in means)
    assert partial(32*beta) < partial(8*beta)
    print("seed beta, annulus mass, partial aligned returns at 8 beta and 32 beta",
          beta, *(round(x, 7) for x in (annulus, partial(8*beta), partial(32*beta))))


def order_check(n):
    earlier = set()
    count = 0
    for axis in (2, 1, 0):
        for tail in product(range(n), repeat=2-axis):
            start = (0,)*(axis+1)+tail
            straight = {(axis, start[:axis]+(j,)+tail) for j in range(n)}
            transport = {(i, (0,)*i+(j,)+start[i+1:])
                         for i in range(axis+1, 3) for j in range(start[i])}
            assert not straight.intersection(earlier | transport)
            earlier.update(straight | transport)
            count += 1
    assert count == 1+n+n**2
    print("side, axial readings with earlier products exterior", n, count)


def controls():
    # The first branch has 1000 orthogonal suffixes. The other is pure.
    c = .9**2/1000+.1**2
    loss = .9*log(.001)-log(c)
    assert loss < -1.
    print("negative prefix log decrease on a discrete orthogonal ensemble", round(loss, 8))
    for s in (64, 512, 4096):
        period = log(s)
        for rate, passed in [(s**-2, False), (8/s, True)]:
            x = exp(-period*rate)
            rho = 2*x/(1+x*x)
            check_close(2/(1+rho)-1, tanh(period*rate/2)**2)
            assert (2/(1+rho) >= 1+9*(period/s)**2) == passed
            assert psi(.5, 1+rho) > log(2/(1+9*(period/s)**2))
        x = exp(-4*period)
        fixed = s**3 * psi(.5, 1+2*x/(1+x*x))
        assert fixed < 3/s
        # Cube whose modes have physical energy <= 1/period.
        j = int(s/(12*period))
        massless = ((2*j+1)**3-1)*(-log1p(-exp(-1)))
        print("S", s, "fixed signed upper, massless log lower",
              format(fixed, ".8g"), format(massless, ".8g"))


if __name__ == "__main__":
    runs = [finite_history(seed) for seed in range(100)]
    print("100 positive transfers, 1200 full histories, minimum and maximum")
    for label, row in zip(("Delta", "log trace upper", "U_half", "largest |p-q|"), zip(*runs)):
        print(label, format(min(row), ".8f"), format(max(row), ".8f"))
    for prob in (1., .5, .02, .001, .0001):
        print("w, E A, sqrt(w) E trials, sqrt(w) E A^2",
              prob, *(round(x, 7) for x in geometric(prob)))
    for beta in (2, 10, 100, 1000):
        print("beta, b/beta^1.5, radial moment, integrated inverse root",
              beta, *(round(x, 6) for x in check_radial(beta)))
    for beta in (2, 10, 100):
        seed_check(beta)
    for n in (4, 7, 14):
        order_check(n)
    controls()
    print("All finite checks passed. No Wilson large-volume estimate tested.")
