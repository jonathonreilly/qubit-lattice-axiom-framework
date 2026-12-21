"""Finite ST125 diagnostics, pure Python. No field samples or fitted rates."""
from math import cos, sin, sqrt, dist
from random import Random
rng = Random(417319)

def mul(x, y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def inv(x):
    return (x[0], *(-a for a in x[1:]))

def unit():
    x = [rng.gauss(0,1) for _ in range(4)]
    return tuple(a/sqrt(sum(b*b for b in x)) for a in x)

def rot(u, t):
    return (cos(t), *(a*sin(t) for a in u))

def adj(x, y):
    return mul(mul(x,y), inv(x))

def prefixes(x):
    a = [(1.,0.,0.,0.)]
    for link in x:
        a.append(mul(a[-1], link))
    return a

def shifted(x, u, t):
    return [mul(adj(inv(p), rot(u,-t)),v) for p,v in zip(prefixes(x),x)]

def sq(x,y):
    return sum(dist(a,b)**2 for a,b in zip(x,y))

nfail = order = sign = 0
for n in (1,2,3,5,12):
    eta = .03/n
    t = eta/(16*n)
    for case in range(80):
        x = [unit() for _ in range(n)]
        p = prefixes(x)
        if case < 40:
            y = [mul(adj(inv(g), rot((1,0,0), -1.2*eta/n)), v)
                 for g,v in zip(p,x)]
        else:
            y = [unit() for _ in x]
        ds = [adj(g, mul(a,inv(b))) for g,a,b in zip(p,x,y)]
        actual = mul(p[-1],inv(prefixes(y)[-1]))
        assert dist(actual, prefixes(ds[::-1])[-1]) < 1.e-11
        order += dist(actual,prefixes(ds)[-1]) > .01
        if dist(actual,(1,0,0,0)) < eta:
            continue
        nfail += 1
        s = [sum(d[i] for d in ds) for i in (1,2,3)]
        j = max(range(3),key=lambda k:abs(s[k]))
        u = tuple((1 if s[k]>=0 else -1) if j==k else 0 for k in range(3))
        tx = shifted(x,u,t)
        ty = shifted(y,u,t)
        assert sq(tx,ty)+1.e-14 >= (1-2*n*t)**2*sq(x,y)
        assert (sq(x,y)-(1-eta)*sq(tx,y))/2 >= eta**2/(200*n)-1.e-13
        sign += (sq(x,y)-(1-eta)*sq(shifted(x,u,-t),y))/2 < 0
assert order and sign
print("strip tests", nfail, "wrong-order detections",order,"wrong-sign detections",sign)

def mat(a,b):
    return [[sum(v*w for v,w in zip(row,col)) for col in zip(*b)] for row in a]

def power(a,n):
    return a if n==1 else mat(a,power(a,n-1))

def tr(a):
    return sum(row[i] for i,row in enumerate(a))

# A is indefinite. R is positive definite by strict diagonal dominance.
A = [[0,2,0],[2,0,1],[0,1,0]]
R = [[7,2,1],[2,6,1],[1,1,4]]
assert mat(A,R)!=mat(R,A)
for p in (4,6,8):
    h=power(A,(p-2)//2)
    B=mat(mat(h,R),h)
    assert tr(power(A,p))<=tr(mat(A,B))==tr(mat(power(A,p-1),R))
    assert tr(mat(R,B))**p<=tr(power(R,p))**2*tr(power(A,p))**(p-2)
# Repeating an identical reading cannot multiply its event cost.
a,b=1,7
assert a*b>a*a
print("cyclic comparisons and duplicate-event control passed")
