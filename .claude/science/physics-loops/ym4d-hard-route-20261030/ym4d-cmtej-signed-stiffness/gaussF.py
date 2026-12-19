# GUIDE (floating point): F_h(n)=(h/2V) sum_{p,q} Tr(G C - G B G B) from the quadratic form (1)
# of cmte-slabkernel-astra62.md (lines 21-34), source direction s=0, charges q in {2,0,-2}.
# Also splits into wall (phi), transverse (v) and mixed pieces in the (v,phi) coordinates of (2).
import numpy as np, sys
def build(h, p, q, th):
    """Hermitian A(theta) per momentum p (3,), charge q. vars: Y_i(t) i=0..2,t=1..h-1 ; phi if p!=0."""
    nz = np.any(p != 0)
    m = 3*(h-1) + (1 if nz else 0)
    def idx(i,t): return 3*(t-1)+i
    a = np.exp(1j*p) - 1.0
    e = th/h
    A = np.zeros((m,m), complex)
    def Yrow(i,t):                      # row vector giving Y_i(t)
        r = np.zeros(m, complex)
        if t == 0:
            if nz: r[m-1] = -a[i]       # Y_i(0)=(1-T_i)phi
        elif t < h: r[idx(i,t)] = 1.0
        return r                        # Y_i(h)=0
    for t in range(h):                  # T1 electric differences
        for i in range(3):
            c = np.cos(e) if i == 0 else 1.0
            l = Yrow(i,t+1) - Yrow(i,t)
            A += c*np.outer(l.conj(), l)
    for t in range(1,h):                # T2 magnetic covariant curl
        ph = q*(t/h)*th
        nab = [np.exp(1j*(p[i] + (ph if i == 0 else 0.0))) - 1.0 for i in range(3)]
        for i in range(3):
            for j in range(i+1,3):
                l = nab[i]*Yrow(j,t) - nab[j]*Yrow(i,t)
                A += np.outer(l.conj(), l)
    for t in range(h):                  # T3 electric spin term -sin e (D Y_s(t), Y_s(t+1))
        Et, Et1 = Yrow(0,t), Yrow(0,t+1)
        M = (-1j*q*np.outer(Et.conj(), Et1) + 1j*q*np.outer(Et1.conj(), Et))/2
        A += -np.sin(e)*M
    if nz:                              # T4 endpoint bracket + sin e (D phi, T_s phi)
        A[m-1,m-1] += np.sin(e)*q*np.sin(p[0])
    return A, m, nz
def Fh(h, n, eps=1e-4, split=True):
    V = n**3; tot = 0.0; parts = np.zeros(5)  # contact_wall, contact_v, var_ww, var_wv(x2), var_vv
    ks = 2*np.pi*np.arange(n)/n
    for k1 in ks:
        for k2 in ks:
            for k3 in ks:
                p = np.array([k1,k2,k3])
                for q in (2,0,-2):
                    A0,m,nz = build(h,p,q,0.0); Ap,_,_ = build(h,p,q,eps); Am,_,_ = build(h,p,q,-eps)
                    if m == 0: continue
                    B = (Ap-Am)/(2*eps); C = (Ap-2*A0+Am)/eps**2
                    if split and nz:
                        # change to (v,phi): Y_i(t) = v_i(t) + (1-t/h)(-a_i) phi
                        a = np.exp(1j*p)-1.0
                        Mv = np.eye(m, dtype=complex)
                        for t in range(1,h):
                            for i in range(3): Mv[3*(t-1)+i, m-1] = (1-t/h)*(-a[i])
                        A0 = Mv.conj().T@A0@Mv; B = Mv.conj().T@B@Mv; C = Mv.conj().T@C@Mv
                    G = np.linalg.inv(A0)
                    tr = np.trace(G@C - G@B@G@B).real
                    tot += tr
                    if split and nz:
                        # A0 block diagonal at theta=0 in (v,phi): whitened pieces
                        w = np.linalg.eigh(A0); Gh = w[1]@np.diag(w[0]**-0.5)@w[1].conj().T
                        Bh = Gh@B@Gh
                        parts[0] += (C[m-1,m-1]/A0[m-1,m-1]).real
                        parts[1] += np.trace(G[:m-1,:m-1]@C[:m-1,:m-1]).real
                        parts[2] += abs(Bh[m-1,m-1])**2
                        parts[3] += 2*np.sum(abs(Bh[:m-1,m-1])**2)
                        parts[4] += np.sum(abs(Bh[:m-1,:m-1])**2)
                    elif split:
                        Gh = np.linalg.cholesky(G)  # p=0: interior only
                        parts[1] += np.trace(G@C).real
                        parts[4] += np.trace(G@B@G@B).real
    f = h/(2*V)
    return f*tot, f*parts
if __name__ == "__main__":
    h = int(sys.argv[1])
    for n in [int(x) for x in sys.argv[2:]]:
        F, P = Fh(h, n)
        print(f"h={h} n={n} F={F:.6f}  contact_wall={P[0]:.5f} contact_v={P[1]:.5f} "
              f"var_ww={P[2]:.5f} var_wv={P[3]:.5f} var_vv={P[4]:.5f} check={P[0]+P[1]-P[2]-P[3]-P[4]:.6f}", flush=True)
