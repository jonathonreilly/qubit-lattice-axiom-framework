# Row 2150. Absolute character sum B(g) on a unit four-cube plus one cap (20 sites, 29 faces). Derived from fourcube.py.
# The cap is a five-face disk on the square p0; its interior link variables are integrated exactly (see the note, 1.5).
# Every link has a one-dimensional invariant space, so |I(S,n)| = prod_v |6j_v| exactly (section 2).
# Weights: prod_p d_n r_n * sqrt(prod_v 6j_v^2). 6j^2 is exact (Fraction); the final sums are floats (guide digits)
# with the label cutoff NMAX; the tail is bounded in the note. Run: python3 -I -B fourcube.py [NMAX]
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from math import factorial as f, sqrt
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 3
def bessel_ratio(beta,k,terms=60):
    # r_k = I_{k+1}(beta)/I_1(beta), rational partial sums (beta rational); tails below 1e-60
    def I(nu):
        h=beta/2; s=Fr(0)
        for m in range(terms): s+=h**(2*m+nu)/(f(m)*f(m+nu))
        return s
    return I(k+1)/I(1)
def tri2(a,b,c):
    # Delta^2 for integer labels (twice the spins); zero if not admissible
    if (a+b+c)%2 or a+b<c or a+c<b or b+c<a: return None
    s=(a+b+c)//2
    return Fr(f(s-c)*f(s-b)*f(s-a),f(s+1))
SIXJ={}
def sixj2(a,b,c,d,e,ff):
    key=(a,b,c,d,e,ff)
    if key in SIXJ: return SIXJ[key]
    t1=tri2(a,b,c); t2=tri2(a,e,ff); t3=tri2(d,b,ff); t4=tri2(d,e,c)
    if None in (t1,t2,t3,t4): SIXJ[key]=None; return None
    A=[(a+b+c)//2,(a+e+ff)//2,(d+b+ff)//2,(d+e+c)//2]
    Bq=[(a+b+d+e)//2,(b+c+e+ff)//2,(a+c+d+ff)//2]
    W=Fr(0)
    for t in range(max(A),min(Bq)+1):
        den=1
        for x in A: den*=f(t-x)
        for y in Bq: den*=f(y-t)
        W+=Fr((-1)**t*f(t+1),den)
    v=t1*t2*t3*t4*W*W
    SIXJ[key]=v; return v
AX=range(4)
faces=[]   # (i,j,frozen coords dict)
fidx={}
for i,j in combinations(AX,2):
    k,l=[a for a in AX if a not in (i,j)]
    for xk,xl in product((0,1),repeat=2):
        fidx[(i,j,xk,xl)]=len(faces); faces.append((i,j,k,l,xk,xl))
def face_at(v,i,j):
    i,j=min(i,j),max(i,j); k,l=[a for a in AX if a not in (i,j)]
    return fidx[(i,j,v[k],v[l])]
verts=list(product((0,1),repeat=4))
vfaces={v:[face_at(v,0,1),face_at(v,0,2),face_at(v,0,3),face_at(v,2,3),face_at(v,1,3),face_at(v,1,2)] for v in verts}
links=[]
for i in AX:
    others=[a for a in AX if a!=i]
    for xs in product((0,1),repeat=3):
        v=[0]*4
        for a,x in zip(others,xs): v[a]=x
        links.append(tuple(face_at(tuple(v),i,a) for a in others))
fverts=[[v for v in verts if p in vfaces[v]] for p in range(24)]
# face order: greedy to close links early
order=[]; rem=set(range(24))
while rem:
    best=max(rem,key=lambda p:(sum(1 for L in links if p in L and sum(1 for q in L if q in order)==2),
                               sum(1 for L in links if p in L and sum(1 for q in L if q in order)==1),-p))
    order.append(best); rem.discard(best)
pos={p:i for i,p in enumerate(order)}
closed_at=[[] for _ in range(24)]
for L in links: closed_at[max(pos[p] for p in L)].append(L)
vclosed_at=[[] for _ in range(24)]
for v in verts: vclosed_at[max(pos[p] for p in vfaces[v])].append(v)
def adm(a,b,c): return (a+b+c)%2==0 and a+b>=c and a+c>=b and b+c>=a

P0=0
seam=set(fverts[P0]); seamlinks=[L for L in links if P0 in L]
def run(beta):
    r=[Fr(1)]+[bessel_ratio(beta,k) for k in range(1,NMAX+1)]
    dr=[float((n+1)*r[n]) for n in range(NMAX+1)]
    lab=[0]*24
    tot={'span':0.0,'thin':0.0,'thick':0.0}; cnt={'span':0,'thin':0,'thick':0}
    for b in range(1,NMAX+1):
        capw=dr[b]**5/float((b+1)**4)      # five cap faces, four tip vertices (1/d_b)^(1/2) each, and (1/d_b)^(1/2) at each seam vertex
        def nv(v):
            labs=[lab[q] for q in vfaces[v]]
            if v in seam:
                i=vfaces[v].index(P0); a=labs[i]; s=Fr(0)
                for c in range(abs(a-b),a+b+1,2):
                    labs[i]=c; x=sixj2(*labs)
                    if x: s+=x
                return s
            return sixj2(*labs)
        def rec(d,w,n2):
            if d==24:
                S=[p for p in range(24) if lab[p]]
                cov=set(seam)
                for p in S: cov.update(fverts[p])
                if len(cov)<16: return
                comp={p:p for p in S}; comp['cap']='cap'
                def find(x):
                    while comp[x]!=x: comp[x]=comp[comp[x]]; x=comp[x]
                    return x
                for v in verts:
                    ps=[p for p in vfaces[v] if lab[p]]+(['cap'] if v in seam else [])
                    for q in ps[1:]: comp[find(q)]=find(ps[0])
                if len({find(p) for p in comp})>1: return
                val=w*capw*sqrt(float(n2))
                tot['span']+=val; cnt['span']+=1
                thick=any(lab[x] and lab[y] and lab[z] for x,y,z in links) or any(sum(1 for q in L if lab[q])>=2 for L in seamlinks)
                key='thick' if thick else 'thin'
                tot[key]+=val; cnt[key]+=1
                return
            p=order[d]
            for n in range(NMAX+1):
                lab[p]=n; ok=True
                for L in closed_at[d]:
                    if L in seamlinks: continue
                    if not adm(lab[L[0]],lab[L[1]],lab[L[2]]): ok=False; break
                if not ok: continue
                m=n2
                for v in vclosed_at[d]:
                    s=nv(v)
                    if s is None or s==0: ok=False; break
                    m=m*s
                if not ok: continue
                rec(d+1,w*dr[n],m)
            lab[p]=0
        rec(0,1.0,Fr(1))
    r1=float(r[1])
    print("beta",beta,"NMAX",NMAX,"(cap label and face labels)")
    print("  labelled sets with support exactly the 20 sites:",cnt)
    print("  absolute sums: B %.6e  thin part %.6e  thick part %.6e"%(tot['span'],tot['thin'],tot['thick']))
    print("  check 4 r1^18 = %.6e"%(4*r1**18))
for b in (Fr(7,10),Fr(1)): run(b)
