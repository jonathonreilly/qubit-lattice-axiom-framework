# refJ_tower.py (referee J).  COMPLETE finite tower model for (2157),(2158): exact rational arithmetic.
# o, and tower states i=1..N, are massive spin-2 particles.  T = sum_i c_i phi_i (linear part) + bilinear part.
# <o|T(k)|j>^{nn} on the null plane (n.k=0, k^2=-x, x=|q|^2) = sum_B H^B_j(x) mono_B ,
#   H^B_j(x) = sum_i c_i g^B_{ij}/(s_i+x) + D^B_j(x) ,
# mono_B = the 11 on-shell cubic structures A^i B^j C^k a^(2-j-k) b^(2-i-k) c^(2-i-j),
#   A=n.l' , B=u.l' , C=u.n , a=u.k , b=n.p' , c=l'.k     (u = polarisation of o, l' = polarisation of j).
# Constraints imposed:  (1) crossing g^{(i,j,k)}_{ij} = (-1)^{j+k} g^{(i,k,j)}_{ji}     (locality of <o|[T,T]|0>)
#                       (2) conservation: gauge invariance under n -> n + zeta k at k^2=0 (poles are TT by themselves)
#                       (3) EVERY helicity entry of the null reading bounded as q -> infinity.
# Then (2157) says, for every i:   sum_j c_j R_{ij} + s_i P_{oi} = 0,  R_ij = residue (zz,zz) at x=-s_i, P = limit q->oo (zz,zz).
from fractions import Fraction as Q
import random, sys
MON=[(i,j,k) for i in range(3) for j in range(3) for k in range(3) if i+j<=2 and j+k<=2 and i+k<=2]
# ---- polynomials in t (list of coefficients)
def pa(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def ps(c,a): return [c*x for x in a]
def pm(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: r[i+j]+=x*y
    return r
ZERO=[Q(0)]; ONE=[Q(1)]
def forms(so,sj):
    X=[Q(0),Q(0),Q(1)]
    C=[[Q(-1)],ZERO,ZERO]; A=[[Q(-1)],ZERO,ZERO]
    a=[ps(Q(-1,2),pa([so-sj],ps(-1,X))),[Q(0),Q(-1)],ZERO]
    c=[ps(Q(-1,2),pa([so-sj],X)),[Q(0),Q(-1)],ZERO]
    B=[[ps(Q(1,2),pa([-so-sj],X)),[Q(0),Q(1)],ZERO],[[Q(0),Q(-1)],[Q(-1)],ZERO],[ZERO,ZERO,[Q(-1)]]]
    return A,B,C,a,c
def sym2(Y,W,p,q):   # symmetrised product of linear forms Y,W on basis vectors p,q
    return ps(Q(1,2),pa(pm(Y[p],W[q]),pm(Y[q],W[p])))
def mono(m,F,p,q,r,s):
    i,j,k=m; A,B,C,a,c=F
    if j==0:
        u=[(a,a),(C,a),(C,C)][k]; v=[(c,c),(A,c),(A,A)][i]
        return pm(sym2(u[0],u[1],p,q),sym2(v[0],v[1],r,s))
    if j==1:
        Y=C if k else a; W=A if i else c; t=ZERO
        for (p1,p2) in ((p,q),(q,p)):
            for (r1,r2) in ((r,s),(s,r)):
                t=pa(t,pm(B[p1][r1],pm(Y[p2],W[r2])))
        return ps(Q(1,4),t)
    return ps(Q(1,2),pa(pm(B[p][r],B[q][s]),pm(B[p][s],B[q][r])))
# polarisation tensors as lists (coef,p,q) in the basis (Zt=mZ, D1, D2)
def tens(s):
    zz=[(Q(2,3)/s,0,0),(Q(-1,3),1,1),(Q(-1,3),2,2)]
    return {'zz':zz,'z1':[(Q(1),0,1)],'dd':[(Q(1),1,1),(Q(-1),2,2)],'z2':[(Q(1),0,2)],'12':[(Q(1),1,2)]}
EVEN=['zz','z1','dd']; ODD=['z2','12']
def entry(m,F,E,Ep):
    t=ZERO
    for (c1,p,q) in E:
        for (c2,r,s) in Ep: t=pa(t,ps(c1*c2,mono(m,F,p,q,r,s)))
    return t
def peval(p,x):         # polynomial even in t evaluated at t^2=x
    assert all(v==0 for v in p[1::2]); return sum((v*x**k for k,v in enumerate(p[0::2])),Q(0))

def nullspace(M,n):
    M=[r[:] for r in M]; piv=[]; row=0
    for col in range(n):
        p=next((r for r in range(row,len(M)) if M[r][col]!=0),None)
        if p is None: continue
        M[row],M[p]=M[p],M[row]; iv=M[row][col]; M[row]=[v/iv for v in M[row]]
        for r in range(len(M)):
            if r!=row and M[r][col]!=0:
                f=M[r][col]; Mr=M[row]; M[r]=[x-f*y if y else x for x,y in zip(M[r],Mr)]
        piv.append(col); row+=1
        if row==len(M): break
    free=[c for c in range(n) if c not in piv]; out=[]
    for fcol in free:
        v=[Q(0)]*n; v[fcol]=Q(1)
        for r,c in enumerate(piv): v[c]=-M[r][fcol]
        out.append(v)
    return out

def build(so,s,c,dmax,unit=None):
    """returns (unknown indexing, equations)"""
    N=len(s); idx={}
    def ix(key):
        if key not in idx: idx[key]=len(idx)
        return idx[key]
    for i in range(N):
        for j in range(i,N):
            for m in MON: ix(('g',i,j,m))
    for j in range(N):
        for m in MON:
            for d in range(dmax+1): ix(('D',j,m,d))
    n=len(idx); eqs=[]
    def gterm(i,j,m):  # returns (index, sign) of g^m_{ij} (exchange i, input j)
        if i<=j: return idx[('g',i,j,m)],Q(1)
        (a_,b_,c_)=m; return idx[('g',j,i,(a_,c_,b_))],Q((-1)**(b_+c_))
    for i in range(N):       # self-consistency on the diagonal
        for m in MON:
            (a_,b_,c_)=m; r=[Q(0)]*n; r[idx[('g',i,i,m)]]+=1; r[idx[('g',i,i,(a_,c_,b_))]]-=(-1)**(b_+c_)
            if any(r): eqs.append(r)
    ent={}
    for j in range(N):
        F=forms(so,s[j]); Eo=tens(so); Ej=tens(s[j])
        for blk in (EVEN,ODD):
            for e1 in blk:
                for e2 in blk:
                    for m in MON: ent[(j,e1,e2,m)]=entry(m,F,Eo[e1],Ej[e2])
    # (3) boundedness: coefficient of t^k, k>=1, of sum_B H^B M_B ; H = sum_d D_d x^d + sum_{l>=1} (-1)^{l-1} sum_i c_i g s_i^{l-1} x^{-l}
    def coeff(j,e1,e2,k):
        r=[Q(0)]*n
        for m in MON:
            p=ent[(j,e1,e2,m)]
            for deg,v in enumerate(p):
                if v==0: continue
                h=k-deg
                if h%2: continue
                h//=2
                if h>=0:
                    if h<=dmax: r[idx[('D',j,m,h)]]+=v
                else:
                    l=-h
                    for i in range(N):
                        ii,sg=gterm(i,j,m); r[ii]+=sg*v*c[i]*(-1)**(l-1)*s[i]**(l-1)
        return r
    for j in range(N):
        for blk in (EVEN,ODD):
            for e1 in blk:
                for e2 in blk:
                    top=max(len(ent[(j,e1,e2,m)]) for m in MON)-1+2*dmax
                    for k in range(1,top+1):
                        r=coeff(j,e1,e2,k)
                        if any(r): eqs.append(r)
    # (2) gauge invariance at x=0 for generic polarisations (variables A,B,C,a,b,c independent)
    for j in range(N):
        db=(so-s[j])/2; acc={}
        for m in MON:
            i_,j_,k_=m; ex=dict(A=i_,B=j_,C=k_,a=2-j_-k_,b=2-i_-k_,c=2-i_-j_)
            H=[Q(0)]*n; H[idx[('D',j,m,0)]]+=1
            for i in range(N):
                ii,sg=gterm(i,j,m); H[ii]+=sg*c[i]/s[i]
            for (v,w,cf) in (('A','c',Q(1)),('C','a',Q(1)),('b',None,db)):
                if ex[v]==0 or cf==0: continue
                e=dict(ex); f=cf*ex[v]; e[v]-=1
                if w: e[w]+=1
                key=tuple(e[x] for x in 'ABCabc'); R=acc.setdefault(key,[Q(0)]*n)
                for q_,val in enumerate(H):
                    if val: R[q_]+=f*val
        eqs+= [r for r in acc.values() if any(r)]
    return idx,eqs,gterm,ent,coeff

def functionals(so,s,c,idx,gterm,ent,coeff):
    N=len(s); n=len(idx)
    P=[coeff(j,'zz','zz',0) for j in range(N)]
    F0=[]
    for j in range(N):
        r=[Q(0)]*n
        for m in MON:
            v=ent[(j,'zz','zz',m)][0]
            r[idx[('D',j,m,0)]]+=v
            for i in range(N):
                ii,sg=gterm(i,j,m); r[ii]+=sg*c[i]*v/s[i]
        F0.append(r)
    R=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            r=[Q(0)]*n
            for m in MON:
                ii,sg=gterm(i,j,m); r[ii]+=sg*peval(ent[(j,'zz','zz',m)],-s[i])
            R[i][j]=r
    return P,F0,R
def ap(r,v): return sum((x*y for x,y in zip(r,v) if x and y),Q(0))

if __name__=='__main__':
    random.seed(3)
    dmax=int(sys.argv[2]) if len(sys.argv)>2 else 1
    NN=int(sys.argv[1]) if len(sys.argv)>1 else 2
    for trial in range(2):
        so=Q(random.randint(2,9),random.randint(1,4)); s=[]
        while len(s)<NN:
            v=Q(random.randint(1,12),random.randint(1,4))
            if v not in s and v!=so: s.append(v)
        c=[Q(random.choice([-3,-2,-1,1,2,3]),random.randint(1,3)) for _ in range(NN)]
        idx,eqs,gterm,ent,coeff=build(so,s,c,dmax)
        ns=nullspace(eqs,len(idx)); P,F0,R=functionals(so,s,c,idx,gterm,ent,coeff)
        print('N=%d so=%s s=%s c=%s : unknowns %d, equations %d, solution space %d'%(NN,so,[str(x) for x in s],[str(x) for x in c],len(idx),len(eqs),len(ns)))
        rnd=0; nzP=0; ok=True; pairfail=0
        for v in ns:
            p=[ap(r,v) for r in P]; f0=[ap(r,v) for r in F0]
            chk=[sum(c[j]*ap(R[i][j],v) for j in range(NN))+s[i]*p[i] for i in range(NN)]
            if any(p): nzP+=1
            if any(chk): ok=False
            if any(ap(R[i][j],v)*s[j]!=ap(R[j][i],v)*s[i] for i in range(NN) for j in range(NN)): pairfail+=1
            if any(f0): rnd+=1
        print('   solutions with P_zz,zz != 0: %d ;  with F_zz,zz(0) != 0: %d ;  basis vectors violating the PAIRWISE identity: %d ;  (2157) holds on the whole solution space: %s'%(nzP,rnd,pairfail,ok))
