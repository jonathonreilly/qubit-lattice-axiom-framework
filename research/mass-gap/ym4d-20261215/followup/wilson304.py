"""WH304. Exact finite diagnostics for the common color, (9) and tensorization."""
from fractions import Fraction as Q
from itertools import product


def mul(a,b):
    w,x,y,z = a
    h,i,j,k = b
    return (w*h-x*i-y*j-z*k, w*i+x*h+y*k-z*j,
            w*j-x*k+y*h+z*i, w*k+x*j-y*i+z*h)


def times(t,q):
    return tuple(t*a for a in q)


def adj(q):
    return (q[0],-q[1],-q[2],-q[3])


one = (1,0,0,0)
i = (0,1,0,0)
j = (0,0,1,0)
sign = [1,1,-1,-1]
h = [2,3,-2,1]
k = [-2,1,1,2]


def curl(f):
    return sum(x*y for x,y in zip(f,sign))


# Multiply polynomials modulo the squares of each of three indeterminates.
def jets(a,b):
    out = {}
    for r,u in a.items():
        for s,v in b.items():
            if r & s:
                continue
            old = out.get(r|s,(0,0,0,0))
            out[r|s] = tuple(x+y for x,y in zip(old,mul(u,v)))
    return out


def hessian(other):
    # One rooted face. An axial tree makes three links trivial.
    # Variables are bare field motion (bit 1), and two forces (bits 2,4).
    p = {0: one}
    for n,eps in enumerate(sign):
        a = {0: one}
        if n == 2:
            a[1] = (0,3,-5,7)
        edge = jets({0:one,2:times(h[n],i)},
                    jets({0:one,4:times(k[n],other)},a))
        if eps < 0:
            edge = {r:adj(q) for r,q in edge.items()}
        p = jets(p,edge)
    return -p[6][0],-p[7][0]


assert hessian(i) == (curl(h)*curl(k),0)
assert hessian(j)[1] != 0
print('same and mixed colors, constant and linear Hessian terms',
      hessian(i),hessian(j))


def axis(r):
    return times(Q(1)/(1+r*r),(1-r*r,2*r,0,0))


def transport_test():
    # A rooted path with two inverse steps and exact unit quaternions.
    edges = [(0,0,1,0), times(Q(1,5),(3,0,0,4)), (0,0,0,1),
             times(Q(1,5),(0,3,-4,0))]
    g = new = one
    for n,(u,eps) in enumerate(zip(edges,sign)):
        old_tail = g if eps > 0 else mul(g,adj(u))
        rot = mul(mul(adj(old_tail),axis(Q(h[n],7))),old_tail)
        changed = mul(rot,u)
        new_tail = new if eps > 0 else mul(new,adj(changed))
        assert mul(mul(adj(old_tail),i),old_tail) == mul(mul(adj(new_tail),i),new_tail)
        g = mul(g,u if eps > 0 else adj(u))
        new = mul(new,changed if eps > 0 else adj(changed))
    assert new != g
    assert mul(mul(adj(new),i),new) == mul(mul(adj(g),i),g)
    assert mul(mul(adj(new),j),new) != mul(mul(adj(g),j),g)


transport_test()

# Rational normal quadrature through degree five per variable, variance 1/2.
weights = {0:Q(9,16),1:Q(5,24),-1:Q(5,24),2:Q(1,96),-2:Q(1,96)}
for r,expected in enumerate([1,0,Q(1,2),0,Q(3,4),0]):
    assert sum(w*x**r for x,w in weights.items()) == expected


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


# X=sG+z, D_i=(1/2) partial_{G_i}, B=X-G. Polynomial a=1+t, d=2+t.
def radial(s,z):
    lhs = rhs = missing = 0
    for g in product(weights,repeat=3):
        w = weights[g[0]]*weights[g[1]]*weights[g[2]]
        x = tuple(s*u+v for u,v in zip(g,z))
        B = tuple(a-b for a,b in zip(x,g))
        t = dot(x,x)
        delta = (s-1)/2
        lhs += w*((t-Q(3,2))*(1+t)-t)
        rhs += w*(delta*(3+5*t)+(dot(B,B)+3*delta)*(2+t)+2*delta*dot(B,x))
        missing += w*(3*delta)*(2+t)
    assert lhs == rhs
    if s != 1:
        assert lhs != rhs-missing
    return lhs


print('radial identity on shifted and scaled normals',
      [radial(s,(1,Q(-1,3),0)) for s in [Q(2,3),Q(1),Q(4,3)]])

# Square roots of two laws. Test duality and loss on product measurements.
p,q = (Q(3,5),Q(4,5)),(Q(4,5),Q(3,5))
H2 = sum((a-b)**2 for a,b in zip(p,q))
assert H2 == sum((a*a-b*b)*(a-b)/(a+b) for a,b in zip(p,q))
for n in range(2,7):
    root1,root2 = [Q(1)],[Q(1)]
    for _ in range(n):
        root1 = [a*b for a,b in product(root1,p)]
        root2 = [a*b for a,b in product(root2,q)]
    d = sum((a-b)**2 for a,b in zip(root1,root2))
    assert H2 < d == 2*(1-dot(p,q)**n) < n*H2
print('Hellinger duality, products and negative controls passed')

# Check the three integrations yielding (10) under the same exact quadrature.
def covariance(s,z):
    delta = s / 2
    lhs = rhs = omit = 0
    mean = Q(3,2)*s*s + dot(z,z)
    for g in product(weights,repeat=3):
        w = weights[g[0]]*weights[g[1]]*weights[g[2]]
        x = tuple(s*u+v for u,v in zip(g,z))
        b = tuple(a-u for a,u in zip(x,g))
        t = dot(x,x)
        lhs += w*t*(t-mean)
        rhs += w*((6*delta-3+dot(b,b))*(t-mean) + 6*delta**2 + 4*delta*dot(b,x))
        omit += w*4*delta*dot(b,x)
    assert lhs == rhs and lhs != rhs-omit
    return lhs


print('covariance identity and control without the cross term',
      covariance(Q(5,4),(Q(1,3),0,Q(-1,4))))
