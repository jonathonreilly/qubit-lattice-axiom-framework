"""Exact local checks for MC104, Python 3 with SymPy. No sampling."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import factorial
import sympy as s

# One varied SU(2) link in a plaquette, the other three links identity.
# Test the weighted integration-by-parts square by direct Haar integration of
# each Taylor coefficient. The common e^(-beta) drops out on both sides.
x = s.symbols("u:4")
w, a, b, c = x
beta = s.symbols("beta")
generators = ((-a, w, -c, b), (-b, c, w, -a), (-c, -b, a, w))
colors = range(3)

def X(i, poly):
    return sum(d * s.diff(poly, z) for z, d in zip(x, generators[i]))

def Y(i, poly):
    return -X(i, poly) + beta * X(i, 1-w) * poly

def haar_monomial(powers):
    if any(n % 2 for n in powers):
        return F(0)
    p = tuple(n//2 for n in powers)
    return F(reduce(lambda z, n: z * factorial(2*n)//factorial(n), p, 1),
             4**sum(p) * factorial(sum(p)+1))

def series(poly, degree=6):
    terms = s.Poly(poly, beta, *x).terms()
    return tuple(sum(F(int(coeff), factorial(n-k)) *
                     haar_monomial((e[0]+n-k, *e[1:]))
                     for (k, *e), coeff in terms if k <= n)
                 for n in range(degree+1))

v = (a+b*c+w*c, b+a*w+c, c*b+w*b+a+1)
raw = sum(Y(i, v[i]) for i in colors)
direct = series(raw**2)
hess = sum(beta*v[i]*v[j]*X(i, X(j, 1-w)) for i,j in product(colors, repeat=2))
pair = sum(X(j,v[i])*X(i,v[j]) for i,j in product(colors, repeat=2))
bracket = sum(v[i]*(X(i,X(j,v[j]))-X(j,X(i,v[j]))) for i,j in product(colors, repeat=2))
assert direct == series(hess+pair-bracket)
assert direct != series(hess+pair)
assert direct != series(hess-bracket)
W = w+a*b+b*w
mixed = series(raw*W*a)
assert mixed == series(sum(v[i]*X(i, W*a) for i in colors))
assert mixed != series(sum(v[i]*W*X(i,a) for i in colors))
print("one-link Haar adjoint square and differentiated multiplier through order six")
print("unnormalized square coefficients", *(str(z) for z in direct))

# Quaternion paths. The two endpoint products are built separately from
# the sum of local plaquette differences. Drop the real defect as a control.
def mult(p, q):
    w,x,y,z = p
    a,b,c,d = q
    return (w*a-x*b-y*c-z*d, w*b+x*a+y*d-z*c,
            w*c-x*d+y*a+z*b, w*d+x*c-y*b+z*a)

unit = (1,0,0,0)
def prod(path):
    return reduce(mult,path,unit)

def inv(p):
    return (p[0], -p[1], -p[2], -p[3])

def minus(p, q):
    return tuple(a-b for a,b in zip(p,q))

def point(i):
    t = (2*i-5, i*i+1, 3-i)
    r = sum(a*a for a in t)
    return (F(1-r,1+r), *(F(2*a,1+r) for a in t))

n = 11
g = [point(i) for i in range(n)]
h = [point(i+n) for i in range(n)]
u = [point(i+2*n) for i in range(n+1)]
diff = minus(prod(g+[u[-1]]),prod([u[0]]+h))
full, imag = [], []
for j in range(n):
    p = prod([g[j],u[j+1],inv(h[j]),inv(u[j])])
    for dest, term in [(full,minus(p,unit)),(imag,(0,*p[1:]))]:
        dest.append(prod(g[:j]+[term,u[j]]+h[j:]))
assert tuple(map(sum,zip(*full))) == diff
assert tuple(map(sum,zip(*imag))) != diff
print("strip telescoping with noncommuting links, real defect deletion rejected")

# Every incoming positive arm is strict before its last point, including
# paths with vanishing coordinate runs. Thus two starts cannot mutually
# occur on the opposite arms. Removing orientation defeats this fact.
def starts(source, target):
    y = list(source)
    for i in range(4):
        while y[i] < target[i]:
            yield tuple(y)
            y[i] += 1

edges = set()
for target in product(range(4), repeat=4):
    for source in product(*(range(t+1) for t in target)):
        arm = list(starts(source,target))
        assert target not in arm
        assert len(set(arm)) == sum(target)-sum(source)
        edges.update((p,target) for p in arm)
assert edges and not any((q,p) in edges for p,q in edges)
print("positive arm strict incidence pairs", len(edges))

# One continuous decreasing radial profile, bounded at both ends.
# Direct dyadic differences and the independently evaluated endpoints.
def U(t):
    return 1/(F(3,7)+t*t) + 1/(F(1,9)+2*t*t)

k = F(1,64)
hs = [k/2**j for j in range(48)]
terms = [U(h)-U(2*h) for h in hs]
assert all(t>0 for t in terms)
assert sum(terms) == U(hs[-1])-U(2*k)
assert sum(terms) != U(hs[-1])-U(k)
assert sum(U(h/2)-U(2*h) for h in hs) == U(hs[-1]/2)+U(hs[-1])-U(k)-U(2*k)
print("one- and two-step telescoping, missing first shell rejected")
