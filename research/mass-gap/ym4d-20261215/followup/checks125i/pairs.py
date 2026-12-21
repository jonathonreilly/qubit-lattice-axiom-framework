"""Rational checks of OH, RS, AE and CT125i. Square roots only for mixed norms."""

import sys
from fractions import Fraction as F
from itertools import product
from math import sqrt

from cuts import budget, multiply, power


def pair_check(n, a, j):
    d = n**a
    size = d*d+n-1
    letters = range(n)
    states = list(product(letters, repeat=2))
    full = range(n*n)
    f = [d if x == b else 1 for x, b in states]
    eps = F(1, 8*d)
    p = [[(1-eps)*(x == y)+eps/n for y in letters] for x in letters]
    u = [[p[x][y]*p[b][c] for y, c in states] for x, b in states]
    t = [row.copy() for row in u]
    for i in full:
        t[i][i] += 1 - sum(u[i][k]*f[k] for k in full)/f[i]
    ratio = max(max(t[i][i]/u[i][i], u[i][i]/t[i][i]) for i in full)
    assert 1 < ratio <= 1+F(2, n)
    q = [[t[i][k]*f[k]/f[i] for k in full] for i in full]
    assert all(min(row) > 0 and sum(row) == 1 for row in q)
    assert all(f[i]**2*q[i][k] == f[k]**2*q[k][i] for i, k in product(full, repeat=2))

    # Diagonalize the single factor explicitly, iterate the full chain instead.
    stay = (1-eps)**j
    mat = [[(x == y)*stay + (1-stay)/n for y in letters] for x in letters]
    heat = 1+(n-1)*stay**2
    circle = [[mat[x][y]**2/heat for y in letters] for x in letters]
    assert sum(map(sum, circle)) == 1
    joint = power(q, j)
    cost = ratio**j
    base = [[f[i]*f[k]*mat[x][y]*mat[b][c]/size
             for k, (y, c) in enumerate(states)] for i, (x, b) in enumerate(states)]
    law = [[f[i]**2*joint[i][k]/size for k in full] for i in full]
    assert all(v/cost <= w <= v*cost for i, k in product(full, repeat=2)
               for v, w in [(base[i][k], law[i][k])])

    def mixed(pair, start):
        last = list(map(sum, zip(*pair)))
        assert list(map(sum, pair)) == start
        second = [sum(cell**2/prob for cell, prob in zip(col, start))
                  for col in zip(*pair)]
        square = sum(v/w for v, w in zip(second, last))
        root = sum(map(sqrt, second))
        tilted = sum(cell*sqrt(cell/(start[i]*last[k]))
                     for i, row in enumerate(pair) for k, cell in enumerate(row))
        assert 1 <= tilted <= root+1e-12 and root**2 <= float(square)+1e-12
        return square, root, tilted

    uncond = [[F() for _ in letters] for _ in letters]
    wrong = 0
    for b in letters:
        slot = [x*n+b for x in letters]
        start = [F(f[i]**2, size) for i in slot]
        plus = [law[i] for i in slot]
        pair = [[sum(row[y*n:(y+1)*n]) for y in letters] for row in plus]
        s, r, tilt = mixed(pair, start)
        sp, rp, tp = mixed(plus, start)
        assert s <= sp <= n and tilt <= tp+1e-12 and r <= rp+1e-12
        norm = F((d+n-1)**2, n*size)
        assert float(norm*heat/cost**2)-1e-12 <= rp**2 <= float(norm*heat*cost**2)+1e-12
        mut = sum(pair[x][y]**2/(start[x]*start[y]) for x, y in product(letters, repeat=2))
        wrong += int(mut != s)
        for x, y in product(letters, repeat=2):
            uncond[x][y] += pair[x][y]/n
    assert wrong == n
    assert all(sum(row) == F(1, n) for row in uncond)
    # Check the HS cancellation against the explicit thermal circle.
    h = [[sum(base[x*n+b][y*n+c] for b, c in product(letters, repeat=2))/(n*mat[x][y])
          for y in letters] for x in letters]
    hs = sum(v*v for row in h for v in row)
    assert hs == norm**2 + (n-1)*((1-norm)*stay/(n-1))**2
    collision = sum(uncond[x][y]**2/circle[x][y] for x, y in product(letters, repeat=2))
    assert heat*hs/cost**2 <= collision <= heat*hs*cost**2
    assert collision*cost**5 >= heat/n and collision <= heat*norm*cost**2

    # Two-sided actual posterior, with both full end states and center label retained.
    # Compare direct Markov joints with the cylinder obtained by cutting both walls.
    jj = multiply(mat, mat)
    avg_w = thermal = 0
    for i, k in product(full, repeat=2):
        z, w = states[i][0], states[k][0]
        ref = [mat[z][x]*mat[x][w]/jj[z][w] for x in letters]
        weight = mat[z][z]/jj[z][w]  # constant diagonal in CT
        assert max(ref) <= mat[z][z]*weight
        for b in letters:
            row = [law[i][x*n+b]*joint[x*n+b][k]/n for x in letters]
            mass = sum(row)
            assert all(v/cost**4 <= cell/mass <= v*cost**4 for cell, v in zip(row, ref))
            avg_w += mass*weight
            thermal += n*sum(cell**2 for cell in row)/mass
    assert avg_w <= cost**2*n*mat[0][0]*norm
    assert 1 <= thermal <= n*mat[0][0]*avg_w*cost**4
    budget()
    return wrong


def nonuniform():
    # A nonconstant diagonal exposes replacing the probability row by counting measure.
    # Stationary Perron vectors (1,b) before normalization. No exterior correction.
    for b, k in product((2, 4, 7), (2, 3, 5)):
        v = (1, b)
        m = 1+b*b
        pair = list(product(range(2), repeat=2))
        p = [[(x == y)*F(1, k)+(1-F(1, k))*v[x]*v[y]/m for y in range(2)]
             for x in range(2)]
        a = power(p, 4)
        end = power(p, 8)
        g = a[0][0]+a[1][1]
        nu = [a[x][x]/g for x in range(2)]
        val = F()
        tilt = ew = 0.0
        for i, h in pair:
            mass = v[i]*v[h]*end[i][h]/m
            post = [a[i][x]*a[x][h]/end[i][h] for x in range(2)]
            assert sum(post) == 1
            ew += mass*sqrt(a[i][i]*a[h][h])/end[i][h]
            val += mass*sum(post[x]**2/nu[x] for x in range(2))
            tilt += mass*sum(post[x]*sqrt(post[x]*m/v[x]**2) for x in range(2))
        assert abs(ew - sum(v[x]*sqrt(a[x][x]) for x in range(2))**2/m) < 1e-12
        assert tilt**2 <= float(val)+1e-12 and val <= g*ew+1e-12 and ew <= g+1e-12


if __name__ == "__main__":
    budget()
    bad = sum(pair_check(n, a, j) for n, a, j in product((2, 3, 4), (1, 2), (2, 4)))
    print(f"12 moving-exterior transfers, {bad} incorrect marginal substitutions detected")
    print("12 unconditional collision bounds and 12 cylinder comparisons passed")
    nonuniform()
    print("9 nonuniform thermal references passed")
    print("nice, peak RSS bytes", budget(), file=sys.stderr)
