# agentH: which forms of the slab condition survive a T7-type end slice?  One angle per slice in a field; the angle pi is the analogue of the
# reversed patch (two ways round; the response of the far slices to a small turn there is of order beta).
# One-step kernel exp(h(cos x+cos y)/2 + beta cos(x-y)), h = beta om^2; K = its b-th power.  Bridge law nu_xz(w) ~ K(x,w)K(w,z).
# In one dimension every flux is F + C, so min over fluxes = min over C.
#   plain    : sup_x sup_z min_C sup_w |V|                                                      (this is (F))
#   point    : least a such that some weight th > 0 has |V(w)| <= a th(x)/th(w) for all x,z,w      (F with weights, pointwise in w)
#   meansq   : least a such that some weight th > 0 has ( E_xz[ V^2 th(w)^2 ] )^(1/2) <= a th(x)    (Theorem MET of row 2033, conformal metric)
# "point" and "meansq" are the spectral radii of the monotone homogeneous maps T(th)(x) = sup_z min_C ||V th||; for every admissible weight
# th >= 1 one has T^n(1) <= a^n th, and max_x T(th)/th is attained by th itself, so both sides are bracketed below.
#   chain    : s(2mb) against (1+s) E_loop[ prod V(x_i,x_(i+1))^2 ], V for the Doob kernel P_b, E over the periodic chain of 2m slabs
import numpy as np, sys
def logpow(L, k, dx):                                  # positive kernels: products without cancellation, rescaled
    K = np.exp(L-L.max())*dx; K /= K.max(); R = None
    while k:
        if k & 1: R = K if R is None else R@K; R = R/R.max()
        k >>= 1
        if k: K = K@K; K = K/K.max()
    return R
def flux(nu, G):                                       # -F' = G, integrated outward from the least likely angle, C = 0 there
    N = len(nu); i0 = int(np.argmin(nu)); n = np.roll(nu, -i0); g = np.roll(G, -i0); j = int(np.argmax(n)); c = (13*(g+np.roll(g, -1))-np.roll(g, 1)-np.roll(g, -2))/24
    f = np.empty(N); up = np.concatenate(([0.], np.cumsum(c[:-1])))
    dn = np.concatenate((np.cumsum(c[::-1])[::-1],))   # dn[i] = int from i to the starting point one turn later
    f[:j+1] = -up[:j+1]; f[j+1:] = dn[j+1:]; return np.roll(f, i0)*2*np.pi/N
def minsup(F, nu, th):                                 # min_C max_w th |F+C|/nu
    A = th*F/nu; B = th/nu; hi = np.abs(A).max(); lo = 0.
    for _ in range(34):
        t = 0.5*(lo+hi)
        if ((-t-A)/B).max() <= ((t-A)/B).min(): hi = t
        else: lo = t
    return hi
def run(bom, om, b, N):
    beta = bom/om; h = beta*om*om; x = 2*np.pi*np.arange(N)/N; dx = 2*np.pi/N; c = np.cos(x)
    L = 0.5*h*(c[:,None]+c[None,:]-2)+beta*(np.cos(x[:,None]-x[None,:])-1); k = np.exp(L)*dx
    Kb1 = logpow(L, b-1, dx); K = k@Kb1; Kx = ((-0.5*h*np.sin(x)[:,None]-beta*np.sin(x[:,None]-x[None,:]))*k)@Kb1; sc = Kx/K
    lK = np.log(K); d = np.pi-x                         # distance from pi
    r = np.concatenate((np.linspace(0, 6/(2*bom), 13), np.geomspace(7/(2*bom), np.pi, 22))); S = np.unique(np.round((np.pi-r)/dx).astype(int)) % N
    Z = np.unique(np.concatenate((S[::4], [0, N//2, N//4, 3*N//4, (N//2+N//64) % N, (N//2-N//64) % N, N//16, N-N//16]))) % N; Z = np.unique(np.concatenate((Z, (N-Z) % N)))
    data = []
    for i in S:
        row = []
        for z in Z:
            l = lK[i]+lK[:,z]; nu = np.exp(l-l.max()); nu /= nu.sum(); G = nu*(sc[i]-(nu*sc[i]).sum()); row.append((nu, flux(nu, G)))
        data.append(row)
    xs = np.minimum(x[S], 2*np.pi-x[S]); o = np.argsort(xs); xa = np.minimum(x, 2*np.pi-x)
    def T(kind, lth):
        th = np.exp(np.interp(xa, xs[o], lth[o])); out = []
        for row in data:
            m = 0.
            for nu, F in row:
                if kind == "point": v = minsup(F, nu, th)
                else: q = th*th/nu; C = -(q*F).sum()/q.sum(); v = np.sqrt((q*(F+C)**2).sum())
                m = max(m, v)
            out.append(m)
        return np.log(np.array(out))
    one = np.zeros(len(S)); plain = np.exp(T("point", one)); ms0 = np.exp(T("meansq", one)); i0 = list(S).index(0)
    nu, F = [data[i0][list(Z).index(0)]][0]; typ = minsup(F, nu, np.ones(N)); res = {}
    for kind in ("point", "meansq"):
        l = one.copy(); up, lo = 1e300, 0.
        for it in range(80):
            q = T(kind, l)-l; up = min(up, np.exp(q.max())); lo = max(lo, np.exp(q.min()))
            if up/lo < 1.02: break
            l = l+0.6*(q-q.max()); l = np.maximum(l-l[i0], -3)
        res[kind] = (lo, up, np.exp(l.max()-l[i0]))
    # chain form
    w, U = np.linalg.eigh(np.exp(L)*dx); Om = np.abs(U[:,-1]); lam = (w/w[-1])**b
    Kn = K/K.max(); g = (Kn@Om)/Om; P = Kn*Om[None,:]/(g[:,None]*Om[:,None]) if False else Kn*Om[None,:]/(Kn@Om)[:,None]
    M = np.empty((N, N)); mean = (P*sc).sum(1)
    for i in range(N):
        nu = np.maximum(P[i], 1e-290); F = flux(nu, nu*(sc[i]-mean[i])); C = -(F/nu).sum()/(1/nu).sum(); M[i] = (F+C)**2/nu
    ch = []; PM = np.eye(N); PP = np.eye(N)
    for m in (1, 2):
        PM = PM@M; PP = PP@P; tr = np.trace(PP@PP); ch.append(((lam[:-1]**(2*m)).sum(), np.trace(PM@PP)))
    print("beta*om=%4g om*b=%.1f | both ends 0: %.4f | no weight, pointwise %.3g, mean square %.3g | best weight, pointwise in w: %.3f..%.3f (largest weight %.2g) | best weight, mean square in w: %.4f..%.4f (%.2g) | chain: s=%.5e <= %.5e; %.5e <= %.5e"
          % (bom, om*b, typ, plain.max(), ms0.max(), *res["point"], *res["meansq"], ch[0][0], ch[0][1], ch[1][0], ch[1][1]), flush=True)
for bom, N in ((2.5, 512), (5, 512), (10, 768), (20, 1024), (40, 1536)): run(bom, 0.2, 15, N)
