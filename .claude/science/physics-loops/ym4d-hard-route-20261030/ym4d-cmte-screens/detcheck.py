# Row 2207: independent per-k check of row 2064 eq (1) (d=4, unit charge) by a direct
# discretised determinant: F_q = (1/2) log det [[M_N, 2iE C],[-2iE C^T, M_D]] (ghost cancels
# the two y-components in d=4). Compare -F_q'' at E=0 with the closed-form integrand of (1)
# minus the total derivative d/dk[k Tr(x^2 (G_N+G_D))] (the shift-regulator term).
import numpy as np
def hess_direct(k,p,b,n):
    d=b/n
    xs=(np.arange(1,n)*d)-b/2               # D sites
    xl=(np.arange(n)+0.5)*d-b/2             # N links
    LD=(np.diag(2*np.ones(n-1))-np.diag(np.ones(n-2),1)-np.diag(np.ones(n-2),-1))/d**2
    Dl=np.zeros((n-1,n)); 
    for j in range(n-1): Dl[j,j]=-1/d; Dl[j,j+1]=1/d
    LN=Dl.T@Dl                              # Neumann link Laplacian
    MD=LD+np.diag(k*k+p*p+0*xs); MN=LN+np.eye(n)*(k*k+p*p)
    C=np.zeros((n,n-1))
    for j in range(n):
        for i in (j-1,j):
            if 0<=i<n-1: C[j,i]=0.5
    Z=np.zeros_like(C)
    M=np.block([[MN,Z],[Z.T,MD]]).astype(complex)
    M1=np.block([[np.diag(2*k*xl),2j*C],[-2j*C.T,np.diag(2*k*xs)]])
    M2=np.block([[np.diag(2*xl**2),Z],[Z.T,np.diag(2*xs**2)]]).astype(complex)
    G=np.linalg.inv(M)
    # weights: the discrete measure: each grid value carries d (so log det of M*d... constants drop)
    F2=0.5*(np.trace(G@M2)-np.trace(G@M1@G@M1))
    return -F2.real*d**0   # note: Tr over grid = sum; integral = sum*d; G_grid = G_cont/d -> Tr(GM'') ~ integral
def kern(K,b,t,v):
    u=np.minimum(t,v); w=np.maximum(t,v)
    GD=np.sinh(K*u)*np.sinh(K*(b-w))/(K*np.sinh(K*b)); GN=np.cosh(K*u)*np.cosh(K*(b-w))/(K*np.sinh(K*b))
    return GD,GN
def closed(k,p,b,m=1200):
    K=np.hypot(k,p); t=(np.arange(m)+0.5)*b/m; T,V=np.meshgrid(t,t,indexing='ij'); h=b/m
    GD,GN=kern(K,b,T,V)
    I=np.sum(4*GN*GD-k*k*(T-V)**2*(GD**2+GN**2))*h*h
    return I
def trx2(k,p,b,m=4000):
    K=np.hypot(k,p); t=(np.arange(m)+0.5)*b/m; x=t-b/2
    GD,GN=kern(K,b,t,t); return np.sum(x*x*(GD+GN))*b/m
for (k,p,b) in [(0.7,1.0,2.0),(1.5,0.5,3.0),(0.3,2.0,1.0),(2.5,1.0,2.0)]:
    dk=1e-4
    tot=(( (k+dk)*trx2(k+dk,p,b)-(k-dk)*trx2(k-dk,p,b))/(2*dk))
    for n in (100,200):
        print("k=%.1f p=%.1f b=%.1f n=%d  direct=%.5f   (1)-integrand - d/dk[k Tr x^2 G]=%.5f   [(1) alone %.5f]"%(k,p,b,n,hess_direct(k,p,b,n),closed(k,p,b)-tot,closed(k,p,b)))
