"""Free-chain check for part w2-nn, one space dimension, one component. Standard library only, 50-digit arithmetic.
h(l): kinetic sin(l) on a0; heavy links D*b_k^+(a_k - T_k a_{k-1}) + h.c.; difference links T vanish at l=0.
Also an on-site bilinear between nearest-neighbour copies (an extra odd kinetic term), as in the construction.
Prints the light eigenvalue and the light amplitude on the last field; halving l should divide the latter by 2^R."""
AUDIT_TIMEOUT_SEC = 120
from decimal import Decimal as Dc, getcontext
getcontext().prec=50
class Z:
    __slots__=('r','i')
    def __init__(s,r,i=0): s.r=Dc(r); s.i=Dc(i)
    def __add__(a,b): return Z(a.r+b.r,a.i+b.i)
    def __sub__(a,b): return Z(a.r-b.r,a.i-b.i)
    def __mul__(a,b): return Z(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r)
    def conj(a): return Z(a.r,-a.i)
    def n2(a): return a.r*a.r+a.i*a.i
    def inv(a): n=a.n2(); return Z(a.r/n,-a.i/n)
def cs(x):
    c=s=Dc(0); t=Dc(1)
    for k in range(60):
        if k%2==0: c+=t*(-1)**(k//2)
        else: s+=t*(-1)**(k//2)
        t=t*x/(k+1)
    return c,s
def build(l,D,eps,pairs,sym=True,broken=False):
    c,s=cs(l); one=Z(1); p=Z(c,s)-one; m=Z(c,-s)-one; sp=Z(c,s); sm=Z(c,-s)
    # fields: a0 ; copies q+-,(b) of a0 shifted by +-1 ; then pairs of difference links
    names=['a0','q+','q-','bq+','bq-']; links=[('bq+','q+',[('a0',sp*Z(eps))]),('bq-','q-',[('a0',sm*Z(eps))])]
    prev='a0'; e=Z(eps)
    for k in range(pairs):
        u,v,w=f'u{k}',f'v{k}',f'w{k}'; names+=[u,v,w,'b'+u,'b'+v,'b'+w]
        links+=[('b'+u,u,[(prev,p*e)]),('b'+v,v,[(prev,m*e)]),('b'+w,w,[(u,m),(v,p)])]; prev=w; e=one
    ix={x:i for i,x in enumerate(names)}; n=len(names); H=[[Z(0) for _ in range(n)] for _ in range(n)]
    def add(a,b,z): H[ix[a]][ix[b]]=H[ix[a]][ix[b]]+z; H[ix[b]][ix[a]]=H[ix[b]][ix[a]]+z.conj()
    H[0][0]=Z(s)
    for b,a,src in links:
        add(b,a,Z(D)); [add(b,x,Z(0)-Z(D)*t) for x,t in src]
    add('a0','q+',Z(0,Dc('-.3'))); add('a0','q-',Z(0,Dc('.3')))       # odd extra kinetic term, on-site in copies
    if broken: add('a0','q+',Z(Dc('.3')))                                # control: breaks l -> -l oddness
    return H,ix[prev]
def solve(H,x):
    n=len(H); A=[r[:]+[x[i]] for i,r in enumerate(H)]
    for i in range(n):
        p=max(range(i,n),key=lambda r:A[r][i].n2()); A[i],A[p]=A[p],A[i]; q=A[i][i].inv()
        A[i]=[y*q for y in A[i]]
        for r in range(n):
            if r!=i and A[r][i].n2()!=0: f=A[r][i]; A[r]=[y-f*z for y,z in zip(A[r],A[i])]
    return [A[i][n] for i in range(n)]
def light(H):
    n=len(H); sh=Dc('1e-9'); K=[[H[i][j]-Z(sh) if i==j else H[i][j] for j in range(n)] for i in range(n)]
    x=[Z(1)]+[Z(0)]*(n-1)
    for _ in range(40):
        x=solve(K,x); N=sum(y.n2() for y in x).sqrt(); x=[Z(y.r/N,y.i/N) for y in x]
    E=sum((x[i].conj()*sum((H[i][j]*x[j] for j in range(n)),Z(0))).r for i in range(n)); return E,x
for pairs in (1,2,3):
    print('R =',2*pairs)
    last=None
    for k in range(5):
        l=Dc('.2')/2**k; H,e=build(l,Dc(5),Dc('.2'),pairs); E,x=light(H); a=x[e].n2().sqrt()
        print('  l=%.5f  E/l=%.8f  amp=%.3e  ratio=%s'%(l,E/l,a,'-' if last is None else '%.4f (2^R=%d)'%(last/a,4**pairs)))
        if last is not None and abs(last/a/4**pairs-1)>.01: raise SystemExit('FAIL: ratio')
        last=a
H,e=build(Dc(0),Dc(5),Dc('.2'),2); E=light(H)[0]; print('E(0), symmetric couplings: %.1e'%E)
if abs(E)>Dc('1e-40'): raise SystemExit('FAIL: light level at zero')
H,e=build(Dc(0),Dc(5),Dc('.2'),2,broken=True); E=light(H)[0]; print('E(0), oddness broken (control): %.4f'%E)
if abs(E)<Dc('.01'): raise SystemExit('FAIL: control did not move the level')
