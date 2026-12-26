# Row 2207: end-to-end numerical check (GUIDE) of row 2060 eq (1).
# Full Wilson temporal plaquettes on an n_s x n_y periodic spatial lattice, two time slices,
# symmetric spatial chart B^{1/2} exp(u) B^{1/2}, moving Coulomb slice (r=1) via polar isometry,
# optional line-mean rotation. Extract the coefficient of eps*z*u by a third mixed central difference.
import numpy as np, itertools
from scipy.linalg import expm, sqrtm, null_space
rng=np.random.default_rng(7)
s1=np.array([[0,1],[1,0]],complex); s2=np.array([[0,-1j],[1j,0]]); s3=np.array([[1,0],[0,-1]],complex)
E=[-1j*s1,-1j*s2,-1j*s3]
def mat(v): return v[0]*E[0]+v[1]*E[1]+v[2]*E[2]
def ip(v,w): return float(np.dot(v,w))           # Wilson metric, orthonormal basis
Jm=np.zeros((3,3)); Jm[2,1]=2; Jm[1,2]=-2          # ad e1: e2->2e3, e3->-2e2
ns,ny=3,4; N=ns*ny
idx=lambda a,b:(a%ns)*ny+(b%ny)
def grad(eps_b,r):
    # map zero-mean xi (3N, restricted later) -> links (2 dirs x N x 3)
    R=expm(r*eps_b*Jm/2); Ri=expm(-r*eps_b*Jm/2)
    G=np.zeros((2*N*3,N*3))
    for a in range(ns):
        for b in range(ny):
            x=idx(a,b)
            xs=idx(a+1,b); xy=idx(a,b+1)
            G[(0*N+x)*3:(0*N+x)*3+3, xs*3:xs*3+3]+=R
            G[(0*N+x)*3:(0*N+x)*3+3, x*3:x*3+3]-=Ri
            G[(1*N+x)*3:(1*N+x)*3+3, xy*3:xy*3+3]+=np.eye(3)
            G[(1*N+x)*3:(1*N+x)*3+3, x*3:x*3+3]-=np.eye(3)
    # restrict to zero-mean xi
    M=np.kron(np.ones((N,1)),np.eye(3)); Z=null_space(M.T)
    return G@Z
def proj_perp(G):
    Q,_=np.linalg.qr(G); return np.eye(G.shape[0])-Q@Q.T
P0=proj_perp(grad(0.0,0))
B0=null_space(np.eye(P0.shape[0])-P0)             # orthonormal basis of flat transverse space
def iso(eps_b,r):
    if r==0: return np.eye(P0.shape[0])
    Pe=proj_perp(grad(eps_b,r))
    A=Pe@P0; M=P0@Pe@P0
    # (P0 Pe P0)^{-1/2} on range P0
    Mr=B0.T@M@B0; Mi=B0@np.real(sqrtm(np.linalg.inv(Mr)))@B0.T
    return A@Mi
def linemean_rot(u,eps_b,on):
    if not on: return u
    u=u.copy().reshape(2,ns,ny,3)
    h=u[0].mean(axis=0)                           # mean of u_s along each s line
    Rh=h@expm(eps_b*Jm/2).T
    u[0]+= (Rh-h)[None,:,:]
    return u.reshape(-1)
def sym_link(bval,uv):
    Bh=expm(bval*mat([1,0,0])/2); return Bh@expm(mat(uv))@Bh
bt=[0.37,0.37+0.11]   # b_t at slice t=0 and t=1; D=0.11
D=bt[1]-bt[0]; bbar=(bt[0]+bt[1])/2
uf=[B0@rng.normal(size=B0.shape[1]) for _ in range(2)]
z=rng.normal(size=(N,3)); z-=z.mean(axis=0)
def action(eps,a,c,r,rot):
    S=0.0
    U=[]
    for t in range(2):
        u=c*uf[t]; u=linemean_rot(u,eps*bt[t],rot); u=iso(eps*bt[t],r)@u
        U.append(u.reshape(2,N,3))
    for x in range(N):
        a0,b0=divmod(x,ny)
        Vx=expm(mat(a*z[x]))
        for i,nb in ((0,idx(a0+1,b0)),(1,idx(a0,b0+1))):
            bb=[eps*bt[0],eps*bt[1]] if i==0 else [0,0]
            Up=sym_link(bb[1],U[1][i,x]); Um=sym_link(bb[0],U[0][i,x])
            Vn=expm(mat(a*z[nb]))
            P=Vx@Up@np.linalg.inv(Vn)@np.linalg.inv(Um)
            S+=1-np.real(np.trace(P))/2
    return S
def mixed(r,rot,h=2e-3):
    tot=0
    for s in itertools.product([1,-1],repeat=3):
        tot+=s[0]*s[1]*s[2]*action(s[0]*h,s[1]*h,s[2]*h,r,rot)
    return tot/(8*h**3)
def formula(r):
    tot=0
    for x in range(N):
        a0,b0=divmod(x,ny); xs=idx(a0+1,b0)
        zb=(z[x]+z[xs])/2
        up=uf[1].reshape(2,N,3)[0,x]; um=uf[0].reshape(2,N,3)[0,x]
        Jz=Jm@zb
        tot+=(1+r)*D*ip(Jz,(up+um)/2)+(r-1)*bbar*ip(Jz,up-um)
    return tot
for r in (0,1):
    for rot in (False,True):
        print("r=%d rot=%s  numeric=%.6f  eq(1)=%.6f"%(r,rot,mixed(r,rot),formula(r)))
