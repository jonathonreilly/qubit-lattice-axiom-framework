"""Finite controls for the unrestricted stationary Wilson lower. Python 3."""
from fractions import Fraction as F
from itertools import product
from math import sqrt


def mul(a, b):
    s,x,y,z = a
    t,i,j,k = b
    return (s*t-x*i-y*j-z*k, s*i+x*t+y*k-z*j,
            s*j+y*t+z*i-x*k, s*k+z*t+x*j-y*i)


def bar(a):
    return (a[0], *(-x for x in a[1:]))


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def scale(c,x):
    return tuple(c*y for y in x)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def conj(q,a):
    return mul(mul(q,a),bar(q))


def imag(x):
    return (0,*x[1:])


one = (1,0,0,0)
zero = (0,0,0,0)
axes = [(0,1,0,0),(0,0,1,0),(0,0,0,1)]
s,r = F(24,25),F(7,25)
Q = [add(scale(F(3,5), one), scale(F(4,5), u)) for u in axes]
B = [one]
for q in Q:
    B.append(mul(q,B[-1]))
assert B[-1] != mul(mul(*Q[:2]),Q[-1])

# Three bonds with six distinct transported links. The raw temporal score
# below uses vectors on the spheres, independently of its frame formula.
C = [scale(sign, axes[a]) for a in range(3) for sign in (1,-1)]
t = [[add(scale(s,one),scale(r,C[(l+2*i+2)%6]))
      for l in range(6)] for i in range(3)]
# Break the cyclic symmetry on the third bond.
t[2] = t[0]
kappa = 6*s
x = [[one]*6]
for i in range(3):
    x.append([mul(mul(B[i+1],t[i][l]),mul(bar(B[i]),x[i][l]))
              for l in range(6)])
    assert add(*(mul(y,bar(a)) for y,a in zip(x[i+1],x[i]))) == scale(kappa,Q[i])
    for l in range(6):
        u = mul(t[i][l], mul(bar(B[i]), x[i][l]))
        assert u == mul(bar(B[i+1]),x[i+1][l])
U = [mul(bar(B[-1]),a) for a in x[-1]]
assert any(u != mul(t[0][l],mul(t[2][l],t[1][l])) for l,u in enumerate(U))
w = [F(i*(11-i),24) for i in range(3,7)]
M = zero
for i in range(3):
    for c,a in zip(C,t[i]):
        M = add(M,scale(w[i]/kappa,imag(mul(c,bar(a)))),
                scale(-w[i+1]/kappa,imag(mul(bar(a),c))))
xi = scale(F(-1,3),add(*(imag(mul(c,imag(u))) for c,u in zip(C,U))))
assert dot(M,xi)>0

# This quadrature shares the angular first and second moments needed for
# the identity. It is not a discrete substitute for the Wilson path law.
angles = [add(scale(s,one),scale(r,c)) for c in C]
beta = 3*s/(kappa*r*r)
assert beta>=4 and beta*kappa*r*r/3 == s
moment = zero
wrong = zero
for hs in product(angles,repeat=3):
    g = [one]
    for a,q in zip(hs,Q):
        g.append(mul(mul(g[-1],a),bar(q)))
    X = [[mul(b,a) for a in row] for b,row in zip(g,x)]
    v = [[mul(conj(mul(g[i],B[i]),c),a) for c,a in zip(C,X[i])]
         for i in range(4)]
    score = sum(w[i]*dot(v[i][l],X[i+1][l])+w[i+1]*dot(v[i+1][l],X[i][l])
                for i in range(3) for l in range(6))
    y = imag(mul(g[-1],B[-1]))
    moment = add(moment,scale(beta*score/len(angles)**3,y))
    wrong = add(wrong,scale(beta*score/len(angles)**3,imag(mul(B[-1],g[-1]))))
assert moment == scale(s**3,M)
assert wrong != moment and dot(moment,xi)>0

# Differentiate the normalized twists at an aligned triple. An error in
# either neighboring term leaves a nonzero interior derivative.
def du(q,d):
    return scale(F(1,6),add(d,scale(-dot(q,d),q)))


left, right = Q[0],Q[1]
for e in axes:
    dl = du(left,mul(e,left))
    dr = du(right,mul(right,bar(e)))
    assert add(mul(dr,left),mul(right,dl)) == zero
    assert mul(dr,left) != zero
    # At the aligned point each neighbor variation contributes one sixth
    # to the common twist. The selected endpoint also turns directly.
    for l in range(6):
        slopes = [add(scale(F(1,6),e),scale(-int(a==l),e)) for a in range(6)]
        dx = scale(F(-1,3),add(*(imag(mul(c,z)) for c,z in zip(C,slopes))))
        assert dx == scale(F(1,3),imag(mul(C[l],e)))


# Derivative of radial clipping. Finite differences perturb the argument
# directly and distinguish the two eigenvalues away from the origin.
def clip(v):
    return scale(1/sqrt(1+dot(v,v)),v)


for t in (0.,.125,1.,4.,16.):
    v = scale(t,axes[0])
    p = clip(v)
    assert dot(p,p)<=min(1,dot(v,p))+1.e-14
    if t>=1:
        assert dot(v,p)+1.e-14>=t/sqrt(2)
    for i,e in enumerate(axes):
        eps = 1.e-5
        der = dot(e,add(clip(add(v,scale(eps,e))),
                        scale(-1,clip(add(v,scale(-eps,e))))))/(2*eps)
        power = -1.5 if i==0 else -.5
        assert abs(der-(1+t*t)**power)<1.e-9
        if t==1:
            assert der>=2**(-1.5)-1.e-9

# Exponents for the clipped, exponentially tilted window. Each list of
# deformations of the corresponding cost is tested before choosing h.
def costs(h,beta):
    delta = F(h,beta)
    eta = 64*delta
    gap = F(h,beta)
    return [h*h*eta*delta/gap, h*eta*beta*delta,
            h*h*(h*delta)/(beta*eta),h*eta]


for n in (4,8,16):
    b = n**6
    assert max(costs(n*n,b))<=64
    assert max(costs(n**3,b))>64  # extending blindly to a square-root window
    assert 2**(12*n) < 2**(16*n)  # e^(16n) dominates the six-link tilt

# Flat control, PB241 §5. Solve the tridiagonal equations independently
# by forward elimination and back substitution on a fixed interval.
def flat_ratio(n,u):
    diag = [2+2*u]*(n-1)
    rhs = [F(1)]*(n-1)
    for j in range(1,n-1):
        rhs[j] += rhs[j-1]/diag[j-1]
        diag[j] -= 1/diag[j-1]
    d = [F(0)]*(n+1)
    for j in reversed(range(1,n)):
        d[j] = (rhs[j-1]+d[j+1])/diag[j-1]
    assert all((2+2*u)*d[j]-d[j-1]-d[j+1]==1 for j in range(1,n))
    return 2*sum(d[j]**2/(j*(n-j)) for j in range(1,n))/sum(d)


for n in (3,8,17):
    massive = [b*(1-flat_ratio(n,F(1,2*b*n*n))) for b in (64,1024)]
    vanishing = [b*(1-flat_ratio(n,F(1,2*b*b*n*n))) for b in (64,1024)]
    assert flat_ratio(n,F(0))==1
    assert 0<vanishing[1]<vanishing[0]<massive[0]
    assert abs(massive[1]-F(n*n+1,10*n*n))<F(1,10_000)
print("Wilson stationary score, product order, derivatives, clipped scales and flat checks passed")

