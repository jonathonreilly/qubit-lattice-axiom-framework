# Lemma B.1 with continuous twists: Z(e^A)/Z(1) <= 1 on the 2x2 torus (doubled edges), S = S^2, w = exp(beta c + gamma c^2)
import math, random, time
random.seed(12)
def gauleg(n):
    xs,ws=[],[]
    for i in range(1,n+1):
        x=math.cos(math.pi*(i-.25)/(n+.5))
        for _ in range(100):
            p0,p1=1.0,x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-15: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
nt,nf=8,16
P=[];Wt=[]
for x,w in zip(*gauleg(nt)):
    s=math.sqrt(1-x*x)
    for k in range(nf):
        a=2*math.pi*(k+.5)/nf; P.append((s*math.cos(a),s*math.sin(a),x)); Wt.append(w/2/nf)
n=len(P)
def rot(A):
    th=math.sqrt(sum(a*a for a in A))
    if th<1e-15: return ((1,0,0),(0,1,0),(0,0,1))
    u=[a/th for a in A]; c,s=math.cos(th),math.sin(th); C=1-c
    x,y,z=u
    return ((c+x*x*C,x*y*C-z*s,x*z*C+y*s),(y*x*C+z*s,c+y*y*C,y*z*C-x*s),(z*x*C-y*s,z*y*C+x*s,c+z*z*C))
def mat(beta,gam,A): # M[i][j]=w(P_i,e^A P_j)
    R=rot(A); Q=[tuple(sum(R[r][k]*p[k] for k in range(3)) for r in range(3)) for p in P]
    out=[]
    for p in P:
        row=[]
        for q in Q:
            c=p[0]*q[0]+p[1]*q[1]+p[2]*q[2]; row.append(math.exp(beta*c+gam*c*c))
        out.append(row)
    return out
# sites a=00,b=10,c=01,d=11. oriented edges: a->b,b->a,c->d,d->c (dir 0); a->c,c->a,b->d,d->b (dir 1)
def Z(beta,gam,A):
    M=[mat(beta,gam,x) for x in A]
    ab,ba,cd,dc,ac,ca,bd,db=M
    # for fixed (a,d): sum over b of ab[a][b]ba[b][a]bd[b][d]db[d][b] ; same for c
    U=[[ab[i][j]*ba[j][i]*Wt[j] for j in range(n)] for i in range(n)]
    V=[[bd[j][k]*db[k][j] for j in range(n)] for k in range(n)]
    U2=[[ac[i][j]*ca[j][i]*Wt[j] for j in range(n)] for i in range(n)]
    V2=[[cd[j][k]*dc[k][j] for j in range(n)] for k in range(n)]
    t=0
    for i in range(n):
        u=U[i];u2=U2[i]
        for k in range(n):
            t+=Wt[i]*Wt[k]*sum(map(float.__mul__,u,V[k]))*sum(map(float.__mul__,u2,V2[k]))
    return t
zero=[(0,0,0)]*8
for beta,gam in ((1.0,0.0),(0.4,0.8)):
    Z1=Z(beta,gam,zero); b=beta+4*gam if gam else beta
    for eps in (0.05,0.2,0.8):
        r=[]
        for t in range(3):
            A=[tuple(eps*random.gauss(0,1) for _ in range(3)) for _ in range(8)]
            v=Z(beta,gam,A)/Z1; n2=sum(x*x for a in A for x in a); r.append((v,(v-1)/n2))
        # gradient (pure gauge) twist about one axis: must give exactly 1
        f=[random.gauss(0,1)*eps for _ in range(4)]; e=[(0,1),(1,0),(2,3),(3,2),(0,2),(2,0),(1,3),(3,1)]
        g=Z(beta,gam,[(0,0,f[y]-f[x]) for x,y in e])/Z1
        print("beta=%.1f gamma=%.1f eps=%.2f  Z(e^A)/Z(1):"%(beta,gam,eps),["%.8f (slope %.3f)"%x for x in r],"max<=1:",max(x[0] for x in r)<=1+1e-9," gauge twist: %.10f"%g,flush=True)
