# GUIDE check, plain Python. Orbit-space term Q_U(x) = 2|P_H M_x N^-1/2|^2 + |P_V M_x N^-1/2|^2 , M_x xi (l) = -1/2 [x_l, Ad(U_l^-1)xi_v + xi_w]
import random, math, itertools
random.seed(3)
def cross(a,b): return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def qm(p,q):
    c=cross(p[1:],q[1:]); return [p[0]*q[0]-p[1]*q[1]-p[2]*q[2]-p[3]*q[3]]+[p[0]*q[1+i]+q[0]*p[1+i]+c[i] for i in range(3)]
def qi(q): return [q[0],-q[1],-q[2],-q[3]]
def rot(q,v): return qm(qm(q,[0]+list(v)),qi(q))[1:]
def expq(v):
    n=math.sqrt(sum(t*t for t in v))
    if n<1e-15: return [1.0,v[0]/2,v[1]/2,v[2]/2]
    s=math.sin(n/2)/n; return [math.cos(n/2),s*v[0],s*v[1],s*v[2]]
def lattice(L,D):
    S=list(itertools.product(range(L),repeat=D)); ix={s:i for i,s in enumerate(S)}
    sh=lambda s,i: tuple((s[j]+(j==i))%L for j in range(D))
    links=[(ix[s],ix[sh(s,i)],i) for s in S for i in range(D)]
    lid={(s,i):D*ix[s]+i for s in S for i in range(D)}
    pl=[(lid[(s,i)],lid[(sh(s,i),j)],lid[(sh(s,j),i)],lid[(s,j)]) for s in S for i in range(D) for j in range(i+1,D)]
    return S,links,pl
def inv(A):
    n=len(A); M=[r[:]+[1.0 if i==j else 0.0 for j in range(n)] for i,r in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]; d=M[c][c]; M[c]=[t/d for t in M[c]]
        for r in range(n):
            if r!=c and M[r][c]!=0.0:
                f=M[r][c]; Mc=M[c]; M[r]=[a-f*b for a,b in zip(M[r],Mc)]
    return [r[n:] for r in M]
def Dop(U,links,xi):  # K_xi in left trivialisation
    out=[]
    for l,(v,w,i) in enumerate(links):
        a=rot(qi(U[l]),xi[3*v:3*v+3]); out+= [a[k]-xi[3*w+k] for k in range(3)]
    return out
def Sop(U,links,xi):
    out=[]
    for l,(v,w,i) in enumerate(links):
        a=rot(qi(U[l]),xi[3*v:3*v+3]); out+= [a[k]+xi[3*w+k] for k in range(3)]
    return out
def DT(U,links,nV,y):
    o=[0.0]*(3*nV)
    for l,(v,w,i) in enumerate(links):
        a=rot(U[l],y[3*l:3*l+3])
        for k in range(3): o[3*v+k]+=a[k]; o[3*w+k]-=y[3*l+k]
    return o
def M(U,links,x,xi):
    s=Sop(U,links,xi); o=[]
    for l in range(len(links)): c=cross(x[3*l:3*l+3],s[3*l:3*l+3]); o+=[-0.5*t for t in c]
    return o
def setup(U,links,nV):
    n=3*nV; cols=[]
    for j in range(n):
        e=[0.0]*n; e[j]=1.0; cols.append(DT(U,links,nV,Dop(U,links,e)))
    N=[[cols[j][i] for j in range(n)] for i in range(n)]
    return N,inv(N)
def mv(A,x): return [sum(a*b for a,b in zip(r,x)) for r in A]
def PV(U,links,nV,Ni,y): return Dop(U,links,mv(Ni,DT(U,links,nV,y)))
def chol(A):
    n=len(A); C=[[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            s=A[i][j]-sum(C[i][k]*C[j][k] for k in range(j))
            C[i][j]=math.sqrt(s) if i==j else s/C[j][j]
    return C
def Q(U,links,nV,Ni,C,x):  # columns of C: N^-1 = C C^T
    n=3*nV; t=0.0
    for j in range(n):
        xi=[C[i][j] for i in range(n)]; m=M(U,links,x,xi); v=PV(U,links,nV,Ni,m)
        vv=sum(a*a for a in v); mm=sum(a*a for a in m); t+=2*(mm-vv)+vv
    return t
def f(U,pl,c): return sum(ci*qm(qm(U[a],U[b]),qm(qi(U[d]),qi(U[e])))[0] for ci,(a,b,d,e) in zip(c,pl))
def move(U,z,s): return [qm(U[l],expq([s*z[3*l+k] for k in range(3)])) for l in range(len(U))]
def dot(a,b): return sum(p*q for p,q in zip(a,b))
L,D=3,3
S,links,pl=lattice(L,D); nV=len(S); nE=len(links)
def nrm(q): n=math.sqrt(dot(q,q)); return [t/n for t in q]
q=[expq([math.pi*(i==j) for j in range(3)]) for i in range(3)]
fields={"T":[q[i] for (_,_,i) in links],"Haar":[nrm([random.gauss(0,1) for _ in range(4)]) for _ in links],"small":[expq([0.5*random.gauss(0,1) for _ in range(3)]) for _ in links]}
for name,U in fields.items():
    N,Ni=setup(U,links,nV); C=chol(Ni)
    c=[random.gauss(0,1) for _ in pl]; h=1e-3
    # gradient of f by central differences, then test Hess f(K_xi,y) = <M_{grad f} xi, y>
    g=[]
    for j in range(3*nE):
        e=[0.0]*(3*nE); e[j]=1.0; g.append((f(move(U,e,h),pl,c)-f(move(U,e,-h),pl,c))/(2*h))
    xi=[random.gauss(0,1) for _ in range(3*nV)]; K=Dop(U,links,xi); y=[random.gauss(0,1) for _ in range(3*nE)]
    def H(z,h=2e-3): return (f(move(U,z,h),pl,c)+f(move(U,z,-h),pl,c)-2*f(U,pl,c))/h**2
    p1=[a+b for a,b in zip(K,y)]; p2=[a-b for a,b in zip(K,y)]
    print(name,"plaq mean %.3f"%(sum(qm(qm(U[a],U[b]),qm(qi(U[d]),qi(U[e])))[0] for a,b,d,e in pl)/len(pl)),
      "|grad f . K|=%.1e"%abs(dot(g,K)),"Hess f(K,y)=%.5f  <M xi,y>=%.5f"%((H(p1)-H(p2))/4,dot(M(U,links,g,xi),y)))
    vals=[]
    for _ in range(12):
        x=[random.gauss(0,1) for _ in range(3*nE)]
        if _%3==1: x=[t if 3*(5)<=k<3*6 else 0.0 for k,t in enumerate(x)]
        if _%3==2: x=[1.0 if k%3==2 and links[k//3][2]==0 else 0.0 for k in range(3*nE)]
        v=PV(U,links,nV,Ni,x); x=[a-b for a,b in zip(x,v)]; n2=dot(x,x)
        if n2>1e-9: vals.append(Q(U,links,nV,Ni,C,x)/n2)
    print("   Q_U(x)/|x|^2 on horizontal samples: min %.4f max %.4f ; 1/(4D)=%.4f ; trN^-1/(3V)=%.4f"%(min(vals),max(vals),1/(4*D),sum(Ni[i][i] for i in range(3*nV))/(3*nV)))
