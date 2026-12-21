"""Finite tube diagnostics, standard library. Float Hessian checks, exact controls."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, sin, sqrt

def mul(p, q):
    a,b,c,d = p
    e,f,g,h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def inv(q):
    return (q[0], -q[1], -q[2], -q[3])

def exp3(v):
    r = sqrt(sum(x*x for x in v))
    return (cos(r), *(x*sin(r)/r if r else 0 for x in v))

def gram(rows, n):
    G = [[0]*n for _ in range(n)]
    for row in rows:
        for i, a in row:
            for j, c in row:
                G[i][j] += a*c
    return G

def positive(G):
    # Float Cholesky, with a strict pivot cutoff.
    L = []
    for i, row in enumerate(G):
        a = []
        for j in range(i):
            a.append((row[j]-sum(x*y for x,y in zip(a,L[j])))/L[j][j])
        pivot = row[i]-sum(x*x for x in a)
        if pivot < 1.e-8:
            return False
        L.append(a+[sqrt(pivot)])
    return True

def check(b):
    T = 3
    vertices = list(product(range(b+1), range(b+1), range(b+1), range(T)))
    def step(x, i):
        y = list(x)
        y[i] = (y[i]+1) % (T if i == 3 else b+1)
        return tuple(y)
    edges = [(x,i) for x in vertices for i in range(4) if i == 3 or x[i]<b]
    free = {e:k for k,e in enumerate((x,i) for x,i in edges
            if (i != 0 or x[0] == b-1) and
            all(0<x[j]<b for j in range(3) if j != i))}
    n = len(free)
    faces = [[((x,i),1), ((step(x,i),j),1), ((step(x,j),i),-1), ((x,j),-1)]
             for x in vertices for i,j in combinations(range(4),2)
             if x[i]<b and (j==3 or x[j]<b)]
    rows = [[(free[e],s) for e,s in p if e in free] for p in faces]
    G = gram(rows,n)
    assert positive(G)
    # Omitting the last layer of axial plaquettes leaves W unconstrained.
    assert not positive(gram([r for p,r in zip(faces,rows)
        if not (p[0][0][1]==0 and p[0][0][0][0]==b-1)], n))
    spread = []
    for e in edges:
        x,i = e
        r = [(free[e], b)] if e in free else []
        for z,s in ((x,-1),(step(x,i),1)):
            w = ((b-1,*z[1:]),0)
            if z[0]<b and w in free:
                r.append((free[w],s*z[0]))
        spread.append(r)
    H = gram(spread,n)   # b times the gauge-corrected variations
    assert positive([[6*b**4*G[i][j]-H[i][j] for j in range(n)] for i in range(n)])
    # Differentiate the actual Wilson action in noncommuting vertex frames.
    frame = {x: exp3([sin((k+1)*r) for r in (1,2,3)]) for k,x in enumerate(vertices)}
    v = {e: tuple((k*7+r*11)%13-6 for r in range(3)) for e,k in free.items()}
    def action(t,eps):
        U = {}
        for e in edges:
            x,i = e
            a = [t*w+eps*sin(free[e]+r) for r,w in enumerate(v[e])] if e in free else (0,)*3
            U[e] = mul(mul(frame[x],exp3(a)),inv(frame[step(x,i)]))
        value = 0
        for p in faces:
            q = (1,0,0,0)
            for e,s in p:
                q = mul(q, U[e] if s>0 else inv(U[e]))
            value += ((q[0]-1)**2+sum(x*x for x in q[1:]))/2
        return value
    flat = sum(sum(s*v[e][r] for e,s in p if e in free)**2 for p in faces for r in range(3))
    d = 1.e-5
    for eps in (0,1.e-4/b**2):
        second = (action(d,eps)-2*action(0,eps)+action(-d,eps))/d**2
        assert second > flat/2 > 0
        if eps==0:
            assert abs(second/flat-1)<1.e-7
    print("width",b,"free scalars",n,"flat Hessian",flat)

for b in (2,3):
    check(b)
# W(y,z)=w(y)w(z), Y_x=-(x/b)dW, constant in time. The gauge
# correction leaves only W/b on all axial edges. Every mixed curl is -dW/b.
b = 256
w = [i*(b-i) for i in range(b+1)]
lambda_W = F(2*sum((a-c)**2 for a,c in zip(w,w[1:])),sum(i*i for i in w))
assert 1/lambda_W < 6*b*b < b/lambda_W  # raw W alone fails
# Time prediction, checked by enumerating full stationary paths.
for r in (F(1,2),F(15,16)):
    for j in (1,2,5,7):
        joint = 0
        for x in product((-1,1), repeat=j+1):
            p = F(1,2)
            for a,c in zip(x,x[1:]):
                p *= (1+r*a*c)/2
            joint += p*x[0]*x[-1]
        assert joint == r**j
        assert joint**2-r**(2*j+2) == (1-r*r)*joint**2
print("Tube gauge, wall deletion and time controls passed")
# Dirichlet time precision tridiag(-1,2+b^-3,-1). Its last inverse
# column solves the covariance recurrence with left datum zero.
for a in (2,3,4):
    b,n = a*a,256
    gap = F(1,b**3)
    z = [F(0),F(1)]
    for _ in range(n):
        z.append((2+gap)*z[-1]-z[-2])
    y = [s/z[-1] for s in z[:-1]]+[F(0)]
    assert all((2+gap)*y[k]-y[k-1]-y[k+1]==(k==n) for k in range(1,n+1))
    r = 1+F(1,2*a**3)
    assert r+1/r-2 < gap/2
    assert y[1]*r**(n-1) <= 2/gap
    # Overweighting loses positivity already on a constant test vector.
    wrong = 1+F(4,b)
    assert n*(2+gap)-(n-1)*(wrong+1/wrong) < 0
print("Weighted time covariance recurrence and excessive weight control passed")
