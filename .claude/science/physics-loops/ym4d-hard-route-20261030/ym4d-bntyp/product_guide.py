"""GUIDE (no proof weight): the constant of (TN-a) in the product model of Section 5.2
(spatial plaquettes off, one link, fibre S^3; check 1993's separation model).
m_theta is the law exp(tau cos(phi)) on S^3, tau = |theta|. Response of the linear functions:
  parallel:      u = cos(phi) - mean, one-dimensional formula;
  transverse:    u = sin(phi) n_1, psi = g(phi) n_1, -(rho g')'/rho + 2 g/sin^2(phi) = sin(phi), rho = e^(tau cos) sin^2.
Lambda(tau) = max of the two. Chain: y_2 ~ vMF(beta y) exactly (the top eigenvector is constant), so
  4 alpha^2 = 4 beta^2 sup over the angle chi between x and y of E[ Lambda(beta |x + y_2|) ].
Criteria written before the run:
  P0 control: at tau = 0 both responses equal 1/12 within 2e-4; if not, nothing below is used.
  P1 report 4 alpha^2 against 1 and against the supremum form 4 beta^2 Lambda(0) = beta^2/3, and the base b_0 = beta Lambda(beta)^(1/2).
"""
import numpy as np, math
N = 4000
phi = (np.arange(N) + 0.5)*math.pi/N; dphi = math.pi/N
def responses(tau):
    rho = np.exp(tau*(np.cos(phi) - 1.0))*np.sin(phi)**2
    Z = rho.sum()*dphi
    # parallel
    u = np.cos(phi); mean = (u*rho).sum()*dphi/Z; uc = (u - mean)*rho
    # psi'(phi_edge) = -(1/rho_edge) * int_0^phi_edge uc ; use edges between midpoints
    cum = np.cumsum(uc)*dphi                       # integral up to the right edge of each cell
    pe = (np.arange(1, N))*math.pi/N               # interior edges
    rho_e = np.exp(tau*(np.cos(pe) - 1.0))*np.sin(pe)**2
    Rpar = ((cum[:-1]**2)/rho_e).sum()*dphi/Z
    # transverse: symmetric tridiagonal system in g at midpoints
    main = np.zeros(N); off = -rho_e/dphi**2
    main[:-1] += rho_e/dphi**2; main[1:] += rho_e/dphi**2
    main += 2.0*rho/np.sin(phi)**2
    rhs = np.sin(phi)*rho
    # Thomas algorithm
    c = np.zeros(N-1); d = np.zeros(N); b = main.copy()
    c[0] = off[0]/b[0]; d[0] = rhs[0]/b[0]
    for i in range(1, N):
        den = b[i] - off[i-1]*c[i-1]
        if i < N-1: c[i] = off[i]/den
        d[i] = (rhs[i] - off[i-1]*d[i-1])/den
    g = np.zeros(N); g[-1] = d[-1]
    for i in range(N-2, -1, -1): g[i] = d[i] - c[i]*g[i+1]
    Rperp = (np.sin(phi)*g*rho).sum()*dphi/Z/3.0
    return Rpar, Rperp
r0 = responses(0.0)
print("P0 control tau=0:", r0, "1/12 =", 1/12)
assert abs(r0[0] - 1/12) < 2e-4 and abs(r0[1] - 1/12) < 2e-4
taus = np.linspace(0, 12, 241)
tab = np.array([responses(t) for t in taus]); Lam = tab.max(axis=1)
print("tau, R_par, R_perp:", [(float(t), round(float(a), 5), round(float(b), 5)) for t, (a, b) in zip(taus[::20], tab[::20])])
print("Lambda decreasing in tau on the grid:", bool(np.all(np.diff(Lam) <= 1e-9)))
M = 400
th = (np.arange(M) + 0.5)*math.pi/M; n1 = (np.arange(M) + 0.5)*2/M - 1
for beta in [1.02, 1.5, 3**0.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]:
    wt = np.exp(beta*(np.cos(th) - 1))*np.sin(th)**2; wt /= wt.sum()
    best = 0.0; arg = None
    for chi in np.linspace(0, math.pi, 61):
        ip = math.cos(chi)*np.cos(th)[:, None] + math.sin(chi)*np.sin(th)[:, None]*n1[None, :]
        tau = beta*np.sqrt(np.maximum(0.0, 2 + 2*ip))
        val = (wt[:, None]*np.interp(tau, taus, Lam)).sum()/M
        if val > best: best, arg = val, chi
    a2 = 4*beta**2*best
    b0 = beta*math.sqrt(float(np.interp(beta, taus, Lam)))
    al = math.sqrt(a2)/2
    kp = (1 + math.sqrt(1 - a2))/(2*al) if a2 < 1 else float('nan')
    print(f"beta={beta:.3f}  4alpha^2={a2:.4f}  worst chi/pi={arg/math.pi:.2f}  supform beta^2/3={beta**2/3:.4f}  b0={b0:.4f}  kappa_plus={kp:.3f}")
