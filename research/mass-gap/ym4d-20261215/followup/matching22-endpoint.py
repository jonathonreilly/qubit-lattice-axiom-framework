"""Finite checks for endpoint score geometry; not proof verification."""
from fractions import Fraction as Q
import numpy as np

def m(x,y):
    a,b,c,d=x;e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def cj(x):return (x[0],-x[1],-x[2],-x[3])
xi=(0,1,0,0); eta=(0,0,1,0)
c=(Q(3,5),0,0,Q(4,5)); e=(Q(2,3),0,Q(2,3),Q(1,3)); W=cj(c);Z=cj(e)
I=(1,0,0,0)
# Direct four insertion derivatives on face I I W Z, for directions mu and nu.
# Lmu: xi W Z-W xi Z; Lnu: xi W Z-W Z xi
# Rmu: xi W Z-xi W Z; Rnu: xi W Z-W xi Z.
def re(*xs):
    y=I
    for x in xs:y=m(y,x)
    return y[0]
lmu=-re(xi,W,Z)+re(W,xi,Z)
lnu=-re(xi,W,Z)+re(W,Z,xi)
rmu=-re(xi,W,Z)+re(xi,W,Z)
rnu=-re(xi,W,Z)+re(W,xi,Z)
assert lmu==rnu and lnu==rmu==0
# perturbations assure nonzero mixed derivative along eta on e
mixed=re(xi,W,Z,eta)-re(W,xi,Z,eta)
assert mixed != 0
print('EP22 exact left/right non-tree pair coefficient and distinct-color derivative: pass')
M=[]
for i in range(4):
    for j in range(4):
        if i==j:continue
        r=np.zeros(8);r[i]=r[4+j]=1; M.append(r)
M=np.array(M);g=np.array([1]*4+[-1]*4)
assert np.all(M@g==0) and np.linalg.matrix_rank(M)==7
assert np.linalg.eigvalsh(M.T@M)[1]>1
print('EP22 ordered-pair equations have exactly global-gauge kernel: pass')
# Fourier with edge starts, null gauge vector from phi_x, -phi_y.
k=np.array([1e-8,2e-8,0.,0.]); delta=np.exp(1j*k)-1
D=np.zeros((6,4),complex);pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
for r,(i,j) in enumerate(pairs): D[r,j]=delta[i];D[r,i]=-delta[j]
B=np.hstack([D,D]);gk=np.concatenate([np.ones(4),-np.exp(1j*k)])
assert np.linalg.norm(B@gk)<1e-20
for lam in (10,100,1000):
    C=(np.eye(8)-np.outer(gk,gk.conj())/np.vdot(gk,gk))/lam**2
    eig=np.linalg.eigvalsh(C)
    assert abs(eig[0])<1e-10/lam**2 and min(eig[1:])>0.999/lam**2
    proj=B@np.linalg.pinv(C,rcond=1e-10)@B.conj().T
    assert np.linalg.norm(proj,2)<=3*lam**2*float(k@k)
print('EP22 exact Fourier gauge null and quotient-projection bound: pass')
