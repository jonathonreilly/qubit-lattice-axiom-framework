"""TT63 self-checks. Exact rational conditioning, then floating comparisons."""
from fractions import Fraction as F
from math import atanh, cos, cosh, exp, log, pi, sin, sinh, tanh


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def inverse(a):
    n = len(a)
    m = [list(row) + [F(i == j) for j in range(n)]
         for i, row in enumerate(a)]
    for i in range(n):
        c = m[i][i]
        m[i] = [x/c for x in m[i]]
        for j in range(n):
            if i != j:
                m[j] = [u - m[j][i]*v for u, v in zip(m[j], m[i])]
    return [x[n:] for x in m]


def entropy_test():
    # Half-arc transfer is a power of t I + (1-t) vv^T/<v,v>.
    B, t, v = 8, F(3, 5), [1, 4, 2, 3]
    K = [[(1-t**(B//2))*F(a*b, dot(v, v)) + (a == b)*t**(B//2)
          for a in v] for b in v]
    Z = sum(dot(row, row) for row in K)
    assert Z == 1 + 3*t**B
    P = [[a*a/Z for a in row] for row in K]
    h = [sum(row) for row in P]
    I = sum(float(p)*log(p/(h[x]*h[y])) for x, row in enumerate(P)
            for y, p in enumerate(row))
    d = 2/B
    moment = sum(float(p)*float(p/(h[x]*h[y]))**d
                 for x, row in enumerate(P) for y, p in enumerate(row))
    upper = log(1+3*t**(B-2)) - (1-d)*log(Z)
    assert log(Z) <= I <= log(moment)/d <= upper/d
    # Prefix chain on the two binary coordinates, local Haar density is 2p.
    chain, W, copy = 0.0, F(0), F(0)
    for i in range(2):
        for prefix in range(1 << i):
            ix = [x for x in range(4) if x >> (2-i) == prefix]
            pm = sum(h[x] for x in ix)
            for y in range(4):
                m = sum(P[x][y] for x in ix)
                for u in [0, 1]:
                    jx = [x for x in ix if (x >> (1-i)) % 2 == u]
                    p = sum(h[x] for x in jx)/pm
                    q = sum(P[x][y] for x in jx)/m
                    chain += float(m*q)*log(q/p)
                    W += m*(q-p)**2
                    copy += m*(q*(1-p)**2 + (1-q)*p*p)
    assert abs(chain-I) < 1e-13 and copy > W > 0
    print(f"two-letter G={log(Z):.8f} I={I:.8f} Renyi-upper={upper/d:.8f}")
    print(f"conditional square={float(W):.8f} same-draw error gives {float(copy):.8f}")


def sphere(k, n):
    # Two opposite staple directions, fair before observing the link.
    nodes = [(cos(pi*i/n), 2*sin(pi*i/n)**2/n) for i in range(1, n)]
    Z = sum(w*exp(k*x) for x, w in nodes)
    W, I, V, bad = 0., 0., 0., 0.
    for x, w in nodes:
        q, p = exp(k*x)/Z, cosh(k*x)/Z
        I += w*q*log(q/p)
        W += w*(q-p)**2
        V += w*q*(k*(1-tanh(k*x)))**2*(1-x*x)
        # Differentiated density divided by density, independently of tanh.
        bad += w*q*(1-x*x)*(k - k*sinh(k*x)/(Z*p))**2
    assert abs(V-bad) < 1e-12
    a, b = exp(-2*k), exp(k)
    assert W/(2*b) <= I <= min(W/(2*a), b*b*V/(3*a*a))
    assert V <= 3*k
    return W, I, V


def gaussian_exact(n, t):
    # Invert the cyclic precision; condition the zero score using raw Grams.
    B, diag = 2*n, t+1/t
    Q = [[diag if i == j else -F((i-j) % B in (1, B-1))
          for j in range(B)] for i in range(B)]
    M = inverse(Q)
    L = [-u for u in Q[0]]
    def cov(f, h):
        return dot(f, [dot(row, h) for row in M])
    def pred(order):
        gram = [[M[i][j] for j in order] for i in order]
        rhs = [dot(M[i], L) for i in order]
        co = [F(0)]*B
        for i, row in zip(order, inverse(gram)):
            co[i] = dot(rhs, row)
        return co
    def sub(x, y):
        return [a-b for a, b in zip(x, y)]
    base = pred([0])
    f = [None] + [sub(pred(sorted({0, j, B-j})), base) for j in range(1, n+1)]
    def sh(i):
        return (t**(-i)-t**i)/2
    def ch(i):
        return (t**(-i)+t**i)/2
    v = [None]+[cov(g, g) for g in f[1:]]
    for j in range(1, n+1):
        assert v[j] == 2*sh(1)*ch(n-j)/(ch(n)*sh(j))
        for m in range(j+1, n+1):
            assert cov(f[j], f[m]) == v[m]
    for j in range(2, n):
        group = [j, B-j]
        div = [sum(f[j][i]*Q[i][k] for i in group) for k in range(B)]
        A = sum(f[j][i]**2 for i in group)
        C = cov(div, div)
        prev, after = sub(f[j], f[j-1]), sub(f[j], f[j+1])
        assert cov(prev, div) == cov(after, div) == A and cov(prev, after) == 0
        assert A*A*(1/(v[j-1]-v[j])+1/(v[j]-v[j+1])) <= C
        assert A*A/(C*v[j]) == sh(1)*ch(n)/(2*ch(1)*sh(j)*ch(n-j))
    print(f"Gaussian precision inverse B={B} transfer={t} terminal={float(v[n]):.9g}")


def gaussian_rate(n, g):
    # Use an equivalent stable formula, including at n*g large.
    r = [tanh(g)*(1/tanh(j*g)+tanh((n-j)*g))/2 for j in range(2, n)]
    rate = sum(atanh(x) for x in r)/n
    actual = (log(cosh((n-1)*g))+log(sinh(n*g)/sinh(g)))/(2*n)
    assert 0 < rate <= actual + 1e-12
    return rate, actual


if __name__ == "__main__":
    entropy_test()
    print("single-link S3 W,I,V", " ".join(f"{x:.8f}" for x in sphere(2, 160)))
    assert max(abs(x-y) for x, y in zip(sphere(2, 80), sphere(2, 160))) < 1e-11
    gaussian_exact(7, F(3, 4))
    gaussian_exact(8, F(31, 32))
    for n in (32, 256, 2048):
        for g in (0.12, 1/(2*n)):
            rate, actual = gaussian_rate(n, g)
            print(f"B={2*n:4d} frequency={g:.8f} derivative={rate:.8f} direct={actual:.8f}")
