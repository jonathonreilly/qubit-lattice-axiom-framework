"""CR123. Exact finite regression, filter and row checks. No Wilson limit."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product

def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

# Six equiprobable orientations integrate the first two angular moments.
x = [(F(3, 5), *(F(4*s*(j == i), 5) for j in range(3)))
     for s, i in product((-1, 1), range(3))]
assert mul(x[0], x[1]) != mul(x[1], x[0])
a = sum(q[0] for q in x)/len(x)
d = (4*a*a-1)/3
start = (F(1), F(0), F(0), F(0))
states = {start: 1}
for n in range(1, 6):
    nxt = defaultdict(int)
    for p, count in states.items():
        # Falsify an abelian replacement by the two parallel imaginary inputs.
        assert any(mul(p, q)[0] != p[0]*q[0] for q in x) or p[0]**2 == 1
        assert sum(mul(p, q)[0] for q in x) == 6*a*p[0]
        for q in x:
            nxt[mul(p, q)] += count
    states = nxt
    moment = sum(k*p[0]**2 for p, k in states.items())/6**n
    assert moment == (1+3*d**n)/4
    if n > 1:
        assert moment != a**(2*n)

for j in range(65):
    z = F(j, 64)
    u, v = F(0), F(1)
    for t in range(1, 33):
        B = z*v/t
        assert (1-B)**2 <= 2*t*t*(1-z)
        assert (1-z*z)*v*v/t**2 <= min(2*(1-z), F(1, t*t))
        u, v = v, 2*z*v-u

for r in (F(1, 2), F(7, 8), F(99, 100)):
    b = F(7, 3)
    mass2 = r+1/r-2
    sigma2 = 1/(b*(1/r-r))
    for j in range(5):
        def cov(t):
            return sigma2*r**abs(t)
        assert b*((2+mass2)*cov(j)-cov(j-1)-cov(j+1)) == (j == 0)
    for p in (mass2, 2+mass2, 4+mass2):
        q, delta = F(3, 2), F(1, 128)
        v = 1/(b*p)
        k = 1-delta*q*p
        noise = delta*q*(2-delta*q*p)/b
        assert k*k*v+noise == v and k*v == v-delta*q/b
        assert k*k*v+2*delta*q/b != v
for m in (3, 10, 65):
    # Normalized tent on a square, Dirichlet edges counted once.
    w = [min(i, m-i) for i in range(m+1)]
    q = F(2*sum((x-y)**2 for x, y in zip(w, w[1:])), sum(x*x for x in w))
    assert 10 <= m*m*q <= 30
print("CR123 exact filter, quaternion moments and Gaussian row checks passed")
