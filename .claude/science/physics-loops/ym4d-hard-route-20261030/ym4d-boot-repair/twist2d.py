#!/usr/bin/env python3
# Exact rational falsifier for row 2161. Single process, single thread, no floats.
from fractions import Fraction as Fr
from math import factorial
N = 22  # series kept through beta^(N-1)
def mul(a, b):
    c = [Fr(0)] * N
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j >= N: break
                if y: c[i + j] += x * y
    return c
def powr(a, n):
    r = [Fr(1)] + [Fr(0)] * (N - 1)
    for _ in range(n): r = mul(r, a)
    return r
def der(a):  # derivative, top coefficient lost (handled by using N+2 internally)
    return [a[i + 1] * (i + 1) for i in range(len(a) - 1)] + [Fr(0)]
def inv(a):
    b = [Fr(0)] * N; b[0] = 1 / a[0]
    for n in range(1, N):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b
def add(*xs): return [sum(v) for v in zip(*xs)]
def sc(c, a): return [c * x for x in a]
def shift(a): return [Fr(0)] + a[:-1]  # multiply by beta
# k_d = 2 I_d(beta)/beta, kept to degree N+1 so two derivatives stay exact to degree N-1
NN = N + 2
def kfull(d):
    a = [Fr(0)] * NN
    k = 0
    while 2 * k + d - 1 < NN:
        a[2 * k + d - 1] = Fr(2, 2 ** (2 * k + d) * factorial(k) * factorial(k + d)); k += 1
    return a
def d1(a): return [a[i + 1] * (i + 1) for i in range(len(a) - 1)]
DM = N + 3
K, K1, K2 = {}, {}, {}
for d in range(1, DM + 1):
    f = kfull(d); g = d1(f); h = d1(g)
    K[d] = f[:N]; K1[d] = g[:N]; K2[d] = (h + [Fr(0)] * N)[:N]
ok = True
# F2 normalisations
Mm = {0: Fr(1)}
for j in range(1, 10, 2): Mm[j + 1] = Fr(j, j + 3) * Mm[j - 1]
print("M2,M4,M10 =", Mm[2], Mm[4], Mm[10]); ok &= (Mm[2] == Fr(1, 4) and Mm[10] == Fr(21, 512))
u1 = mul(K1[1], inv(K[1]))
print("one-face z'/z:", u1[:6]); ok &= (u1[:5] == [0, Fr(1, 4), 0, Fr(-1, 96), 0])
# one-face moments and the collision defect  -3E[x^2] + beta E[x(1-x^2)] = -(1-E[x^2])
ex2 = mul(K2[1], inv(K[1])); k3 = d1(d1(d1(kfull(1)))); ex3 = mul((k3 + [Fr(0)] * N)[:N], inv(K[1]))
lhs = add(sc(-3, ex2), shift(add(u1, sc(-1, ex3)))); rhs = add([Fr(-1)] + [Fr(0)] * (N - 1), ex2)
dd = [a - b for a, b in zip(lhs, rhs)][:N - 3]
print("one-face collision identity residual zero:", all(x == 0 for x in dd), " defect leading 1-E[x^2] =", -rhs[0]); ok &= all(x == 0 for x in dd)
# F3: 2D torus, M faces, sector sign eps_d = 1 or (-1)^(d-1)
M = 16
def sector(tw):
    eps = lambda d: (-1) ** (d - 1) if tw else 1
    Z = [Fr(0)] * N; U = [Fr(0)] * N; X2 = [Fr(0)] * N; XX = [Fr(0)] * N; R = [Fr(0)] * N
    for d in range(1, DM):
        pm1 = powr(K[d], M - 1); pm2 = powr(K[d], M - 2)
        Z = add(Z, sc(eps(d), mul(pm1, K[d]))); U = add(U, sc(eps(d), mul(pm1, K1[d])))
        X2 = add(X2, sc(eps(d), mul(pm1, K2[d]))); XX = add(XX, sc(eps(d), mul(pm2, mul(K1[d], K1[d]))))
        for dp in (d - 1, d + 1):
            if dp >= 1:
                R = add(R, sc(Fr(eps(d) * dp, 2 * d), mul(pm2, mul(K[dp], K[dp]))))
    zi = inv(Z)
    return [mul(a, zi) for a in (U, X2, XX, R)], Z
(U0, A0, B0, R0), Z0 = sector(False)
(Ut, At, Bt, Rt), Zt = sector(True)
def resid(U, A, B, R):
    one = [Fr(1)] + [Fr(0)] * (N - 1)
    return add(sc(-3, U), shift(add(one, sc(-1, A), R, sc(-1, B))))
r0 = resid(U0, A0, B0, R0); rt = resid(Ut, At, Bt, Rt)
print("SD residual periodic zero through beta^%d:" % (N - 1), all(x == 0 for x in r0))
print("SD residual twisted  zero through beta^%d:" % (N - 1), all(x == 0 for x in rt))
ok &= all(x == 0 for x in r0) and all(x == 0 for x in rt)
D = [a - b for a, b in zip(U0, Ut)]
first = next(i for i, x in enumerate(D) if x != 0)
print("u_per - u_tw first nonzero: beta^%d coefficient %s; expected 2/4^16 = %s" % (first, D[first], Fr(2, 4 ** 16)))
ok &= (first == 15 and D[first] == Fr(2, 4 ** 16))
print("periodic 2D u:", U0[:6])
# control: a WRONG sector sign (eps=-1 on d=2 only) must break SD or not? (it is a different exact combination; report)
print("ALL PASS" if ok else "FAIL")
