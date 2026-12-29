# GUIDE only: sanity checks of algebraic identities of drafts/push/2710.md. No step of a proof.
import numpy as np
rng=np.random.default_rng(7)
print("== A. periodic chain, exact sums: (5),(6),(14),(19),(28), log-convexity, Prop A")
n=6
x=np.linspace(0,1,n)
K=np.exp(-3.0*(x[:,None]-x[None,:])**2)
w=np.exp(0.3*rng.normal(size=n)); T=K*w[:,None]*w[None,:]
T/=np.linalg.eigvalsh(T)[-1]
ev=np.sort(np.linalg.eigvalsh(T))[::-1]
print(" eigenvalues",np.round(ev,5))
g=rng.normal(size=n)+1j*rng.normal(size=n)
def P(k): return np.linalg.matrix_power(T,int(k))
def pred(l,r,pos):          # E[g(X_pos)-g(X_{pos+1}) | X_l=x, X_r=y], matrix in (x,y)
    A=P(pos-l)@(g[:,None]*P(r-pos)); B=P(pos+1-l)@(g[:,None]*P(r-pos-1))
    return (A-B)/P(r-l)
def two(l,r,per):           # law of (X_l,X_r)
    M=P(r-l)*P(per-(r-l)).T; return M/M.sum()
def E3(a,b,c,per):          # law of (X_a,X_b,X_c), a<b<c<a+per
    M=np.einsum('ij,jk,ki->ijk',P(b-a),P(c-b),P(per-(c-a))); return M/M.sum()
h=14; per=2*h; d=1
def N(j): return (two(0,h,per)*abs(pred(0,h,1+j))**2).sum()
def corr(s):                 # E[conj g(X_0) g(X_s)]
    M=P(s)*P(per-s).T; M=M/M.sum(); return (np.conj(g)[:,None]*g[None,:]*M).sum()
e5=e6=0
for j in range(0,5):
    f=pred(0,h,1+j); b=pred(-d,h-d,1+j); G=pred(-d,h,1+j)
    L=E3(-d,0,h,per); A=(L*abs(f[None,:,:]-G[:,None,:])**2).sum()
    L=E3(-d,h-d,h,per); B=(L*abs(b[:,:,None]-G[:,None,:])**2).sum()
    e5=max(e5,abs(N(j)-N(j+1)-(A-B)),abs(A-(N(j)-(two(-d,h,per)*abs(G)**2).sum())))
    r=corr(2*(1+j))-corr(2*(1+j)+1)*1-np.conj(corr(2*(1+j)+1))*1+corr(2*(1+j)+2)
    e6=max(e6,abs(N(j)-r))
print(" (5) max error %.1e   (6) max error %.1e"%(e5,e6))
Ns=np.array([N(j) for j in range(0,10)])
print(" log-convex N:",bool(np.all(Ns[1:-1]**2<=Ns[:-2]*Ns[2:]*(1+1e-9))), " ratios",np.round(Ns[1:]/Ns[:-1],4))
v=[];ell=[]
for i in range(0,10):
    p=pred(-i,h,1); v.append((two(-i,h,per)*abs(p)**2).sum())
    q=pred(-i-1,h,1); L=E3(-i-1,-i,h,per); ell.append((L*abs(p[None,:,:]-q[:,None,:])**2).sum())
v=np.array(v);ell=np.array(ell)
print(" (14) v_0=N_0 %.1e, v_i-v_{i+1}=l_i %.1e, v_i<=N_i %s"%(abs(v[0]-Ns[0]),abs(v[:-1]-v[1:]-ell[:-1]).max(),bool(np.all(v<=Ns*(1+1e-9)))))
M=np.diag(P(per)); 
# E(F|X_h)
cond=np.array([ (P(h-1)[y,:]*g@P(h+1)[:,y]-P(h-2)[y,:]*g@P(h+2)[:,y])/P(per)[y,y] for y in range(n)])
fl=(M/M.sum()*abs(cond)**2).sum()
print(" remote-wall floor E|E(F|X_h)|^2 = %.3e <= N_j for all j<h-2: %s"%(fl,bool(all(fl<=N(j)*(1+1e-9) for j in range(1,h-3)))))
r=1.7;k=7; wi=np.array([1]+[r**i-r**(i-1) for i in range(1,k)])
# E|H_k|^2 by nested Gram matrix: E[conj p_i p_j]=v_max(i,j)
H=sum(wi[i]*wi[j]*v[max(i,j)] for i in range(k) for j in range(k))
rhs=ell[0]+sum(r**(2*i)*ell[i] for i in range(1,k))+r**(2*(k-1))*v[k]
print(" (19) identity error %.1e"%abs(H-rhs))
bad=0
for s in range(1,7):
    for t in range(200):
        z=rng.normal(size=(n,n,n))
        L=E3(-s-1,-s,-s+1,per); m=(L*z).sum(1)/L.sum(1); Z=z-m[:,None,:]
        # E[p(s) Z] needs joint of X_{-s-1},X_{-s},X_{-s+1},X_h
        J=np.einsum('ij,jk,kl,li->ijkl',T,T,P(h+s-1),P(per-(h+s+1))); J/=J.sum()
        val=np.einsum('ijkl,jl,ijk->',J,pred(-s,h,1),Z); EZ=(L*Z**2).sum()
        if abs(val)**2>EZ*(v[s]-v[s+1])*(1+1e-9): bad+=1
print(" (28) violations in 1200 random scores:",bad)
h=60; per=2*h
vi=[(two(-i,h,per)*abs(pred(-i,h,1))**2).sum() for i in (5,10,20)]
print(" Prop A: v_i^(1/2i) at i=5,10,20:",[round(vv**(1/(2*i)),4) for vv,i in zip(vi,(5,10,20))]," lambda1/lambda0 = %.4f"%(ev[1]/ev[0]))

print("== B. rotor chain, one angle per slice: (26),(27),(30)")
m=48; th=2*np.pi*np.arange(m)/m
a,b_,c=np.meshgrid(th,th,th,indexing='ij')   # x_{-1}, x_0 (wall), x_1; pins x_{-2}=D, x_2=Y
beta=1.3;kap=0.4;D=0.7;Y=-1.1
S=-beta*(np.cos(D-a)+np.cos(a-b_)+np.cos(b_-c)+np.cos(c-Y))-kap*(np.cos(a)+np.cos(b_)+np.cos(c))
dSb=-beta*(np.sin(a-b_)-np.sin(b_-c))+kap*np.sin(b_)
dSa=beta*(-np.sin(D-a)+np.sin(a-b_))+kap*np.sin(a)
dSc=-beta*(np.sin(b_-c)-np.sin(c-Y))+kap*np.sin(c)
mu=np.exp(-S);mu/=mu.sum()
F=np.sin(c)+0.3*np.cos(2*c)
Splus=-beta*(np.cos(b_-c)+np.cos(c-Y))-kap*np.cos(c); dSp=beta*np.sin(b_-c)
W=np.exp(-Splus)[0]; p=(F[0]*W).sum(1)/W.sum(1); p3=p[None,:,None]*np.ones_like(a)
def dd(f,ax):
    k=np.fft.fftfreq(m,1/m); k[m//2]=0; sh=[1,1,1]; sh[ax]=m
    return np.fft.ifft(1j*k.reshape(sh)*np.fft.fft(f,axis=ax),axis=ax).real
def rnd():
    f=np.zeros_like(a)
    for _ in range(5):
        q=rng.integers(-2,3,size=3); f+=rng.normal()*np.cos(q[0]*a+q[1]*b_+q[2]*c+rng.uniform(0,6.28))
    return f
Va,Vb,Vc=rnd(),rnd(),rnd()
Z=dd(Va,0)+dd(Vb,1)+dd(Vc,2)-dSa*Va-dSb*Vb-dSc*Vc
lhs=(mu*p3*Z).sum()
mb=mu.sum((0,2)); EV=(mu*Vb).sum((0,2))/mb
frc=((F[0]-p[:,None])*dSp[0]*W).sum(1)/W.sum(1)
print(" (26) lhs %.10f rhs %.10f   mean of Z %.1e"%(lhs,(mb*EV*frc).sum(),(mu*Z).sum()))
V=[Va,Vb,Vc]; tr=sum(dd(V[j],i)*dd(V[i],j) for i in range(3) for j in range(3))
g3=[dSa,dSb,dSc]; hes=sum(dd(g3[i],j)*V[i]*V[j] for i in range(3) for j in range(3))
print(" (27) lhs %.10f rhs %.10f"%((mu*Z*Z).sum(),(mu*(tr+hes)).sum()))
u=(1+0.5*np.sin(b_)); Z0=dd(u,1)-u*dSb
cz=(mu*Z0).sum((0,2))/mb; force=u*dSb; mf=(mu*force).sum((0,2))/mb
kk=np.fft.fftfreq(m,1/m);kk[m//2]=0
marg=np.fft.ifft(1j*kk*np.fft.fft(u[0,:,0])).real+u[0,:,0]*np.fft.ifft(1j*kk*np.fft.fft(np.log(mb))).real
print(" (30) price %.10f vs %.10f ; saving %.10f vs %.10f"%((mb*cz**2).sum(),(mb*marg**2).sum(),(mu*Z0**2).sum()-(mb*cz**2).sum(),(mu*(force-mf[None,:,None])**2).sum()))

print("== C. the constant c_0 of (31): inf (1+a)^2 min(axial, transverse variance) on S^3")
y=np.cos(np.pi*(np.arange(20000)+0.5)/20000); wt=(1-y*y)   # dx sqrt(1-x^2) = sin^2 dtheta
best=(9,0)
for A in np.concatenate([np.linspace(0,20,401),np.geomspace(20,2000,60)]):
    q=wt*np.exp(A*(y-1)); q/=q.sum(); m1=(q*y).sum(); va=(q*(y-m1)**2).sum(); vt=(q*(1-y*y)).sum()/3
    best=min(best,((1+A)**2*min(va,vt),A))
print(" c_0 = %.4f at a = %.2f ; Haar value 1/4"%best)

print("== D. free photon, F = F_12(0,t0)-F_12(0,t0+1), t0=1, d=1")
def shells(nm):
    s=int(np.sqrt(nm))+1; q=np.zeros(nm+1); 
    for z in range(-s,s+1):
        if z*z<=nm: q[z*z]+=1
    L=2*(nm+1); f=np.fft.rfft(q,L); r2=np.rint(np.fft.irfft(f*f,L))[:nm+1]
    return np.rint(np.fft.irfft(np.fft.rfft(r2,L)*f,L))[:nm+1]
t0=1.0
Ninf=lambda i:((2*(t0+i))**-4-2*(2*(t0+i)+1)**-4+(2*(t0+i)+2)**-4)/np.pi**2
for h in (8,16,32,64):
    K=25; nm=int((K*h/np.pi)**2); r3=shells(nm); nn=np.arange(1,nm+1); keep=r3[1:]>0
    om=np.pi/h*np.sqrt(nn[keep]); c=(2/3)*om**2*r3[1:][keep]/(2*h)**3
    sh=lambda z,zz: np.exp(om*(z-zz))*(1-np.exp(-2*om*z))/(1-np.exp(-2*om*zz))  # sinh(om z)/sinh(om zz)
    G=lambda t: (np.exp(-om*t)+np.exp(-om*(2*h-t)))/(1-np.exp(-2*om*h))/(2*om)
    out=[]
    for i in range(0,6):
        s=float(i); al=sh(h-t0,h+s)-sh(h-t0-1,h+s); be=sh(t0+s,h+s)-sh(t0+1+s,h+s)
        out.append((c*((al**2+be**2)*G(0.0)+2*al*be*G(h+s))).sum())
    print(" h=%3d  v_i/N_i(infinite volume), i=0..5:"%h,np.round([o/Ninf(i) for i,o in enumerate(out)],5))
v=np.array([Ninf(i) for i in range(0,2001)]); el=v[:-1]-v[1:]
print(" i^7 l_i * pi^2/(20*6*2^-6) at i=10,100,1000:",[round(float(i**7*el[i]*np.pi**2/(120/64)),4) for i in (10,100,1000)])
for R in (1.01,1.05,1.2):
    S=np.cumsum(R**(2*np.arange(2000.0))*el)
    kc=int(np.argmax(S>2*v[0])) if S[-1]>2*v[0] else None
    print(" R=%.2f partial sums/N_0 at k=10,100,1000,2000:"%R,["%.3g"%(S[k-1]/v[0]) for k in (10,100,1000,2000)]," first k with sum>2N_0:",kc)
