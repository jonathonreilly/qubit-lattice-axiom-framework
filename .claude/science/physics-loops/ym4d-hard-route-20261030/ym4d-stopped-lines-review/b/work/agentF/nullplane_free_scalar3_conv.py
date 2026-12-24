# Convergence study for test 3 (identities (2360), (2185), (2359)) on the free massive scalar.
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import jv, kv
def gl(n, a, b):
    t, c = leggauss(n); return .5*(b-a)*t+.5*(b+a), .5*(b-a)*c
def graded(n, b, p):
    t, c = gl(n, 0., 1.); return b*t**p, b*p*t**(p-1)*c
def polys(a, c):
    def dP(P):
        o = {}
        for p, q in P.items():
            o[p-1] = o.get(p-1, 0)+p*q; o[p-3] = o.get(p-3, 0)+2*a*q; o[p+1] = o.get(p+1, 0)-2*c*q
        return o
    def ev(P):
        def f(r):
            r = np.asarray(r, float); q = np.maximum(r, 1e-3)
            return np.where(r > 1e-3, np.exp(-a/q**2-c*q**2), 0.)*sum(v*q**p for p, v in P.items())
        return f
    sh = lambda P, k, s=1.: {p+k: s*q for p, q in P.items()}
    def add(A, B):
        o = dict(A)
        for p, q in B.items(): o[p] = o.get(p, 0)+q
        return o
    P0 = {0: 1.}; P1 = dP(P0); P2 = dP(P1); L = add(P2, sh(P1, -1))
    return [ev(P) for P in (P0, P1, L, dP(L), add(P2, sh(P1, -1, -1.)))]
def run(a, c, NX, NW, NL, WM, LM=12.):
    th, ct = gl(NX, 0., np.pi/2); xs = np.sin(th)**2; cx = 2*np.sin(th)*np.cos(th)*ct
    ws, cw = graded(NW, WM, 2); ls, cl = graded(NL, LM, 3); rs, cr = gl(700, 0., 7.)
    J = [jv(k, np.outer(ls, ws)) for k in (0, 1, 2)]
    u, u1, f, f1, G = polys(a, c); T = dict.fromkeys(('MqIu', 'qMIf', 'Q1', 'Q2', 'L1', 'R1', 'L2', 'R2'), 0.)
    # transform tabulated once in m, then used by interpolation-free evaluation in chunks
    for x, wx in zip(xs, cx):
        mu2 = 1/(x*(1-x))
        if mu2 > WM**2: continue
        m = np.sqrt(ws**2+mu2)
        h = 6*m**4*(kv(0, np.outer(m, rs)) @ (cr*rs*u(rs))); q = m**2*h
        z = 1/3-2*x*(1-x)+2/(3*m**2); kap = 2*(.5-x)*np.sqrt(x*(1-x)); cc = x*(1-x)*ws**2/m**2
        ze = lambda F: J[0] @ (cw*ws*z*F); et = lambda F: J[1] @ (cw*ws*(ws/m)*F); ga = lambda F: J[2] @ (cw*ws*cc*F)
        dz = (2/3)*kv(0, np.sqrt(mu2)*ls)
        y1 = ls*np.sqrt((1-x)/x); y2 = ls*np.sqrt(x/(1-x))
        E = lambda F: x*F(y1)+(1-x)*F(y2); O = lambda F: x*F(y1)-(1-x)*F(y2); W = wx*cl*2*ls
        MqIu = -np.sum(W*kap*et(m*q)*O(u1)*dz); qMIf = -np.sum(W*kap*et(q/m)*O(f1)*dz)
        qZf = np.sum(W*ze(q)*E(f)*dz); qTu = -np.sum(W*ga(q)*E(G)*dz)
        T['MqIu'] += MqIu; T['qMIf'] += qMIf
        T['Q1'] += np.sum(W*ze(h)*E(f)*dz); T['Q2'] += np.sum(W*ze(q)*E(u)*dz)
        lz = np.sum(W*ls**2*ze(q)**2)
        T['L1'] += 2*np.sum(W*ls**2*kap**2*et(m*q)*et(q/m)); T['R1'] += 3*lz+36*(qZf-2*qTu+2*qMIf)
        T['L2'] += np.sum(W*ls**2*ga(q)**2); T['R2'] += 6*np.sum(W*ze(q/m)**2)+1.5*lz-36*(qZf+2*qTu)
    r = lambda A, B: (T[A]-T[B])/max(abs(T[A]), abs(T[B]))
    print((a, c), 'NX,NW,NL,Wmax=', NX, NW, NL, WM, ' (2360) %.1e  (2185) %.1e  (2359) %.1e %.1e'
          % (r('MqIu', 'qMIf'), r('Q1', 'Q2'), r('L1', 'R1'), r('L2', 'R2')), flush=True)
for a, c in ((1.0, .4), (.3, .6), (.1, 1.1)):
    for g in ((48, 420, 420, 60.), (72, 700, 700, 120.), (96, 1100, 1000, 220.)):
        run(a, c, *g)
