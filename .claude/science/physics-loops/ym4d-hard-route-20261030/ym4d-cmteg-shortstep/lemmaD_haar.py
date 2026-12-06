# Guide check of Lemma D (row 2235): Monte Carlo Haar integration of the U-channel integral at n = 3.
# I(g) = E[ prod_a chi(w_a tau_{a+1} lam_a^-1 tau_a^-1) chi(lam_a mu_{a+1} lam'_a^-1 mu_a^-1) chi(w_a tau'_{a+1} lam'_a^-1 tau'_a^-1) ]
# with w_a = 1 for a != n-1 and w_{n-1} = g. Claim: I(g) = 2^(-3n) chi(g)^2, chi = chi_{1/2} = 2 Re.
import numpy as np, sys, math
rng = np.random.default_rng(22350)
def haar(N):
    q = rng.normal(size=(N,4)); q /= np.linalg.norm(q, axis=1)[:,None]; return q
def mul(x, y):
    r = np.empty_like(x)
    r[:,0] = x[:,0]*y[:,0] - np.einsum('ij,ij->i', x[:,1:], y[:,1:])
    r[:,1:] = x[:,[0]]*y[:,1:] + y[:,[0]]*x[:,1:] + np.cross(x[:,1:], y[:,1:])
    return r
def inv(x):
    r = x.copy(); r[:,1:] *= -1; return r
def chi(x): return 2*x[:,0]
n = 3
def sample(g, N):
    tau = [haar(N) for _ in range(n)]; taup = [haar(N) for _ in range(n)]
    lam = [haar(N) for _ in range(n)]; lamp = [haar(N) for _ in range(n)]; mu = [haar(N) for _ in range(n)]
    G = np.tile(np.array(g), (N,1)); one = np.tile(np.array([1.0,0,0,0]), (N,1))
    prod = np.ones(N)
    for a in range(n):
        b = (a+1) % n; w = G if a == n-1 else one
        prod *= chi(mul(mul(mul(w, tau[b]), inv(lam[a])), inv(tau[a])))
        prod *= chi(mul(mul(mul(lam[a], mu[b]), inv(lamp[a])), inv(mu[a])))
        prod *= chi(mul(mul(mul(w, taup[b]), inv(lamp[a])), inv(taup[a])))
    return prod
chunks, N = int(sys.argv[1]), 500000
for phi in [0.0, math.pi/3, math.pi/2, 2.0]:
    g = [math.cos(phi), math.sin(phi), 0.0, 0.0]
    means = np.array([sample(g, N).mean() for _ in range(chunks)])
    exact = 2.0**(-3*n) * (2*math.cos(phi))**2
    print(f"phi={phi:.4f} MC={means.mean():.6f} +- {means.std(ddof=1)/math.sqrt(chunks):.6f} claim={exact:.6f}")
