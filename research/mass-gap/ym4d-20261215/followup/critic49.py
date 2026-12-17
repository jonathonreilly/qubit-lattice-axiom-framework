"""Small exact circle controls and decimal semigroup diagnostics for CR49."""
from fractions import Fraction as F
from itertools import permutations, product
from decimal import Decimal as R, getcontext

def bit(p, z):
    w = (1-p,p)
    return w, [[1-z+z*(i==j)/w[j] for j in range(2)] for i in range(2)]

def tensor(a,b):
    w,m = a
    v,n = b
    ix = list(product(range(2), repeat=2))
    return [w[i]*v[j] for i,j in ix], [[m[i][k]*n[j][l] for k,l in ix] for i,j in ix]

def opposite(law):
    w,m = law
    t = [(i,j,w[i]*w[j]*m[i][j]**2) for i,j in product(range(len(w)),repeat=2)]
    H = sum(p for i,j,p in t)
    return H, [(i,j,p/H) for i,j,p in t]

def scores(law, a):
    m = law[1]
    H,t = opposite(law)
    X=Z=Q=F(0)
    perms = list(permutations(range(3)))
    signs = [(-1)**sum(s[i]>s[j] for i in range(3) for j in range(i+1,3)) for s in perms]
    for v in product(t,repeat=3):
        z = [m[v[0][0]][v[s[0]][1]]*m[v[1][0]][v[s[1]][1]]*m[v[2][0]][v[s[2]][1]] for s in perms]
        det = sum(i*j for i,j in zip(z,signs))
        X += v[0][2]*v[1][2]*v[2][2]*det**2/sum(i*i for i in z)
    for (x,y,p),(u,v,q) in product(t, repeat=2):
        r = m[x][v]*m[u][y]/(m[x][y]*m[u][v])
        h = max(0,1-r/a)
        Q += p*q*h
        Z += p*q*((1-r)**2-h-r*r*max(0,1-1/(r*a)))/(1+r*r)
    return H,X,Z,Q

def circles():
    r,s = F(31,32),F(1,4)
    a,b = bit(F(1,29),r),bit(F(1,2),s)
    H,X,Z,Q = scores(tensor(a,b),F(1,4))
    h,x,z,q = scores(a,F(1,4))
    # Separate diagonalization by the two tensor copies.
    ls = [1,r*r,s*s,r*r*s*s]
    p = sum(i*i for i in ls)/H**2
    c = sum(i**3 for i in ls)/H**3
    pp = (1+r**4)/h**2
    assert H==sum(ls) and h==1+r*r
    assert X==1-3*p+2*c and Z==1-p-Q and z==1-pp-q
    assert x==0 and X>0 and z!=Z and h!=H
    assert 2*(h-1)/h**2+pp >= 2*(H-1)/H**2+p
    print("full H, X, Z and projected H, X, Z",*(f"{float(u):.8f}" for u in (H,X,Z,h,x,z)))
    # The off-sector heat is a price for summing the wrong squared density.
    print("mean squared arc / square of mean, integrated",H/h)
    for b0 in (12,28,60):
        e = F(1,2**b0)
        law = bit(e,1-e)
        _,t = opposite(law)
        cross = 2*t[0][2]*t[-1][2]
        assert cross>F(49,100) and 4*e*(1-e)<F(1,100)
        print("rare sign exponent, opposite mass, bounded centered visibility",
              b0,f"{float(cross):.10f}",f"{float(4*e*(1-e)):.3e}")

def bridge(n):
    # A five-state reversible lazy birth-death P with eigenfunction i-2.
    # Its normalized positive and negative parts agree up to reflection.
    I = range(5)
    e = R(2)**(-2*n)
    p = [[R(0)]*5 for _ in I]
    p[0][1]=p[4][3]=e
    p[1][0]=p[3][4]=p[2][1]=p[2][3]=R(1)/8
    p[1][2]=p[3][2]=R(1)/8+e/2
    for i in I:
        p[i][i]=1-sum(p[i])
    a = [R(1)]
    for i in range(4):
        a.append(a[-1]*p[i][i+1]/p[i+1][i])
    w = [u/sum(a) for u in a]
    def mv(m,x):
        return [sum(m[i][j]*x[j] for j in I) for i in I]
    def mul(m,y):
        return [[sum(m[i][k]*y[k][j] for k in I) for j in I] for i in I]
    def dot(x,y):
        return sum(w[i]*x[i]*y[i] for i in I)
    def norm2(x):
        return dot(x,x)
    def dif(x,y,r):
        return [i-r*j for i,j in zip(x,y)]
    def trace(m):
        return sum(m[i][i] for i in I)
    f = [R(i-2) for i in I]
    r = 1-e/2
    assert max(map(abs,dif(mv(p,f),f,r))) < R('1e-100')
    S = p
    for _ in range(n-1):
        S = mul(S,p)
    K = mul(S,S)
    H=trace(K)
    D=H-trace(mul(K,K))
    z=r**n
    delta=1-z*z
    ell=-D.ln()
    assert 0<delta<D and H<R("2.25")
    A=[max(i,R(0)) for i in f]
    A=[i/norm2(A).sqrt() for i in A]
    B=A[::-1]
    a,b=mv(S,A),mv(S,B)
    W=dif(b,B,z)
    U=dif(mv(p,B),B,r)
    assert min(W)>=0 and min(U)>=0
    # Both choices for assigning the zero state.
    mixed=[]
    for pos in ((2,3,4),(3,4)):
        mixed.append(sum(w[i]*S[i][j]*min(a[i]*a[j],b[i]*b[j])
                         for i in pos for j in I if j not in pos))
    assert abs(mixed[0]-mixed[1])<R('1e-100')
    ratios=[]
    for k in range(2*n+1):
        s=R(2)**(-k)
        v=[min(s*A[i],W[i]) for i in I]
        t=dif([s*x for x in A],v,R(1))
        energy=dot(t,dif(t,mv(p,t),R(1)))
        assert energy<=s*s*(1-r)+s*dot(A,mv(S,U))+R('1e-110')
        ratios.append(norm2(v)/(s*delta/ell+delta**2))
    print("bridge power, D, delta, max truncation ratio, mixed / (delta sqrt(D/ell))",
          n,*(f"{float(x):.4e}" for x in (D,delta,max(ratios),mixed[0]/(delta*(D/ell).sqrt()))))

def characters():
    # Lazy walk on one even spatial cycle with character of order eight.
    # Real parts of eighth roots of unity in cyclic order.
    c=R(2).sqrt()/2
    cosines=[1,c,0,-c,-1,-c,0,c]
    jumps=R(1)/64
    levels=[1-jumps*(1-u) for u in cosines]
    for k in range(1,9):
        assert 1-levels[k%8]<=k*k*(1-levels[1])+R("1e-130")
    assert abs(sum(levels)-8*(1-jumps))<R("1e-130")
    # Only characters 0 and 4 survive translation by two.
    fixed=[k for k in range(8) if (2*k)%8==0]
    assert fixed==[0,4] and 1 not in fixed
    print("character order, full and even-shift heat",8,sum(levels).normalize(),sum(levels[k] for k in fixed).normalize())

def waits():
    for L in (10,100,1000):
        v=R(L)**(-8)
        w=16*R(L).ln()
        def sq(t):
            t=R(t)
            return (1-v)*(-2*t).exp()+v*(-2*t/(L*L)).exp()
        assert (sq(w+1)/sq(w)).sqrt()>R("0.98") and sq(1).sqrt()<R("0.4")
        print("L, first and waited norm ratios",L,*(f"{float(x):.9f}" for x in (sq(1).sqrt(),(sq(w+1)/sq(w)).sqrt())))

if __name__=="__main__":
    getcontext().prec=150
    circles()
    for n in (32,64,128):
        bridge(n)
    characters()
    waits()
