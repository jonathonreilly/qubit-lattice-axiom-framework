# GUIDE (floating point), vectorized version of gaussF.py over momenta p != 0 (p=0 done by gaussF.py logic).
import numpy as np, sys
from gaussF import build
def buildv(h, P, q, th):
    Np = P.shape[0]; m = 3*(h-1)+1
    a = np.exp(1j*P) - 1.0            # (Np,3)
    e = th/h
    A = np.zeros((Np,m,m), complex)
    def Yrow(i,t):
        r = np.zeros((Np,m), complex)
        if t == 0: r[:,m-1] = -a[:,i]
        elif t < h: r[:,3*(t-1)+i] = 1.0
        return r
    def add(l, c=1.0):
        A[...] += c*np.einsum('pi,pj->pij', l.conj(), l)
    for t in range(h):
        for i in range(3):
            add(Yrow(i,t+1)-Yrow(i,t), np.cos(e) if i == 0 else 1.0)
    for t in range(1,h):
        ph = q*(t/h)*th
        nab = [np.exp(1j*(P[:,i] + (ph if i == 0 else 0.0)))[:,None] - 1.0 for i in range(3)]
        for i in range(3):
            for j in range(i+1,3):
                add(nab[i]*Yrow(j,t) - nab[j]*Yrow(i,t))
    for t in range(h):
        Et, Et1 = Yrow(0,t), Yrow(0,t+1)
        M = (-1j*q*np.einsum('pi,pj->pij', Et.conj(), Et1) + 1j*q*np.einsum('pi,pj->pij', Et1.conj(), Et))/2
        A[...] += -np.sin(e)*M
    A[:,m-1,m-1] += np.sin(e)*q*np.sin(P[:,0])
    return A
def Fh(h, n, eps=1e-4, chunk=None):
    V = n**3
    k = 2*np.pi*np.arange(n)/n
    # transverse symmetry: indices j2<=j3 in 0..n/2 range folded (u depends on |p_i|, curl via reflections)
    half = np.arange(n//2+1)
    w1d = np.where((half == 0) | (2*half == n), 1, 2)
    pts=[]; wts=[]
    for j2 in half:
        for j3 in half:
            if j3 < j2: continue
            wgt = w1d[j2]*w1d[j3]*(1 if j2 == j3 else 2)
            for j1 in range(n):
                if j1 == 0 and j2 == 0 and j3 == 0: continue
                pts.append((k[j1],k[j2],k[j3])); wts.append(wgt)
    pts = np.array(pts); wts = np.array(wts, float)
    assert abs(wts.sum() - (V-1)) < 1e-9
    m = 3*(h-1)+1
    if chunk is None: chunk = max(200, int(1.5e6/m**2))
    tot = 0.0; parts = np.zeros(5)
    for s in range(0, len(pts), chunk):
        P = pts[s:s+chunk]; W = wts[s:s+chunk]
        a = np.exp(1j*P)-1.0
        Mv = np.tile(np.eye(m, dtype=complex), (len(P),1,1))
        for t in range(1,h):
            for i in range(3): Mv[:,3*(t-1)+i,m-1] = (1-t/h)*(-a[:,i])
        MvH = np.conj(np.transpose(Mv,(0,2,1)))
        for q in (2,0,-2):
            A0 = buildv(h,P,q,0.0); Ap = buildv(h,P,q,eps); Am = buildv(h,P,q,-eps)
            B = (Ap-Am)/(2*eps); C = (Ap-2*A0+Am)/eps**2
            A0 = MvH@A0@Mv; B = MvH@B@Mv; C = MvH@C@Mv
            G = np.linalg.inv(A0)
            GB = G@B
            tr = (np.trace(G@C,axis1=1,axis2=2) - np.einsum('pij,pji->p',GB,GB)).real
            tot += (W*tr).sum()
            ev, U = np.linalg.eigh(A0)
            Gh = U@(ev[:,:,None]**-0.5*np.conj(np.transpose(U,(0,2,1))))
            Bh = Gh@B@Gh
            parts[0] += (W*(C[:,m-1,m-1]/A0[:,m-1,m-1]).real).sum()
            parts[1] += (W*np.trace(G[:,:m-1,:m-1]@C[:,:m-1,:m-1],axis1=1,axis2=2).real).sum()
            parts[2] += (W*abs(Bh[:,m-1,m-1])**2).sum()
            parts[3] += (W*2*np.sum(abs(Bh[:,:m-1,m-1])**2,axis=1)).sum()
            parts[4] += (W*np.sum(abs(Bh[:,:m-1,:m-1])**2,axis=(1,2))).sum()
    # p = 0 sector (interior only)
    for q in (2,0,-2):
        if h == 1: break
        p0 = np.zeros(3)
        A0,_,_ = build(h,p0,q,0.0); Ap,_,_ = build(h,p0,q,eps); Am,_,_ = build(h,p0,q,-eps)
        B = (Ap-Am)/(2*eps); C = (Ap-2*A0+Am)/eps**2; G = np.linalg.inv(A0)
        tr = np.trace(G@C - G@B@G@B).real
        tot += tr; parts[1] += np.trace(G@C).real; parts[4] += np.trace(G@B@G@B).real
    f = h/(2*V)
    return f*tot, f*parts
if __name__ == "__main__":
    h = int(sys.argv[1])
    for n in [int(x) for x in sys.argv[2:]]:
        F, Pp = Fh(h, n)
        print(f"h={h} n={n} F={F:.6f} contact_wall={Pp[0]:.5f} contact_v={Pp[1]:.5f} var_ww={Pp[2]:.5f} "
              f"var_wv={Pp[3]:.5f} var_vv={Pp[4]:.5f} 4hI_n?={Pp[2]:.5f}", flush=True)
