# GUIDE: numerical checks of the lemmas used in Theorems A and B
import numpy as np
from scipy.special import ive
rng=np.random.default_rng(1)
# Lemma 3: ratios (1-k)/min(1,(nu^2-1)/beta) and |k'|/(1-k), k = I_nu(b beta)/I_1(b beta)
print("Lemma 3")
for beta in (5.,50.,1e3,1e5):
    nu=np.unique(np.round(np.logspace(np.log10(2),np.log10(20*np.sqrt(beta)+20),200)).astype(int)).astype(float)
    k=ive(nu,beta)/ive(1,beta)
    # x I_nu'/I_nu = nu + x I_{nu+1}/I_nu ; k' = k*(x I_nu'/I_nu - x I_1'/I_1)
    g=(nu+beta*ive(nu+1,beta)/ive(nu,beta))-(1+beta*ive(2,beta)/ive(1,beta)); kp=k*g
    r1=(1-k)/np.minimum(1,(nu**2-1)/beta); r2=np.abs(kp)/(1-k); r3=k*(nu**2-1)/beta
    print("beta %8g  min (a) %.3f  max (b) %.3f  max (c) %.3f"%(beta,np.nanmin(r1),np.nanmax(r2),np.nanmax(r3)))
# (5.1): 1-tr(UVU^-1V^-1)/2 = 2|u x v|^2
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def su2():
    q=rng.normal(size=4); q/=np.linalg.norm(q); return q[0]*np.eye(2)+1j*sum(q[i+1]*s[i] for i in range(3)),q[1:]
e=0
for _ in range(1000):
    U,u=su2();V,v=su2(); e=max(e,abs(1-np.trace(U@V@U.conj().T@V.conj().T).real/2-2*np.sum(np.cross(u,v)**2)))
print("(5.1) max error",e)
# Jacobian of x = c(x)n + eta : compare with |c|^2(1-s2^2/s1^2)(1-s3^2/s1^2) by a Gaussian integral of a test function
n=2000000
x=rng.normal(size=(n,3,3)); sv=np.linalg.svd(x,compute_uv=False)
lhs=np.mean(np.exp(-sv[:,0]))      # E over 9-dim Gaussian
# rhs: (1/2) int dc dn deta J (2pi)^{-9/2} exp(-|x|^2/2) f, sample c in R^3, eta in R^4 Gaussian, n uniform
c=np.linalg.norm(rng.normal(size=(n,3)),axis=1); eta=rng.normal(size=(n,2,2)); t=np.linalg.svd(eta,compute_uv=False)
J=c**2*(1-(t[:,0]/c)**2)*(1-(t[:,1]/c)**2); ok=t[:,0]<c
rhs=.5*4*np.pi*(2*np.pi)**(-1.)*np.mean(np.where(ok,J*np.exp(-c),0))
print("Jacobian check: ",lhs,rhs)
# virial / W formula
x=rng.normal(size=(5,3,3)); sv=np.linalg.svd(x,compute_uv=False)**2
W=.5*(np.sum(np.cross(x[:,0],x[:,1])**2,1)+np.sum(np.cross(x[:,0],x[:,2])**2,1)+np.sum(np.cross(x[:,1],x[:,2])**2,1))
print("W by singular values error",np.max(abs(W-.5*(sv[:,0]*sv[:,1]+sv[:,0]*sv[:,2]+sv[:,1]*sv[:,2]))))
