"""OD53 finite algebra and controls. No Wilson data."""
from cmath import exp
from fractions import Fraction as Q
from math import asin, cos, e, sinh

# Signed permutations represented on a pair with distinct absolute entries.
start = (1, 2)
generators = (lambda z: (z[0], -z[1]), lambda z: (z[1], z[0]))
words = {start: ()}
for _ in range(4):
    for z, word in list(words.items()):
        for j, g in enumerate(generators):
            words.setdefault(g(z), word + (j,))
assert len(words) == 8 and max(map(len, words.values())) == 4
coeff = {z: 0 for z in words}
for word in words.values():
    z = start
    for j in word:
        y = generators[j](z)
        assert generators[j](y) == z
        coeff[z] += 1
        coeff[y] -= 1
        z = y
assert all(c == 8 * (z == start) - 1 for z, c in coeff.items())
print("square order and maximal generator length", len(words), max(map(len, words.values())))

# Use the largest allowed lattice momentum at the sampled energies.
floor = e**(-.5) * cos(1)
worst = 1.
for L in (2, 3, 11, 31, 100):
    r = .25/L
    for i in range(1, 20):
        E = r*i/19
        p = 2*asin(sinh(E/2))
        assert 0 < p <= 2*E
        for t, x, pitch in ((0, 1, 2), (1, 0, 1), (1, 1, 2), (1, -1, 1)):
            worst = min(worst, sum(exp(pitch*j*(-t*E+1j*x*p)).real for j in range(L))/L)
assert worst > floor
assert abs(sum(exp(2j*3.141592653589793*j/11) for j in range(11))) < 1e-12
print("least sampled real multiplier, proved floor", worst, floor)

# A normalized massless spectral control E exp(-E)dE has cumulative <= r^2/2.
# Its Laplace transform at 2w is 1/(1+2w)^2. Compare absolute and relative loss.
def ret(w):
    return Q(1, (1+2*w)**2)
for w in (1, 10, 10**6):
    ratio = ret(w+1)/ret(w)
    assert Q(1, 10**30)*ret(w+1)/(Q(1, 10**30)*ret(w)) == ratio
    assert 1-ratio <= Q(2, w)
    print("wait, return, massless ratio, unit mass shifted ratio",
          w, float(ret(w)), float(ratio), float(ratio)/e**2)
assert ratio > Q(99999, 100000)

# D4 interpolation at nonzero frequency. Use arbitrary independent inputs
# for the eight group elements. Products of integer matrices encode offsets.
from math import sin
def interpolation(H, p, h, x):
    vals = {}
    for k, key in enumerate(words):
        row = [(int(abs(y)==1)*(1 if y>0 else -1),
                int(abs(y)==2)*(1 if y>0 else -1)) for y in key]
        (u, v), (s, t) = row
        vals[u,v,s,t] = complex(k+1, (k*k)%5)
    def avg(j, y):
        return sum(f*exp((j*h*u-y*v)*H+1j*(-j*h*s+y*t)*p)
                   for (u,v,s,t), f in vals.items())/8
    a, c = exp(-h*H), cos(h*p)
    q = [-a, 1+2*a*c, -2*c-a, 1]
    d = (exp(h*H)-a)*((exp(h*H)-1)**2+2*exp(h*H)*(1-c))
    assert d.real >= 2*(h*H)**3
    def lhs(y):
        return 8*sum(q[j]*avg(j,y) for j in range(4))
    f, g = vals[1,0,0,1], vals[1,0,0,-1]
    for y in [0,x]:
        assert abs(lhs(y)-d*(exp(1j*y*p)*f+exp(-1j*y*p)*g)) < 1e-10
    assert abs(lhs(x)-cos(x*p)*lhs(0)-1j*sin(x*p)*d*(f-g)) < 1e-10
    return abs(d*sin(x*p))
for k in (0,1,3,6):
    p = .5*10**(-k)
    print("momentum, odd multiplier", p, interpolation(1,p,.25,.5))
assert interpolation(1,0,.25,.5) == 0
