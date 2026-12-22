import sys, numpy as np, time
beta=float(sys.argv[1]); nb=int(sys.argv[2]); t0=time.time()
# one bond: a = beta^{-1/2}(d + beta sin/2) on L2(dphi); basis = lowest nb eigenfunctions of a^*a, in the real cos/sin basis
M=int(12+7*np.sqrt(beta)); n=np.arange(-M,M+1); N=len(n)
S=np.diag(np.ones(N-1),-1).astype(complex); cos=(S+S.conj().T)/2; sin=(S-S.conj().T)/2j
R=np.zeros((N,N),complex); R[M,0]=1
for q in range(1,M+1): R[M+q,2*q-1]=R[M-q,2*q-1]=1/np.sqrt(2); R[M+q,2*q]=-1j/np.sqrt(2); R[M-q,2*q]=1j/np.sqrt(2)
re=lambda T:(lambda Z:(Z.real if abs(Z.imag).max()<1e-12 else 1/0))(R.conj().T@T@R)
cos=re(cos); a=re((1j*np.diag(n)+beta/2*sin)/np.sqrt(beta)); ev,F=np.linalg.eigh(a.T@a); F=F[:,:nb]
C=F.T@cos@F; A=F.T@a@F
e=ev[:nb]; At=A.T
ap=lambda T,x,ax: np.moveaxis(np.tensordot(T,x,axes=(1,ax)),0,ax)
sh=(nb,)*4; E=np.zeros(sh)
for j in range(4): E=E+2*e.reshape([-1 if i==j else 1 for i in range(4)])
def H(x):
    y=E*x; Ax=[ap(A,x,j) for j in range(4)]
    for j in range(3): y=y-ap(At,Ax[j+1],j)-ap(At,Ax[j],j+1)
    return y
def L(w,rows):                        # rows subset of 1,2,3 ; w[r]
    cs={}
    out={}
    for r in rows: out[r]=H(w[r])+ap(C,w[r],r-1)+ap(C,w[r],r)
    for r in rows:
        if r+1 in rows: out[r]=out[r]-ap(C,w[r+1],r); out[r+1]=out[r+1]-ap(C,w[r],r)
    return out
dot=lambda u,v: sum(float(np.vdot(u[r],v[r])) for r in u)
cnt=[0]
def solve(g,rows,tol=1e-8):
    x={r:np.zeros(sh) for r in rows}; r_={r:g[r].copy() if r in g else np.zeros(sh) for r in rows}
    pre=lambda u:{r:u[r]/(E+1.5) for r in rows}
    z=pre(r_); p=z; rz=dot(r_,z); g0=np.sqrt(dot(r_,r_))
    for it in range(400):
        q=L(p,rows); cnt[0]+=1; al=rz/dot(p,q); x={r:x[r]+al*p[r] for r in rows}; r_={r:r_[r]-al*q[r] for r in rows}
        if np.sqrt(dot(r_,r_))<tol*g0: break
        z=pre(r_); rn=dot(r_,z); p={r:z[r]+rn/rz*p[r] for r in rows}; rz=rn
    return x
# s = norm of S11^{-1/2} S13 S33^{-1/2};  T = S11^{-1} S13 S33^{-1} S31 has top eigenvalue s^2.  Power iteration in the S11 inner product.
rng=np.random.default_rng(1); x=ap(np.ones((nb,nb)),rng.normal(size=sh),0)*0+rng.normal(size=sh)*np.exp(-E/2)
s2=0
for it in range(250):
    y2=solve({2:ap(C,x,1)},[2])[2]; f3=ap(C,y2,2)                       # f3 = -S31 x up to sign: L32 L22^{-1} L21 x
    y=solve({3:f3},[2,3]); y3=y[3]
    y2=solve({2:ap(C,y3,2)},[2])[2]; f1=ap(C,y2,1)
    z=solve({1:f1},[1,2])[1]
    new=float(np.vdot(x,z)/np.vdot(x,x)); x=z/np.linalg.norm(z)
    if abs(new-s2)<1e-7*new: break
    s2=new
s=np.sqrt(new)
# where does the worst field sit?  distribution of cos(phi_j) on row-1 component
print('beta %.0f basis %d  s=%.5f  worst ratio K=%.4f  mean cos on bonds 0..3 in the worst field: %s  its %d matvec %d  %.0fs'%(beta,nb,s,1/(1-s),' '.join('%.3f'%np.vdot(x,ap(C,x,j)) for j in range(4)),it+1,cnt[0],time.time()-t0))
