"""HC140x. Finite algebra and adverse controls, no Wilson simulation."""
from fractions import Fraction as F
from itertools import product, combinations


def add(*v):
    return tuple(map(sum, zip(*v)))
def scale(a, v):
    return tuple(a*x for x in v)
def sub(v, w):
    return add(v, scale(-1, w))
def dot(v, w):
    return sum(x*y for x,y in zip(v,w))
def sq(v):
    return dot(v,v)
def cross(v,w):
    return tuple(v[(i+1)%3]*w[(i+2)%3]-w[(i+1)%3]*v[(i+2)%3] for i in range(3))
def qmul(p,q):
    a,b = p[1:],q[1:]
    return (p[0]*q[0]-dot(a,b),*add(scale(p[0],b),scale(q[0],a),cross(a,b)))
def conj(p):
    return (p[0],*scale(-1,p[1:]))
def adj(p,v):
    return qmul(qmul(p,(0,*v)),conj(p))[1:]
one = (1,0,0,0)
zero = (0,0,0,0)
def jetmul(a,b):
    return tuple(add(*(qmul(a[i],b[k-i]) for i in range(k+1))) for k in range(3))
def linkjet(p,v):
    return (p,qmul((0,*v),p),scale(-F(sq(v),2),p))

def face_check():
    # Compare direct truncated geodesic products with the ordered cross terms.
    wrong_rot = wrong_sign = 0
    for k in range(16):
        p = [tuple(F(1 if ((k+1)*(a+3)+i*i+a*i)%7<4 else -1,2)
                   for i in range(4)) for a in range(4)]
        v = [tuple(((a+3)*(k+i+2)+i*i)%9-4 for i in range(3)) for a in range(4)]
        jet = (one,zero,zero)
        for a in range(4):
            t = linkjet(p[a],v[a])
            jet = jetmul(jet,tuple(map(conj,t)) if a>=2 else t)
        u = jet[0]
        target = -2*jet[2][0]
        x = [v[0],adj(p[0],v[1]), scale(-1,adj(p[3],v[2])),scale(-1,v[3])]
        def score(y,sign):
            return u[0]*sq(add(*y))+sign*2*sum(dot(u[1:],cross(a,b)) for a,b in combinations(y,2))
        y = x[:2]+[adj(u,a) for a in x[2:]]
        assert score(y,1)==target
        wrong_rot += score(x,1)!=target
        wrong_sign += score(y,-1)!=target
    assert wrong_rot and wrong_sign
    print("geodesic jet agrees; wrong rotations and sign rejected",wrong_rot,wrong_sign)

def hodge_check():
    n,d=2,4
    sites = list(product(range(n),repeat=d))
    def step(x,i,sgn):
        return tuple((a+sgn*(i==k))%n for k,a in enumerate(x))
    U={(x,i):tuple(F(1 if (11*l+3*i+7*k+k*l+2*i*k)%13<7 else -1,2)
                    for k in range(4)) for l,x in enumerate(sites) for i in range(d)}
    v=[{x:tuple((i*5+3*l+k*l+i*k)%11-5 for k in range(3))
        for l,x in enumerate(sites)} for i in range(d)]
    def D(i,f,sgn=1):
        out={}
        for x in sites:
            y=step(x,i,sgn)
            q=U[x,i] if sgn>0 else conj(U[y,i])
            out[x]=sub(adj(q,f[y]),f[x])
        return out
    def energy(f):
        return sum(sq(a) for a in f.values())
    G=sum(energy(D(i,v[j])) for i in range(d) for j in range(d))
    div=[D(i,v[i],-1) for i in range(d)]
    div2=sum(sq(add(*(f[x] for f in div))) for x in sites)
    curl=0
    for i,j in combinations(range(d),2):
        a,b=D(i,v[j]),D(j,v[i])
        curl+=sum(sq(sub(a[x],b[x])) for x in sites)
    comm=0
    for i,j in product(range(d),repeat=2):
        a=D(i,D(j,v[i]),-1)
        b=D(j,D(i,v[i],-1))
        comm+=sum(dot(v[j][x],sub(a[x],b[x])) for x in sites)
    assert curl==G-div2-comm and comm and div2
    print("curl, connection, divergence, commutator",curl,G,div2,comm)

def symmetry_and_projection():
    # Weight second moment and scalar Chebyshev identity, evaluated recursively.
    x=F(3,5)
    a,b=0,1
    c,d=1,x
    for j in range(1,60):
        assert 3*sum(k*k for k in range(-j,j+1,2))==(j+1)*j*(j+2)
        assert (1-x*x)*b*b+d*d==1
        a,b=b,2*x*b-a
        c,d=d,2*x*d-c
    # Rational two-column stack. Remove the deterministic range by least squares.
    M=[(1,0),(0,1),(1,0),(0,1)]
    X=[(1,0),(0,2),(-1,0),(0,-2)]
    def gram(A):
        return tuple(tuple(sum(r[i]*r[j] for r in A) for i in range(2)) for j in range(2))
    for t in [1,-1,10**12]:
        Z=[add(scale(t,m),x) for m,x in zip(M,X)]
        assert gram(Z)==((2*t*t+2,0),(0,2*t*t+8))
    assert gram([add(m,scale(-1,m)) for m in M])==((0,0),(0,0))
    print("character, polynomial, and deterministic-range controls agree")

def time_test():
    # Stationary binary example with rare atom. Form row traces without
    # diagonalizing the circular two-point integral.
    p=F(1,10**12)
    r=F(19,20)
    pi=(1-p,p)
    h=(-p,1-p)
    def P(t,i,j):
        return pi[j]+r**t*(int(i==j)-pi[j])
    T=16
    Z=sum(P(T,i,i) for i in range(2))
    mean=sum(P(T,i,i)*h[i] for i in range(2))/Z
    raw=sum(P(u,i,j)*P(T-u,j,i)*h[i]*h[j] for u in range(T)
            for i,j in product(range(2),repeat=2))/Z-T*mean**2
    expect=(p*(1-p)*(1+r)*(1-r**T)/(1-r)/Z
            +T*r**T*(1-2*p)**2/Z**2)
    assert raw==expect and raw!=expect-T*r**T*(1-2*p)**2/Z**2
    # A fixed physical stride of m steps at two different scales.
    for m in (16,64,256):
        for q in (1,2):
            y=F(m**q-1,m**q)
            assert (1+y)/(1-y)==2*m**q-1
            if q==1:
                assert y**m<F(1,2)
            else:
                assert y**m>=1-F(1,m)
            # Geometric recurrence proves cancellation of arbitrary waiting powers.
            for t in (0,1,137):
                assert y**(t+m)/y**t==y**m
    print("rare circular susceptibility, massive and collapsing energies agree")

if __name__=="__main__":
    face_check()
    hodge_check()
    symmetry_and_projection()
    time_test()
