import numpy as np
rng = np.random.default_rng(1)
best=None
for trial in range(20000):
    k = rng.integers(2, 7)
    r = np.concatenate([[1.0], rng.uniform(0, 1, k-1)**rng.uniform(0.2, 3)])
    w = int(rng.integers(1, 4)); g0 = int(rng.integers(2, 5)); j = int(rng.integers(0, 6)); h0 = int(rng.integers(1, 4))
    hp = int(rng.integers(1, 6)); g = g0 + j
    n = 4*w + 2*g + h0 + hp; gp = n - 2*w - g
    BW = (rng.normal(size=(k,k)) + 1j*rng.normal(size=(k,k))) * np.exp(rng.normal(size=(k,1))*2)
    T = lambda e: np.diag(r**e)
    Z = np.sum(r**n); S = Z - 1; theta = S/Z
    M = np.trace(BW @ T(n-w))/Z
    B = BW - M*T(w)
    Fg = np.real(np.trace(B.conj().T @ T(g) @ B @ T(gp)))/Z
    R0 = np.real(np.trace(B.conj().T @ T(g0) @ B @ T(n-2*w-g0)))/Z
    Q = B.conj().T @ T(g) @ B
    F4 = np.real(np.trace(Q @ T(h0) @ Q @ T(hp)))/Z
    rho = np.max(r[1:])
    x = B[0,0]; A = sum(r[kk]**g*abs(B[kk,0])**2 for kk in range(1,k))
    q = np.real(np.diag(Q)); L = sum(r[i]**gp*q[i] for i in range(1,k))
    rhs = rho**j*R0 + (1+S)*np.sqrt(theta*F4)
    ratio = Fg/rhs
    if best is None or ratio>best[0]:
        best=(ratio, dict(k=k,r=r,w=w,g0=g0,j=j,h0=h0,hp=hp,n=n,Z=Z,Fg=Fg,R0=R0,F4=F4,rho=rho,x2=abs(x)**2,A=A,L=L,
              Abound=rho**j*R0*Z, Lbound=np.sqrt(S*Z*F4), xbound=S*L, sumcheck=abs(x)**2+A+L-Fg*Z))
print(best)
