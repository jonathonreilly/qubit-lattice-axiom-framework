"""Check the critical test on finite strictly positive transitions.

Propagate one step at a time with a dense matrix in decimal arithmetic.
Compare to the exact predicted powers and the summation endpoint.
"""
from decimal import Decimal as D, getcontext
from math import prod
from resource import RUSAGE_SELF, getrusage

getcontext().prec = 70


def check(k):
    states = [(j, s) for j in range(k+1) for s in (1, -1)]
    r = [D(32)**(-D(1)/(2**j)) for j, _ in states]
    pi = [D(256)**(-j) for j, _ in states]
    pi = [p/sum(pi) for p in pi]
    reset = [p*(1-v) for p, v in zip(pi, r)]
    matrix = [[(v if i == j else 0)+(1-v)*w/sum(reset) for j, w in enumerate(reset)]
              for i, v in enumerate(r)]
    tol = D("1e-59")
    for i, row in enumerate(matrix):
        assert min(row) > 0 and abs(sum(row)-1) < tol
        for j, value in enumerate(row):
            assert abs(pi[i]*value-pi[j]*matrix[j][i]) < tol

    def inner(f, g):
        return sum(p*x*y for p, x, y in zip(pi, f, g))

    fields = [[D(s) for _, s in states]]
    for i in range(2**k+1):
        fields.append([sum(x*y for x, y in zip(row, fields[i])) for row in matrix])
    c = [inner(f, f) for f in fields]
    for i in range(len(fields)):
        direct = sum(p*v**(2*i) for p, v in zip(pi, r))
        assert abs(c[i]-direct) < tol
    u = lambda i: prod(range(i-4, i+5))
    for m in range(3, k+1):
        n = 2**m
        t = s = D(0)
        for i in range(5, n+1):
            g = [x-y for x, y in zip(fields[i-1], fields[i+1])]
            q = (inner(fields[i-1], g)-inner(fields[i+1], g))**2/inner(g, g)
            t += u(i)*q
            s += prod(range(i-3, i+4))*c[i]
        edge = u(n+1)*c[n]-u(n)*c[n+1]
        assert abs(t-72*s+edge-362880*c[4]) < D("1e-42")
        samples = sum(256**j*c[2**j] for j in range(m+1))
        assert samples >= D(m+1)/2048 and t < 72*s
        print(k, m, float(samples), float(t/s), float(edge))
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000


if __name__ == "__main__":
    for modes in (5, 8, 10):
        check(modes)
