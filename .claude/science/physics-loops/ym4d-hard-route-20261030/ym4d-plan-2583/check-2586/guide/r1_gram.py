# Guide for (R1): B(x,y) [ sum_{|a|>=1} d^a f(x) d^a f(y)/(a! beta^|a|) - (f(x)-f(y))^2 ] is a Gram kernel, B=exp(-beta|x-y|^2/2).
# One link (S^3) with quadratic f, and an ordered product of two links with f one coordinate of the product.
import numpy as np, os
assert os.environ.get("OPENBLAS_NUM_THREADS")=="1"
rng=np.random.default_rng(4); worst=1; control={}
def pts(n): x=rng.standard_normal((n,4)); return x/np.linalg.norm(x,axis=1)[:,None]
for beta in (0.3,1.,4.,20.):
    for _ in range(20):
        x=pts(120); M=rng.standard_normal((4,4)); M=(M+M.T)/2; b=rng.standard_normal(4)
        f=np.einsum('ni,ij,nj->n',x,M,x)+x@b; g=2*x@M+b; h2=4*(M*M).sum()
        B=np.exp(-beta*((x[:,None]-x[None])**2).sum(-1)/2)
        K=B*(g@g.T/beta+0.5*h2/beta**2-(f[:,None]-f[None])**2); w=np.linalg.eigvalsh(K); worst=min(worst,w[0]/w[-1])
        # two links, f = a.(x y): bilinear f = x^T N y
        y=pts(120); N=np.zeros((4,4)); a=pts(1)[0]
        L=lambda q: np.array([[q[0],-q[1],-q[2],-q[3]],[q[1],q[0],-q[3],q[2]],[q[2],q[3],q[0],-q[1]],[q[3],-q[2],q[1],q[0]]])
        N=np.stack([a@L(e) for e in np.eye(4)]); f=np.einsum('ni,ij,nj->n',x,N,y); gx=y@N.T; gy=x@N
        B2=B*np.exp(-beta*((y[:,None]-y[None])**2).sum(-1)/2)
        K=B2*((gx@gx.T+gy@gy.T)/beta+(N*N).sum()/beta**2-(f[:,None]-f[None])**2); w=np.linalg.eigvalsh(K); worst=min(worst,w[0]/w[-1])
        K0=B2*((gx@gx.T+gy@gy.T)/beta-(f[:,None]-f[None])**2); w0=np.linalg.eigvalsh(K0); control[beta]=min(control.get(beta,1),w0[0]/w0[-1])
print("smallest eigenvalue / largest over 160 kernels:",worst)
print("control, second-order term dropped: worst smallest/largest by beta =",{b:round(float(v),4) for b,v in control.items()}," (a negative value shows that the test detects the missing term)")
