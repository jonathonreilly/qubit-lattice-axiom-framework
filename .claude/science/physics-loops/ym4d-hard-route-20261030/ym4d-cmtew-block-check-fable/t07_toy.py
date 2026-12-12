"""Control 7: toy test of the imported identification (U1).
Two SU(2) links U1, U2 with normalized Haar measure,
  E_t(U) = q(U1) + q(U2) + q(M(U)^{-1} exp(t T)),
  M = polar mean of the noncommuting words U1 U2 (weight 13/25) and U2 U1 (12/25),
score xi = <T, Im M>.  Exact identity (section 1.1):
  H(Y) = -d^2/dt^2 log Z(t) at 0 = Y E[Re M] - Y^2 Var(xi).
Three evaluations of the order-one coefficient h_1 in H = Y h_0 + h_1 + O(1/Y):
  (a) brute force: 6-dimensional Gauss-Hermite quadrature of the exact Haar
      integral at several Y, then the limit of H - Y h_0;
  (b) row 2389 (2a): h_1 = -1/2 <|QX|^2>_C - B, with
      B = <P^2 + 2 L V> + 2 <P L D_1> + Cov(L^2, D_2 + D_1^2/2),
      D_1 = -E_3, D_2 = -E_4 - 1/3 sum |X|^2  (jets in the fixed chart exp(tX));
  (c) determinant form (1.4): h_1 = 1/2 d^2/dt^2 log det K(t), K(t) the Hessian
      at the minimizer in left-translated coordinates, no Haar term.
Pass criteria (written before the run): (b) = (c) to 1e-8; (a) approaches them
with an error decreasing like 1/Y.
"""
import itertools, numpy as np, torch
from torch.func import hessian, jacfwd, vmap
import blk
torch.set_default_dtype(torch.float64)
UW, WW = 13/25, 12/25

def qexp_full(X):
    n = torch.sqrt((X*X).sum(-1) + 1e-300)
    return torch.cat([torch.cos(n).unsqueeze(-1), (torch.sin(n)/n).unsqueeze(-1)*X], dim=-1)

def M_of(U1, U2):
    A = UW*blk.qmul(U1, U2) + WW*blk.qmul(U2, U1)
    return A / torch.sqrt((A*A).sum(-1, keepdim=True))

def energy_U(U1, U2, t):
    M = M_of(U1, U2)
    V = torch.stack([torch.cos(t), torch.sin(t), torch.zeros_like(t), torch.zeros_like(t)], -1)
    return (1-U1[...,0]) + (1-U2[...,0]) + 1 - (M*V).sum(-1)

# ---------- (c) determinant form
def E_left(X, a, t):
    """left-translated chart about the Cartan point exp(a1 T), exp(a2 T)."""
    U1 = blk.qmul(blk.qexp(X[0]), blk.qexpT(a[0])); U2 = blk.qmul(blk.qexp(X[1]), blk.qexpT(a[1]))
    return energy_U(U1, U2, t)
def grad_ab(a, t):
    f = lambda aa: E_left(torch.zeros(2,3), aa, t)
    return torch.func.grad(f)(a)
def minimizer(t):
    a = torch.zeros(2)
    for _ in range(60):
        g = grad_ab(a, t)
        Hh = jacfwd(lambda aa: grad_ab(aa, t))(a)
        a = a - torch.linalg.solve(Hh, g)
    return a
def logdetK(t):
    a = minimizer(t)
    K = hessian(lambda X: E_left(X, a, t))(torch.zeros(2,3)).reshape(6,6)
    return torch.linalg.slogdet(K)[1], a
h = 1e-3
l0, a0 = logdetK(torch.tensor(0.0)); lp, ap = logdetK(torch.tensor(h)); lm, am = logdetK(torch.tensor(-h))
l2p, _ = logdetK(torch.tensor(2*h)); l2m, _ = logdetK(torch.tensor(-2*h))
d2 = (-l2p + 16*lp - 30*l0 + 16*lm - l2m)/(12*h*h)
h1_det = 0.5*float(d2)
print('(c) determinant form: h_1 =', h1_det, ' minimizer at t=h:', ap.numpy(), ' (odd in t:', (ap+am).abs().max().item(), ')')

# ---------- Gaussian data at t = 0
K0 = hessian(lambda X: E_left(X, torch.zeros(2), torch.tensor(0.0)))(torch.zeros(2,3)).reshape(6,6).numpy()
C0 = np.linalg.inv(K0)
# ---------- (b) row 2389 (2a) in the fixed chart U = exp(s X)
def xi_s(s, X):
    U1 = blk.qexp(s*X[0]); U2 = blk.qexp(s*X[1])
    return M_of(U1, U2)[1]
def reM_s(s, X):
    U1 = blk.qexp(s*X[0]); U2 = blk.qexp(s*X[1])
    return M_of(U1, U2)[0]
def E_s(s, X):
    U1 = blk.qexp(s*X[0]); U2 = blk.qexp(s*X[1])
    return energy_U(U1, U2, torch.tensor(0.0))
def jets(fn, X, order):
    """Taylor coefficients in s at 0 up to 'order' by nested forward mode."""
    fs = [lambda s: fn(s, X)]
    for _ in range(order):
        prev = fs[-1]
        fs.append(jacfwd(prev))
    s0 = torch.tensor(1e-200) * 0
    out = []; fact = 1.0
    for n, f in enumerate(fs):
        if n > 0: fact *= n
        out.append(f(torch.tensor(0.0)) / fact)
    return torch.stack(out)
# Gauss-Hermite in 6 dims for polynomial expectations under N(0, C0)
nodes, wts = np.polynomial.hermite_e.hermegauss(6)
wts = wts / wts.sum()
Lc = np.linalg.cholesky(C0)
pts = np.array(list(itertools.product(nodes, repeat=6)))
w6 = np.prod(np.array(list(itertools.product(wts, repeat=6))), axis=1)
Xs = torch.tensor(pts @ Lc.T).reshape(-1, 2, 3)
# jets at s = 0 use the entire series blk.qexp (exact through order 12 in s)
jx = vmap(lambda X: jets(xi_s, X, 3))(Xs).numpy()      # [n, 4]: xi_0..xi_3
je = vmap(lambda X: jets(E_s, X, 4))(Xs).numpy()       # [n, 5]
Lj, Pj, Vj = jx[:,1], jx[:,2], jx[:,3]
E3, E4 = je[:,3], je[:,4]
X2 = (Xs.numpy()**2).sum(axis=(1,2))
D1 = -E3; D2 = -E4 - X2/3
ev = lambda f: float((w6*f).sum())
A_cov = ev(Lj*Lj)
B = ev(Pj*Pj + 2*Lj*Vj) + 2*ev(Pj*Lj*D1) + (ev(Lj*Lj*(D2 + D1*D1/2)) - ev(Lj*Lj)*ev(D2 + D1*D1/2))
# <|QX|^2>: quadratic jet of q(M) = 1 - Re M
jr = vmap(lambda X: jets(reM_s, X, 2))(Xs).numpy()
half_QX2 = ev(-jr[:,2])                       # = 1/2 <|QX|^2>_C
h0 = 1 - A_cov
h1_2a = -half_QX2 - B
print('(b) row 2389 (2a):   h_1 =', h1_2a, '  [A =', A_cov, ' B =', B, ' 1/2<|QX|^2> =', half_QX2, ']')
print('    difference (b) - (c) =', h1_2a - h1_det)
# Haar piece alone, to show its size
B_haar = ev(Lj*Lj*(-X2/3)) - ev(Lj*Lj)*ev(-X2/3)
print('    Haar summand of B alone =', B_haar)
# ---------- (a) brute force at finite Y
n1 = 12
nd, wt = np.polynomial.hermite_e.hermegauss(n1); wt = wt/wt.sum()
grid = np.array(list(itertools.product(nd, repeat=6)))
wg = np.prod(np.array(list(itertools.product(wt, repeat=6))), axis=1)
def brute(Y):
    Z = np.zeros(3)
    for chunk in range(0, len(grid), 500000):
        z = grid[chunk:chunk+500000]; w = wg[chunk:chunk+500000]
        X = torch.tensor((z @ Lc.T)/np.sqrt(Y)).reshape(-1,2,3)
        U1 = qexp_full(X[:,0]); U2 = qexp_full(X[:,1])
        E = energy_U(U1, U2, torch.tensor(0.0)).numpy()
        M = M_of(U1, U2).numpy()
        n1_ = np.sqrt((X[:,0].numpy()**2).sum(-1)); n2_ = np.sqrt((X[:,1].numpy()**2).sum(-1))
        haar = np.sinc(n1_/np.pi)**2 * np.sinc(n2_/np.pi)**2
        dens = w*np.exp(-Y*E + 0.5*(z*z).sum(-1))*haar
        Z += np.array([dens.sum(), (dens*M[:,0]).sum(), (dens*M[:,1]**2).sum()])
    return Y*Z[1]/Z[0] - Y*Y*Z[2]/Z[0]
prev = None
for Y in (500.0, 1000.0, 2000.0, 4000.0, 8000.0):
    H = brute(Y)
    r = H - Y*h0
    ext = '' if prev is None else '  Richardson with previous: %.8f' % (2*r - prev)
    print('(a) Y = %6.0f  H - Y h_0 = %.8f%s' % (Y, r, ext))
    prev = r
