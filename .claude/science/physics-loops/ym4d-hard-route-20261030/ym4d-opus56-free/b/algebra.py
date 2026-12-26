# Exact check of the twist algebra used in attack.md (sections 2 and 4), on RANDOM data Z^e, e in F_2^6.
# These are identities of finite Fourier analysis, so random rational input tests every sign and label.
# It does not test positivity statements (domination); those are proved from the transfer operator.
import itertools, random
from fractions import Fraction as F
AX=(1,2,3,4)
planes=[frozenset(p) for p in itertools.combinations(AX,2)]
twists=[frozenset(s) for r in range(7) for s in itertools.combinations(planes,r)]
random.seed(1)
Z={e:F(random.randint(1,10**6),random.randint(1,10**3)) for e in twists}

def P(a,b): return frozenset((a,b))
def third(i,a):                    # the two spatial axes other than a, in frame i
    return [b for b in AX if b not in (i,a)]
def tw(i,k,B):                     # twist with electric part k (dict axis->bit), magnetic part B (dict axis->bit)
    e=set()
    for a in AX:
        if a==i: continue
        if k[a]: e.add(P(i,a))
        if B[a]:
            b,c=third(i,a); e.add(P(b,c))
    return frozenset(e)
def vecs(i):
    ax=[a for a in AX if a!=i]
    for bits in itertools.product((0,1),repeat=3): yield dict(zip(ax,bits))
def dot(u,v): return sum(u[a]*v[a] for a in u)%2
def sector(i,chi,B):               # Z^{(i)}_{chi,B}
    return sum((-1)**dot(k,chi)*Z[tw(i,k,B)] for k in vecs(i))/8
S={}
for i in AX:
    for chi in vecs(i):
        for B in vecs(i):
            S[i,tuple(sorted(chi.items())),tuple(sorted(B.items()))]=sector(i,chi,B)
def s(i,chi,B):
    ax=[a for a in AX if a!=i]
    return S[i,tuple((a,chi.get(a,0)) for a in ax),tuple((a,B.get(a,0)) for a in ax)]
N={j:sum(Z[e] for e in twists if all(j in p for p in e))/8 for j in AX}
ok=True
for i in AX:
    ok&= N[i]==s(i,{},{})
    for j in AX:
        if j==i: continue
        l,n=[a for a in AX if a not in (i,j)]
        tot=0
        for cl,cn,bl,bn in itertools.product((0,1),repeat=4):
            tot+=s(i,{l:cl,n:cn},{l:bl,n:bn})
        ok&= N[j]==tot/4                                         # Lemma 2
        for sl,sn,tl,tn in itertools.product((0,1),repeat=4):    # Fourier relation between frames
            rhs=0
            for cl,cn,bl,bn in itertools.product((0,1),repeat=4):
                rhs+=(-1)**(sl*bn+sn*bl+tn*cl+tl*cn)*s(i,{l:cl,n:cn},{l:bl,n:bn})
            ok&= s(j,{l:sl,n:sn},{l:tl,n:tn})==rhs/4
        # frame l expression of the charged sector (sigma_l=1, sigma_n, B=0) with time axis j
        for sn in (0,1):
            rhs=0
            for ci,cn2,bi,bn in itertools.product((0,1),repeat=4):
                # in frame l the spatial axes are i,j,n ; chi_j=1 ; B_j=0 ; plane {j,n}<->B_i ; plane {j,i}<->B_n
                rhs+=(-1)**(sn*bi)*s(l,{j:1,i:ci,n:cn2},{i:bi,n:bn})
            ok&= s(j,{l:1,n:sn},{})==rhs/4
print("Lemma 2, Fourier relation, frame-l formula:",ok)
# K={ij} identity and (star), written for every labelling, on general (non-symmetric) data
ok2=True
for i,j,l,n in itertools.permutations(AX):
    lhs=(Z[frozenset()]+Z[frozenset([P(i,j)])])/2
    a=sum(s(i,{l:x,n:y},{}) for x in (0,1) for y in (0,1))
    b=sum(s(l,{i:x,j:y,n:z},{n:B}) for x in (0,1) for y in (0,1) for z in (0,1) for B in (0,1))/2
    ok2&= lhs==a==b
    d=Z[frozenset([P(i,j),P(i,l)])]-Z[frozenset([P(i,j),P(i,l),P(i,n)])]
    ok2&= d==2*(s(i,{n:1},{})-s(i,{n:1,j:1},{})-s(i,{n:1,l:1},{})+s(i,{n:1,j:1,l:1},{}))
    g=(Z[frozenset()]+Z[frozenset([P(i,j)])]+Z[frozenset([P(i,l)])]+Z[frozenset([P(i,j),P(i,l)])])/4
    ok2&= g==s(i,{},{})+s(i,{n:1},{})
    ok2&= g==sum(s(n,{i:x,j:y,l:z},{l:bl,j:bj}) for x in (0,1) for y in (0,1) for z in (0,1) for bl in (0,1) for bj in (0,1))/4
print("single-plane identity, (star), two-plane identity:",ok2)
# Classification: subsets H of F_2^4 with |H|=4, 0 in H, Fourier sums in {0,4}  <=> subgroups of order 4;
# with domination (chi,B) in H => (0,B) in H  they are products C x B.
pts=list(itertools.product((0,1),repeat=4))   # (chi_l,chi_n,B_l,B_n)
def pair(v,h): return (v[0]*h[3]+v[1]*h[2]+v[3]*h[0]+v[2]*h[1])%2
good=[]
for rest in itertools.combinations([p for p in pts if any(p)],3):
    H=((0,0,0,0),)+rest
    if all(sum((-1)**pair(v,h) for h in H) in (0,4) for v in pts): good.append(frozenset(H))
sub=[H for H in good if all(tuple((a+b)%2 for a,b in zip(h,g)) in H for h in H for g in H)]
dom=[H for H in good if all((0,0,h[2],h[3]) in H for h in H)]
sym=[H for H in dom if all((h[1],h[0],h[3],h[2]) in H for h in H)]
print("four-element sets with sums in {0,4}:",len(good)," all subgroups:",len(sub)==len(good),
      " with domination:",len(dom)," also l<->n symmetric:",len(sym))
for H in sym: print("   ",sorted(H))
def perp(H): return frozenset(v for v in pts if all(pair(v,h)==0 for h in H))
C=frozenset((0,0,a,b) for a in (0,1) for b in (0,1)); E=frozenset((a,b,0,0) for a in (0,1) for b in (0,1))
print("annihilator of full magnetic is full magnetic:",perp(C)==C,"; of full electric is full electric:",perp(E)==E)
