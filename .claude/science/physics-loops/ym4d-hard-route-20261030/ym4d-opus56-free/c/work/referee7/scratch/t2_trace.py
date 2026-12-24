# Lemma 3.4 step 1: complex bond energy.  Direct evaluation of 1/2 tr(e(d xi) Z e(-d xi') Z') for complex d=u+iv,
# compare with 1/2 tr(W1 W2)+ (1/2) v^2(|xi|^2+|xi'|^2), and check the covariance/sign convention of the substitution on
# (i) ordinary bonds, (ii) the twisted bond, (iii) U_23.
import cmath, math, random
random.seed(5)
def mul(A,B): return [[A[0][0]*B[0][0]+A[0][1]*B[1][0],A[0][0]*B[0][1]+A[0][1]*B[1][1]],[A[1][0]*B[0][0]+A[1][1]*B[1][0],A[1][0]*B[0][1]+A[1][1]*B[1][1]]]
def tr(A): return A[0][0]+A[1][1]
def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return [[A[1][1]/d,-A[0][1]/d],[-A[1][0]/d,A[0][0]/d]]
def e(z,xi): # exp(i z xi.sigma/2), z complex
    n=math.sqrt(sum(x*x for x in xi))
    if n==0: return [[1,0],[0,1]]
    c=cmath.cos(z*n/2); s=1j*cmath.sin(z*n/2)/n
    return [[c+s*xi[2],s*(xi[0]-1j*xi[1])],[s*(xi[0]+1j*xi[1]),c-s*xi[2]]]
def rg():
    v=[random.gauss(0,1) for _ in range(4)]; n=math.sqrt(sum(x*x for x in v)); a,b,c,d=[x/n for x in v]
    return [[a+1j*d,c+1j*b],[-c+1j*b,a-1j*d]]
def rv(r):
    v=[random.gauss(0,1) for _ in range(3)]; n=math.sqrt(sum(x*x for x in v)); return [r*x/n for x in v]
worst=-1e9; worstratio=0
for _ in range(200000):
    r1=random.random(); r2=random.random()*math.sqrt(1-r1*r1)
    xi=rv(r1); xp=rv(r2) if random.random()<.7 else [t*r2/r1 for t in xi]
    u=random.uniform(-3,3); v=random.uniform(-1,1); d=complex(u,v)
    Z=rg(); Zp=rg()
    if random.random()<.5: # near-minimal energy configurations
        Zp=inv(Z)
    val=tr(mul(mul(e(d,xi),Z),mul(e(-d,xp),Zp)))/2
    ref=tr(mul(mul(e(u,xi),Z),mul(e(-u,xp),Zp)))/2
    exc=val.real-ref.real-0.5*v*v*(r1*r1+r2*r2)
    worst=max(worst,exc)
    if abs(v)>.05: worstratio=max(worstratio,(val.real-ref.real)/(v*v*(r1*r1+r2*r2)))
print("max of Re(lhs)-[rhs] over 2e5 samples (must be <=0):",worst," max ratio Re-excess/(v^2(|xi|^2+|xi'|^2)):",worstratio,"(claimed <=1/2)")
# substitution convention
mx=0
for _ in range(2000):
    xi=rv(random.random()); xp=rv(random.random()); g=rg(); gp=rg(); U1=rg(); U0=rg()
    z=complex(random.uniform(-2,2),random.uniform(-1,1)); F0=complex(random.uniform(-1,1),random.uniform(-1,1)); F1=complex(random.uniform(-1,1),random.uniform(-1,1))
    sub=lambda U,F: mul(mul(e(-F,xi),U),e(F,xp))
    # untwisted bond p=0,q=1: delta=F(p)-F(q)
    a=tr(mul(sub(U1,F1),inv(sub(U0,F0)))); de=F0-F1
    b=tr(mul(mul(e(de,xi),U1),mul(e(-de,xp),inv(U0)))); mx=max(mx,abs(a-b))
    # twisted bond, F(t=1)=0: twist (e(z xi)g, e(z xp)gp)
    G=mul(e(z,xi),g); Gp=mul(e(z,xp),gp)
    a=tr(mul(mul(G,U1),mul(inv(Gp),inv(sub(U0,F0))))); de=z+F0
    b=tr(mul(mul(e(de,xi),mul(g,U1)),mul(mul(inv(gp),e(-de,xp)),inv(U0)))); mx=max(mx,abs(a-b))
    # U_23(y)=U2(y)U3(y+e2)U2(y+e3)^-1 U3(y)^-1, rotation c_y=e(-F xi_y)
    xs=[rv(random.random()) for _ in range(4)] # y,y+e2,y+e3,y+e2+e3
    U2=rg();U3a=rg();U2b=rg();U3=rg()
    s=lambda U,i,j: mul(mul(e(-F0,xs[i]),U),e(F0,xs[j]))
    a=tr(mul(mul(U2,U3a),mul(inv(U2b),inv(U3))))
    b=tr(mul(mul(s(U2,0,1),s(U3a,1,3)),mul(inv(s(U2b,2,3)),inv(s(U3,0,2))))); mx=max(mx,abs(a-b))
print("max deviation of the three substitution identities (complex z):",mx)
