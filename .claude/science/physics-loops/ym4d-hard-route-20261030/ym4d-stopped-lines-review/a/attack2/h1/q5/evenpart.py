# Own scalars for (1983), the equal-parity tail and Y_2, from the walk determinant (1984); exact rational power series.
from fractions import Fraction as Fr
from math import comb, sqrt
def mul(a,b,N):
    c=[Fr(0)]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if i+j>N: break
                c[i+j]+=x*y
    return c
def inv(a,N):
    b=[Fr(0)]*(N+1); b[0]=1/a[0]
    for n in range(1,N+1): b[n]=-sum(a[k]*b[n-k] for k in range(1,min(n,len(a)-1)+1))/a[0]
    return b
def power(a,e,N):
    r=[Fr(1)]+[Fr(0)]*N
    for _ in range(e): r=mul(r,a,N)
    return r
def det(d,N):
    V=3**d; q=2*d-1
    r=power([Fr(1),Fr(0),Fr(-1)],(d-1)*V,N)
    for j in range(d+1): r=mul(r,power([Fr(1),Fr(-(2*d-3*j)),Fr(q)],comb(d,j)*2**j,N),N)
    return r
# independent check of (1984): traces of N^l from an explicit arc matrix
def traces(d,L):
    import itertools
    S=list(itertools.product(range(3),repeat=d)); arcs=[]
    for v in S:
        for i in range(d):
            for s in (1,2):
                w=list(v); w[i]=(w[i]+s)%3; arcs.append((v,tuple(w)))
    ix={a:i for i,a in enumerate(arcs)}
    out={}
    for a in arcs: out.setdefault(a[0],[]).append(a)
    nxt=[[ix[b] for b in out[a[1]] if b[1]!=a[0]] for a in arcs]
    # vertex/arc transitivity: Tr N^l = (#arcs) * (closed walks from arc 0)
    vec=[0]*len(arcs); vec[0]=1; T=[]
    for l in range(1,L+1):
        nv=[0]*len(arcs)
        for i,x in enumerate(vec):
            if x:
                for j in nxt[i]: nv[j]+=x
        vec=nv; T.append(len(arcs)*vec[0])
    return T
N=60
for d in (2,3):
    D=det(d,N); T=traces(d,10)
    # log det = - sum Tr N^l x^l / l
    lg=[Fr(0)]*(N+1)
    for n in range(1,N+1): lg[n]=(n*D[n]-sum(k*lg[k]*D[n-k] for k in range(1,n)))/n
    assert all(-l*lg[l]==T[l-1] for l in range(1,11)), "Ihara determinant"
    G=mul(inv(D,N),inv(D,N),N)
    print("d=%d: Tr N^l/2l for l=3..9:"%d,[str(Fr(T[l-1],2*l)) for l in range(3,10)])
    def tail(x,l0,full):
        # sum over all degrees minus degrees < l0; closed form value of the determinant in floats
        q=2*d-1; v=(1-x*x)**((d-1)*3**d)
        for j in range(d+1): v*=(1-(2*d-3*j)*x+q*x*x)**(comb(d,j)*2**j)
        return v**-2-sum(float(G[k])*x**k for k in range(l0))
    y,z=0.04261,0.0354
    print("   tail l>=6 at y: %.4g"%tail(y,6,0), "   series check %.4g"%sum(float(G[k])*y**k for k in range(6,N+1)))
    if d==3:
        w=0.02881; r=tail(z,10,0); short=9*(27*w**6+81*w**8)
        print("   (1983): short %.4g, tail l>=10 at z %.4g (series %.4g), norm <= sqrt(2.62*sum) = %.6f ; printed 0.00069"%(short,r,sum(float(G[k])*z**k for k in range(10,N+1)),sqrt(2.62*(short+r))))
        print("   with H_0 measured 1.846: %.6f ; leading true size sqrt(27) w^3 = %.6f"%(sqrt(1.846*(short+r)),sqrt(27)*w**3))
        print("   equal-parity tail: 2.62*%.4g = %.4g"%(tail(y,6,0),2.62*tail(y,6,0)))
    if d==2:
        rho1=0.38158**3; rho2=0.10218**3
        assert 1.5*rho2<=rho1**2
        # next price ratios (n+2)/2 * (r_{n+1}/r_n)^3 with r_{n+1}/r_n<=1.7/(2(n+2))
        assert all((n+2)/2*(1.7/(2*(n+2)))**3<=rho1 for n in range(2,60))
        print("   Y_2 <= det^{-2} at u^3=%.5f: %.6f ; printed 1.008"%(rho1,1+tail(rho1,1,0)))
