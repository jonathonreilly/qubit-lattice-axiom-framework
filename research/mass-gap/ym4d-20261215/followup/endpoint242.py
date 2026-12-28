"""Exact product and transport tests for EP242."""
from fractions import Fraction as F
from itertools import product


def mul(a, b):
    s,x,y,z = a
    r,i,j,k = b
    return (s*r-x*i-y*j-z*k, s*i+x*r+y*k-z*j,
            s*j+y*r+z*i-x*k, s*k+z*r+x*j-y*i)


def bar(a):
    return (a[0], *(-x for x in a[1:]))


def chain(xs):
    r = (1,0,0,0)
    for x in xs:
        r = mul(r,x)
    return r


def body(q,u):
    return chain([bar(q),u,q])


s, r = F(3,5), F(4,5)
B = [(1,0,0,0)]
Q = [(s,r,0,0), (s,0,r,0), (s,0,0,r)]
for q in Q:
    B.append(mul(q,B[-1]))
g = [Q[1],Q[0],Q[2],bar(Q[0])]
H = [chain([bar(g[i]),g[i+1],Q[i]]) for i in range(3)]
Y = chain([body(B[i],H[i]) for i in range(3)])
assert Y == chain([bar(g[0]),g[-1],B[-1]])
assert Y != chain([bar(g[0]),g[-1],chain(Q)])

# Angular quadrature exact through second degree at a fixed real coordinate.
axes = [(s,*[r*sign*(j==i) for j in range(3)])
        for sign,i in product([-1,1],range(3))]
v = [F(0)]*3
for hs in product(axes,repeat=3):
    y = chain([body(B[i],hs[i]) for i in range(3)])
    score = sum(h[i+1] for i,h in enumerate(hs))
    for j in range(3):
        v[j] += score*y[j+1]/216
wanted = [sum(body(B[i],tuple(int(k==i+1) for k in range(4)))[j+1]
              for i in range(3))*s*s*r*r/3 for j in range(3)]
assert v == wanted
assert v != [s*s*r*r/3]*3

# Orthogonal innovation in a reversible chain. A pure difference telescopes.
for l in (2,4,8):
    walks = list(product([-1,1], repeat=l+1))
    second = lambda vals: sum(a*a for a in vals)/len(walks)
    assert second([sum(x*y for x,y in zip(w,w[1:])) for w in walks]) == l
    assert second([sum(x-y for x,y in zip(w,w[1:])) for w in walks]) == 2
print("EP242 product order, conditional pairing and coboundary controls passed")
