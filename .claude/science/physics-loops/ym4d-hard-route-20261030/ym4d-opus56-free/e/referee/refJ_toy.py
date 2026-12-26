# refJ_toy.py  (referee J)
# Finite tower ("resonance") model of <o| T(k) T(p') |0>, exact rational arithmetic, with P != 0.
# o = massive spin-2 particle (mass^2 so).  T couples linearly to spin-2 (or 0) particles of mass^2 s_i with strength c_i.
# Amplitude:  sum_ij c_i c_j g_ij G(eps_o; F, F') / ((s_i - k^2)(s_j - p'^2)),   p = k + p',
# G built only from F = k^l, F' = p'^l'  (l,l' = polarisation vectors of the two T's): conserved in both legs,
# polynomial, crossing symmetric: a local model of T T Omega projected on one particle o.
# Form factor on the null plane (n.k=0, k^2=-q^2):  F_oj(q) = sum_i c_i g_ij N(q^2; so, s_j)/(s_i+q^2).
# (2157) in this model:  sum_j c_j F_{oz,jz}(q) = - sum_j c_j F_{oz,jz}(inf) s_j/(s_j+q^2)  mod polynomials,
# i.e.  N(q^2=-s_i; so, s_j) = kappa/4 * ( - s_i * lim N(q^2; so, s_i)/q^2 )   with kappa = 4 claimed.
from fractions import Fraction as Q
import random
eta=[Q(1),Q(-1),Q(-1),Q(-1)]
def dot(a,b): return sum(eta[i]*a[i]*b[i] for i in range(4))
def add(*vs): return [sum(v[i] for v in vs) for i in range(4)]
def mul(c,a): return [c*x for x in a]
n =[Q(1),Q(0),Q(0),Q(1)]
nb=[Q(1),Q(0),Q(0),Q(-1)]
e =[[Q(0),Q(1),Q(0),Q(0)],[Q(0),Q(0),Q(1),Q(0)]]
def mom(s,b,w):
    A=(s+w[0]*w[0]+w[1]*w[1])/b
    # n.p=b : component along nbar/2 ; nbar.p=A
    return add(mul(A/2,n),mul(b/2,nb),mul(w[0],e[0]),mul(w[1],e[1]))
def frame_unnorm(s,b,p,w):
    """returns Zt = m*Z (rational) and D_i ; Z.Z=-1 => Zt.Zt=-s"""
    Zt=add(mul(s/b,n),mul(Q(-1),p))
    # transverse rest vectors D_i = e_i + c_i n with D_i.p=0
    D=[]
    for i in range(2):
        c=-dot(e[i],p)/dot(n,p)
        D.append(add(e[i],mul(c,n)))
    return Zt,D
def F_of(k,l):   # F^{mu}{}_{nu} = k^mu l_nu - l^mu k_nu
    return [[k[i]*l[j]*eta[j]-l[i]*k[j]*eta[j] for j in range(4)] for i in range(4)]
def mm(*Ms):
    R=Ms[0]
    for B in Ms[1:]:
        R=[[sum(R[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    return R
def tr(A): return sum(A[i][i] for i in range(4))
def sw(a,A,b): return sum(a[i]*eta[i]*A[i][j]*b[j] for i in range(4) for j in range(4))
def sy(u,A,v): return (sw(u,A,v)+sw(v,A,u))/2
# structures bilinear in l and in l' ; eps_o=u(x)v symmetrised.  l'(1),l'(2) are allowed different (polarise)
def G1(u,v,Fa,Fb,Ga,Gb):   # eps(F G) tr(F G)   (needs symmetrisation in the two G's and the two F's)
    return sy(u,mm(Fa,Ga),v)*tr(mm(Fb,Gb))
def G2(u,v,Fa,Fb,Ga,Gb):   # u F G G F v
    return sy(u,mm(Fa,Ga,Gb,Fb),v)
def G2t(u,v,Fa,Fb,Ga,Gb):  # u G F F G v
    return sy(u,mm(Ga,Fa,Fb,Gb),v)
def G3(u,v,Fa,Fb,Ga,Gb):   # u F G F G v
    return sy(u,mm(Fa,Ga,Fb,Gb),v)
def G4(u,v,Fa,Fb,Ga,Gb):   # u F F G G v
    return sy(u,mm(Fa,Fb,Ga,Gb),v)
def G5(u,v,Fa,Fb,Ga,Gb):   # u F F v  tr(G G)
    return sy(u,mm(Fa,Fb),v)*tr(mm(Ga,Gb))
def G5t(u,v,Fa,Fb,Ga,Gb):  # u G G v tr(F F)
    return sy(u,mm(Ga,Gb),v)*tr(mm(Fa,Fb))
STR={'G1':(G1,G1),'G2':(G2,G2t),'G2t':(G2t,G2),'G3':(G3,G3),'G4':(G4,G4),'G5':(G5,G5t),'G5t':(G5t,G5)}

def symG(G,u,v,Fa,Fb,Ga,Gb):
    return (G(u,v,Fa,Fb,Ga,Gb)+G(u,v,Fb,Fa,Ga,Gb)+G(u,v,Fa,Fb,Gb,Ga)+G(u,v,Fb,Fa,Gb,Ga))/4

def matrix(G,so,sj,w,r,b=Q(1),l=None,pp=None):
    """return 3x3 (o index, traceless zz element) and j-index quadratic form; z-z element normalised with rational Zt:
       returns ozz-part contracted: sum over eps_o=ZZ+ (1/3) metric..., j-part zz - trace/3"""
    p=mom(so,b,w); pj=mom(sj,b,r) if pp is None else pp
    k=add(p,mul(Q(-1),pj))
    ll=n if l is None else l
    F=F_of(k,ll)
    Zo,Do=frame_unnorm(so,b,p,w)
    Zj,Dj=frame_unnorm(sj,b,pj,r)
    def quad(u,v):
        # j-part : (1/sj) M(Zj,Zj) - (1/3) [ M(Zj,Zj)/sj + sum M(D_i,D_i) ]
        Mzz=symG(G,u,v,F,F,F_of(pj,Zj),F_of(pj,Zj))/sj
        Mtt=sum(symG(G,u,v,F,F,F_of(pj,Dj[i]),F_of(pj,Dj[i])) for i in range(2))
        return Mzz-(Mzz+Mtt)/3
    ozz=quad(Zo,Zo)/so
    ott=quad(Do[0],Do[0])+quad(Do[1],Do[1])
    return ozz-(ozz+ott)/3

def polyN(G,so,sj,b=Q(1)):
    """N(q^2;so,sj) is a polynomial of degree 1 in q^2 without constant term?  fit with several q, check"""
    vals=[]
    for (qx,qy) in [(1,0),(2,0),(3,1),(5,2)]:
        r=[Q(1,3),Q(-2,7)]; w=[r[0]+qx,r[1]+qy]
        q2=Q(qx*qx+qy*qy)
        vals.append((q2,matrix(G,so,sj,w,r,b)/(b*b)))
    # fit a0+a1 q2+a2 q2^2 with 3 points, check the fourth
    import itertools
    x=[v[0] for v in vals]; y=[v[1] for v in vals]
    # Lagrange -> newton divided differences
    d=[y[:]]
    for m in range(1,4):
        d.append([(d[-1][i+1]-d[-1][i])/(x[i+m]-x[i]) for i in range(4-m)])
    c0,c1,c2,c3=d[0][0],d[1][0],d[2][0],d[3][0]
    # convert to monomials
    def P(X): return c0+c1*(X-x[0])+c2*(X-x[0])*(X-x[1])+c3*(X-x[0])*(X-x[1])*(X-x[2])
    a3=c3; a2=c2-c3*(x[0]+x[1]+x[2])
    a0=P(Q(0)); 
    a1=c1-c2*(x[0]+x[1])+c3*(x[0]*x[1]+x[0]*x[2]+x[1]*x[2])
    return a0,a1,a2,a3,P
if __name__=='__main__':
    random.seed(5)
    for name,(G,Gt) in STR.items():
        print('structure',name)
        for trial in range(3):
            so=Q(random.randint(1,9),random.randint(1,5)); si=Q(random.randint(1,9),random.randint(1,5)); sj=Q(random.randint(1,9),random.randint(1,5))
            a0,a1,a2,a3,P=polyN(G,so,sj)
            b0,b1,b2,b3,Pt=polyN(Gt,so,si)
            lhs=P(-si); rhs=-si*b1
            print('  so,si,sj=',so,si,sj,' N(q2)=',a0,'+',a1,'q2 +',a2,'q4 +',a3,'q6 ;  N(-si)=',lhs,'  -si*n^T(so,si)=',rhs,' ratio*4=',(4*lhs/rhs if rhs!=0 else None))
