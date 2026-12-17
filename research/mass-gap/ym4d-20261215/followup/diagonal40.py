"""DT40 finite diagnostics. OpenAI GPT-6.3 Astra max. No SU(2) measurements."""
from collections import Counter
from itertools import product
from math import comb, cosh, exp, factorial, log, prod
import numpy as np


def convolution(a, b):
    out = Counter()
    for (x, t), u in a.items():
        for (y, s), v in b.items():
            out[x+y, t+s] += u*v
    return {k: v for k, v in out.items() if v}


def power(a):
    b = {(0, 0): 1}
    for _ in range(4):
        b = convolution(a, b)
    return b


for ex, et in product((-1, 1), repeat=2):
    target = {(0, 2*et*j): (-1)**j * comb(4, j) for j in range(5)}
    plus = {(0, 0): 1, (ex, et): -1}
    minus = {(0, 0): 1, (-ex, et): -1}
    shifted = convolution({(ex, et): 1}, minus)
    assert power({k: plus.get(k, 0)+shifted.get(k, 0)
                  for k in set(plus)|set(shifted)}) == target
    assert power({k: plus.get(k, 0)+minus.get(k, 0)
                  for k in set(plus)|set(minus)}) != target
print("4 orientations, fourth powers exact. Dropping the shift changes all 4.")


# Integer nearest-neighbor Ising weights on a 6 x 6 torus. The axial
# transfer attaches row bonds at the input end. D advances by (1,1).
n = 6
states = list(product((-1, 1), repeat=n))
def weight(a, b):
    return 2 + int(a == b)


def matrix(entry):
    return np.array([[entry(a, b) for b in states] for a in states], dtype=object)


V = matrix(lambda a, b: prod(weight(a[j], a[j-1])*weight(a[j], b[j])
                              for j in range(n)))
H = matrix(lambda a, b: prod(weight(a[j], b[j])*weight(a[j], b[(j+1) % n])
                              for j in range(n)))
D = H @ H.T
S = matrix(lambda a, b: int(a == b[n//2:]+b[:n//2]))
I = np.eye(len(states), dtype=object)
spin = np.array(states, dtype=object).T
V2 = V @ V
V3 = V2 @ V
D2 = D @ D
Z = np.trace(V3 @ V3)
W = np.trace(D2 @ D)
upper = np.trace(V3)**2
assert Z == np.trace(D2 @ D @ S)
assert Z < W <= upper


def diagonal_pair(t1, t2, closure):
    # A_j[k] is the spin at (x,t)=(k+j,j-k) on level z=x+t=2j.
    values = [[1]*len(states) for _ in range(3)]
    for x, t in [(0, t1), (2, t2)]:
        j = (x+t) % n // 2
        values[j] = values[j]*spin[(x-j) % n]
    a, b, c = [np.array(row, dtype=object)[:, None]*D for row in values]
    return np.trace((a @ b @ c) @ closure)


def axial_pair(t1, t2):
    gap = ((t2-t1) % n)//2
    p = [I, V2, V2 @ V2, V3 @ V3]
    return np.sum((spin[0][:, None]*p[gap]) * (spin[2][:, None]*p[3-gap]).T)


def marked(pair):
    terms = [(-1)**i*comb(4, i) for i in range(5)]
    table = {(i, j): pair(2*i, 2*j) for i, j in product(range(3), repeat=2)}
    return sum(c*d*table[i % 3, j % 3] for i, c in enumerate(terms)
               for j, d in enumerate(terms))


J = marked(axial_pair)
Jshift = marked(lambda i, j: diagonal_pair(i, j, S))
Jplain = marked(lambda i, j: diagonal_pair(i, j, I))
assert J == Jshift and J != Jplain and J != 0
print("ordinary, skew, square of shorter trace", Z, W, upper)
print("two temporal differences, ordinary, shifted, unshifted", J, Jshift, Jplain)


# Short cyclic grid, including repeated positions and ordering at the seam.
def cost(p, m):
    out = 1.
    for i, x in enumerate(p):
        d = min(min((x-y) % m, (y-x) % m) for j, y in enumerate(p) if i != j)
        out *= (1+d)**(-4/3)
    return out


m = 12
independent = sum(cost(p, m) for p in product(range(m), repeat=4))/m**4
repeated = sum(cost(p+p, m) for p in product(range(m), repeat=2))/m**2
assert 0 < independent < repeated == 1
print("nearest cost, independent and repeated", f"{independent:.9f}", repeated)


# A single reversible field with two cells, each with two possible readings.
# The endpoint is in the full band of this finite control.
R = np.array([[.75, .25], [.25, .75]])
g = np.array([1.4, -.2])
h = abs(np.linalg.solve(R, g))
h /= np.sqrt(h @ h/2)
f = R @ h
F = np.array([[[[.5, 1], [-.25, .6]], [[.8, .3], [.5, -.7]]],
              [[[-1, .5], [.75, .4]], [[.6, -.2], [-.5, .9]]]])
orders = (2, 4)
paths = []
for x, y, z, b in product(range(2), repeat=4):
    mass = .5*f[x]*f[b]*R[x, y]*(R @ R)[y, z]*R[z, b]
    values = np.mean(F[:, :, y, x]*F[:, :, z, b], axis=1)
    paths.append((mass, values))
atom = 1-sum(p for p, s in paths)
assert atom >= 0
paths.append((atom, np.zeros(2)))
moment = sum(p*prod(s**orders) for p, s in paths)
A = np.zeros((2, 2))
C = np.zeros((4, 4))
wrong = 0.
for choices in product(range(2), repeat=sum(orders)):
    K = R.copy()
    for i, j in enumerate(choices):
        K *= F[int(i >= orders[0]), j]
    y = K @ f
    A += np.outer(y, y)/2/2**len(choices)
    M = np.kron(K @ R, K @ R)
    C += M/2**len(choices)
    wrong += np.sum(M*M)/2**len(choices)
tr2 = np.trace(A @ A)
np.testing.assert_allclose([np.trace(A @ R @ R), np.linalg.norm(C @ np.kron(h, h))**2/4],
                           [moment, tr2], atol=1e-15, rtol=1e-13)
assert moment**3 <= np.trace(np.linalg.matrix_power(R, 6))*tr2
assert tr2 <= np.sum(C*C) < wrong
print("orders 2,4 moment and Tr A^2", f"{moment:.10g}", f"{tr2:.10g}")
print("HS square, average before and after", f"{np.sum(C*C):.10g}", f"{wrong:.10g}")

x = 1.7
generating = sum(p*prod(cosh(x*t) for t in s) for p, s in paths)
series = sum(x**(i+j)/factorial(i)/factorial(j) *
             sum(p*s[0]**i*s[1]**j for p, s in paths)
             for i, j in product(range(0, 24, 2), repeat=2))
mean_abs = sum(p*sum(abs(s)) for p, s in paths)
assert abs(generating-series) < 1e-13
assert exp(x*mean_abs)/4 <= generating
print("cosh integral and even series", f"{generating:.12g}", f"{series:.12g}")

L = 1024
for T in [0., 16*log(L)]:
    def ret(t):
        return exp(-t) + L**(-8)*exp(-t/L)
    ratio = ret(T+1)/ret(T)
    assert (ratio < .5 if T == 0 else ratio > .99)
    print("wait and return ratio", f"{T:.9g}", f"{ratio:.9g}")
