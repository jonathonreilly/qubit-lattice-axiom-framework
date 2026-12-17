"""RT54. Exact two-element group comparison and a floating SU(2) check."""
from fractions import Fraction as Q
from itertools import product
from math import cos, exp, factorial, fsum, pi, prod, sin, sqrt


def signs():
    # Triangle, spanning tree edges 0 and 1, chord 2. Probability Haar.
    signs = (-1, 1)
    fields = tuple(product(signs, repeat=3))
    s = (Q(3, 4), Q(2, 3), Q(4, 5))

    def h(x):
        return 1 + Q(prod(x), 3)

    def d(x):
        return (1+s[0]*x[0])*(1+s[1]*x[1])

    def k(u, v):
        return 1+s[2]**2*u*v

    def pair(x, y):
        return h(x)*h(y)*prod(1+t*t*u*v for t, u, v in zip(s, x, y))

    def fixed(x, y):
        return h(x)*h(y)*d(x)*d(y)*k(x[2], y[2])

    def matrix(fn):
        return [[fn(i, j) for j in signs] for i in signs]

    def joint(weight, label):
        return matrix(lambda i, j: sum(weight(x, y) for x in fields for y in fields
                                        if label(x) == i and label(y) == j)/64)

    def rows(q):
        return [[x/sum(row) for x in row] for row in q]

    def multiply(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]

    def second(a):
        # The nonconstant eigenvalue of any two-state stochastic matrix.
        assert all(sum(row) == 1 for row in a)
        return a[0][0]-a[1][0]

    q = joint(pair, prod)
    assert q == joint(fixed, prod)
    p = rows(q)
    chord_q = joint(fixed, lambda x: x[2])
    assert sum(map(sum, chord_q)) == sum(map(sum, q))
    chord = rows(chord_q)
    H = {i: sum(h(x)*d(x) for x in fields if x[2] == i)/4 for i in signs}
    G = {i: sum(k(i, j)*H[j] for j in signs)/2 for i in signs}
    C = matrix(lambda i, j: sum(h(x)*d(x) for x in fields
                                 if x[2] == i and prod(x) == j)/(4*H[i]))
    wrong = matrix(lambda i, j: sum(d(x) for x in fields
                                     if prod(x) == i and x[2] == j)/4)
    adj = rows([[x*G[j] for x, j in zip(row, signs)] for row in wrong])
    assert adj != wrong
    assert multiply(adj, multiply(chord, C)) == p
    midpoint = matrix(lambda i, j: (1+s[2]*i*j)*H[j])
    B = rows(midpoint)
    m = [sum(row)/2 for row in midpoint]
    Bstar = matrix(lambda i, j: (1+s[2]*i*j)*m[(j+1)//2]/(2*G[i]))
    assert multiply(Bstar, B) == chord
    U = multiply(multiply(B, C), multiply(adj, Bstar))
    U0 = multiply(B, Bstar)
    assert 0 < second(p) == second(U) < second(U0) == second(chord) < 1
    print('triangle invariant masses equal, incorrect row rejected')
    print('fresh and held nonconstant eigenvalues', second(U), second(U0))


def sphere():
    # Sampled character projection only. Neither tail nor roundoff certified.
    for b in (1., 3., 6.):
        def I(j):
            return fsum((b/2)**(j+2*p)/(factorial(p)*factorial(j+p))
                        for p in range(40))

        order = 60
        n = 160
        a = [I(j)/I(1) for j in range(1, order+1)]
        rows = []
        for i in range(1, n):
            t = i*pi/n
            chars = [sin(j*t)/sin(t) for j in range(1, order+1)]
            root = fsum(j*sqrt(v)*c for j, (v, c) in enumerate(zip(a, chars), 1))
            rows.append((2*sin(t)**2/n, root, chars, exp(b*cos(t))*b/(2*I(1))))
        assert min(r for _, r, _, _ in rows) > 0
        assert abs(fsum(w*r for w, r, _, _ in rows)-1) < 1e-11
        coeff = [fsum(w*r*cs[i] for w, r, cs, _ in rows)/(i+1)
                 for i in range(order)]
        err = max(abs(fsum(j*c*c*t for j, (c, t) in enumerate(zip(coeff, cs), 1))-k)
                  for _, _, cs, k in rows)
        assert err < 1e-9
        print('beta', b, 'sampled convolution max error below 1e-9')


if __name__ == '__main__':
    signs()
    sphere()
    # Independent finite m-cycle ratios by geometric summation.
    from math import expm1
    for m in (10,100,1000,10000):
        a = 1/m
        q = []
        for power, edges in [(2,m),(2,1),(3,m)]:
            u = edges*a**power
            x = exp(-u)
            q.append(-expm1(-u)/(1-(1-a)*x))
        assert abs(q[0]-0.5)<1/m and abs(q[1]-q[2])<1e-10 and q[1]<1/m
        print("cycle",m,"fresh held static",*(round(x,7) for x in q))
