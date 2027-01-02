# agentH: can slice-dependent weights always absorb a T7-type end slice?  Replaces cycle_toy.py, whose eigen-decomposition lost all
# accuracy at improbable slices.  All kernels used here are entrywise positive, so every step is a log-sum-exp without cancellation.
# Model: one spin per slice on S^(c) (c = 2: S^2, circle of ways; c = 3: S^3, two-sphere of ways, as for the SU(2) patch), field along e0,
# one-step kernel exp(h(x0+y0)/2 + beta x.y), h = beta omega^2.  Typical slices are near e0; -e0 is the analogue of the reversed patch.
# (F_theta): |F_v(w)| <= a Q(w) theta(x)/theta(w) for all ends x, z and all w.  With theta(e0) = min theta:
#   end slice at distance r from -e0:  theta(r) >= J2(r)/a,  J2 = |d E f|, f = w.v (|df| <= 1), other end e0
#   both ends e0, half ball E_r at -e0: int_E d_v Q <= int_{dE} |F| <= a^2 int_{dE} Q/J2        so a^2 >= LB(r) for every weight
import numpy as np
from numpy.polynomial.legendre import leggauss
def lse(M): m = M.max(1, keepdims=True); return (m[:,0]+np.log(np.exp(M-m).sum(1)))
def logbes(z, c):                               # log of exp(-z) * (m=0, m=1 angular integrals over the sphere of ways)
    if c == 3:
        y = np.maximum(z, 1e-12); e = np.exp(-2*y); i0 = (1-e)/(2*y)
        i1 = np.where(y > 0.02, (1+e)/(2*y)-(1-e)/(2*y*y), np.exp(-y)*(y/3+y**3/30)); return np.log(4*np.pi*i0), np.log(4*np.pi*i1)
    i0 = np.empty_like(z); i1 = np.empty_like(z); s = z < 60
    t = (np.arange(96)+0.5)*np.pi/96; ct = np.cos(t); zz = z[s]; a0 = np.zeros_like(zz); a1 = np.zeros_like(zz)
    for q in ct: g = np.exp(zz*(q-1)); a0 += g; a1 += g*q
    small = zz < 1e-3; i0[s] = a0/96; i1[s] = np.where(small, zz/2, a1/96)
    y = z[~s]; i0[~s] = (1+1/(8*y)+9/(128*y*y)+75/(1024*y**3))/np.sqrt(2*np.pi*y); i1[~s] = (1-3/(8*y)-15/(128*y*y)-105/(1024*y**3))/np.sqrt(2*np.pi*y)
    return np.log(2*np.pi*i0), np.log(2*np.pi*i1)
def run(c, beta, om, bs, n):
    h = beta*om*om; x, wx = leggauss(n); al = 0.5*np.pi*(x+1); co, s = np.cos(al), np.sin(al)
    # sin near pi from the distance itself, for accuracy
    dist = 0.5*np.pi*(1-x); s = np.where(al > 1.5, np.sin(dist), s); co = np.where(al > 1.5, -np.cos(dist), co)
    lw = np.log(0.5*np.pi*wx)+(c-1)*np.log(s)
    l0, l1 = logbes(beta*np.outer(s, s), c); ex = 0.5*h*(co[:,None]+co[None,:]-2)+beta*(np.cos(al[:,None]-al[None,:])-1)
    L0, L1 = ex+l0+lw[None,:], ex+l1+lw[None,:]                     # kernels including the quadrature weight of the summed variable
    sym = lambda L: np.exp(L+0.5*lw[:,None]-0.5*lw[None,:]); top = np.linalg.eigvalsh(sym(L0))[-1]; rho = np.linalg.eigvalsh(sym(L1))[-1]/top
    ls = np.log(s); lk0 = 0.5*h*(co-1)+beta*(co-1); out = {}
    A, B = lk0.copy(), lk0+np.log(beta)+ls                           # log K^k(e0,.), log of the cos-coefficient of d_v K^k(e0,.)
    for k in range(2, max(bs)+1):
        A, B = lse(L0+A[None,:]), lse(L1+B[None,:])
        if k in bs: out[k] = (A.copy(), B.copy())
    for b in bs:
        A, B = out[b]; U, V = A.copy(), A+ls
        for _ in range(b): U, V = lse(L0+U[None,:]), lse(L1+V[None,:])
        J2 = np.exp(V-U-ls)
        o = np.argsort(dist); r = dist[o]; j2 = J2[o]; lp = (2*A)[o]; sc = np.exp((B-A)[o]); wr = np.exp(lw)[o]; dr = (0.5*np.pi*wx)[o]; sr = np.sin(r)
        best = (0, 0)
        for i in range(len(r)):
            if r[i] > 1.2: break
            q = np.exp(lp[:i+1]-lp[i])
            num = (2 if c == 2 else np.pi)*np.sum((wr*sc)[:i+1]*q)
            arc = (np.pi*sr[i] if c == 2 else 2*np.pi*sr[i]**2)/j2[i]
            flat = (2*np.sum(dr[:i+1]*q/j2[:i+1]) if c == 2 else 2*np.pi*np.sum((dr*sr)[:i+1]*q/j2[:i+1]))
            best = max(best, (num/(arc+flat), r[i]))
        typ = np.sum(np.exp(lw+ls+A+B-2*A.max()))/c/np.sum(np.exp(lw+2*A-2*A.max()))
        print("c=%d beta=%5g omega=%.2f b=%2d  beta*omega=%4g omega*b=%.1f  rate^b=%.4f  typical ends %.4f  plain array: a >= %.3f  every weight: a >= %.3f (r=%.4f)  ratio to typical %.2f"
              % (c, beta, om, b, beta*om, om*b, rho**b, typ, j2.max(), np.sqrt(best[0]), best[1], np.sqrt(best[0])/typ), flush=True)
for c in (2, 3):
    for beta, om, n in ((40, 0.2, 500), (100, 0.2, 600), (400, 0.2, 900), (1600, 0.2, 1500)):
        run(c, beta, om, [5, 10, 15], n)
run(3, 1600, 0.1, [10, 20, 30], 1500)
