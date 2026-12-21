"""Finite diagnostics for MP122i, WS122i and FR122i. Standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import exp, fsum, log, sqrt
import os
import resource


def budget():
    # ru_maxrss on the target Mac is in bytes.
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 1_000_000_000:
        raise RuntimeError("unexpected memory use")


def check(x, y):
    assert x <= y + 2e-11 * max(1, abs(y)), (x, y)


def integral(k, p, q, t, u):
    return fsum(px * fsum(py * float(v)**(1 + u) for py, v in zip(q, row))
                ** (t / u) for px, row in zip(p, k))


def transpose(a):
    return list(map(list, zip(*a)))


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in transpose(b)] for row in a]


def power(a, n):
    assert n >= 1
    result = a
    for _ in range(1, n):
        result = multiply(result, a)
    return result


def paths():
    tests = bad_orientation = 0
    # Sample rectangular joint weights, then enumerate the alternating paths.
    for raw in product((1, 3), repeat=6):
        budget()
        a = [[Q(x, sum(raw)) for x in raw[i:i+3]] for i in (0, 3)]
        p, q = list(map(sum, a)), list(map(sum, transpose(a)))
        k = [[v/p[i]/q[j] for j, v in enumerate(row)]
             for i, row in enumerate(a)]
        kt = transpose(k)
        high = log(float(max(map(max, k)) / min(map(min, k))))
        for n in (2, 3, 4, 5):
            weights = ([p, q] * 3)[:n+1]
            links = [k, kt] * 3
            last = weights[-1]
            law = [[Q(0) for _ in last] for _ in p]
            for idx in product(*(range(len(w)) for w in weights)):
                value = p[idx[0]]
                for i, (x, y) in enumerate(zip(idx, idx[1:])):
                    value *= links[i][x][y] * weights[i+1][y]
                law[idx[0]][idx[-1]] += value
            assert list(map(sum, law)) == p
            assert list(map(sum, transpose(law))) == last
            end = [[v/p[i]/last[j] for j, v in enumerate(row)]
                   for i, row in enumerate(law)]
            # Independent check of the Haar (counting here) multiplication.
            u = [[float(v)/sqrt(p[i]*q[j]) for j, v in enumerate(row)]
                 for i, row in enumerate(a)]
            chain = u
            for i in range(1, n):
                chain = multiply(chain, transpose(u) if i % 2 else u)
            for x, y in product(range(2), range(len(last))):
                target = float(law[x][y])/sqrt(p[x]*last[y])
                check(abs(chain[x][y]-target), 0)
                if n % 2 == 0:
                    wrong = float(law[x][y])/sqrt(p[x]*q[y])
                    bad_orientation += abs(chain[x][y]-wrong) > 1e-7
            for t, u in ((.5, 1), (.75, 1), (.25, 1/3), (.75, 3)):
                v = integral(end, p, last, t, u)
                check(integral(end, p, last, t, t), v)
                check(v, integral(k, p, q, t, t)*exp(t*high/(n-1)))
                tests += 1
    assert bad_orientation
    print("enumerated path comparisons", tests)
    print("wrong even terminal marginal disagreed in cells", bad_orientation)


def rare():
    # Exact two-type computation. B is the type transition without a refresh.
    # The integrated-index transition is C. Thus each equal-index correction
    # is B^n, and the uniform background is (C^n-B^n)/N.
    t, u, n = .25, 1, 10
    for size in (2, 4, 32, 256, 512):
        budget()
        N = 2**size
        d = Q(1, 2**(size//4))
        p = [1/(1+d), d/(1+d)]
        b = [[d/4, d/4], [Q(1, 4), Q(1, 4)]]
        c = [[(1-d/2)/2+p[0]/2, d/4+p[1]/2],
             [Q(1, 4)+p[0]/2, Q(1, 4)+p[1]/2]]

        def cells(j):
            bn, cn = power(b, j), power(c, j)
            rows = []
            for i in range(2):
                row = []
                for l in range(2):
                    background = (cn[i][l]-bn[i][l])/p[l]
                    row += [background+N*bn[i][l]/p[l], background]
                rows.append(row)
            return rows

        refs = [pj*h/N for pj in p for h in (1, N-1)]
        first, last = cells(1), cells(n)
        assert all(sum(v*r for v, r in zip(row, refs)) == 1
                   for row in first+last)
        if size <= 4:
            # Independent dense matrix multiplication with the index present.
            dense = [[b[i][l]*(x == y)+(c[i][l]-b[i][l])/N
                      for l, y in product(range(2), range(N))]
                     for i, x in product(range(2), range(N))]
            full = power(dense, n)
            for i, l, x, y in product(range(2), range(2), range(N), range(N)):
                assert full[i*N+x][l*N+y]*N/p[l] == last[i][2*l+(x != y)]
        else:
            # Stay in log space for the largest equal-index terms.
            def moment(k, exponent):
                return log(fsum(float(px)*fsum(
                    exp(log(r.numerator)-log(r.denominator)
                        + (1+exponent)*(log(v.numerator)-log(v.denominator)))
                    for r, v in zip(refs, row))**(t/exponent)
                    for px, row in zip(p, k)))
            gap = moment(last, u)-moment(first, t)
            penalty = t*log(float(max(map(max, first))/min(map(min, first))))/(n-1)
            print("outside range, log2 N", size,
                  "excess over proposed penalty %.6f" % (gap-penalty))
    assert gap > penalty


def transfer():
    # Counting coordinates. Condition on initial b, then sum true fluxes.
    p = [[Q(3, 4), Q(1, 4)], [Q(1, 4), Q(3, 4)]]
    m = [[Q(2, 3), Q(1, 3)], [Q(1, 3), Q(2, 3)]]
    states = list(product(range(2), repeat=2))
    h = [3, 4, 4, 3]
    pm = [[p[x][y]*m[b][c] for y, c in states] for x, b in states]
    step = [[v/2 for v in row] for row in pm]
    for i, row in enumerate(step):
        row[i] += 1-sum(v*z for v, z in zip(row, h))/h[i]
        assert row[i] >= pm[i][i]/2
    wall = max(abs(log(step[i][j]/pm[i][j]))
               for i, j in product(range(4), repeat=2))
    tests = 0
    for b in range(2):
        old = 3
        for j in range(1, 9):
            budget()
            a, exterior, full = power(p, j), power(m, j), power(step, j)
            f = [Q(h[2*x+b], 5) for x in range(2)]
            s = [sum(v*z for v, z in zip(row, f)) for row in a]
            r = [sum(exterior[b][c]*Q(h[2*y+c], 5) for c in range(2))
                 for y in range(2)]
            w = [v/z for v, z in zip(r, s)]
            joint = [[Q(h[2*x+b]*h[z], 25)*full[2*x+b][z]
                      for z in range(4)] for x in range(2)]
            small = [[row[0]+row[1], row[2]+row[3]] for row in joint]
            start = [v*v for v in f]
            assert list(map(sum, joint)) == start
            def square(q):
                end = list(map(sum, transpose(q)))
                return sum(v*v/start[x]/end[y] for x, row in enumerate(q)
                           for y, v in enumerate(row))
            z, plus = square(small), square(joint)
            assert z <= plus <= old
            old = plus
            tr = sum(a[x][y]**2*w[y] for x, y in states)
            assert tr == sum(w)/2 * (1+Q(1, 2)**(2*j))
            check(abs(log(z/tr)), 3*j*wall)
            check(log(plus/z), 4*j*wall)
            # Both eigenvectors have squared entries 1/2.
            for lam in (1, Q(1, 2)):
                term = lam**(2*j)*sum(w)/2
                check(term, exp(j*wall))
                assert term <= lam**(2*j)*max(w)
            tests += 1
    print("conditioned product transfers", tests)


def moments():
    # Exact stationary positive kernels, no cut error. Use the two projectors.
    tests = failed_reversal = 0
    for m, lam, j in product((2, 5, 11), (.2, .85, .999), (2, 3, 4, 9)):
        p = [1/m, 1-1/m]
        def ratio(a, b, lag):
            return 1-lam**lag + (a == b)*lam**lag/p[b]
        k = [[ratio(a, b, j) for b in range(2)] for a in range(2)]
        high = log(max(map(max, k))/min(map(min, k)))
        for t in (.5, .75, 1., 1.4, 2., 3.):
            def row(lag):
                return log(fsum(px*ratio(x, x, lag)**t
                                for x, px in enumerate(p)))
            ft = log(integral(k, p, p, t, t))
            if t <= 1:
                check(row(14*j)-t*high/6, ft)
                check(ft, row(2*j))
            else:
                check(row(2*j), ft)
                check(ft, row(j))
                failed_reversal += ft > row(2*j)+1e-7
            # Sum over the square independently of either path formula.
            entries = [(p[x]*p[y]*k[x][y]**2, k[x][y])
                       for x, y in product(range(2), repeat=2)]
            log_mgf = log(fsum(w*z**(t-1) for w, z in entries)
                          / fsum(w for w, z in entries))
            check(abs(log_mgf-ft+log(1+lam**(2*j))), 0)
            tests += 1
    assert failed_reversal
    print("signed moment comparisons", tests)
    print("reversed upper-tilt Jensen failed", failed_reversal)


if __name__ == "__main__":
    assert __debug__
    assert os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert all(os.environ[x] == "1" for x in
               ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"))
    paths()
    rare()
    transfer()
    moments()
    budget()
    print("finite diagnostics passed")
    import sys
    print("peak bytes", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "nice", os.getpriority(os.PRIO_PROCESS, 0), file=sys.stderr)
