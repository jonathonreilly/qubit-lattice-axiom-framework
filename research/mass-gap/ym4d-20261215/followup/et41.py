"""ET41 finite control. Python 3, standard library. No Wilson data."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, prod

bits = (-1, 1)
N, B, u = 2, 2, 2
strings = tuple(product(bits, repeat=N))
orient = (1, -1)  # a fixed public list
A = F(1, 20)


def R(x, y, t=1):
    return (1 + F(x * y, 2**t)) / 2


def l(x):
    return 1 + A * x


def f(x, t=B):
    return 1 + A * x * F(1, 2**t)


def pair(v, w, t):
    return sum(v[x] * R(x, y, t) * w[y] / 2 for x in bits for y in bits)


def mark(x, y, i):
    return orient[i] * F(x - y, 2)


def coins(x, y, s):
    return prod((1 + s[i] * mark(x, y, i) / 2) / 2 for i in range(N))


# Enumerate complete stationary histories with true tilt and shared path.
P = {(s, t): F(0) for s in strings for t in strings}
c = F(0)
for xs in product(bits, repeat=2 * B + u + 1):
    mass = (l(xs[0]) * l(xs[-1]) / 2
            * prod(R(x, y) for x, y in zip(xs, xs[1:])))
    c += mass
    for s, t in P:
        P[s, t] += (mass * coins(xs[B], xs[B-1], s)
                    * coins(xs[B+u], xs[B+u+1], t))
P = {st: p / c for st, p in P.items()}
assert sum(P.values()) == 1
a = {s: sum(P[s, t] for t in strings) for s in strings}
Q = {(s, t): a[s] * a[t] for s, t in P}
assert all(P[s, t] == P[t, s] for s, t in P)

# Reconstruct the same experiment by transferring conditional coin arrays.
def V(j):
    return {x: sum(R(x, y) * f(y, 1) * j(x, y) for y in bits) for x in bits}


fv = V(lambda x, y: 1)
assert fv == {x: f(x) for x in bits}
assert c == pair(fv, fv, u)
d = {s: V(lambda x, y: coins(x, y, s)) for s in strings}
assert all(P[s, t] == pair(d[s], d[t], u) / c for s, t in P)
s0 = pair(fv, fv, 0)
reference = {s: pair(d[s], fv, 0) / s0 for s in strings}
assert reference != a  # the cancelling product is not the null marginal

walsh = {}
for mask in product((0, 1), repeat=N):
    J = [i for i, j in enumerate(mask) if j]
    walsh[mask] = sum(a[s] * prod(s[i] for i in J) for s in strings)
    v = V(lambda x, y: prod(mark(x, y, i) for i in J))
    assert walsh[mask] == pair(v, fv, u) / (2**len(J) * c)
collision = sum(x*x for x in walsh.values())
assert collision == 2**N * sum(v*v for v in a.values())
assert walsh[1, 1] != walsh[1, 0] * walsh[0, 1]  # fresh path per site
assert walsh[1, 1]**2 > 0   # sharing orientation preserves it
assert sum(F(i*j, 4) * walsh[1, 1] for i in bits for j in bits)**2 == 0

p = {}
for i in range(N):
    for s in strings:
        prefix = [t for t in strings if t[:i] == s[:i]]
        prob = sum(a[t] for t in prefix)
        assert F(1, 4)**i <= prob <= F(3, 4)**i
        p[i, s] = sum(a[t] * t[i] for t in prefix) / prob


def score(s, t):
    return sum((s[i]-p[i, s])*(t[i]-p[i, t]) for i in range(N)) / N


S = sum(q * score(*st) for st, q in P.items())
assert sum(q * score(*st) for st, q in Q.items()) == 0
W = comb = F(0)
for i in range(N):
    g = V(lambda x, y: mark(x, y, i))
    W += pair(g, g, 0) / N  # band contains both levels
    v = {x: sum((s[i]-p[i, s])*d[s][x] for s in strings) for x in bits}
    comb += pair(v, v, u) / (N*c)
assert S == comb
D = sum(float(q) * log(q*2**N) for q in a.values())
I = sum(float(q) * log(q/Q[st]) for st, q in P.items())
err = sum((f(x)-f(x, B+u))**2 for x in bits) / 2
mu = max(0., float(W/(8*c)-err/c) - 4*D/N) / 2**u
assert 0 < mu < float(S)
assert D <= log(collision)
assert N*mu**2/32 <= I <= log(1 + 2**(-2*u)) + 2*log(s0/c)
assert sum(q for st, q in P.items() if score(*st) >= mu/2) >= mu/8
assert sum(q for st, q in Q.items() if score(*st) >= mu/2) <= exp(-N*mu**2/128)
print("c", c, "W", W, "collision", collision)
print("true ++", a[1, 1], "reference ++", reference[1, 1])
print("shared-path product", walsh[1, 1], "redrawn", walsh[1, 0]*walsh[0, 1])
print("D %.10g I %.10g mean %.10g lower %.10g" % (D, I, S, mu))
# Exact late-weight test in rational time units, eigenvalues 1/2 and 1-1/L.
L = 2**16
def ret(t):
    return F(1, 2)**t + F(1, L**8) * F(L-1, L)**t
wait = 16*16
assert ret(1)/ret(0) < F(51, 100) and ret(wait+1)/ret(wait) > F(999, 1000)
print("one-step ratios %.9g %.9g" % (ret(1)/ret(0), ret(wait+1)/ret(wait)))
