"""Finite diagnostics for TN54. Python 3 standard library. No Wilson simulation."""
from fractions import Fraction as F
from math import exp, erfc, pi, sqrt


def matrix(n, func):
    return [[func(i, j) for j in range(n)] for i in range(n)]


def solve(a, b):
    # Gauss-Jordan on a fresh augmented matrix.
    rows = [row[:] + [x] for row, x in zip(a, b)]
    for i, row in enumerate(rows):
        piv = row[i]
        row[:] = [x / piv for x in row]
        for j, other in enumerate(rows):
            if j != i:
                other[:] = [u - other[i] * v for u, v in zip(other, row)]
    return [row[-1] for row in rows]


def sub(u, v):
    return [a - b for a, b in zip(u, v)]


def expect(p, v):
    return sum(a * b for a, b in zip(p, v))


def bilinear(q, v, w):
    return sum(x * expect(row, w) for x, row in zip(v, q))


def mass(q):
    return sum(map(sum, q))


def norm(q):
    return [[x / mass(q) for x in row] for row in q]


def probabilities(q):
    return list(map(sum, q))


def prediction(q, v, rho):
    p = probabilities(q)
    a = matrix(len(q), lambda i, j: (i == j) * p[i] - rho * q[i][j])
    return solve(a, [(1 - rho) * expect(row, v) for row in q])


def ell(q, v, rho):
    return expect(probabilities(q),
                  [x*y for x, y in zip(v, sub(v, prediction(q, v, rho)))])


def increment(q, v, rho):
    # Direct quadratic g(T), with q the joint table.
    t = [[x / sum(row) for x in row] for row in q]
    a = matrix(len(q), lambda i, j: F(i == j) - rho * t[i][j])
    u = solve(a, sub(v, [expect(row, v) for row in t]))
    return bilinear(q, v, u)


def mixture():
    # V labels iid endpoint pairs. Z retains groups of these labels.
    inputs = [(2, [8, 2, 1]), (1, [1, 4, 3]),
              (5, [1, 1, 9]), (3, [2, 5, 1])]
    rows = [[F(x, sum(weights)) for x in weights] for _, weights in inputs]

    def table(ids):
        return matrix(3, lambda i, j: sum(inputs[k][0]*rows[k][i]*rows[k][j]
                                           for k in ids))

    q = norm(table(range(4)))
    parts = [table((0, 1)), table((2, 3))]
    v = [F(3), F(-2), F(4)]
    v = sub(v, [expect(probabilities(q), v)] * 3)
    for rho in (F(1, 3), F(7, 8), F(99, 100)):
        diff, lower, incorrect = F(), F(), F()
        group_pred = prediction(q, v, rho)
        for i, raw in enumerate(parts):
            weight = mass(raw) / sum(map(mass, parts))
            z = norm(raw)
            local = prediction(z, v, rho)
            d = sub(local, group_pred)
            quad = expect(probabilities(z), [x*x for x in d])
            diff += weight * (quad - rho*bilinear(z, d, d))/(1-rho)
            lower += weight * increment(z, v, rho)
            residual = sub(v, local)
            terminal = sum(inputs[k][0] * expect(rows[k], residual)**2
                           for k in (2*i, 2*i+1)) / mass(raw)
            assert terminal == bilinear(z, residual, residual)
            assert 0 < terminal <= increment(z, v, rho)
            # Deliberate error. Reusing one endpoint adds conditional variance.
            incorrect += weight * expect(probabilities(z), [x*x for x in residual])
        full = increment(q, v, rho)
        assert diff > 0 and full == lower + diff
        assert full > lower  # replacing every conditional walk by P changes it
        assert incorrect > full
        print('rho', rho, 'g full / conditioned / copied',
              *(round(float(x), 8) for x in (full, lower, incorrect)))


def deletion():
    # Exact, discrete two-radius analogue of (1).
    h = [F(1), F(3), F(2)]
    def radial(u):
        return 1 + F(2)**u
    vals = [-1, 0, 1]
    original = matrix(3, lambda i,j: h[i]*h[j]*radial(vals[i]+vals[j]))
    removed = matrix(3, lambda i,j: h[i]*h[j]*radial(vals[i]+1)
                     * radial(1+vals[j])/radial(2))
    assert all(x >= y for row, rep in zip(original, removed)
               for x,y in zip(row,rep))
    alpha = mass(removed)/mass(original)
    for rho in (F(1, 8), F(99, 100)):
        for v in ([F(0), F(0), F(1)], [F(1), F(-1), F(0)]):
            assert ell(norm(original), v, rho) >= alpha*ell(norm(removed), v, rho)
    diff = [[a-b for a,b in zip(line,subline)] for line,subline in zip(original,removed)]
    assert mass(diff) > 0 and all(x>=0 for line in diff for x in line)
    assert all(diff[i][j]**2 == diff[i][i]*diff[j][j] for i in range(3) for j in range(3))
    # Discrete radii have a rank-one remainder. Remove the zero-mass row.
    assert sum(diff[2]) == 0
    q = norm([row[:2] for row in diff[:2]])
    for rho in (F(1,8), F(99,100)):
        v = [F(3), F(-2), F(1)]
        total = ell(norm(original), v, rho)
        kept = alpha*ell(norm(removed), v, rho)
        assert kept < kept + (1-alpha)*ell(q, v[:2], rho) <= total
    print('discrete deletion mass', alpha)


def radial_and_gaussian():
    # Uncertified floating checks. Gaussian primitives and midpoint quadrature.
    def H(t):
        h0 = sqrt(pi/2)*exp(t*t/2)*erfc(-t/sqrt(2))
        h1 = 1 + t*h0
        return 2*h1+t*(h0+t*h1)
    for beta in (2, 7, 16):
        for a in (-.6, .1, .9):
            for b in (-.4, .3, .85):
                r = sqrt(beta)
                ratio = H(r*(a+b))*H(2*r)/(H(r*(a+1))*H(r*(b+1)))
                assert 1 <= ratio <= exp(beta*(1-a)*(1-b))
    for mass_value in (1., .1, .01):
        a = .05
        x, rho = exp(-a*mass_value), 1-a
        beta = x/(1-x*x)
        def response(s):
            subtr = s*beta*(1+x)**2/(1+s*beta*2*(1+x))
            corr = (x-subtr)/(1-subtr)
            b = sqrt(beta)*(1+x-2*subtr)
            return (b*(1-(1-rho)*corr/(1-rho*corr)))**2
        n = 32768
        numerical = sum(response((i+.5)/n) for i in range(n))/n
        spectral = x*(1-x)/(1-rho*x)
        assert abs(numerical - spectral) < 5e-7
        print('mass', mass_value, 'score / spectral',
              f'{numerical:.8f}', f'{spectral:.8f}')


if __name__ == '__main__':
    mixture()
    deletion()
    radial_and_gaussian()
