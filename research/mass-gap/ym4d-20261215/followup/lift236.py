"""FL236. Exact finite tests of the lift, matrix order and selected-link strip."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def transpose(a):
    return list(map(list, zip(*a)))


def mul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in transpose(b)]
            for row in a]


def scale(s, a):
    return [[s*x for x in row] for row in a]


def add(a, b):
    return [[x+y for x,y in zip(ra,rb)] for ra,rb in zip(a,b)]


def minus(a, b):
    return add(a, scale(-1, b))


def dot(x, y):
    return mul(transpose(x), y)[0][0]


def cheb(m, n, second=False):
    v = [eye, scale(2 if second else 1, m)]
    for _ in range(2,n+1):
        v.append(minus(scale(2, mul(m,v[-1])),v[-2]))
    return v[n]


def check_order(b, c, n, wrong=False):
    d = minus(b,c)
    rhs = mul(cheb(b,n-1,True),d)
    for j in range(1,n):
        u, t = cheb(b,n-1-j,True), cheb(c,j)
        term = mul(mul(u,t),d) if wrong else mul(mul(u,d),t)
        rhs = add(rhs,scale(2,term))
    return rhs == minus(cheb(b,n),cheb(c,n))


def det(m):
    if len(m)==1:
        return m[0][0]
    return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in m[1:]])
               for j,x in enumerate(m[0]))


eye = [[int(i==j) for j in range(3)] for i in range(3)]
j = [[1,0],[0,2],[0,0]]
a = mul(j,transpose(j))
h = [[1],[2],[1]]
nsite = 2
t = dot(h,h)/Q(nsite)
force = mul(transpose(j),h)
u = dot(force,force)/Q(nsite)
penalty = minus(scale(t,eye),scale(Q(1,nsite),mul(h,transpose(h))))
assert mul(penalty,h)==[[0]]*3
assert det(a)==0 and mul(a,h)!=[[0]]*3
for alpha in (Q(1),Q(1,7),Q(1,4096)):
    lifted = add(a,scale(alpha,penalty))
    assert mul(lifted,h)==mul(j,force)
    assert mul(add(a,scale(alpha*t,eye)),h)!=mul(j,force)
    lower = minus(lifted,scale(alpha*u/72,eye))
    for r in range(1,4):
        assert det([row[:r] for row in lower[:r]])>0
    for y in product(range(-2,3),repeat=3):
        col = [[x] for x in y]
        assert dot(col,mul(lower,col))>=0
    b = minus(scale(Q(1,64),add(a,scale(alpha*t,eye))),eye)
    c = minus(scale(Q(1,64),lifted),eye)
    assert all(check_order(b,c,k) for k in range(1,10))
    assert not check_order(b,c,2,wrong=True)
# Omitting alpha in the lower bound fails on the old kernel.
assert lifted[2][2]<u/72


def quat(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)


def conj(q):
    return (q[0],-q[1],-q[2],-q[3])


# In an oriented word U V W^{-1} Z^{-1}, W is the selected opposite link.
basis = [tuple(int(i==k) for i in range(4)) for k in range(4)]
u0 = (Q(3,5),0,Q(4,5),0)
v0 = (Q(1,2),)*4
z0 = (Q(5,13),0,0,Q(12,13))
rows = []
for w in basis:
    face = quat(quat(u0,v0),quat(conj(w),conj(z0)))
    grad = [-quat(e,face)[0] for e in basis[1:]]
    assert tuple(grad)==face[1:]
    assert min(x*x for x in grad)<=Q(1,3)
    rows.append(face)
assert mul(rows,transpose(rows))==[list(e) for e in basis]
# Distinct targets are sampled without replacement.
for k in range(1,12):
    for length in range(4*k,8*k+2):
        assert 4**k*comb(length//2,k)>=comb(length,k)
# Test the moving polynomial identity h*(I-r)Z = (J*h)* J* p Z.
def scalar_cheb(x, degree):
    a, b = Q(1), x
    for _ in range(degree):
        a, b = b, 2*x*b-a
    return a


def shifted_coeffs(x0, slope, degree):
    a, b = [Q(1)], [x0, slope]
    for k in range(degree):
        c = [Q(0)]*(k+3)
        for r, value in enumerate(b):
            c[r] += 2*x0*value
            c[r+1] += 2*slope*value
        for r, value in enumerate(a):
            c[r] -= value
        a, b = b, c
    return a


def apply_poly(coefficients, matrix, vec):
    value = scale(0,vec)
    for coeff in reversed(coefficients):
        value = add(mul(matrix,value),scale(coeff,vec))
    return value


lifted = add(a,penalty)
z = [[2],[-1],[1]]
lo = Q(1,16)
x0, slope = -(128+lo)/(128-lo), 2/(128-lo)
for degree in (1,2,9,36):
    denom = scalar_cheb(x0,degree)
    r = [x/denom for x in shifted_coeffs(x0,slope,degree)]
    assert r[0]==1
    p = [-c for c in r[1:]]
    assert dot(h,minus(z,apply_poly(r,lifted,z))) == dot(
        force,mul(transpose(j),apply_poly(p,lifted,z)))
    assert abs(denom)>1
    assert all(abs(scalar_cheb(x0+slope*pt,degree))<=1
               for pt in [lo,1,2,10,100,128])
print("FL236 lift, failed unscaled floor, order, force, sampling and polynomial checks passed")
