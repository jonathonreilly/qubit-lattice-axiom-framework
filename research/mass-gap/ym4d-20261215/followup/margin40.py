"""Exact local controls for MV40. Standard library."""
from fractions import Fraction as F
from itertools import product

def add(*vs):
    return tuple(map(sum, zip(*vs)))

def scale(x, a):
    return tuple(x*y for y in a)

def dot(a, b):
    return sum(x*y for x, y in zip(a,b))

def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))

def qmul(a, b):
    x, y = a[1:], b[1:]
    return (a[0]*b[0]-dot(x,y), *add(scale(a[0],y), scale(b[0],x), cross(x,y)))

def inv(q):
    return (q[0], *scale(-1,q[1:]))

def prodq(*args):
    p = (1,0,0,0)
    for arg in args:
        p = qmul(p,arg)
    return p

def conj(a, b):
    return prodq(a,b,inv(a))

def unit(v):
    """Rational unit quaternion with first variation 2v."""
    q = dot(v,v)
    return (F(1-q,1+q), *scale(F(2,1+q),v))

# Raw plaquettes are based at the bottom left and traversed counterclockwise.
def h(i,j):
    return unit((i+2*j, j+1, i+1))

def v(i,j):
    return unit((1+i, i+j, 2-j))

def loop(l,r,b,t):
    return prodq(*(h(i,b) for i in range(l,r)),
                 *(v(r,j) for j in range(b,t)),
                 *(inv(h(i,t)) for i in reversed(range(l,r))),
                 *(inv(v(l,j)) for j in reversed(range(b,t))))

W = loop(0,4,0,4)
err = 0
for i,j in product(range(1,4),repeat=2):
    right, left = [], []
    for a,b in [(i,4),(0,i)]:
        side = prodq(*(v(a,y) for y in range(j)))
        top = conj(side, loop(a,b,j,4))
        low = loop(a,b,0,j)
        right.append(prodq(low,top))
        left.append(prodq(top,low))
    base = prodq(*(h(x,0) for x in range(i)))
    assert prodq(conj(base,right[0]),right[1]) == W
    err += prodq(conj(base,left[0]),left[1]) != W
assert err == 9
print("unequal_and_equal_splits",9,"reject_reversed_horizontal_order",err)

# Full quaternion product at rational small arguments, checked against
# its independent alternating quadratic expression with three perturbations.
X = [(2,1,-2),(1,1,0),(-3,2,0),(0,1,-1)]
D = [(2,0,1),(-1,1,3),(1,-1,1),(0,2,2)]
pairs = add(*(cross(X[i], X[j]) for i in range(4) for j in range(i+1,4)))
transport = add(*(cross(d,x) for d,x in zip(D,X)))
expected = add(pairs,scale(2,transport))
bad = [add(pairs,transport), pairs, add(scale(-1,pairs),scale(2,transport))]
def difference(n):
    children = [unit(scale(F(1,2*n),x)) for x in X]
    rotations = [unit(scale(F(1,2*n),d)) for d in D]
    parent = prodq(*(conj(d,x) for d,x in zip(rotations, children)))
    return scale(n*n, add(parent[1:], *(scale(-1,c[1:]) for c in children)))

def err2(x,y):
    z=add(x,scale(-1,y))
    return dot(z,z)
# Exact t^2 coefficient via multiplication in H[t]/(t^3).
# The parameterization of unit(tv/2) is (1-|v|^2 t^2/2, tv) through t^2.
def jet(v):
    return [(1,0,0,0),(0,*v),(-F(dot(v,v),2),0,0,0)]
def multiply(a,b):
    return [add(*(qmul(a[j],b[i-j]) for j in range(i+1))) for i in range(3)]
P=jet((0,0,0))
for d,x in zip(D,X):
    for a in (jet(d),jet(x),jet(scale(-1,d))):
        P=multiply(P,a)
assert P[2][1:] == expected
for n in [256,512,1024]:
    actual = difference(n)
    assert err2(actual,expected) < min(err2(actual,u) for u in bad)
    assert min(err2(actual,u) for u in bad) > 1
    assert err2(difference(2*n),expected) < err2(actual,expected)/3
print("quadratic",expected,"wrong_transport_or_sign",len(bad))

# Exponents relative to sqrt(v), v=lambda^p, L=lambda^q.
def margins(p,q):
    t=F(1,2)
    B=max(p,F(5,2)*p-1)
    b=max(p/2-1,2*p-2)
    costs=[3*p-2,B-1,t+p-1,t+p/2+B-2,
           p+(p+b-1),p+b,p+(p/2-1),
           2*p-1-q,4*p-3,2*p+q-2,p+3*q-1,2*p+F(5,2)*q-2]
    return [x-p/2 for x in costs]
p,q=F(4,5),F(1,5)
assert max(margins(p,q)) == 0
for d in [F(1,100),F(1,1000)]:
    assert max(margins(p+d,q)) > 0
    assert max(margins(p,q+d)) > 0 and max(margins(p,q-d)) > 0
assert 2*p-1-p/2 > 0
print("endpoint_excess",max(margins(p,q)), "absolute_merges_excess",2*p-1-p/2)
