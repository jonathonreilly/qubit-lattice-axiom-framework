# Geometry check of Lemma T5 for SU(3), with the projector form of Lemma T4:
#   w_tau(x) = e^{2 pi i k tau/3} (1 + (e^{-2 pi i k tau} - 1) P(x)),   P(x) a slowly varying rank-one projector on the twisted thin torus.
# usage: check_vortex_su3.py rho [k] [seed] [m]     (k = 1, 2: w = e^{2 pi i k/3}; twist z = e^{2 pi i/3} in the thin plane)
import numpy as np, sys
rho=int(sys.argv[1]); k=int(sys.argv[2]) if len(sys.argv)>2 else 1
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 1)
m=int(sys.argv[4]) if len(sys.argv)>4 else rho
R=int(1.25*rho)+2; n=2*R
om=np.exp(2j*np.pi/3); w=om**k; one=np.eye(3,dtype=complex)
CL=np.diag([1,om,om**2]); SH=np.roll(np.eye(3),1,axis=0).astype(complex)      # SH e_j = e_{j+1}; CL SH = om SH CL
assert np.allclose(CL@SH,om*SH@CL)
dag=lambda a: np.conj(np.swapaxes(a,-1,-2))
X0,X3,X1,X2=np.meshgrid(np.arange(n),np.arange(n),np.arange(m),np.arange(m),indexing='ij')
def expi(H):                                   # exp(i H), H hermitian
    e,v=np.linalg.eigh(H); return np.einsum('...ij,...j,...kj->...ik',v,np.exp(1j*e),v.conj())
def logu(U):                                   # hermitian H with U = exp(i H), eigenvalues in (-pi,pi)
    H=1j*np.linalg.solve(one+U,one-U); H=(H+dag(H))/2                  # i(1-U)/(1+U) = tan(theta/2)
    e,v=np.linalg.eigh(H); return np.einsum('...ij,...j,...kj->...ik',v,2*np.arctan(e),v.conj())
def nrm(A): return np.sqrt((np.abs(A)**2).sum((-1,-2)))
coef=[[(a,b,rng.integers(-1,2),rng.integers(-1,2),*(rng.normal(size=2)*1.5),rng.normal(),rng.uniform(0,2*np.pi)) for a in range(3) for b in range(3) if (a,b)!=(0,0)] for mu in range(4)]
def smooth(mu):                                # one fixed continuum field, sampled more finely when rho grows
    A=np.zeros(X0.shape+(3,3),complex)
    for (a,b,q1,q2,k0,k3,amp,ph) in coef[mu]:
        M=np.linalg.matrix_power(CL,a)@np.linalg.matrix_power(SH,b)    # CL M CL^-1 = om^b M, SH M SH^-1 = om^-a M
        c=amp*np.exp(1j*((2*np.pi/m)*((q1+b/3)*X1+(q2-a/3)*X2)+k0*(X0-R+.5)/rho+k3*(X3-R+.5)/rho+ph))
        A+=c[...,None,None]*M
    return (A+dag(A))*(0.25/rho)
F=[expi(smooth(mu)) for mu in range(4)]
F[2][X1==m-1]=F[2][X1==m-1]@CL; F[3][X2==m-1]=F[3][X2==m-1]@SH
sh=lambda a,mu: np.roll(a,-1,axis=mu)
def plaq(U,mu,nu): return U[mu]@sh(U[nu],mu)@dag(sh(U[mu],nu))@dag(U[nu])
inner=(X0<n-1)&(X3<n-1)
zz=np.where((X1==m-1)&(X2==m-1),1/om,1.0)[...,None,None]
def maxpl(U,mask,wp=None):
    best=0
    for mu in range(4):
        for nu in range(mu+1,4):
            P=plaq(U,mu,nu)
            if (mu,nu)==(2,3): P=P*zz
            if (mu,nu)==(0,1) and wp is not None: P=P*wp
            s=sh(mask,mu); ok=mask&s&sh(mask,nu)&sh(s,nu)&inner
            best=max(best,nrm(P-one)[ok].max())
    return best
y0=R-.5; dx=X0-y0; dy=X3-y0; r=np.hypot(dx,dy); ang=(np.arctan2(dy,dx)/(2*np.pi))%1.0
print('SU(3) rho',rho,'m',m,'k',k,' rho^2*max|plaq-1| of F: %.2f'%(maxpl(F,r<1.2*rho)*rho**2))
# ---- the projector field on the fibre: level-3 theta functions, a section of the twisted CP^2 bundle
u1,u2=np.meshgrid(np.arange(m)/m,np.arange(m)/m,indexing='ij')
nn=np.arange(-6,7); v=np.stack([(np.exp(2j*np.pi*u1[...,None]*(nn+j/3)-3*np.pi*(nn+j/3-u2[...,None]/3)**2)).sum(-1) for j in range(3)],-1)
nv=np.linalg.norm(v,axis=-1); print('min |v| / max |v| =',round(nv.min()/nv.max(),3)); v=v/nv[...,None]
P0=np.einsum('...i,...j->...ij',v,v.conj())
f1=F[2][R,R]; f2=F[3][R,R]
print('T4: m*max covariant difference of P:',['%.2f'%(m*nrm(P0-f@np.roll(P0,-1,axis=a)@dag(f)).max()) for a,f in ((0,f1),(1,f2))])
# ---- extension to the tube by transport along axis 0, then axis 3
T=np.zeros(X0.shape+(3,3),complex); T[R,R]=one
for a in range(R,n-1): T[R,a+1]=dag(F[1][R,a])@T[R,a]
for a in range(R,0,-1): T[R,a-1]=F[1][R,a-1]@T[R,a]
for a in range(R,n-1): T[a+1]=dag(F[0][a])@T[a]
for a in range(R,0,-1): T[a-1]=F[0][a-1]@T[a]
P=T@P0[X1,X2]@dag(T); del T
ph=np.exp(2j*np.pi*k*ang)[...,None,None]; g=np.exp(2j*np.pi*k*ang/3)[...,None,None]*(one+(1/ph-1)*P); del P,ph
print('    det g - 1: %.1e'%np.abs(np.linalg.det(g[R,R+2])-1).max())
cr=((X3==R-1)&(X0>=R))[...,None,None]; cfac=lambda mu: np.where(cr,1/w,1.0) if mu==1 else 1.0
b=[logu((g*cfac(mu))@F[mu]@dag(sh(g,mu))@dag(F[mu])) for mu in range(4)]
ok=(r>rho/4)&(r<1.2*rho)&inner
print('T5: rho*max|b|, rho/4<r<1.2rho:',['%.2f'%(nrm(b[mu])[ok&sh(ok,mu)].max()*rho) for mu in range(4)],' max|tr b| %.1e'%max(np.abs(np.trace(b[mu],axis1=-2,axis2=-1))[ok&sh(ok,mu)].max() for mu in range(4)))
def cut(r,a,c): x=np.clip((r-a)/(c-a),0,1); return x*x*(3-2*x)
chi=cut(r,rho/3,rho/2)[...,None,None]
FF=[expi(np.where(chi>0,chi*b[mu],0))@F[mu] for mu in range(4)]; del b
print('T5: rho^2*max|plaq-1| of the smooth vortex field, r<1.1rho: %.2f (r<rho/3: %.2f, r>rho/2: %.2f)'%(maxpl(FF,r<1.1*rho)*rho**2,maxpl(FF,r<rho/3)*rho**2,maxpl(FF,(r>rho/2)&(r<1.1*rho))*rho**2))
a=np.where((r>=.9*rho)[...,None,None],dag(g),one)
V=[a@(FF[mu]/cfac(mu))@dag(sh(a,mu)) for mu in range(4)]; del FF
far=(r>=.9*rho)&(r<1.1*rho)&inner
print('V=F outside r<.9rho: max difference %.1e'%max(np.abs(V[mu]-F[mu])[far&sh(far,mu)].max() for mu in range(4)))
pp=(X0==R-1)&(X3==R-1); Pp=plaq(V,0,1)[pp]
print('plaquettes of V over p: rho^2*max distance from w: %.2f'%(nrm(Pp-w*one).max()*rho**2))
print('all plaquettes of V read with the twist over p: rho^2*max = %.2f'%(maxpl(V,r<1.1*rho,np.where(pp,1/w,1.0)[...,None,None])*rho**2))
