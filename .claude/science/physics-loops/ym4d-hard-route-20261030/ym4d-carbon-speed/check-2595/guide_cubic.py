"""Row 2595 guide (floating point, never a proof step): first kill test of (VT), first order in a cubic vertex.
Free modes w_i, vertex g v x1 x2 x3.  Transport of the vacuum: b_i = v x_j x_k / Sig^2, Sig = w1+w2+w3.
Hand result: N_b = -(dg) v sum_s 4 w_s (w_i+w_j)/Sig^2 * (q_s-q_i q_j)/(w_i+w_j-w_s) * (A_i A_j B_s + B_i B_j A_s),
q = exp(-m w), A=(x-q y)/(1-q^2), B=(y-q x)/(1-q^2): no term with all three amplitudes from one end.
(1) checks this against quadrature.  (2) sums it over a lattice (L=2D, m=D/u) with the Yang-Mills cubic vertex
of transverse gluons, W = 4 X^2 [sum 1/k_i^2 + (c12/k3+c23/k1+c31/k2)^2], X=|k1 x k2|."""
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[v]="1"
import numpy as np, time
from scipy.integrate import quad
rng=np.random.default_rng(1); worst=0; wc=0
for _ in range(200):
    w=rng.uniform(.2,3,3); m=rng.uniform(.3,3); x=rng.normal(size=3); y=rng.normal(size=3); q=np.exp(-m*w); S=w.sum()
    phi=lambda t:(x*np.sinh(w*(m-t))+y*np.sinh(w*t))/np.sinh(w*m)
    dlogK=-quad(lambda t:np.prod(phi(t)),0,m,epsabs=1e-12,epsrel=1e-12)[0]
    A=(x-q*y)/(1-q*q); B=(y-q*x)/(1-q*q)
    px=w*(-A+q*B); py=w*(q*A-B)                      # d/dx, d/dy of log K at g=0
    pr=lambda z:np.array([z[1]*z[2],z[0]*z[2],z[0]*z[1]])/S**2
    N=dlogK-(pr(x)@px+pr(y)@py)
    F=0
    for s in range(3):
        i,j=[k for k in range(3) if k!=s]; d=w[i]+w[j]-w[s]
        F-=4*w[s]*(w[i]+w[j])/S**2*(q[s]-q[i]*q[j])/d*(A[i]*A[j]*B[s]+B[i]*B[j]*A[s])
    worst=max(worst,abs(N-F)/(1+abs(dlogK)))
print("(1) hand formula against quadrature, worst error %.1e over 200 random cases"%worst)

def G(w1,w2,w3,m):                                   # E[N^2]/v^2 per triple, and the part removed by transport
    q=[np.exp(-m*z) for z in (w1,w2,w3)]; w=(w1,w2,w3); S=w1+w2+w3; Q=q[0]*q[1]*q[2]
    a=1.
    for z,p in zip(w,q): a=a/(2*z*(-np.expm1(-2*m*z)))
    c=[]
    for s in range(3):
        i,j=[k for k in range(3) if k!=s]; d=w[i]+w[j]-w[s]
        d=np.where(np.abs(d)<1e-9,1e-9,d)
        r=np.where(d>0,q[s]*(-np.expm1(-np.maximum(d,0)*m))/d,q[i]*q[j]*np.expm1(np.minimum(d,0)*m)/d)
        c.append(4*w[s]*(w[i]+w[j])/S**2*r)
    e=(1-Q)*(c[0]**2+c[1]**2+c[2]**2)+2*(c[0]*c[1]*(q[0]*q[1]-q[2])+c[0]*c[2]*(q[0]*q[2]-q[1])+c[1]*c[2]*(q[1]*q[2]-q[0]))
    return 2*a*e, 2*a*(1-Q)*((1-Q)/S)**2
def lattice(D,u,X,full=False):
    L=2*D; m=D/u; n=np.arange(L); h=2*np.sin(np.pi*n/L)     # lattice momentum, sign kept for 0..L-1 through sin(pi n/L)>=0
    sg=lambda a:2*np.sin(np.pi*(((a+L//2)%L)-L//2)/L)
    K=np.array(np.meshgrid(n,n,n,indexing="ij")).reshape(3,-1); P2=sg(K).astype(np.float64); W2=np.sqrt((P2**2).sum(0))
    tot=0; raw=0; H=L//2
    for a in range(H+1):
        for b in range(a+1):
            for c in range(b+1):
                k=np.array([a,b,c]); p1=sg(k).astype(float); w1=np.sqrt((p1**2).sum())
                if w1==0 or (not full and w1*m>X): continue
                mult=len({(s0*z[0]%L,s1*z[1]%L,s2*z[2]%L) for z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)) for s0 in (1,-1) for s1 in (1,-1) for s2 in (1,-1)})
                P3=sg(-(K+k[:,None])); W3=np.sqrt((P3**2).sum(0)); ok=(W2>0)&(W3>0)
                p2=P2[:,ok]; p3=P3[:,ok]; w2=W2[ok]; w3=W3[ok]
                x=np.array([p1[1]*p2[2]-p1[2]*p2[1],p1[2]*p2[0]-p1[0]*p2[2],p1[0]*p2[1]-p1[1]*p2[0]]); X2=(x**2).sum(0)
                c12=(p1[:,None]*p2).sum(0)/(w1*w2); c23=(p2*p3).sum(0)/(w2*w3); c31=(p1[:,None]*p3).sum(0)/(w1*w3)
                V=4*X2*(1/w1**2+1/w2**2+1/w3**2+(c12/w3+c23/w1+c31/w2)**2)
                g,r=G(w1,w2,w3,m)
                if full: tot+=mult*(V*g).sum(); raw+=mult*(V*r).sum()
                else:
                    ns=1+(w2*m<=X)+(w3*m<=X); tot+=mult*(3*V*g/ns).sum()
    return tot/L**3, raw/L**3
def orbits(R,test):
    for a in range(R+1):
        for b in range(a+1):
            for c in range(b+1):
                if test(a,b,c):
                    yield (a,b,c),len({(s0*z[0],s1*z[1],s2*z[2]) for z in ((a,b,c),(a,c,b),(b,a,c),(b,c,a),(c,a,b),(c,b,a)) for s0 in (1,-1) for s1 in (1,-1) for s2 in (1,-1)})
def continuum(u,N,X):
    """same sum without lattice: k = 2 pi n/L, L/m = 2u; |n2|,|n3| <= N; F = (2 pi)^-3 sum W G in units k -> n, m -> pi/u."""
    m=np.pi/u; r=np.arange(-N,N+1); K=np.array(np.meshgrid(r,r,r,indexing="ij")).reshape(3,-1).astype(float); K=K[:,((K**2).sum(0)<=N*N)&((K**2).sum(0)>0)]
    W2=np.sqrt((K**2).sum(0)); tot=0.; R=int(X/m)
    for k,mult in orbits(R,lambda a,b,c:0<np.sqrt(a*a+b*b+c*c)*m<=X):
        p1=np.array(k,float); w1=np.sqrt(p1@p1); p3=-(K+p1[:,None]); w3=np.sqrt((p3**2).sum(0)); ok=(w3>0)&(w3<=N); p2=K[:,ok]; p3=p3[:,ok]; w2=W2[ok]; w3=w3[ok]
        d12=p1@p2; X2=np.maximum(w1*w1*w2*w2-d12**2,0); c12=d12/(w1*w2); c31=(p1@p3)/(w1*w3); c23=(p2*p3).sum(0)/(w2*w3)
        V=4*X2*(1/w1**2+1/w2**2+1/w3**2+(c12/w3+c23/w1+c31/w2)**2); g,_=G(w1,w2,w3,m); ns=1+(w2*m<=X)+(w3*m<=X)
        tot+=mult*(3*V*g/ns).sum()
    return tot/(2*np.pi)**3
u=6.; print("(2) lattice sums, u=6, m=D/6; E[N_b^2] = beta^-3 * F")
for D in (6,12):
    f,r=lattice(D,u,0,True); s,_=lattice(D,u,6.)
    print("  D=%-3d F(all triples)=%.4f  F(one mode with m w<=6)=%.4f  removed by the transport: %.4g"%(D,f,s,r),flush=True)
for D in (24,48): print("  D=%-3d F(one mode with m w<=6)=%.4f"%(D,lattice(D,u,6.)[0]),flush=True)
print("(3) continuum limit of the same sum, cutoff |n|<=N, and 2F(2N)-F(N) (tail is O(1/N))")
for u,Ns in ((6.,(12,24,48)),(9.,(12,24,48))):
    v=[continuum(u,N,6.) for N in Ns]; print("  u=%g "%u,"  ".join("N=%d: %.4f"%z for z in zip(Ns,v)),"  extrapolated %.4f %.4f   per u^3: %.4f"%(2*v[1]-v[0],2*v[2]-v[1],(2*v[2]-v[1])/u**3),flush=True)
