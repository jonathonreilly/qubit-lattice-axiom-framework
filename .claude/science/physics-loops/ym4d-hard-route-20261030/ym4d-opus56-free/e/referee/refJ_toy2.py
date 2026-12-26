# refJ_toy2.py (referee J).  Same finite tower model as refJ_toy.py.
# Tests with exact rationals (1) the contact term (2157) and (2) the whole trace identity (1893) / (2158)
# for every pair (exchange i, input j) and all crossing-symmetric structures.  P != 0 here.
from fractions import Fraction as Q
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'refJ_toy.py')).read().split("if __name__=='__main__':")[0])

def contr(G,so,sj,w,r,b=Q(1)):
    """returns dict of contractions of M(eps_o ; F,F ; F'F') / b^2 :
       zz_zz : eps_o=ZZ-1/3 , eps_j=ZZ-1/3
       It_It : sum_i  (m_o Z_o D_i)(m_j Z_j D_i)     (both with 1/2 sym)
       It_zz : list over i of (m_o Z_o D_i ; ZZ-1/3)
       zz_It : list over i of (ZZ-1/3 ; m_j Z_j D_i)"""
    p=mom(so,b,w); pj=mom(sj,b,r); k=add(p,mul(Q(-1),pj)); F=F_of(k,n)
    Zo,Do=frame_unnorm(so,b,p,w); Zj,Dj=frame_unnorm(sj,b,pj,r)
    def g(u,v,a,c): return symG(G,u,v,F,F,F_of(pj,a),F_of(pj,c))/(b*b)
    def oz(a,c):
        z=g(Zo,Zo,a,c)/so; t=g(Do[0],Do[0],a,c)+g(Do[1],Do[1],a,c)
        return z-(z+t)/3
    def jz(fn):
        z=fn(Zj,Zj)/sj; t=fn(Dj[0],Dj[0])+fn(Dj[1],Dj[1])
        return z-(z+t)/3
    zz_zz=jz(oz)
    It_zz=[jz(lambda a,c,i=i:g(Zo,Do[i],a,c)) for i in range(2)]
    zz_It=[oz(Zj,Dj[i]) for i in range(2)]
    It_It=sum(g(Zo,Do[i],Zj,Dj[i]) for i in range(2))
    return zz_zz,It_It,It_zz,zz_It

def fitpoly(xs,ys):
    # exact interpolation to monomial coefficients
    m=len(xs); A=[[x**k for k in range(m)]+[y] for x,y in zip(xs,ys)]
    for i in range(m):
        piv=next(r for r in range(i,m) if A[r][i]!=0); A[i],A[piv]=A[piv],A[i]
        A[i]=[v/A[i][i] for v in A[i]]
        for r in range(m):
            if r!=i and A[r][i]!=0:
                f=A[r][i]; A[r]=[a-f*c for a,c in zip(A[r],A[i])]
    return [A[i][m] for i in range(m)]
def ev(c,x): return sum(a*x**k for k,a in enumerate(c))

def polys(G,so,sj):
    xs=[];zz=[];II=[];Iz=[]
    for (qx,qy) in [(1,0),(2,0),(3,1),(5,2),(1,1)]:
        r=[Q(1,3),Q(-2,7)]; w=[r[0]+qx,r[1]+qy]
        a,bb,c,d=contr(G,so,sj,w,r,Q(3,2))
        xs.append(Q(qx*qx+qy*qy)); zz.append(a); II.append(bb); Iz.append(qx*c[0]+qy*c[1])
        # c must be parallel to q
        assert c[0]*qy==c[1]*qx
    return fitpoly(xs,zz),fitpoly(xs,II),fitpoly(xs,Iz)

def lhs_rhs(coefs,so,si,sj,contact):
    """coefs: dict structure->coupling (for the ordered pair (exchange,input)=(i,j)); transposed structures for (j,i).
    LHS uses exchange i, input j, coefficient of G_j ; RHS uses exchange j, input i, coefficient of G_j."""
    # LHS
    zz=[Q(0)]*5; II=[Q(0)]*5
    for nm,cf in coefs.items():
        a,b2,c=polys(STR[nm][0],so,sj)
        zz=[x+cf*y for x,y in zip(zz,a)]; II=[x+cf*y for x,y in zip(II,b2)]
    # large q constant term of zz(x)/(si+x)
    # zz = x(n+alpha x): P = n - alpha si , growth alpha x
    alpha=zz[2]; P=zz[1]-alpha*si
    assert zz[0]==0 and zz[3]==0 and zz[4]==0
    lam2=lambda c:-4*(c[1]/si-c[0]/si**2)
    F0=zz[0]/si
    pref=6*sj**2/sj
    L=pref*(4*(F0-P)+(so+sj)*lam2(zz)-Q(4,3)*lam2(II))
    # RHS : exchange j, input i, transposed structures
    zzT=[Q(0)]*5; IzT=[Q(0)]*5
    for nm,cf in coefs.items():
        a,b2,c=polys(STR[nm][1],so,si)
        zzT=[x+cf*y for x,y in zip(zzT,a)]; IzT=[x+cf*y for x,y in zip(IzT,c)]
    x=-sj
    Cg=24*si*ev(zzT,x)/si              # C(g) = 24 L_z omega(g) s z
    dz=(24*so*ev(zzT,x)+24*sj*ev(zzT,x)+48*ev(IzT,x))/si
    # contact: -kappa P h z  with P of (exchange i,input j)
    return L,Cg,dz,-4*P*pref,alpha,zz,II,IzT
if __name__=='__main__':
    random.seed(11)
    print('polynomials N_zz,N_II,N_Iz (coefficients of 1,q2,q4,...) at so=2,sj=3:')
    for nm in STR:
        a,b2,c=polys(STR[nm][0],Q(2),Q(3)); print(' ',nm,[str(t) for t in a[:4]],[str(t) for t in b2[:4]],[str(t) for t in c[:4]])
    print()
    print('single structures (growth q^2 formally subtracted) : C(g) coefficient vs -4 P h z ; LHS(1893) vs C(g)+d_z terms')
    for nm in STR:
        for t in range(2):
            so,si,sj=[Q(random.randint(1,9),random.randint(1,5)) for _ in range(3)]
            L,Cg,dz,con,alpha,zz,II,IzT=lhs_rhs({nm:Q(1)},so,si,sj,None)
            print(' ',nm,'so,si,sj=',so,si,sj,' alpha=',alpha,'  C(g)=',Cg,' -4Phz=',con,'  kappa=',(-4*Cg/con*-1 if con!=0 else None),' LHS-RHS(1893)=',L-Cg-dz)
    print()
    print('bounded combinations (alpha=0 for both orders): a(G2+G2t)+c G3+d G4+e G1 with 6a+c-2d+2e=0')
    for t in range(6):
        a,d_,e_=[Q(random.randint(-5,5),random.randint(1,3)) for _ in range(3)]
        c=2*d_-6*a-2*e_
        so,si,sj=[Q(random.randint(1,9),random.randint(1,5)) for _ in range(3)]
        L,Cg,dz,con,alpha,zz,II,IzT=lhs_rhs({'G2':a,'G2t':a,'G3':c,'G4':d_,'G1':e_},so,si,sj,None)
        print('  so,si,sj=',so,si,sj,' alpha=',alpha,' C(g)=',Cg,' -4Phz=',con,' kappa=',(4*Cg/con if con!=0 else None),' LHS-RHS(1893)=',L-Cg-dz)
