# Geometry check of Lemmas T4 and T5 (SU(2), w=-1, twist z=-1 in the thin plane): build a smooth twisted field F on
# (disk in the (0,3) plane) x (Z/m)^2, the section G(theta;x) by cells, insert the vortex, and look at
# rho^2 * max |plaquette-1| for F, for FF (smooth vortex), and at the lifted plaquette at p; also (V.1) far out.
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
rho=int(sys.argv[1]); m=2*rho; R=int(1.25*rho)+2; n=2*R   # base coordinates 0..n-1, p at (R-1/2,R-1/2)
# quaternions: arrays (...,4)
def mul(a,b):
    a0,a1,a2,a3=np.moveaxis(a,-1,0); b0,b1,b2,b3=np.moveaxis(b,-1,0)
    return np.stack([a0*b0-a1*b1-a2*b2-a3*b3,a0*b1+a1*b0+a2*b3-a3*b2,a0*b2-a1*b3+a2*b0+a3*b1,a0*b3+a1*b2-a2*b1+a3*b0],-1)
def inv(a): return a*np.array([1.,-1,-1,-1])
def expq(v):
    t=np.linalg.norm(v,axis=-1,keepdims=True); s=np.where(t>1e-12,np.sin(t)/np.maximum(t,1e-12),1.0)
    return np.concatenate([np.cos(t),s*v],-1)
def logq(q):
    v=q[...,1:]; s=np.linalg.norm(v,axis=-1,keepdims=True); t=np.arctan2(s,q[...,:1])
    return np.where(s>1e-12,t/np.maximum(s,1e-12),1.0)*v
def dist(q): return 2*np.arctan2(np.linalg.norm(q[...,1:],axis=-1),q[...,0])   # angle distance to +1
one=np.array([1.,0,0,0]); I=np.array([0,1.,0,0]); J=np.array([0,0,1.,0])
# axes order in arrays: (x0,x3,x1,x2)
X0,X3,X1,X2=np.meshgrid(np.arange(n),np.arange(n),np.arange(m),np.arange(m),indexing='ij')
# smooth adjoint-periodic fluctuation: colour components with the periodicities of Ad(I),Ad(J)
coef=[[[(rng.integers(-1,2),rng.integers(-1,2),*(rng.normal(size=2)*1.5),rng.normal(),rng.uniform(0,2*np.pi)) for _ in range(3)] for c in range(3)] for mu in range(4)]
def smooth(mu):   # the same continuum field for every rho (sampled finer when rho grows)
    out=np.zeros(X0.shape+(3,))
    for c,(a1,a2) in enumerate([(0,1),(1,0),(1,1)]):
        for (q1,q2,k0,k3,amp,ph) in coef[mu][c]:
            k1=(2*q1+a1)*np.pi/m; k2=(2*q2+a2)*np.pi/m
            out[...,c]+=amp*np.cos(k1*X1+k2*X2+k0*(X0-R+.5)/rho+k3*(X3-R+.5)/rho+ph)
    return out/rho*0.5
# links F[mu], mu=0:dir0,1:dir3,2:dir1,3:dir2, fluctuation times seam matrices (U1=I at x1=m-1, U2=J at x2=m-1)
F=[expq(smooth(mu)) for mu in range(4)]
s1=(X1==m-1)[...,None]; s2=(X2==m-1)[...,None]
F[2]=np.where(s1,mul(F[2],np.broadcast_to(I,F[2].shape)),F[2]); F[3]=np.where(s2,mul(F[3],np.broadcast_to(J,F[3].shape)),F[3])
# random gauge transformation, so that nothing depends on a nice gauge
if len(sys.argv)>3 and sys.argv[3]=='random':
    g=rng.normal(size=X0.shape+(4,)); g/=np.linalg.norm(g,axis=-1,keepdims=True)
else: g=np.broadcast_to(one,X0.shape+(4,))
def sh(a,mu):   # value at x+mu (thin: periodic; base: roll, last layer unused)
    return np.roll(a,-1,axis=mu)
F=[mul(mul(g,F[mu]),inv(sh(g,mu))) for mu in range(4)]
def plaq(U,mu,nu): return mul(mul(U[mu],sh(U[nu],mu)),mul(inv(sh(U[mu],nu)),inv(U[nu])))
sg=np.where((X1==m-1)&(X2==m-1),-1.0,1.0)[...,None]     # twist z=-1 on the thin (1,2) corner plaquette
inner=(X0<n-1)&(X3<n-1)
def maxpl(U,mask,wp=None):
    best=0
    for mu in range(4):
        for nu in range(mu+1,4):
            P=plaq(U,mu,nu)
            if (mu,nu)==(2,3): P=P*sg
            if (mu,nu)==(0,1) and wp is not None: P=P*wp
            ok=mask&np.roll(mask,-1,axis=mu)&np.roll(mask,-1,axis=nu)&np.roll(np.roll(mask,-1,axis=mu),-1,axis=nu)&inner
            best=max(best,dist(P)[ok].max())
    return best
y0=R-1/2.; dx=X0-y0; dy=X3-y0; r=np.hypot(dx,dy); th=(np.arctan2(dy,dx)/(2*np.pi))%1.0
print('rho',rho,'m',m,'eta*rho^2 for F:',maxpl(F,r<1.2*rho)*rho**2)
# ---- Lemma T4 on the fibre over y=(R,R): cells of side rho (2x2 cells)
b=(R,R); f1=F[2][b]; f2=F[3][b]     # shape (m,m,4)
def gam(t): t=np.asarray(t)[...,None]; return np.concatenate([np.cos(np.pi*t),np.zeros_like(t),np.zeros_like(t),np.sin(np.pi*t)],-1)
def kpath(tau): return logq(tau)       # k_t=exp(t*log tau)
NT=64; ths=np.arange(NT+1)/NT
Gt=np.zeros((NT+1,m,m,4))
def conj(k,a): return mul(mul(k,a),inv(k))
for ci in range(2):
    for cj in range(2):
        # transports T from the corner, first axis 1 then axis 2, including the far edges (indices 0..rho)
        T=np.zeros((rho+1,rho+1,4)); T[0,0]=one
        for i in range(rho): T[i+1,0]=mul(T[i,0],f1[(ci*rho+i)%m,cj*rho])
        for j in range(rho): T[:,j+1]=mul(T[:,j],np.stack([f2[(ci*rho+i)%m,(cj*rho+j)%m] for i in range(rho+1)]))
        # transports along the 4 edges from their own start vertices
        def edge(i0,j0,ax):
            tau=[one]; 
            for q in range(rho):
                l=f1[(ci*rho+q)%m,(cj*rho+j0)%m] if ax==1 else f2[(ci*rho+i0)%m,(cj*rho+q)%m]
                tau.append(mul(tau[-1],l))
            return np.array(tau)
        E={'b':edge(0,0,1),'t':edge(0,rho,1),'l':edge(0,0,2),'r':edge(rho,0,2)}
        # value on an edge point q (real), theta t, in the corner frame
        start={'b':(0,0),'t':(0,rho),'l':(0,0),'r':(rho,0)}
        # precompute discrete corner-frame values on boundary for all theta
        val={}
        for e,tau in E.items():
            lk=kpath(tau[-1])
            i0,j0=start[e]; k=expq(np.arange(rho+1)[:,None]/rho*lk)
            local=conj(k[None],gam(ths)[:,None,:])                # = tau_i G tau_i^-1
            Gx=conj(inv(tau)[None],local)                          # G at the point, own frame
            Tx=np.stack([T[q,j0] if e in 'bt' else T[i0,q] for q in range(rho+1)])
            val[e]=conj(Tx[None],Gx)                               # corner frame
        # boundary map on the cube, by bilinear interpolation (normalised) of the discrete values
        def bd(u):   # u in [0,1]^3 on the boundary, (xi1,xi2,theta)
            out=np.zeros(u.shape[:-1]+(4,)); done=np.zeros(u.shape[:-1],bool)
            for cond,q in ((u[...,2]<=1e-9,one),(u[...,2]>=1-1e-9,-one)):
                s=cond&~done; out[s]=q; done|=s
            for e,ax,v in (('l',0,0.),('r',0,1.),('b',1,0.),('t',1,1.)):
                s=(abs(u[...,ax]-v)<1e-9)&~done
                q=u[...,1-ax][s]*rho; t=u[...,2][s]*NT
                iq=np.minimum(q.astype(int),rho-1); it=np.minimum(t.astype(int),NT-1); a=(q-iq)[:,None]; c=(t-it)[:,None]
                V=val[e]; w=(1-a)*(1-c)*V[it,iq]+a*(1-c)*V[it,iq+1]+(1-a)*c*V[it+1,iq]+a*c*V[it+1,iq+1]
                out[s]=w/np.linalg.norm(w,axis=-1,keepdims=True); done|=s
            assert done.all(); return out
        # a point of S^3 missed by the image: sample the boundary, take the candidate farthest away
        gr=np.linspace(0,1,41); P=[]
        A,B=np.meshgrid(gr,gr,indexing='ij')
        for ax in range(3):
            for v in (0.,1.):
                u=np.zeros(A.shape+(3,)); u[...,ax]=v; o=[q for q in range(3) if q!=ax]; u[...,o[0]]=A; u[...,o[1]]=B; P.append(bd(u).reshape(-1,4))
        P=np.concatenate(P); cand=np.random.default_rng(5).normal(size=(4000,4)); cand/=np.linalg.norm(cand,axis=1,keepdims=True)
        mx=(cand@P.T).max(1); q0=cand[mx.argmin()]; gapq=np.arccos(mx.min())
        # cone extension in stereographic coordinates from q0
        def ster(q): d=1-(q@q0); return (q-(q@q0)[...,None]*q0)/d[...,None]
        def unst(y): s=(y**2).sum(-1,keepdims=True); return (2*y+(s-1)*q0)/(s+1)
        ii,jj,tt=np.meshgrid(np.arange(rho),np.arange(rho),ths,indexing='ij')
        u=np.stack([ii/rho,jj/rho,tt],-1); c=u-0.5; mxn=np.abs(c).max(-1,keepdims=True)*2; ub=np.where(mxn>1e-12,0.5+c/np.maximum(mxn,1e-12),np.array([1.,.5,.5]))
        ub=np.clip(ub,0,1)
        Phi=unst(mxn*ster(bd(ub)))                     # shape rho,rho,NT+1,4
        G=conj(inv(T[:rho,:rho])[:,:,None],Phi)
        Gt[:,ci*rho:(ci+1)*rho,cj*rho:(cj+1)*rho]=np.moveaxis(G,2,0)
        print(' cell',ci,cj,'distance of the image from the missed point %.2f'%gapq)
def cov(Gt):
    d1=dist(mul(Gt,inv(conj(f1[None],np.roll(Gt,-1,axis=1))))).max(); d2=dist(mul(Gt,inv(conj(f2[None],np.roll(Gt,-1,axis=2))))).max()
    dt=dist(mul(Gt[1:],inv(Gt[:-1]))).max()*NT
    return d1*rho,d2*rho,dt
print('T4: rho*max covariant difference (axis1, axis2), Lipschitz in theta:',['%.2f'%v for v in cov(Gt)])
# ---- extension to the tube: transport along axis 0 then axis 3 to y0=(R,R)
P=np.zeros(X0.shape+(4,)); P[R,R]=one
for a in range(R,n-1): P[R,a+1]=mul(inv(F[1][R,a]),P[R,a])
for a in range(R,0,-1): P[R,a-1]=mul(F[1][R,a-1],P[R,a])
for a in range(R,n-1): P[a+1]=mul(inv(F[0][a]),P[a])
for a in range(R,0,-1): P[a-1]=mul(F[0][a-1],P[a])
# G at the angle of the point, interpolated in theta
t=th*NT; it=np.minimum(t.astype(int),NT-1); a=(t-it)[...,None]
v=(1-a)*Gt[it,X1,X2]+a*Gt[it+1,X1,X2]; v/=np.linalg.norm(v,axis=-1,keepdims=True)
gx=conj(P,v)
cr=((X3==R-1)&(X0>=R))[...,None]                         # links in direction 3 crossing the ray upwards
bs=[]; 
for mu in range(4):
    c=np.where(cr,-1.0,1.0) if mu==1 else 1.0
    q=mul(mul(gx,c*F[mu]),mul(inv(sh(gx,mu)),inv(F[mu])))
    bs.append(logq(q))
ok=(r>rho/4)&(r<1.2*rho)&inner
print('T5: rho*max|b| for rho/4<r<1.2rho:',['%.2f'%(np.linalg.norm(bs[mu],axis=-1)[ok&np.roll(ok,-1,axis=mu)].max()*rho) for mu in range(4)])
def cut(r,a,b): 
    x=np.clip((r-a)/(b-a),0,1); return x*x*(3-2*x)
chi=cut(r,rho/3,rho/2)[...,None]
FF=[mul(expq(chi*np.where((chi>0),bs[mu],0)),F[mu]) for mu in range(4)]
print('T5: rho^2*max|plaquette-1| of the smooth vortex field FF, r<1.1rho: %.2f'%(maxpl(FF,r<1.1*rho)*rho**2))
print('    the same for r<rho/3: %.2f, for r>rho/2: %.2f'%(maxpl(FF,r<rho/3)*rho**2,maxpl(FF,(r>rho/2)&(r<1.1*rho))*rho**2))
# field on the torus with the twist over p: V=c^{-1}FF, undo gx for r>=.9rho; compare with F there
a=np.where((r>=.9*rho)[...,None],inv(gx),one)
V=[]
for mu in range(4):
    c=np.where(cr,-1.0,1.0) if mu==1 else 1.0
    V.append(mul(mul(a,c*FF[mu]),inv(sh(a,mu))))
far=(r>=.9*rho)&(r<1.1*rho)&inner
print('V=F outside r<.9rho: max difference %.1e'%max(np.abs(V[mu]-F[mu])[far&np.roll(far,-1,axis=mu)].max() for mu in range(4)))
pp=(X0==R-1)&(X3==R-1)
Pp=plaq(V,0,1)[pp]
print('plaquettes of V over p: distance from -1 times rho^2: %.2f'%(dist(-Pp).max()*rho**2))
wp=np.where(pp,-1.0,1.0)[...,None]
print('all plaquettes of V read with the twist over p: rho^2*max = %.2f'%(maxpl(V,r<1.1*rho,wp)*rho**2))
