"""Finite algebra and adverse tests for WG56. No sampling of a Wilson law."""
from itertools import product, combinations
from math import pi, sin, cos, atan2, sqrt, fsum, exp, tanh, prod
from random import Random

rng = Random(561329)
I = (1., 0., 0., 0.)
def mul(a, b):
    w, x, y, z = a
    r, s, t, u = b
    return (w*r-x*s-y*t-z*u, w*s+x*r+y*u-z*t,
            w*t-x*u+y*r+z*s, w*u+x*t-y*s+z*r)
def inv(a):
    return (a[0], -a[1], -a[2], -a[3])
def dot(a, b):
    return fsum(x*y for x,y in zip(a,b))
def d2(a, b):
    return fsum((x-y)**2 for x,y in zip(a,b))
def rot(a, q, b):
    return mul(mul(a, q), inv(b))
def fresh():
    a = tuple(rng.gauss(0.,1.) for _ in range(4))
    return tuple(x/sqrt(dot(a,a)) for x in a)
def power(a, v):
    n = sqrt(dot(a[1:], a[1:]))
    if not n:
        return I if a[0] > 0 else (cos(pi*v),sin(pi*v),0.,0.)
    t = v*atan2(n,a[0])
    return (cos(t),)+tuple(sin(t)*x/n for x in a[1:])
def H(r, a, v):
    return I if a==I else mul(power(r,v), power(mul(inv(r),a),v))
def step(p, k, s=1):
    return tuple(x+s*(j==k) for j,x in enumerate(p))
def wall(p,k):
    return any(x in (0,b) for j,x in enumerate(p) if j!=k)
def strict(i):
    return all(0<x<b for x in i)
def transform(B, g):
    return {(p,k):rot(g[p],B[p,k],g[step(p,k)]) for p,k in edges}
def action(B):
    return {(p,j,k):.5*d2(mul(B[p,j],B[step(p,j),k]),
                           mul(B[p,k],B[step(p,k),j]))
            for p in vertices for j,k in combinations(range(3),2)
            if p[j]<b and p[k]<b}
def frames(B, a):
    h = min(range(b+1), key=lambda z: fsum(a[(x,y,z),0,1]
                                            for x,y in product(range(b),repeat=2)))
    m = {(0,0,h): I}
    def extend(p, k, direction):
        q = step(p,k,direction)
        u = B[p,k] if direction==1 else inv(B[q,k])
        m[q] = mul(m[p],u)
    for x in range(b):
        extend((x,0,h),0,1)
    for x in range(b+1):
        for y in range(b):
            extend((x,y,h),1,1)
    for x,y in columns:
        for z in range(h,b):
            extend((x,y,z),2,1)
        for z in range(h,0,-1):
            extend((x,y,z),2,-1)
    return m

def fixture(flat):
    # B is axial. For flat=True it minimizes S with its own nonconstant wall.
    f = {p:fresh() for p in vertices}
    for x,y in columns:
        if strict((x,y)):
            for z in range(1,b):
                f[x,y,z] = f[x,y,0]
    B, U = {}, {}
    for p,k in edges:
        tree = k==2 and strict(p[:2]) and p[2]<b-1
        a = I if flat else power(fresh(),.025)
        B[p,k] = I if tree else rot(f[p],a,f[step(p,k)])
        U[p,k] = B[p,k] if tree or wall(p,k) else mul(power(fresh(),.083),B[p,k])
    return B,U

def row(B,U,r):
    a,u = action(B),action(U)
    total = fsum(a.values())+fsum(u.values())
    m = frames(B,a)
    assert fsum(d2(q,I) for q in transform(B,m).values()) <= 6*b*(b+1)*fsum(a.values())+1e-10
    F,A,g = {},{},{}
    for i in columns:
        p = i+(b-1,)
        F[i] = mul(B[p,2],inv(U[p,2])) if strict(i) else I
        A[i] = rot(m[p],F[i],m[p])
        for k in range(b+1):
            p = i+(k,)
            g[p] = rot(inv(m[p]),H(r,A[i],k/b),inv(m[p])) if strict(p) else I
    assert fsum(d2(q,I) for q in F.values()) <= 2*b**3*total + 1e-10
    Ug = transform(U,g)
    ag = action(Ug)
    assert max(abs(ag[p]-u[p]) for p in u)<1e-11
    for p,k in edges:
        q = step(p,k)
        i,j = p[:2],q[:2]
        if wall(p,k):
            assert d2(Ug[p,k],U[p,k])<1e-22
        elif k==2:
            target = d2(H(r,A[i],p[2]/b),H(r,A[i],q[2]/b))
            assert abs(d2(Ug[p,k],B[p,k])-target)<1e-11
        else:
            D = fsum(h[i+(z,),k,2] for h in (u,a) for z in range(b))
            assert d2(U[p,k],B[p,k]) <= 4*p[2]*D+1e-10
            assert d2(mul(F[i],U[p,k]),mul(B[p,k],F[j])) <= 4*(b-p[2])*D+1e-10
    return Ug,g

def mixed(U,V):
    return {(p,k):rot(inv(V[p]),U[p,k],inv(V[step(p,k)])) for p,k in edges}
def crossing(A,B):
    return fsum(dot(A[e],B[e]) for e in edges if not wall(*e))
def check_order(rows):
    # Enumerate all sign sequences on the actual rotated crossings.
    beta = .078
    vals = []
    for tail in product((0,1),repeat=len(rows)-1):
        order = (0,)+tail
        score = fsum(crossing(rows[t][order[t]^k][1],rows[t+1][order[t+1]^k][0])
                     for t in range(len(rows)-1) for k in (0,1))
        vals.append((1-2*order[-1],beta*score))
    offset = max(v for _,v in vals)
    exact = fsum(s*exp(v-offset) for s,v in vals)/fsum(exp(v-offset) for _,v in vals)
    bonds = []
    for a,c in zip(rows,rows[1:]):
        J = beta/2*fsum((1 if k==j else -1)*crossing(a[k][1],c[j][0])
                        for k,j in product((0,1),repeat=2))
        bonds.append(tanh(J))
    assert abs(exact-prod(bonds))<1e-11
    return abs(exact-prod(bonds[:-1]))

bad,order_bad = 0.,0.
for b in (2,3,5):
    columns = list(product(range(b+1),repeat=2))
    vertices = list(product(range(b+1),repeat=3))
    edges = [(p,k) for p in vertices for k in range(3) if p[k]<b]
    rows = []
    for t in range(5):
        B,U = fixture(t%2==0)
        V = {p:fresh() for p in vertices}
        with_seed = []
        for _ in range(2):
            # Same B and seed within a time. Perturb only nonwall off-tree links.
            if not with_seed:
                r = fresh()
            U = {e:q if wall(*e) or (e[1]==2 and e[0][2]<b-1)
                 else mul(power(fresh(),.18),q) for e,q in U.items()}
            V = {p:fresh() if strict(p) else q for p,q in V.items()}
            Ug,g = row(B,U,r)
            with_seed.append((U,Ug,g,V))
        rows.append(with_seed)
    rotated = []
    for i,layer in enumerate(rows):
        pair = []
        for j,(U,Ug,g,V) in enumerate(layer):
            X,Xg,h,_ = rows[(i+1)%len(rows)][j]
            Y = {p:rot(g[p],V[p],h[p]) for p in vertices}
            W,Wg = mixed(U,V),mixed(Ug,Y)
            assert max(abs(d2(W[e],X[e])-d2(Wg[e],Xg[e])) for e in edges)<1e-10
            bad = max(bad,abs(crossing(W,X)-crossing(mixed(Ug,V),Xg)))
            pair.append((Ug,Wg))
        rotated.append(pair)
    order_bad = max(order_bad,check_order(rotated))
assert bad>1e-3 and order_bad>1e-8
print("Noncommuting boxes b=2,3,5: frames, strips, final increments, wall and mixed faces agree.")
print("Signed order agrees. Omitting the temporal rotations or the final sign bond fails.")

# Loss of uniform Lipschitz continuity at the cut. Test radial and angular
# changes separately on S^3. The radial density cancels their singularity.
for eps in (.01,.0001,.000001):
    a = (-cos(eps),sin(eps),0.,0.)
    d = (-cos(eps),-sin(eps),0.,0.)
    assert d2(H(I,a,.5),H(I,d,.5))>3.99 and d2(a,d)<.001
for v in (0.,.2,.5,.85,1.):
    power_sum,log_sum=0.,0.
    n = 1000
    for h in range(n):
        t = (h+.5)*pi/n
        x,y = (cos(t),sin(t),0.,0.),(cos(t),0.,sin(t),0.)
        w = 2*sin(t)**2/n
        angular = d2(power(x,v),power(y,v))/d2(x,y)
        assert angular*sin(t)**2<=1+1e-12
        power_sum += w*max(v*v,angular)
        log_sum += w*2*t*t/d2(x,y)
    assert power_sum<=2+1e-9 and abs(log_sum-2*pi**2/3)<3e-6
print("Unseeded square root fails at the cut. Polar bounds tested at 1000 midpoint radii.")

# The product upper uses new seeds at each time. With a common seed, even
# Jensen on a product of two identical tanh costs can fail.
costs = (0.,.4)
joint = fsum(tanh(x)*tanh(y) for x,y in product(costs,repeat=2))/4
reused = fsum(tanh(x)**2 for x in costs)/2
assert joint<tanh(.2)**2<reused
c = 2*((4*sqrt(2)+5*pi)**2+pi**4/3)
assert c<1000 and 4*2000*24*(3000+10/8)<580000000
print(f"Spatial constant before rounding {c:.6f}. Reusing a seed fails product Jensen.")

# Exact profile from the proof evaluated directly, without a fitted power.
for b in (3,9,27,81):
    f = {(x,y):sin(pi*x/b)*sin(pi*y/b) for x,y in product(range(b+1),repeat=2)}
    grad = [theta-f[step(i,k)] for i,theta in f.items() for k in range(2) if i[k]<b]
    S = fsum(2*b*sin(x/(2*b))**2 for x in grad)
    top = fsum(4*sin(theta/2)**2 for theta in f.values())
    assert top>=b*b/pi**2 and 0<S<=2*pi*pi/b
    assert top/S>=b**3/(2*pi**4)
    print(f"b={b:2d}  top/(S b^3)={top/(S*b**3):.7f}  top/(S b^2)={top/(S*b**2):.6f}")
