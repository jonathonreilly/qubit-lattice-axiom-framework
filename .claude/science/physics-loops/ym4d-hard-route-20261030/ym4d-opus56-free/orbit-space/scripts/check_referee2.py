# my own checks of the referee's objections 1, 2 and of the improved constant in Theorem 8(a)
from math import exp
from itertools import product
# (1) Remark 8.1: six face-centre plaquettes of a cube of side 3 per block; count plaquettes that share a link with one of them; slices that contain their links
def links(p):   # plaquette = (site, i, j), i<j ; links = (site, dir)
    (x,i,j)=p; e=lambda v,k:tuple(v[a]+(a==k) for a in range(3))
    return [(x,i),(x,j),(e(x,i),j),(e(x,j),i)]
def six(o):
    out=[]
    for ax in range(3):
        i,j=[k for k in range(3) if k!=ax]
        for h in (0,3):
            v=[1,1,1]; v[ax]=h; out.append((tuple(v[a]+o[a] for a in range(3)),i,j))
    return out
for b in (4,5,6,7):
    N=2*b; m=lambda v:tuple(c%N for c in v)
    sp=[p for o in product((0,b),repeat=3) for p in six(o)]
    L=[(m(x),d) for p in sp for (x,d) in links(p)]
    assert len(set(L))==len(L)          # no common links
    S=set(L); cnt=0
    for x in product(range(N),repeat=3):
        for i,j in ((0,1),(0,2),(1,2)):
            if any((m(y),d) in S for (y,d) in links((x,i,j))): cnt+=1
    print("b=%d left out per block=%.1f fraction=%.4f  26/b^3=%.4f  slices c mod b with special links: %s"%(b,cnt/8,cnt/(3*N**3),26/b**3,sorted({x[d]%b for (x,d) in S})))
# (2) counterexample to 'convex + pointwise limit => integrals converge as T->infinity'
for T in (10.,100.,1000.):
    n=200000; h=T/n; f=lambda t: exp(-t)+exp(-(T-t))+1/T
    print("T=%6.0f integral of convex f_T = %.4f  (integral of the pointwise limits: 2)"%(T,h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(T))/2)))
# (3) smallest Casimir of a non-trivial irrep (j1..j4) of the corner group that occurs in functions of 4 links: -1 at all corners acts trivially, so 2(j1+..+j4) is even
best=min(sum(k*(k+2)/4 for k in t) for t in product(range(5),repeat=4) if any(t) and sum(t)%2==0)
print("smallest Casimir =",best," => orbit eigenvalue >=",best/4,", cost >= s *",best/8)
