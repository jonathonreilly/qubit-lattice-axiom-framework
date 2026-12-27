"""VT226b. Deterministic finite row comparisons in stationary coordinates."""
from math import exp, sqrt
import numpy as np


def fixture(n):
    # Reflecting nearest-neighbor reversible walk with two preferred endpoints.
    i = np.arange(2*n+1)
    pi = 4.0**(-np.minimum(i, 2*n-i))
    pi /= pi.sum()
    x = (i-n)/n
    c = np.minimum(pi[:-1], pi[1:])/4
    flow = np.diag(c, -1) + np.diag(c, 1)
    flow += np.diag(pi-flow.sum(axis=1))
    P = flow/pi[:,None]
    H = (x[:,None]+x[None,:])/2
    X = (P*H).sum(axis=1)
    return pi, P, H, X


def killed(pi, P, X, v, h, E, T):
    """Cross-check weighted survival using path probabilities and symmetry."""
    a = abs(v)
    law = pi*a*a
    q = np.vdot(v, pi*(v-P@v)).real
    S = P*np.sqrt(pi[:,None]/pi[None,:])
    r = np.sum(np.linalg.eigvalsh(S) >= exp(-E))
    cell = np.floor(X/h).astype(int)
    good = []
    survival = 0.
    product = 0.
    for i in range(cell.min()-1, cell.max()+2):
        I = cell == i
        J = abs(cell-i) <= 1
        if not J.any():
            continue
        block = S[np.ix_(J,J)]
        if np.linalg.eigvalsh(block)[-1] > exp(-E/4):
            good.append(i)
            continue
        power = np.linalg.matrix_power(P[np.ix_(J,J)], T)
        survival += ((law[J]*I[J]) @ power).sum()
        mixed = (pi[J]*a[J]*I[J]) @ power @ a[J]
        vector = np.sqrt(pi[J])*a[J]
        symmetric = (vector*I[J]) @ np.linalg.matrix_power(block,T) @ vector
        assert abs(mixed-symmetric) < 1e-12
        assert mixed <= exp(-E*T/4)*sqrt(law[I].sum()*law[J].sum())+1e-12
        product += mixed
    assert len(good) <= 6*r
    assert product <= sqrt(3)*exp(-E*T/4)+1e-12
    assert survival <= 2*product + 2*T*q + 1e-12
    # The same function is applied regardless of v.
    g = X.copy()
    for i in sorted({i+j for i in good for j in (-1,0,1)}):
        g -= np.clip(X-i*h, 0, h)-np.clip(-i*h, 0, h)
    assert np.max(abs(g-X)) <= 18*r*h+1e-12
    cost = np.vdot(g*v, pi*(g*v-P@(g*v))).real
    jumps = (law[:,None]*P*(g[None,:]-g[:,None])**2).sum()
    assert cost <= 2*q+jumps+1e-12
    return g, q, survival


def compare():
    n = 10
    pi, P, H, X = fixture(n)
    N = len(pi)
    V = n*n
    flow = pi[:,None]*P
    assert np.max(abs(flow-flow.T)) < 1e-14
    # The coordinates of the preceding mark average to X under reversal.
    assert np.max(abs((flow*H).sum(axis=0)/pi-X)) < 1e-14
    A = (P*H) @ np.linalg.inv(P)
    assert np.max(abs(A@P-P@(A.T*pi[None,:]/pi[:,None]))) < 1e-12
    triple = flow[:,:,None]*P[None,:,:]
    diff = H[:,: ,None]-H[None,:,:]
    G = []
    for label, vector in (
        ("constant", np.ones(N)),
        ("sign", np.sign(X)),
        ("rare", np.eye(N)[n]),
        ("complex", np.exp(3j*X)),
    ):
        v = vector/sqrt(np.vdot(vector, pi*vector).real)
        g, q, survival = killed(pi, P, X, v, .21, .04, 11)
        G.append(g)
        a = abs(v)
        # Test the truncated Jensen step at nonzero thresholds without tail fits.
        for h in (.007, .03, .071):
            err = abs(X[:,None]-H)
            left = ((a*a)[:,None]*flow*(err>=h)*err**2).sum()
            psi = np.maximum(0., abs(diff)-h/2)**2
            inside = (triple*(a*a)[None,:,None]*psi).sum()
            outside = (triple*a[:,None,None]*a[None,None,:]*psi).sum()
            assert left <= 4*inside + 1e-12
            # a_j² ≤ 4a_-a_+ + 4(a_j−a_-)² + 4(a_j−a_+)² and psi ≤ 4
            assert inside <= 4*outside + 64*q + 1e-12
        assert np.sum(pi*abs(A@P@v-X*v)**2) <= 2*q+1e-12
        print(f"{label:8s}  energy={q:.8g}  bad-cell survival={survival:.8g}")
    assert np.max(np.ptp(np.array(G),axis=0)) < 1e-12
    # A unit vector on the rare middle has O(1) cost for the identity.
    # Constant coordinates do not erase this initial energy.
    v = np.eye(N)[n]/sqrt(pi[n])
    assert np.vdot(v,pi*(v-P@v)) > .4 and pi[n] < 1e-6
    # Interior and exterior weights need not give the same integral.
    a = abs(v)
    event = abs(diff) > .04
    middle = (triple*(a*a)[None,:,None]*event).sum()
    exterior = (triple*a[:,None,None]*a[None,None,:]*event).sum()
    assert middle > .1 and exterior == 0.
    print("rare-weight control distinguishes interior from exterior")
    print("finite comparisons passed")


if __name__ == "__main__":
    compare()
