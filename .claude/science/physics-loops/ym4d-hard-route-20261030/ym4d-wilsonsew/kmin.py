# lowest eigenvalues of the frame Hessian K(p) at small spatial momentum: guide for the wall-to-wall soft mode
import numpy as np, sys
def K_of(d, p):
    Ds = 3; m = Ds*(d-1)+1; itau = m-1
    idx = lambda mu, t: (t-1)*Ds+mu
    e = [np.exp(1j*x) for x in p]; rows = []
    for t in range(d):
        for mu in range(Ds):
            L = np.zeros(m, complex)
            if t >= 1: L[idx(mu, t)] += 1
            if t+1 <= d-1: L[idx(mu, t+1)] -= 1
            else: L[itau] -= (1-e[mu])
            rows.append(L)
    for t in range(1, d):
        for mu in range(Ds):
            for nu in range(mu+1, Ds):
                L = np.zeros(m, complex); L[idx(mu, t)] += (1-e[nu]); L[idx(nu, t)] -= (1-e[mu]); rows.append(L)
    Lm = np.array(rows); return Lm.conj().T @ Lm
for d in (2, 4, 8, 16):
    for q in (0.4, 0.1, 0.025):
        p = (q, 0.0, 0.0); ev = np.linalg.eigvalsh(K_of(d, p)); E = 2-2*np.cos(q)
        print('D=%2d |p|=%.3f  lowest eig %.3e   E(p)/D^2-ish: E/D=%.3e  second %.3e  (pi/2D)^2=%.3e' % (d, q, ev[0], E/d, ev[1], (np.pi/(2*d))**2))
