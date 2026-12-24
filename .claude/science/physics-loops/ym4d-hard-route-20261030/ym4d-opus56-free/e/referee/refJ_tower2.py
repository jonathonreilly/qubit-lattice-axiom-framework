# refJ_tower2.py (referee J).  Uses refJ_tower.py.  Further exact tests on the complete finite tower:
#  - gauge invariance imposed in d=4 exactly (explicit null kinematics in split signature) instead of generic d;
#  - o itself a member of the tower (s_o = s_1): then a unit charge F_oo(0) != 0 is allowed;
#  - negative controls: drop (3) boundedness of the helicity-flip entries, or drop (1) crossing;
#  - further statements of T in the model: first moments, (1895), P on the circular columns, (2148).
from fractions import Fraction as Q
import random, sys, os
here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here,'refJ_tower.py')).read().split("if __name__=='__main__':")[0])

# ---------- d=4 gauge condition: metric of split signature, v=(x1,y1,x2,y2), v.w = x1 y1' + y1 x1' + x2 y2' + y2 x2'
def d4(v,w): return v[0]*w[1]+v[1]*w[0]+v[2]*w[3]+v[3]*w[2]
def basis_perp(p):       # three independent vectors orthogonal to p
    out=[]; pp=d4(p,p)
    for i in range(4):
        e=[Q(0)]*4; e[i]=Q(1); f=d4(e,p)/pp
        out.append([a-f*b for a,b in zip(e,p)])
    # choose three independent ones
    import itertools
    for tri in itertools.combinations(out,3):
        G=[[d4(a,b) for b in tri] for a in tri]
        det=(G[0][0]*(G[1][1]*G[2][2]-G[1][2]*G[2][1])-G[0][1]*(G[1][0]*G[2][2]-G[1][2]*G[2][0])+G[0][2]*(G[1][0]*G[2][1]-G[1][1]*G[2][0]))
        if det!=0: return list(tri),G,det
def inv3(G,det):
    c=[[Q(0)]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            a=[r for r in range(3) if r!=i]; b=[r for r in range(3) if r!=j]
            c[j][i]=(-1)**(i+j)*(G[a[0]][b[0]]*G[a[1]][b[1]]-G[a[0]][b[1]]*G[a[1]][b[0]])/det
    return c
def gauge4_rows(so,sj,al):
    """for each traceless pair of polarisations: dict mono -> value of d/dzeta mono(n+zeta k) at k^2=0"""
    be=(so-sj)/2; k=[Q(1),Q(0),Q(0),Q(0)]; n=[Q(0),Q(0),Q(1),Q(0)]
    pj=[al,be,(sj-2*al*be)/2,Q(1)]; p=[a+b for a,b in zip(pj,k)]
    assert d4(pj,pj)==sj and d4(p,p)==so and d4(n,k)==0 and d4(n,pj)==1
    U,Gu,du=basis_perp(p); L,Gl,dl=basis_perp(pj); Iu=inv3(Gu,du); Il=inv3(Gl,dl)
    B=[[[d4(u,l)] for l in L] for u in U]
    def F(zz):
        nn=[a+zz*b for a,b in zip(n,k)]
        return ([[d4(nn,l)] for l in L],B,[[d4(nn,u)] for u in U],[[d4(k,u)] for u in U],[[d4(k,l)] for l in L]), d4(nn,pj)
    def val(m,zz,p_,q_,r_,s_):
        f,b=F(zz); v=mono(m,f,p_,q_,r_,s_); return (v[0] if v else Q(0))*b**(2-m[0]-m[2])
    rows=[]
    tab={}
    for m in MON:
        # derivative in zeta of a polynomial of degree <=2 : (v(1)-v(-1))/2
        t={}
        for p_ in range(3):
            for q_ in range(p_,3):
                for r_ in range(3):
                    for s_ in range(r_,3):
                        t[(p_,q_,r_,s_)]=(val(m,Q(1),p_,q_,r_,s_)-val(m,Q(-1),p_,q_,r_,s_))/2
        def g(p_,q_,r_,s_): return t[(min(p_,q_),max(p_,q_),min(r_,s_),max(r_,s_))]
        for p_ in range(3):
            for q_ in range(p_,3):
                for r_ in range(3):
                    for s_ in range(r_,3):
                        def tl(r2,s2):
                            return g(p_,q_,r2,s2)-Gu[p_][q_]/3*sum(Iu[x][y]*g(x,y,r2,s2) for x in range(3) for y in range(3))
                        w=tl(r_,s_)-Gl[r_][s_]/3*sum(Il[x][y]*tl(x,y) for x in range(3) for y in range(3))
                        tab.setdefault((p_,q_,r_,s_),{})[m]=w
    return list(tab.values())

def build2(so,s,c,dmax,gauge='generic',crossing=True,flips=True,bounded=True):
    N=len(s); idx,eqs,gterm,ent,coeff=build(so,s,c,dmax)
    n=len(idx); eqs=[]
    if crossing:
        for i in range(N):
            for m in MON:
                (a_,b_,c_)=m; r=[Q(0)]*n; r[idx[('g',i,i,m)]]+=1; r[idx[('g',i,i,(a_,c_,b_))]]-=(-1)**(b_+c_)
                if any(r): eqs.append(r)
    if bounded:
        for j in range(N):
            for blk in (EVEN,ODD):
                for e1 in blk:
                    for e2 in blk:
                        if not flips and (e1,e2)!=('zz','zz'): continue
                        top=max(len(ent[(j,e1,e2,m)]) for m in MON)-1+2*dmax
                        for k in range(1,top+1):
                            r=coeff(j,e1,e2,k)
                            if any(r): eqs.append(r)
    for j in range(N):
        db=(so-s[j])/2
        def Hrow(m):
            H=[Q(0)]*n; H[idx[('D',j,m,0)]]+=1
            for i in range(N):
                ii,sg=gterm(i,j,m); H[ii]+=sg*c[i]/s[i]
            return H
        HR={m:Hrow(m) for m in MON}
        if gauge=='generic':
            acc={}
            for m in MON:
                i_,j_,k_=m; ex=dict(A=i_,B=j_,C=k_,a=2-j_-k_,b=2-i_-k_,c=2-i_-j_); H=HR[m]
                for (v,w,cf) in (('A','c',Q(1)),('C','a',Q(1)),('b',None,db)):
                    if ex[v]==0 or cf==0: continue
                    e=dict(ex); f=cf*ex[v]; e[v]-=1
                    if w: e[w]+=1
                    key=tuple(e[x] for x in 'ABCabc'); R=acc.setdefault(key,[Q(0)]*n)
                    for q_,val in enumerate(H):
                        if val: R[q_]+=f*val
            eqs+=[r for r in acc.values() if any(r)]
        elif gauge=='d4':
            for al in (Q(1),Q(-2,3)):
                for row in gauge4_rows(so,s[j],al):
                    r=[Q(0)]*n
                    for m,w in row.items():
                        if w:
                            for q_,val in enumerate(HR[m]):
                                if val: r[q_]+=w*val
                    if any(r): eqs.append(r)
    return idx,eqs,gterm,ent,coeff

def residue(so,s,idx,gterm,ent,i,j,e1,e2):
    """residue of the entry at x=-s_i ; odd entries carry one explicit factor t, stripped (value of entry/t)"""
    n=len(idx); r=[Q(0)]*n
    for m in MON:
        p=ent[(j,e1,e2,m)]
        if any(p[1::2]):
            assert not any(p[0::2]); v=sum((w*(-s[i])**k for k,w in enumerate(p[1::2])),Q(0))
        else: v=sum((w*(-s[i])**k for k,w in enumerate(p[0::2])),Q(0))
        ii,sg=gterm(i,j,m); r[ii]+=sg*v
    return r
def report(tag,so,s,c,dmax,**kw):
    N=len(s); idx,eqs,gterm,ent,coeff=build2(so,s,c,dmax,**kw)
    ns=nullspace(eqs,len(idx)); P,F0,R=functionals(so,s,c,idx,gterm,ent,coeff)
    bad=0; nP=0; nF=0; pair=0; kap=set()
    for v in ns:
        p=[ap(r,v) for r in P]; lhs=[sum(c[j]*ap(R[i][j],v) for j in range(N)) for i in range(N)]
        if any(lhs[i]+s[i]*p[i]!=0 for i in range(N)): bad+=1
        for i in range(N):
            if p[i]!=0: kap.add(-4*lhs[i]/(s[i]*p[i]))
        nP+=any(p); nF+=any(ap(r,v) for r in F0)
        pair+=any(ap(R[i][j],v)*s[j]!=ap(R[j][i],v)*s[i] for i in range(N) for j in range(N))
    print('%-46s N=%d dim=%3d  P!=0:%3d  F(0)!=0:%3d  pairwise identity violated:%3d  (2157) violated:%3d  kappa values: %s'%(tag,N,len(ns),nP,nF,pair,bad,sorted(map(str,kap))[:6]))
    return idx,ns,gterm,ent,coeff

if __name__=='__main__':
    random.seed(7)
    def masses(N,so):
        s=[]
        while len(s)<N:
            v=Q(random.randint(1,12),random.randint(1,4))
            if v not in s and v!=so: s.append(v)
        return s
    def cs(N): return [Q(random.choice([-3,-2,-1,1,2,3]),random.randint(1,3)) for _ in range(N)]
    print('kappa := -(4) sum_j c_j R_ij /(s_i P_oi);  claim (2157): kappa = 4')
    for N in (2,3,4):
        so=Q(random.randint(2,9),random.randint(1,4)); s=masses(N,so); c=cs(N)
        report('generic-d conservation',so,s,c,1); report('d=4 conservation',so,s,c,1,gauge='d4')
    for N in (2,3,4):
        so=Q(random.randint(2,9),random.randint(1,4)); s=masses(N,so); s[0]=so; c=cs(N)
        report('o in the tower, s_1=s_o, generic d',so,s,c,1); report('o in the tower, s_1=s_o, d=4',so,s,c,1,gauge='d4')
    print('negative controls:')
    so=Q(5,2); s=[Q(3),Q(9,4),Q(7)]; c=[Q(1,3),Q(-2),Q(1)]
    report('all constraints',so,s,c,1)
    report('no crossing on the diagonal',so,s,c,1,crossing=False)
    report('only the zz,zz entry bounded',so,s,c,1,flips=False)
    report('no conservation at k^2=0',so,s,c,1,gauge='none')
