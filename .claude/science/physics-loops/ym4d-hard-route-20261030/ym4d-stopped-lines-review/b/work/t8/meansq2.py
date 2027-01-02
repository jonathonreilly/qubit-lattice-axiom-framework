# Two coupled angles: s = Tr P^2 - 1  against  R = sum_i int int nu(dx) nu(dy) |F_i(x,y)|^2 = (1+s) E|W|^2,
# F_i = grad_y phi_i the field of least mean square with  int nu <df,F_i> = d/dx_i int nu p f  for all f.  Exact on the grid (odd N, spectral derivative).
# Kernels are kept only if s > 1e-3 and the divergence equation is solved to relative accuracy 1e-8.
import numpy as np
N=13; th=2*np.pi*np.arange(N)/N
d=np.array([[0 if i==j else 0.5*(-1.0)**(i-j)/np.sin((th[i]-th[j])/2) for j in range(N)] for i in range(N)])
I=np.eye(N); D=[np.kron(d,I),np.kron(I,d)]
X1,X2=np.meshgrid(th,th,indexing="ij"); x1,x2=X1.ravel(),X2.ravel(); M=N*N
rng=np.random.default_rng(3); best=[]; skipped=0
while len(best)<60:
    k1,k2=rng.uniform(1,5,2); a=rng.normal(0,0.35,6)
    V=a[0]*np.cos(x1)+a[1]*np.cos(x2)+a[2]*np.cos(x1-x2+0.4)+a[3]*np.sin(x1+2*x2)+a[4]*np.sin(2*x1)+a[5]*np.cos(2*x2-x1)
    K=np.exp(k1*np.cos(x1[:,None]-x1[None,:])+k2*np.cos(x2[:,None]-x2[None,:])+V[:,None]+V[None,:])
    lam,U=np.linalg.eigh(K); om=np.abs(U[:,-1]); r=lam/lam[-1]; s=(r[:-1]**2).sum(); nu=om**2; p=K/(lam[-1]*np.outer(om,om))
    A=sum(Dk.T@(nu[:,None]*Dk) for Dk in D); R=0; ok=s>1e-3 and abs(((p**2)*np.outer(nu,nu)).sum()-1-s)<1e-9
    for Dk in D:
        g=(Dk@p)*nu[None,:]; phi=np.linalg.lstsq(A,g.T,rcond=None)[0].T
        ok=ok and np.abs(phi@A-g).max()<1e-8*np.abs(g).max()
        for Dl in D: F=phi@Dl.T; R+=((F**2)*nu[None,:]*nu[:,None]).sum()
    if not ok: skipped+=1; continue
    best.append(R/s)
print("two coupled angles: 60 kernels kept, %d skipped as inaccurate; R/s min %.6f, median %.3f, max %.3f; violations of s<=R: %d"%(skipped,min(best),np.median(best),max(best),sum(b<1-1e-7 for b in best)))
