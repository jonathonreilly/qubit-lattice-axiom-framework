import numpy as np
rng=np.random.default_rng(5)
# (1) free control: sum over lambda_k<theta of 2 z^2 sin^2(pi k/m)/(m lambda_k) <= sqrt(z theta); eigenvalues against the matrix
worst=0
for _ in range(4000):
    m=int(rng.integers(2,400)); z=np.exp(-10**rng.uniform(-6,1)); th=10**rng.uniform(-5,0.7); k=np.arange(1,m)
    lam=(1-z)**2+2*z*(1-np.cos(np.pi*k/m)); s=(2*z*z*np.sin(np.pi*k/m)**2/(m*lam))[lam<th].sum(); worst=max(worst,s/np.sqrt(z*th))
m,z=37,0.93; Q=(1+z*z)*np.eye(m-1)-z*(np.eye(m-1,k=1)+np.eye(m-1,k=-1)); k=np.arange(1,m)
print("(1) free control: worst ratio %.4f (<=1); eigenvalue formula error %.1e; full sum vs z^2 (Q^-1)_11: %.1e"%(worst,np.abs(np.linalg.eigvalsh(Q)-np.sort((1-z)**2+2*z*(1-np.cos(np.pi*k/m)))).max(),
      abs((2*z*z*np.sin(np.pi*k/m)**2/(m*((1-z)**2+2*z*(1-np.cos(np.pi*k/m))))).sum()-z*z*np.linalg.inv(Q)[0,0])))
# (2) is the r^2 charge on exceptional boxes real? Gaussian arc, 1+1 dim, a fixed 5x7 well tuned to criticality in infinite volume.
def lap(R,Wd):
    n=R*Wd; A=np.zeros((n,n)); ix=lambda t,x:t*Wd+x
    for t in range(R):
        for x in range(Wd):
            i=ix(t,x); A[i,i]=4
            for tt,xx in ((t+1,x),(t,x+1)):
                if tt<R and xx<Wd: A[i,ix(tt,xx)]-=1; A[ix(tt,xx),i]-=1
    return A,ix
def well(R,Wd,ix):
    w=np.zeros(R*Wd)
    for t in range(5):
        for dx in range(-3,4): w[ix(t,Wd//2+dx)]=1
    return w
A,ix=lap(44,89); w=well(44,89,ix)
sup=np.where(w>0)[0]; e=np.linalg.eigvalsh(np.linalg.inv(A)[np.ix_(sup,sup)]).max(); s=1/e      # critical strength (Birman-Schwinger)
print("(2) critical strength in the large box %.5f"%s)
for r in (6,10,16,24,32,40):
    B,jx=lap(r,2*r-1); ww=well(r,2*r-1,jx); M=B-np.diag(0.999999*s*ww)+np.eye(len(ww))/r**2
    c=(2*r-1)//2; v=np.zeros(len(ww)); v[[jx(0,c+d) for d in range(-3,4)]]=1; Y=v@np.linalg.solve(M,v)/7
    print("   r=%-3d Y_z/M^2=%8.3f   Y_z/(M^2 r^2)=%.4f"%(r,Y,Y/r**2))
