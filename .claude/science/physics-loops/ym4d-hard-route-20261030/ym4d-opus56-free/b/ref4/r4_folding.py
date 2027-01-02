# Exact test of the folding identity (2597) on TWISTED boxes (Lemma T3, item 4), in two dimensions with SU(2) and
# rough random links: (2s)^2 T_D(F) = sum_{p in {s,2s}^2} (-1)^{#(p_j=s)} sum_{b in D} T_{D_p}(F^{b,p}).
# T_D = sum_x t(F at x), t a nonlinear, reflection invariant rule of radius 1, invariant under F -> phi.F (closed loops).
import numpy as np, itertools
rg=np.random.default_rng(5)
def su2(): 
    q=rg.normal(size=4); q/=np.linalg.norm(q); return np.array([[q[0]+1j*q[3],q[2]+1j*q[1]],[-q[2]+1j*q[1],q[0]-1j*q[3]]])
class Lift:                    # field on Z^2 with F^(e+l1 e1)=F^(e), F^(e+l2 e2)=phi2.F^(e), phi2(x)=z^{floor(x1/l1)}
    def __init__(s,l,z): s.l=l; s.z=z; s.U={(a,b,mu):su2() for a in range(l[0]) for b in range(l[1]) for mu in (0,1)}
    def link(s,x,mu):
        a,b=x; k=b//s.l[1]; y=(a+1,b) if mu==0 else (a,b+1)
        ph=(s.z**(a//s.l[0]))**k*(s.z**(y[0]//s.l[0]))**k     # z=+-1; phi acts as phi(x) U phi(y)^-1 with k periods in x2
        return ph*s.U[(a%s.l[0],b%s.l[1],mu)]
class Fold:                    # pullback of a lift under the product folding map with corner b and half periods p; periodic
    def __init__(s,F,b,p): s.F=F; s.b=b; s.p=p; s.l=(2*p[0],2*p[1])
    def m(s,i,j): i%=2*s.p[j]; return s.b[j]+(i if i<=s.p[j] else 2*s.p[j]-i)
    def link(s,x,mu):
        X=(s.m(x[0],0),s.m(x[1],1)); y=(x[0]+(mu==0),x[1]+(mu==1)); Y=(s.m(y[0],0),s.m(y[1],1))
        d=Y[mu]-X[mu]
        return s.F.link(X,mu) if d==1 else s.F.link(Y,mu).conj().T
def loop(F,x,path,sg):
    M=np.eye(2,dtype=complex); x=list(x)
    for d in path:
        mu=abs(d)-1; s=(1 if d>0 else -1)*sg[mu]
        if s>0: M=M@F.link(tuple(x),mu); x[mu]+=1
        else: x[mu]-=1; M=M@F.link(tuple(x),mu).conj().T
    return M
P1=(1,2,-1,-2); P2=(1,2,-1,-1,-2,1); P3=(2,-1,-2,-2,1,2)      # all within distance 1 of x
def t(F,x,cache=None):
    s=0
    for sg in itertools.product((1,-1),repeat=2):
        A=loop(F,x,P1,sg); B=loop(F,x,P2,sg); C=loop(F,x,P3,sg)
        a=np.trace(A).real; b=np.trace(B).real; c=np.trace(A@C).real
        s+=np.exp(.3*a)*b+a*a*c+.2*b**3
    return s/4
def T(F): return sum(t(F,(i,j)) for i in range(F.l[0]) for j in range(F.l[1]))
s=5
for l in ((5,5),(5,10),(10,10)):
    for z in (1,-1):
        F=Lift(l,z)
        # consistency of the lift: the rule must be periodic although the field is not
        per=max(abs(t(F,(i,j))-t(F,(i+l[0],j+2*l[1]))) for i in range(3) for j in range(3))
        tw=np.trace(np.linalg.multi_dot([F.link((l[0]-1,l[1]-1),0),F.link((l[0],l[1]-1),1),F.link((l[0]-1,l[1]),0).conj().T,F.link((l[0]-1,l[1]-1),1).conj().T])).real
        L=(2*s)**2*T(F); R=0
        for p in itertools.product((s,2*s),repeat=2):
            sign=(-1)**sum(q==s for q in p)
            R+=sign*sum(T(Fold(F,(b0,b1),p)) for b0 in range(l[0]) for b1 in range(l[1]))
        print('D=%s z=%+d  periodicity of the rule %.1e   (2s)^2 T_D = %.8f   folded sum = %.8f   difference %.1e'%(l,z,per,L,R,abs(L-R)))
