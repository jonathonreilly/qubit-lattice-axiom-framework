# GUIDE-2b (not a proof step): same toy, relative residual in L^p(rho) for p = 2, 4, 16, and the smallest
# common widening factor lam (rho widths = lam * marginal widths) for which f is in L^16(rho).
import numpy as np
V = {1: 0.5, 2: 1.369312, 4: 3.261484, 8: 7.167860}
bK = 11*2/(3*16*np.pi**2)
gam = lambda k, gR2=0.5: 1.0/(1.0 - gR2*2*bK*k*np.log(2))
def resid(C, sx2, sy2, p, n=1601):
    Q = np.linalg.inv(C); D = np.diag([1/sx2, 1/sy2]); M = 0.5*(Q - D)
    P = p*M + D
    if np.min(np.linalg.eigvalsh(P)) <= 0: return np.inf
    a = M[0,0] + 1/sx2
    fbar = lambda y: np.sqrt(1/(sx2*a))*np.exp(0.5*(M[0,1]*y)**2/a - 0.5*M[1,1]*y**2)
    w = np.sqrt(np.diag(np.linalg.inv(P)))
    x = np.linspace(-14*w[0], 14*w[0], n); y = np.linspace(-14*w[1], 14*w[1], n)
    X, Y = np.meshgrid(x, y, indexing='ij')
    rho = np.exp(-0.5*X**2/sx2 - 0.5*Y**2/sy2)
    f = np.exp(-0.5*(M[0,0]*X**2 + 2*M[0,1]*X*Y + M[1,1]*Y**2))
    return (np.sum(rho*np.abs(f - fbar(Y))**p)/np.sum(rho*f**p))**(1/p)
for k, l in enumerate((1, 2, 4)):
    c = V[2*l]/4; C = np.array([[V[l], c], [c, V[2*l]]]); kap = c/np.sqrt(V[l]*V[2*l])
    refs = {"(i) wide x100": (100*V[l], 100*V[2*l]), "(ii) run-coupl": (0.5*gam(k), 0.5*gam(k+1)),
            "(iii) marginals": (V[l], V[2*l])}
    for name, (sx2, sy2) in refs.items():
        print(f"l={l} kappa={kap:.4f} {name:16s} r_2={resid(C,sx2,sy2,2):.4f} r_4={resid(C,sx2,sy2,4):.4f} r_16={resid(C,sx2,sy2,16):.4f}")
    lam = 1.0
    while resid(C, lam*V[l], lam*V[2*l], 16) == np.inf: lam *= 1.01
    print(f"   smallest widening of the marginal reference with f in L^16: lam ~ {lam:.3f}; r_16 there = "
          f"{resid(C, 1.02*lam*V[l], 1.02*lam*V[2*l], 16):.4f}")
