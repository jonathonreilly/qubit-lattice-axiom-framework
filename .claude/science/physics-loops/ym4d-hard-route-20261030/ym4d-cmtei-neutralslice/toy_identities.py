# Guide only (floating point): checks the exact identities and inequalities of row 2271
# on random finite positive symmetric kernels. Not a proof step.
import numpy as np
rng = np.random.default_rng(2271)
worst = {}
def upd(k, v):
    worst[k] = max(worst.get(k, -1e9), v)
for trial in range(400):
    n = int(rng.integers(6, 30)); h = int(rng.integers(1, 5)); D = 2*h
    # symmetric matrix with positive entries, positive definite after squaring
    A = rng.random((n, n))**int(rng.integers(1, 6)); A = (A + A.T)/2
    T = A @ A                       # positive entries, PSD
    # optional symmetry: sigma = reversal permutation commuting with T
    sym = trial % 2 == 0
    if sym:
        Pm = np.eye(n)[::-1]
        T = (T + Pm @ T @ Pm)/2
    T /= np.linalg.eigvalsh(T).max()
    Kh = np.linalg.matrix_power(T, h); KD = np.linalg.matrix_power(T, D)
    Z = np.trace(KD); lam = np.linalg.eigvalsh(T).max()
    t = lam**D / Z; Theta = 1/t - 1
    g = np.sqrt(np.diag(KD)); p = g**2 / Z
    v = Kh / g[:, None]             # row x = v_x
    Ev = p @ v
    V = 1 - Ev @ Ev
    upd('1-t - V', (1-t) - V); upd('V - (1-t^2)', V - (1-t**2))
    upd('Theta - V/(1-V)', Theta - V/(1-V))
    # random partition B (if sym, make it invariant: bins are unions of {x, n-1-x})
    nb = int(rng.integers(1, n+1))
    if sym:
        half = rng.integers(0, nb, size=(n+1)//2)
        B = np.array([half[min(x, n-1-x)] for x in range(n)])
    else:
        B = rng.integers(0, nb, size=n)
    W = 0.0; between = 0.0
    for b in np.unique(B):
        idx = B == b; pb = p[idx].sum()
        Evb = (p[idx] @ v[idx]) / pb
        W += (p[idx] * ((v[idx] - Evb)**2).sum(1)).sum()
        between += pb * ((Evb - Ev)**2).sum()
    upd('|W+between-V|', abs(W + between - V))
    # coarse matrix pi(b,c) on opposite slices, joint density Kh^2/Z
    bins = np.unique(B); P = Kh**2 / Z
    pi = np.array([[P[np.ix_(B == b, B == c)].sum() for c in bins] for b in bins])
    piX = pi.sum(1); cond = pi / piX[:, None]
    Vpi = 1 - ((piX @ np.sqrt(cond))**2).sum()
    upd('Vpi - V', Vpi - V)
    upd('sqrtV - sqrtVpi - 4sqrtW', np.sqrt(V) - np.sqrt(max(Vpi, 0)) - 4*np.sqrt(W))
    # reading lower bound: E <f,v>^2 = <f,T^D f>/Z
    f = rng.standard_normal(n)
    upd('|E<f,v>^2 - fTf/Z|', abs((p * (v @ f)**2).sum() - f @ KD @ f / Z))
    if sym:
        PG = (np.eye(n) + Pm)/2
        upd('(1 - Tr(PG KD)/Z) - W  [sym B]', (1 - np.trace(PG @ KD)/Z) - W)
for k, val in worst.items():
    print(f'{k:40s} max = {val:.3e}  (should be <= ~0)')
