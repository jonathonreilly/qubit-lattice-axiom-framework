import math, cmath, random
def gl(n):
    xs=[];ws=[]
    for i in range(n):
        x=math.cos(math.pi*(i+0.75)/(n+0.5))
        for _ in range(100):
            p0=1.0;p1=x
            for k in range(2,n+1): p0,p1=p1,((2*k-1)*x*p1-(k-1)*p0)/k
            dp=n*(x*p1-p0)/(x*x-1); dx=p1/dp; x-=dx
            if abs(dx)<1e-16: break
        xs.append(x);ws.append(2/((1-x*x)*dp*dp))
    return xs,ws
random.seed(2580)
p=(1.25,0.75,0.0,0.0); s=p[0]**2-p[1]**2
rs=math.sqrt(s)
def boost(n):  # L_p(0,n), p along axis 1
    c=p[0]/rs; sh=p[1]/rs
    return (sh*n[0], c*n[0], n[1], n[2])
x,wx=gl(10); M=16
nq=[]
for c,wc in zip(x,wx):
    st=math.sqrt(1-c*c)
    for m in range(M):
        ph=2*math.pi*(m+0.5)/M
        n=(st*math.cos(ph),st*math.sin(ph),c)
        nq.append((n,wc/2/M))
eps=0.2
wq=[];xw,ww=gl(6)
Z=0
for a,b in zip(xw,ww):
    w=1.5+0.5*a; f=math.exp(-1/(1-a*a)); wq.append((w,b*f)); Z+=b*f
wq=[(w,b/Z) for w,b in wq]
m2=sum(b*(1+eps*w)**2 for w,b in wq)
print("check int g =",sum(wt*(n[0]**2-n[1]**2) for n,wt in nq))
psi,wp=gl(12)
uq=[]
for a,b in zip(psi,wp):
    ps=(a+1)*math.pi/4; w0=b*math.pi/4*math.sin(ps)**2
    for c,wc in zip(x,wx):
        st=math.sqrt(1-c*c)
        for m in range(M):
            ph=2*math.pi*(m+0.25)/M
            uq.append(((math.cos(ps),math.sin(ps)*st*math.cos(ph),math.sin(ps)*st*math.sin(ph),math.sin(ps)*c),w0*wc*2*math.pi/M))
print("half sphere area / pi^2 =",sum(w for _,w in uq)/math.pi**2)
J=[[0]*4 for _ in range(4)]
for i in range(4):
    for j in range(i,4):
        J[i][j]=J[j][i]=random.uniform(-1,1)
phase=[1,1j]
def T(mu,nu):
    if mu==0 and nu==0: return J[0][0]
    if mu==0 or nu==0: return 1j*J[mu][nu]
    return -J[mu][nu]
vs=[]
for n,wt in nq:
    v=tuple(0.5*rs*c for c in boost(n)); vs.append((v,wt*(n[0]**2-n[1]**2)))
Tvv=sum(wt*sum(v[i]*v[j]*T(i,j) for i in range(4) for j in range(4)) for v,wt in vs)
print("[T(v,v)] =",Tvv)
def run(r):
    z=0;q=0
    for u,wu in uq:
        K=0
        for v,wt in vs:
            e=r*complex(v[0]*u[0], v[1]*u[1]+v[2]*u[2]+v[3]*u[3])
            K+=wt*sum(b*cmath.exp((1+eps*w)*e) for w,b in wq)
        z+=wu*K
        q+=wu*K*sum(u[i]*u[j]*J[i][j] for i in range(4) for j in range(4))
    return z,q
for r in (2.0,1.0,0.2,0.1):
    z,q=run(r)
    ratio=q/((math.pi**2/24)*m2*r*r*Tvv)
    print("r=%g  |int K'|=%.3e  ratio=%s"%(r,abs(z),ratio))
