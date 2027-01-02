# Adversarial guide for (F): largest |<dB,d(phi_i B)> - sum phi_ij |dB|^2| / |B|^2 over co-closed B on the cube.
import numpy as np, os
from scipy.fft import dctn, idctn
from scipy.sparse.linalg import LinearOperator, eigsh
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
def bump(t):
    s=(t-0.5)/0.25; out=np.zeros_like(s); m=np.abs(s)<1; out[m]=np.exp(1-1/(1-s[m]**2)); return out
def setup(R,centred):
    n=R+1; N=n+2
    x=np.arange(-1,n+1)/R; p1=bump(x)
    phi=p1[:,None,None,None]*p1[None,:,None,None]*p1[None,None,:,None]*p1[None,None,None,:]
    sh=lambda a,m:np.roll(a,-1,axis=m); bk=lambda a,m:np.roll(a,1,axis=m)
    M=lambda m,f:0.5*(f+sh(f,m))
    if centred:
        we=[M(a,phi) for a in range(4)]; wf={(a,b):M(a,M(b,phi)) for a in range(4) for b in range(a+1,4)}
    else:
        we=[phi]*4; wf={(a,b):phi for a in range(4) for b in range(a+1,4)}
    mask=[]
    for a in range(4):
        m=np.zeros([N]*4); sl=[slice(1,-1)]*4; sl[a]=slice(1,-2); m[tuple(sl)]=1; mask.append(m)
    k=np.arange(n); ev=4*np.sin(np.pi*k/(2*n))**2
    lam=ev[:,None,None,None]+ev[None,:,None,None]+ev[None,None,:,None]+ev[None,None,None,:]; lam[0,0,0,0]=1
    core=(slice(1,-1),)*4
    def proj(B):  # remove gradients inside the cube (Neumann vertex Laplacian)
        dv=sum(bk(B[a],a)-B[a] for a in range(4))[core]
        u=dctn(dv,norm='ortho')/lam; u[0,0,0,0]=0; u=idctn(u,norm='ortho')
        U=np.zeros([N]*4); U[core]=u
        return [mask[a]*(B[a]-(sh(U,a)-U)) for a in range(4)]
    def curl(B): return {(a,b):sh(B[b],a)-B[b]-sh(B[a],b)+B[a] for a in range(4) for b in range(a+1,4)}
    def curlT(F):
        B=[np.zeros([N]*4) for _ in range(4)]
        for (a,b),C in F.items():
            B[b]+=bk(C,a)-C; B[a]+=-bk(C,b)+C
        return B
    def E(B):
        X=curlT(curl([we[a]*B[a] for a in range(4)])); Y=curlT(curl(B)); Y=[we[a]*Y[a] for a in range(4)]
        F=curl(B); Z=curlT({k_:wf[k_]*F[k_] for k_ in F})
        return [0.5*(X[a]+Y[a])-Z[a] for a in range(4)]
    return N,mask,proj,E
for centred in (False,True):
    print("centred weights" if centred else "base-point weights")
    for R in (8,12,16,24):
        N,mask,proj,E=setup(R,centred); sz=4*N**4
        def mv(v):
            B=[mask[a]*v.reshape(4,N,N,N,N)[a] for a in range(4)]
            B=proj(B); return np.stack(proj([mask[a]*e for a,e in enumerate(E(B))])).ravel()
        w=eigsh(LinearOperator((sz,sz),matvec=mv,dtype=float),k=1,which='LM',tol=1e-2,maxiter=400,ncv=12,return_eigenvectors=False)
        print(f"  R={R:3d}  worst |error|/|B|^2 = {abs(w[0]):.5f}   times R: {abs(w[0])*R:.3f}   times R^2: {abs(w[0])*R*R:.3f}",flush=True)
