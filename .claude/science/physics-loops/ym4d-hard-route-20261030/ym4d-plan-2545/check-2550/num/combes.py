# Second look at the range of the paid band, by a different mechanism than the partition in (K9):
# the shifted one-form resolvent (W+theta)^{-1} between two first-layer links, theta = 449/r^2, Gaussian arc in 1+1 dimensions.
# Weighted-norm argument (mine): with 14 partners, exp(eta*dist) conjugation costs 14(cosh eta - 1) <= theta/2, so decay rate
# eta(theta) = arccosh(1+theta/28), i.e. about sqrt(449/14)/r = 5.7/r, using only W >= 0.
import numpy as np
N,m=160,20; k=m-1; n=N*k
def K(mass):
    A=np.zeros((n,n))
    for t in range(k):
        for x in range(N):
            i=t*N+x; A[i,i]=4+mass
            for j in ([(t+1)*N+x] if t+1<k else [])+[t*N+(x+1)%N]: A[i,j]-=1; A[j,i]-=1
    return A
W=K(0.0); rng=np.random.default_rng(1); V=np.zeros(n); V[rng.choice(n,size=n//30,replace=False)]=1.0
s=1.0
while np.linalg.eigvalsh(W-np.diag(s*V))[0]<1e-6: s*=0.8
W=W-np.diag(s*V); lam=np.linalg.eigvalsh(W)[0]
print("lowest eigenvalue of W %.2e, frozen correction strength %.3f"%(lam,s))
for r in (22,40,60):
    th=449/r**2; G=np.linalg.inv(W+th*np.eye(n)); eta=np.arccosh(1+th/28)
    row=np.abs(G[N//2,:N]); d=np.abs(np.arange(N)-N//2); ok=(row<=2/th*np.exp(-eta*d)*(1+1e-9)).all()
    print("  r=%d theta=%.4f eta*r=%.3f: bound (2/theta)exp(-eta d) holds: %s ; |G| at d=r: %.2e, bound %.2e"%(r,th,eta*r,ok,row[N//2+r],2/th*np.exp(-eta*r)))
