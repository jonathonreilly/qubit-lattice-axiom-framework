# independent check of X (tw2x.c): same program as tw2loop.py, but the action of one plaquette is 1-cos|F| + (1-zeta)|F|^4/24 with F = Y1+Y2+Y3+Y4 at leading order.  c_1(zeta) = c_1(1) + (zeta-1) X.
import sys,time,itertools,numpy as np
import tw2loop as t2
d=np.eye(3); add=np.zeros((12,)*4)
for i,j,k,l in itertools.product(range(4),repeat=4): add[3*i:3*i+3,3*j:3*j+3,3*k:3*k+3,3*l:3*l+3]+=np.einsum('ab,cd->abcd',d,d)/24
h4W=t2.h4.copy(); h4add=t2.sym(add)
def run(N,S,zetas):
    out=[]
    for z in zetas:
        t2.h4=h4W+(1-z)*h4add; b=t2.Box(N,S); c0,c1=b.coef((N-1)//2); out.append(c1*b.V**2)
    return out
for N,S in ((3,1),(5,1),(3,2)):
    t=time.time(); a=run(N,S,(1.,0.,-5.)); print("%d x %d^3: c1(1) = %.8f  c1(0) = %.8f  c1(-5) = %.8f   X = %.8f (from 0), %.8f (from -5)   (%.0f s)"%(N,S,a[0],a[1],a[2],a[0]-a[1],(a[0]-a[2])/6,time.time()-t),flush=True)
