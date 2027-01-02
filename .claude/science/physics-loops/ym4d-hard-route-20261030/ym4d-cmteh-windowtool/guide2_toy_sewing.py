# GUIDE-2 (not a proof step). Two cells share a fine packet X and a coarse packet Y (one colour).
# Physical law N(0,C); product reference rho = N(0,sx2) x N(0,sy2); share 1/2 each: f = (q/rho)^{1/2}.
# Relative last-shell residual r = ||f - E_rho[f|Y]||_{L16(rho)} / ||f||_{L16(rho)}.
import numpy as np
V = {1: 0.5, 2: 1.369312, 4: 3.261484, 8: 7.167860}       # from guide1 (d=4)
bK = 11*2/(3*16*np.pi**2)                                # SU(2) one-loop coefficient
def gam(k, gR2=0.5):                                     # g_{R-k}^2 / g_R^2 on the one-loop trajectory
    return 1.0/(1.0 - gR2*2*bK*k*np.log(2))
def resid(C, sx2, sy2, n=1601):
    Q = np.linalg.inv(C); D = np.diag([1/sx2, 1/sy2])
    M = 0.5*(Q - D)                                      # f = exp(-1/2 z^T M z)
    P16 = 16*M + D                                       # precision of rho f^16
    if np.min(np.linalg.eigvalsh(P16)) <= 0:
        return np.inf, np.inf
    # conditional mean over X under rho_X: integrate exp(-1/2(M_xx+1/sx2)X^2 - M_xy X Y) -> Gaussian in Y
    a = M[0,0] + 1/sx2
    if a <= 0:
        return np.inf, np.inf
    fbar = lambda y: np.sqrt(1/(sx2*a))*np.exp(0.5*(M[0,1]*y)**2/a - 0.5*M[1,1]*y**2)
    # grid scaled to the rho f^16 Gaussian
    w = np.sqrt(np.diag(np.linalg.inv(P16)))
    x = np.linspace(-14*w[0], 14*w[0], n); y = np.linspace(-14*w[1], 14*w[1], n)
    X, Y = np.meshgrid(x, y, indexing='ij')
    rho = np.exp(-0.5*X**2/sx2 - 0.5*Y**2/sy2)/(2*np.pi*np.sqrt(sx2*sy2))
    f = np.exp(-0.5*(M[0,0]*X**2 + 2*M[0,1]*X*Y + M[1,1]*Y**2))
    dA = (x[1]-x[0])*(y[1]-y[0])
    num = np.sum(rho*np.abs(f - fbar(Y))**16)*dA
    den = np.sum(rho*f**16)*dA
    return (num/den)**(1/16), den**(1/16)
print("l  kappa    ref                 r=||D||/||f||   ||f||_16 (unnormalised)")
for k, l in enumerate((1, 2, 4)):
    c = V[2*l]/4; C = np.array([[V[l], c], [c, V[2*l]]])
    kap = c/np.sqrt(V[l]*V[2*l])
    refs = {"(i) wide x100": (100*V[l], 100*V[2*l]),
            "(ii) run-coupl": (0.5*gam(k), 0.5*gam(k+1)),
            "(iii) marginals": (V[l], V[2*l])}
    for name, (sx2, sy2) in refs.items():
        r, b = resid(C, sx2, sy2)
        print(f"{l}  {kap:.4f}   {name:18s}  {r:.4f}          {b:.4g}")
