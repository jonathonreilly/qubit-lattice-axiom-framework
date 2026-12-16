"""PH35. Exact small tests and floating controls. No simulation."""
import cmath
import itertools
import math
from fractions import Fraction as Q

# Count the minimal Taylor supports directly by simple cycles, all directions.
n = 6
directions = tuple((i, t) for i in range(3) for t in (-1, 1))

def step(x, e):
    i, t = e
    return tuple((y + t * (j == i)) % n for j, y in enumerate(x))

def circuits(k):
    root = (0, 0, 0)
    total = 0
    for word in itertools.product(directions, repeat=k):
        vertices = [root]
        for e in word:
            vertices.append(step(vertices[-1], e))
        if vertices[-1] == root and len(set(vertices[:-1])) == k:
            total += 1
    return Q(n**3 * total, 2 * k)

assert circuits(3) == 0 and circuits(4) == 3*n**3
# In the SU(2) fundamental one-link multiplier the linear coefficient
# is E[Re(U)^2]=1/4 by permutation symmetry of the four coordinates.
b = 4
N = 4*b
assert 2 * circuits(4) * Q(1,4)**N == 6*n**3 * Q(1,4)**N

# Exact contact order for the two-state control, with t=exp(alpha z)-1.
# Common normalization removed, the eigenvalues are (2+t)^4 and t^4.
def mul(a, b):
    c = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c

def partition(k):
    p = [math.comb(k,j) * 2**(k-j) for j in range(k+1)]
    p[k] += 1
    return p

def contact(k):
    a = mul(partition(k), partition(k))
    d = [x-y for x,y in zip(a,partition(2*k))]
    return next(i for i,x in enumerate(d) if x), d[k]

assert contact(N) == (N,2**(N+1))
assert contact(3*b)[0] < N  # shortening the fundamental loop breaks the test

# A matched pair. Check the real endpoint derivative and direct integral
# by independent midpoint quadrature, and test omission of Taylor correction.
r = 0.76
v, h = 0.58+0.28j, 0.002-0.003j

def primitive(v):
    return math.log(abs(1-r/v)) + sum(((r/v)**j/j).real for j in range(1,N))

def integral(f):
    k = 4000
    return sum(f((j+0.5)/k) for j in range(k))/k

err = primitive(v+h) - primitive(v)
slope = integral(lambda t: (h*(r/(v+t*h))**N/(v+t*h-r)).real)
direct = integral(lambda t: (r*((r*t/(v+h))**(N-1)/(r*t-v-h)
                                  -(r*t/v)**(N-1)/(r*t-v))).real)
assert abs(slope - err) < 1e-8 and abs(direct - err) < 1e-5
assert abs(err - math.log(abs((1-r/(v+h))/(1-r/v)))) > 1e-3

# Closed-form zeros of the hidden two-state control at alpha'=2.
j = 3
z = cmath.atanh(cmath.exp(1j * math.pi*(2*j+1)/N))
assert abs(z.imag - math.pi/4) < 1e-13
assert abs(1+cmath.tanh(z)**N) < 1e-12
assert abs(1+cmath.tanh(z)**(2*N)) > 1
for L in [10**4,10**6]:
    beta = math.log(L)
    u = round(L*beta)
    log_lambda = 4*math.log1p(-2/(L+1))
    log_hidden = 4*math.log1p(-2/(L**2+1))
    assert abs(-u*log_lambda/beta-8) < 1e-4
    assert math.log1p(math.exp(u*log_hidden)) > 0.68
print('cycles', int(circuits(4)), 'contact', N, 'mutant', 3*b)
print('pair endpoint %.8g quadrature error %.3g' % (err, abs(direct-err)))
print('critical exponent 8 and hidden pole controls passed')
