# Row 2150. Absolute character sum B(g) on the unit four-cube g (16 sites, 24 faces, every link in 3 faces).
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
def run(beta):
    r=[Fr(1)]+[bessel_ratio(beta,k) for k in range(1,NMAX+1)]
    dr=[float((n+1)*r[n]) for n in range(NMAX+1)]
    lab=[0]*24
    tot={'all':0.0,'span':0.0,'thin':0.0,'thick':0.0}
    cnt={'all':0,'span':0,'thin':0,'thick':0}
    byarea={}
    def rec(d,w,n2):
        if d==24:
            S=[p for p in range(24) if lab[p]]
            if not S: return
            val=w*sqrt(float(n2))
            tot['all']+=val; cnt['all']+=1
            cov=set()
            for p in S: cov.update(fverts[p])
            if len(cov)<16: return
            # vertex-connectedness of S
            comp={p:p for p in S}
            def find(x):
                while comp[x]!=x: comp[x]=comp[comp[x]]; x=comp[x]
                return x
            for v in verts:
                ps=[p for p in vfaces[v] if lab[p]]
                for q in ps[1:]: comp[find(q)]=find(ps[0])
            if len({find(p) for p in S})>1: return
            tot['span']+=val; cnt['span']+=1
            thick=any(lab[a] and lab[b] and lab[c] for a,b,c in links)
            key='thick' if thick else 'thin'
            tot[key]+=val; cnt[key]+=1
            if not thick:
                k=(len(S),max(lab)); byarea[k]=byarea.get(k,0)+1
            return
        p=order[d]
        for n in range(NMAX+1):
            lab[p]=n
            ok=True
            for a,b,c in closed_at[d]:
                if not adm(lab[a],lab[b],lab[c]): ok=False; break
            if not ok: continue
            m=n2
            for v in vclosed_at[d]:
                s=sixj2(*[lab[q] for q in vfaces[v]])
                if s is None or s==0: ok=False; break
                m=m*s
            if not ok: continue
            rec(d+1,w*dr[n],m)
        lab[p]=0
    rec(0,1.0,Fr(1))
    r1=float(r[1])
    print("beta",beta,"NMAX",NMAX,"r1 %.12f"%r1)
    print("  labelled face sets (nonempty, admissible, nonzero):",cnt)
    print("  absolute sums: all %.6e  spanning-connected B %.6e  thin part %.6e  thick part %.6e"%(tot['all'],tot['span'],tot['thin'],tot['thick']))
    print("  thin spanning sheets by (area, label): ",dict(sorted(byarea.items())))
    print("  check 4 r1^14 = %.6e,  r1^16 = %.6e"%(4*r1**14,r1**16))
# normalisation checks (T2): 6j^2 with a zero, and the cube vertex
print("6j^2 {1 1 0; 0 0 1} (labels) =",sixj2(1,1,0,0,0,1)," expect 1/2")
print("6j^2 {1 1 2; 1 1 2}        =",sixj2(1,1,2,1,1,2)," expect 1/36")
for b in (Fr(7,10),Fr(1)): run(b)
