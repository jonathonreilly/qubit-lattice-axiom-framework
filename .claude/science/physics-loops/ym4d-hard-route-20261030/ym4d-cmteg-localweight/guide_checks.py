# Numerical GUIDE only (floating point). Nothing here is a proof step.
import numpy as np, math
rng = np.random.default_rng(2237)

# --- 1. three-point inequality and the tail-weight sandwich on random measures on [0,1]
worst3 = 0.0; worst_tail = 0.0; worst_up = 0.0
for trial in range(2000):
    n = rng.integers(1, 8)
    lam = rng.random(n); w = rng.random(n) * 10**rng.uniform(-6, 0, n)
    C = lambda k: float(np.sum(w * lam**k))
    u, s, T = sorted(rng.integers(0, 60, 3))
    if u < T and C(u) > 0 and C(T) > 0:
        al = (s-u)/(T-u)
        worst3 = max(worst3, C(s) / (C(u)**(1-al) * C(T)**al))
    # Markov: mu([x,1]) <= x^{-k} C(k)
    k = int(rng.integers(1, 60)); x = rng.random()
    if x > 0:
        worst_tail = max(worst_tail, float(np.sum(w[lam >= x])) / (x**(-k) * C(k) + 1e-300))
print("max C(s)/(C(u)^(1-al) C(T)^al)   (must be <= 1):", worst3)
print("max mu([x,1]) / (x^-k C(k))        (must be <= 1):", worst_tail)

# sufficiency direction: F(E) <= C0*min(1, exp(-(m-E)T)) for E<m  =>  C <= (C0*(1+m*T)) e^{-mT}
for trial in range(2000):
    a = 10**rng.uniform(-3, -1); m = rng.uniform(0.5, 3); T = rng.uniform(1, 12); k = int(T/a); T = a*k
    C0 = 1.0
    # build a measure saturating the tail bound on a grid of energies
    E = np.linspace(0, 6*m, 4000)
    F = C0*np.minimum(1.0, np.exp(-(m-E)*T))           # allowed distribution function
    wts = np.diff(np.concatenate([[0.0], F]))
    lam = np.exp(-a*E)
    Ck = float(np.sum(wts*lam**k))
    worst_up = max(worst_up, Ck/((C0*(1+m*T))*math.exp(-m*T)))
print("max C(k)/((1+mT) C0 e^{-mT})       (must be <= 1):", worst_up)

# --- 2. the calibrated slope
b = 11/(3*math.pi**2)
print("b=%.6f  2b=%.6f  4b=%.6f  1/(2b)=%.6f" % (b, 2*b, 4*b, 1/(2*b)))
for a in [1e-3, 1e-6, 1e-12]:
    beta = b*math.log(1/a)
    for N in [1, 2, 3]:
        rate = -math.log(math.tanh(N*beta))/a        # guaranteed inverse physical length of an N-bond seam
        print("  a=%.0e N=%d  -log tanh(N beta)/a = %.3e" % (a, N, rate))

# --- 3. Gaussian toy: time-column heat-bath sweeps versus the reflected correlation
Nt, Nx, mu = 96, 24, 0.25
idx = lambda t, x: (t % Nt)*Nx + (x % Nx)
n = Nt*Nx
Q = np.zeros((n, n))
for t in range(Nt):
    for x in range(Nx):
        i = idx(t, x); Q[i, i] += mu**2 + 4
        for (dt, dx) in [(1,0),(-1,0),(0,1),(0,-1)]:
            Q[i, idx(t+dt, x+dx)] -= 1
Sig = np.linalg.inv(Q)
ev = np.array([idx(t, x) for t in range(Nt) for x in range(0, Nx, 2)])
od = np.array([idx(t, x) for t in range(Nt) for x in range(1, Nx, 2)])
def proj(l, D, R):          # conditional mean of l.phi given phi on R (D deleted)
    out = np.zeros_like(l); out[R] = l[R] - Q[np.ix_(R, D)] @ np.linalg.solve(Q[np.ix_(D, D)], l[D])
    return out
# Fourier factor check on one mode
pt, px = 2*math.pi*3/Nt, 2*math.pi*2/Nx
l = np.zeros(n)
for t in range(Nt):
    for x in range(1, Nx, 2): l[idx(t, x)] = math.cos(pt*t + px*x)
l2 = proj(proj(l, od, ev), ev, od)
fac = (2*math.cos(px)/(mu**2 + 4 - 2*math.cos(pt)))**2
print("sweep factor on a Fourier mode: numeric %.12f  formula (c/D)^2 %.12f" % (l2[od[5]]/l[od[5]], fac))
# block observable at positive time, margin bm from the link mirror t -> -1-t
bm, wt, wx = 4, 4, 6
A = np.zeros(n)
for t in range(bm, bm+wt):
    for x in range(wx): A[idx(t, x)] = 1.0
thA = np.zeros(n)
for t in range(bm, bm+wt):
    for x in range(wx): thA[idx(-1-t, x)] = 1.0
def shift(l, k):
    out = np.zeros(n)
    for t in range(Nt):
        for x in range(Nx): out[idx(t+k, x)] = l[idx(t, x)]
    return out
print("L2 variance of A: %.4f   reflected norm C(0): %.4f" % (A@Sig@A, thA@Sig@A))
l = A.copy(); v = [A@Sig@A]
for s in range(1, 31):
    l = proj(proj(l, ev, od), od, ev); v.append(l@Sig@l)
for s in [0, 2, 4, 8, 12, 16, 20]:
    print("  s=%2d  C(2s)=%.4e   Var(S^s A)=%.4e   Var(S^(2s) A)=%.4e" %
          (s, thA@Sig@shift(A, 2*s), v[s], v[min(2*s, 30)]))
print("  energy of lowest mode: m_lat = %.4f per step; sweep rate of p=0 mode: %.4f per sweep"
      % (math.acosh(1+mu**2/2), -math.log((2/(mu**2+2))**2)))
