# refJ_spin1.py (referee J).  Spin-one analogue of the contact (2157), as a test of the METHOD of CCCXXIV
# in models that have BOTH a unit charge and P != 0 (impossible for a finite spin-2 tower).
#
# Prediction of the method, re-derived for a conserved current J^a_mu (flavour index a):
#   A^a(f)=int ds d^2y f J^a_n ,  z^b=J^b_n Omega/K ,  xi_Z = Q(s/Z) z^b , symbol J_n/beta = +J(N)/t = (1/t) circle mean of J(l)
#   factors: jump and half line 2 pi/a, vacuum leg a, one-particle normalisation 2 h_l/(2pi)^3, h_l -> t/2, du/2u = dx/2x
#   => (1/(2(2pi)^2)) int d(x)dx/x , averaged incoming coordinate d_z' = 1-2s/D, the 1 is killed by the hole of g
#   => lim L_z w^a(g) Q(s/Z) z^b = - Q(0) L_z P^b [ s int g^(q)/(s+q^2) d^2q ] z^a .                       (*)
# In a finite tower J = sum_i c_i V_i + bilinear, (*) says for each i:
#   sum_j (c_j/m_j) R_ij = sigma m_i P_oi ,  sigma=+1 (flavour antisymmetric), -1 (flavour symmetric).      (**)
# R_ij = residue/c_i of the zz entry at x=-s_i, P = its limit at x -> infinity.
from fractions import Fraction as Q
import random, os
here=os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(here,'refJ_tower.py')).read().split("def sym2(")[0])
exec("def nullspace"+open(os.path.join(here,'refJ_tower.py')).read().split("def nullspace")[1].split("def build(")[0])
def ap(r,v): return sum((x*y for x,y in zip(r,v) if x and y),Q(0))
MON1=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]      # abc , A a , B b , C c
def mono1(m,F,p,r):                          # p: component of u in (mZ,D1,D2), r: component of l'
    A,B,C,a,c=F
    if m==(0,0,0): return pm(a[p],c[r])
    if m==(1,0,0): return pm(A[r],a[p])
    if m==(0,1,0): return B[p][r]
    return pm(C[p],c[r])
def build1(so,s,c,dmax,flav,cross=True,cons=True,flips=True):                # c_i are the couplings of J to V_i
    N=len(s); idx={}
    def ix(k):
        if k not in idx: idx[k]=len(idx)
    for i in range(N):
        for j in range(i,N):
            for m in MON1: ix(('g',i,j,m))
    for j in range(N):
        for m in MON1:
            for d in range(dmax+1): ix(('D',j,m,d))
    n=len(idx); eqs=[]
    def sg(m): return Q((-1)**(1-m[1]-m[2]))*(1 if flav=='sym' else -1)
    def gt(i,j,m):
        if i<=j: return idx[('g',i,j,m)],Q(1)
        return idx[('g',j,i,(m[0],m[2],m[1]))],sg(m)
    for i in range(N):
        for m in MON1:
            r=[Q(0)]*n; r[idx[('g',i,i,m)]]+=1; r[idx[('g',i,i,(m[0],m[2],m[1]))]]-=sg(m)
            if any(r) and cross: eqs.append(r)
    ent={}
    for j in range(N):
        F=forms(so,s[j])
        for p in range(3):
            for r_ in range(3):
                for m in MON1: ent[(j,p,r_,m)]=mono1(m,F,p,r_)
    def coeff(j,p,r_,k):
        r=[Q(0)]*n
        for m in MON1:
            for deg,v in enumerate(ent[(j,p,r_,m)]):
                if v==0: continue
                h=k-deg
                if h%2: continue
                h//=2
                if h>=0:
                    if h<=dmax: r[idx[('D',j,m,h)]]+=v
                else:
                    l=-h
                    for i in range(N):
                        ii,q_=gt(i,j,m); r[ii]+=q_*v*c[i]*(-1)**(l-1)*s[i]**(l-1)
        return r
    for j in range(N):                       # every helicity entry bounded; flips must tend to 0 is NOT imposed
        for p in range(3):
            for r_ in range(3):
                if not flips and (p,r_)!=(0,0): continue
                top=max(len(ent[(j,p,r_,m)]) for m in MON1)-1+2*dmax
                for k in range(1,top+1):
                    r=coeff(j,p,r_,k)
                    if any(r): eqs.append(r)
    for j in range(N):                       # conservation: n -> n+zeta k at x=0 : A->A+zeta c, C->C+zeta a, b->b+zeta (so-sj)/2
        db=(so-s[j])/2; H={}
        for m in MON1:
            h=[Q(0)]*n; h[idx[('D',j,m,0)]]+=1
            for i in range(N):
                ii,q_=gt(i,j,m); h[ii]+=q_*c[i]/s[i]
            H[m]=h
        # abc -> a c db ; A a -> c a ; B b -> B db ; C c -> a c
        r1=[H[(0,0,0)][k]*db+H[(1,0,0)][k]+H[(0,0,1)][k] for k in range(n)]
        r2=[H[(0,1,0)][k]*db for k in range(n)]
        for r in (r1,r2):
            if any(r) and cons: eqs.append(r)
    return idx,eqs,gt,ent,coeff
def evalp(p,x):
    assert not any(p[1::2]); return sum((v*x**k for k,v in enumerate(p[0::2])),Q(0))
def run(tag,so,s,c,flav,dmax=1,**kw):
    N=len(s); idx,eqs,gt,ent,coeff=build1(so,s,c,dmax,flav,**kw); n=len(idx); ns=nullspace(eqs,n)
    sig=1 if flav=='anti' else -1
    # zz entries carry 1/(m_o m_j): work with mZ components, F^{zz}=E/(m_o m_j). (**) multiplied by m_o:
    #   sum_j (c_j/s_j) R~_ij = sigma P~_oi   (tilde = without 1/(m_o m_j))
    P=[coeff(j,0,0,0) for j in range(N)]
    def res(i,j,p,r_):
        r=[Q(0)]*n
        for m in MON1:
            ii,q_=gt(i,j,m); r[ii]+=q_*evalp(ent[(j,p,r_,m)],-s[i])
        return r
    R=[[res(i,j,0,0) for j in range(N)] for i in range(N)]
    def at0(j,p,r_):
        r=[Q(0)]*n
        for m in MON1:
            v=ent[(j,p,r_,m)][0]; r[idx[('D',j,m,0)]]+=v
            for i in range(N):
                ii,q_=gt(i,j,m); r[ii]+=q_*c[i]*v/s[i]
        return r
    F0=[at0(j,0,0) for j in range(N)]; F011=[at0(j,1,1) for j in range(N)]
    bad=nP=nF=both=pair=0
    for v in ns:
        p=[ap(r,v) for r in P]; f=[ap(r,v) for r in F0]; f11=[ap(r,v) for r in F011]
        for j in range(N):
            if s[j]==so and kw.get('cons',True): assert f[j]==so*f11[j]      # same charge for longitudinal and transverse polarisation
        lhs=[sum(c[j]/s[j]*ap(R[i][j],v) for j in range(N)) for i in range(N)]
        bad+=any(lhs[i]!=sig*p[i] for i in range(N)); nP+=any(p); nF+=any(f); both+=any(p) and any(f)
        pair+=any(ap(R[i][j],v)*s[i]!=sig*ap(R[j][i],v)*s[j] for i in range(N) for j in range(N))
    print('%-34s flavour %-4s N=%d dim=%2d  P!=0:%2d  charge F(0)!=0:%2d  both:%2d  (**) violated:%2d'%(tag,flav,N,len(ns),nP,nF,both,bad))
    return idx,ns,gt,ent,coeff
if __name__=='__main__':
    random.seed(11)
    # 1. the custodial SU(2) Higgs model at leading order: one vector W, J^a=c W^a, Yang-Mills vertex 2(Aa+Bb-Cc)
    s=Q(7,3); so=s; F=forms(so,s)
    print('custodial SU(2) Higgs model, reading F(x)=[s/(s+x)] * vertex/2 , m^2=s=7/3 :')
    for x in (Q(0),Q(1),Q(5),Q(100),Q(10**6)):
        def E(p,r):
            v=pa(pa(mono1((1,0,0),F,p,r),mono1((0,1,0),F,p,r)),ps(Q(-1),mono1((0,0,1),F,p,r)))
            return evalp(v,x)
        # frames: mZ.mZ' is normalised by 1/s ; sign: u.l' = -1 for parallel unit vectors
        LL=-E(0,0)/s*s/(s+x); TT=-E(2,2)*s/(s+x)
        print('  x=%-8s F_LL=%-22s 1/2+s/(2(s+x))=%-22s   F_22=%-18s s/(s+x)=%s'%(x,LL,Q(1,2)+s/(2*(s+x)),TT,s/(s+x)))
    print('  so F_LL(0)=1 (unit charge), P=F_LL(infinity)=1/2, pole coefficient s/2 = + P s, as (*) predicts with sigma=+1.')
    print('  (T-type coefficient kappa_1 := pole/(P s) = 1; a wrong sign or factor would give F_LL(0) != 1.)')
    # 2. the complete tower with all four cubic structures
    for flav in ('anti','sym'):
        for N in (1,2,3,4):
            ss=[]
            while len(ss)<N:
                v=Q(random.randint(1,12),random.randint(1,4))
                if v not in ss: ss.append(v)
            c=[Q(random.choice([-3,-2,-1,1,2,3]),random.randint(1,3)) for _ in range(N)]
            run('o in the tower (s_o=s_1)',ss[0],ss,c,flav)
            so=Q(random.randint(2,9),5)
            run('o outside the tower',so,ss,c,flav)
    print('negative controls (the identity must fail when a hypothesis is dropped):')
    ss=[Q(5,2),Q(3),Q(9,4)]; c=[Q(1,3),Q(-2),Q(1)]
    run('all hypotheses',ss[0],ss,c,'anti')
    run('no crossing on the diagonal',ss[0],ss,c,'anti',cross=False)
    run('only the zz,zz entry bounded',ss[0],ss,c,'anti',flips=False)
    run('no conservation',ss[0],ss,c,'anti',cons=False)
