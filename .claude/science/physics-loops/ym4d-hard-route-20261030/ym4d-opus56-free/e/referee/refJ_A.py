# refJ_A.py (referee J): one-particle (hence Fock-space, additivity) test of (1490) and (1505)
# for massive scalar, massive Dirac, Maxwell, massive vector (Proca), plus negative control T + c box T.
# Contravariant components, metric (+,-,-,-), n=(1,0,0,1), K=n.p, L=nbar.p.  <p'|T|p> matrix elements at equal K.
import random, math, cmath
random.seed(3)
eta=[1,-1,-1,-1]
def dot(a,b): return sum(eta[i]*a[i]*b[i] for i in range(4))
n=[1.,0,0,1.]; nb=[1.,0,0,-1.]; e=[[0,1.,0,0],[0,0,1.,0]]
def mom(m,K,w):
    A=(m*m+w[0]**2+w[1]**2)/K
    return [A/2*n[i]+K/2*nb[i]+w[0]*e[0][i]+w[1]*e[1][i] for i in range(4)]
# ---- Dirac matrices
I2=[[1,0],[0,1]]; s1=[[0,1],[1,0]]; s2=[[0,-1j],[1j,0]]; s3=[[1,0],[0,-1]]
def kron(a,b): return [[a[i//2][j//2]*b[i%2][j%2] for j in range(4)] for i in range(4)]
g0=kron(s3,I2); iy=[[0,1],[-1,0]]
G=[g0]+[kron(iy,s) for s in (s1,s2,s3)]
def madd(*Ms): return [[sum(M[i][j] for M in Ms) for j in range(4)] for i in range(4)]
def msc(c,M): return [[c*x for x in r] for r in M]
def mv(M,v): return [sum(M[i][j]*v[j] for j in range(4)) for i in range(4)]
def mmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def slash(a): return madd(*[msc(eta[i]*a[i],G[i]) for i in range(4)])
ID=[[1 if i==j else 0 for j in range(4)] for i in range(4)]
def bar(u): 
    v=[x.conjugate() if isinstance(x,complex) else x for x in u]
    return [sum(v[i]*g0[i][j] for i in range(4)) for j in range(4)]
def bl(ub,M,u): 
    w=mv(M,u); return sum(ub[i]*w[i] for i in range(4))
ns=slash(n)
# two independent chi with chibar' nslash chi = delta : eigen-spinors
chis=[]
for c in ([1,0,0,0],[0,1,0,0]):
    norm=bl(bar(c),ns,c); chis.append([x/cmath.sqrt(norm) for x in c])
def u(m,p,s):
    K=dot(n,p); v=mv(madd(slash(p),msc(m,ID)),mv(ns,chis[s])); return [x/math.sqrt(2*K) for x in v]
def T_dirac(m,pp,p,a,b):   # a,b contravariant vectors contracted: T(a,b) = T^{mu nu} a_mu b_nu ; returns 2x2 matrix
    q=[pp[i]+p[i] for i in range(4)]
    M=madd(msc(dot(b,q)/4,slash(a)),msc(dot(a,q)/4,slash(b)))
    return [[bl(bar(u(m,pp,i)),M,u(m,p,j)) for j in range(2)] for i in range(2)]
def T_scalar(m,pp,p,a,b):
    return [[dot(a,pp)*dot(b,p)+dot(a,p)*dot(b,pp)-dot(a,b)*(dot(pp,p)-m*m)]]
def pol(m,p):
    K=dot(n,p); L=[]
    for i in range(2):
        w=-dot(e[i],p)   # contravariant component p^i
        L.append([e[i][k]+w/K*n[k] for k in range(4)])
    if m>0: L.append([p[k]/m-m*n[k]/K for k in range(4)])
    return L
def T_vec(m,pp,p,a,b):
    E=pol(m,p); Ep=pol(m,pp); R=[]
    def F(k,ev): return lambda x,y: dot(k,x)*dot(ev,y)-dot(k,y)*dot(ev,x)
    basis=[[1 if i==j else 0 for j in range(4)] for i in range(4)]
    out=[]
    for ep in Ep:
        row=[]
        for ev in E:
            f=F(p,ev); fp=F(pp,ep)
            # F_{a alpha}F'^{alpha}_b : sum over alpha with metric
            s=sum(eta[c]*(f(a,basis[c])*fp(b,basis[c])+fp(a,basis[c])*f(b,basis[c])) for c in range(4))
            ff=sum(eta[c]*eta[d]*f(basis[c],basis[d])*fp(basis[c],basis[d]) for c in range(4) for d in range(4))
            val=-s+dot(a,b)*ff/2 + m*m*(dot(a,ev)*dot(b,ep)+dot(a,ep)*dot(b,ev)-dot(a,b)*dot(ev,ep))
            row.append(val)
        out.append(row)
    return out
def test(name,T,m,dim):
    wmax=0;w2=0;w3=0
    for t in range(40):
        K=random.uniform(.5,3); r=[random.uniform(-2,2) for _ in range(2)]; q1=[random.uniform(-2,2) for _ in range(2)]; q2=[random.uniform(-2,2) for _ in range(2)]
        P=lambda *qs: mom(m,K,[r[0]+sum(q[0] for q in qs),r[1]+sum(q[1] for q in qs)])
        # A_q : p -> p+q with matrix T_nn/(2K) should be K*1
        Mnn=T(m,P(q1),P(),n,n)
        wmax=max(wmax,max(abs(Mnn[i][j]/(2*K)-(K if i==j else 0)) for i in range(dim) for j in range(dim)))
        # (1505): commutator [A_q1, N_i,q2] : K*( M_i(p+q2,p) - M_i(p+q1+q2,p+q1) ) must be prop. to q1_i * K * 1
        for i in range(2):
            Ma=T(m,P(q2),P(),n,e[i]); Mb=T(m,P(q1,q2),P(q1),n,e[i])
            for a_ in range(dim):
                for b_ in range(dim):
                    c=(Ma[a_][b_]-Mb[a_][b_])/(2*K)      # expected: T(n,e_i) covector sign: -( -q1_i )...
                    exp=(q1[i] if a_==b_ else 0)          # T_{n i}= n_mu e_i,nu T^{mu nu} = -K p^i -> difference = +q1_i
                    w2=max(w2,abs(c-exp))
        # (1490): L=(m^2+p^2)/K ;  [A_q1,[L,A_q2]] = -2 q1.q2 K (= 2A(grad f.grad g)) with full spin matrices
        L=lambda *qs: ((r[0]+sum(q[0] for q in qs))**2+(r[1]+sum(q[1] for q in qs))**2+m*m)/K
        def A(q,*pre): 
            M=T(m,P(q,*pre),P(*pre),n,n); return [[x/(2*K) for x in row] for row in M]
        def mul(X,Y): return [[sum(X[i][k]*Y[k][j] for k in range(dim)) for j in range(dim)] for i in range(dim)]
        AA=mul(A(q1,q2),A(q2)); BB=mul(A(q2,q1),A(q1))
        for i in range(dim):
            for j in range(dim):
                val=AA[i][j]*(L(q2)-L())-(L(q1,q2)-L(q1))*BB[i][j]
                exp=-2*(q1[0]*q2[0]+q1[1]*q2[1])*K if i==j else 0
                w3=max(w3,abs(val-exp))
    print('%-22s max|T_nn/2K - K 1| = %.2e   (1505) defect = %.2e   (1490) defect = %.2e'%(name,wmax,w2,w3))
test('scalar m=0.7',T_scalar,0.7,1)
test('Dirac m=0.7',T_dirac,0.7,2)
test('Maxwell',T_vec,0.0,2)
test('Proca m=0.7',T_vec,0.7,3)
# negative control: T+c box T  => A_q -> (1+c q^2) A_q  (box -> -k^2 = +q^2 on the null plane)
c=0.3; K=1.3; q1=(0.7,-0.2); q2=(0.4,1.1); r=(0.3,0.5)
f=lambda q:1+c*(q[0]**2+q[1]**2)
lhs=f(q1)*f(q2)*(-2*(q1[0]*q2[0]+q1[1]*q2[1])*K); qs=(q1[0]+q2[0],q1[1]+q2[1]); rhs=f(qs)*(-2*(q1[0]*q2[0]+q1[1]*q2[1])*K)
print('negative control T+c box T: lhs=%.6f  2A(grad f grad g)=%.6f  -> (1490) violated, charges unchanged (q=0 factor 1)'%(lhs,rhs))
# non-pointlike one-body reading of N=infinity holography: F_f(X,z)=(2/pi) int f z^4/(z^2+|y-X|^2)^3
# f=g=y1 : (grad F)^2 total = |grad_X F|^2+|d_z F|^2 =1 ; f=y1^2-y2^2=g -> X^2 only
print('N=infinity bulk one-body reading, f=y1 y2: lhs/2K = |X|^2 ,  F_{|grad f|^2} = |X|^2 + z^2  (checked below)')
def Fbulk(f,X,z,N=400,R=60):
    s=0
    for i in range(N):
        # radial variable t in (0,1): rho=z*sqrt(t/(1-t)) , (2/pi) z^4/(z^2+rho^2)^3 rho drho dphi = 2(1-t) dt *dphi/(2pi)*... 
        t=(i+.5)/N; rho=z*math.sqrt(t/(1-t)); wt=2*(1-t)/N
        a=0
        for k in range(24):
            ph=2*math.pi*k/24; a+=f(X[0]+rho*math.cos(ph),X[1]+rho*math.sin(ph))/24
        s+=wt*a
    return s
f12=lambda x,y:x*y
X=(0.4,-0.9); z=0.8; h=1e-3
F=lambda X,z:Fbulk(f12,X,z)
gx=(F((X[0]+h,X[1]),z)-F((X[0]-h,X[1]),z))/(2*h); gy=(F((X[0],X[1]+h),z)-F((X[0],X[1]-h),z))/(2*h); gz=(F(X,z+h)-F(X,z-h))/(2*h)
# |grad f|^2 = |y|^2 , its bulk average is |X|^2 + <rho^2> with <rho^2> = int 2(1-t) z^2 t/(1-t) dt = z^2
print('  |grad F|^2 (X and z) = %.6f , F_{|grad f|^2} = |X|^2+z^2 = %.6f'%(gx*gx+gy*gy+gz*gz,X[0]**2+X[1]**2+z*z))
