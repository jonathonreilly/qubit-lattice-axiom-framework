# Third test on the free massive scalar: exchange symmetry (2185) in the form (2360) and Q(f,Lap f)=Q(Lap f,f),
# then the quadratic identity (2359), both lines, with q = S h_u, f = Lap u.
import numpy as np, importlib.util, os
from scipy.special import kv
here = os.path.dirname(os.path.abspath(__file__))
def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(here, name + '.py'))
    M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M); return M
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    N = load('nullplane_free_scalar'); N2 = load('nullplane_free_scalar2')
ws, cw, ls, cl, xs, cx = N.ws, N.cw, N.ls, N.cl, N.xs, N.cx
for a, c in ((0.3, 0.6), (0.1, 1.1), (1.0, 0.4)):
    u, u1, f, f1, G = N2.polys(a, c)          # u, u', f = Lap u, f', u''-u'/r
    T = dict.fromkeys(('MqIu', 'qMIf', 'Q1', 'Q2', 'L1', 'R1', 'L2', 'R2'), 0.0)
    for x, wx in zip(xs, cx):
        mu2 = 1/(x*(1-x)); m = np.sqrt(ws**2+mu2)
        h = 6*N.bessel_moment(0, 4, u, m); q = m**2*h
        z = 1/3-2*x*(1-x)+2/(3*m**2); kap = 2*(0.5-x)*np.sqrt(x*(1-x)); cc = x*(1-x)*ws**2/m**2
        ze = lambda F: N.J0 @ (cw*ws*z*F); et = lambda F: N.J1 @ (cw*ws*(ws/m)*F); ga = lambda F: N.J2 @ (cw*ws*cc*F)
        dz = (2/3)*kv(0, np.sqrt(mu2)*ls)
        y1 = ls*np.sqrt((1-x)/x); y2 = ls*np.sqrt(x/(1-x))
        E = lambda F: x*F(y1)+(1-x)*F(y2); O = lambda F: x*F(y1)-(1-x)*F(y2)
        W = wx*cl*2*ls
        MqIu = -np.sum(W*kap*et(m*q)*O(u1)*dz); qMIf = -np.sum(W*kap*et(q/m)*O(f1)*dz)
        qZf = np.sum(W*ze(q)*E(f)*dz); qTu = -np.sum(W*ga(q)*E(G)*dz)
        T['MqIu'] += MqIu; T['qMIf'] += qMIf
        T['Q1'] += np.sum(W*ze(h)*E(f)*dz); T['Q2'] += np.sum(W*ze(q)*E(u)*dz)
        lz = np.sum(W*ls**2*ze(q)**2)
        T['L1'] += 2*np.sum(W*ls**2*kap**2*et(m*q)*et(q/m))
        T['R1'] += 3*lz + 36*(qZf - 2*qTu + 2*qMIf)
        T['L2'] += np.sum(W*ls**2*ga(q)**2)
        T['R2'] += 4*1.5*np.sum(W*ze(q/m)**2) + 1.5*lz - 36*(qZf + 2*qTu)
    rel = lambda A, B: (T[A]-T[B])/max(abs(T[A]), abs(T[B]))
    print((a, c), '(2360) %.1e' % rel('MqIu', 'qMIf'), ' Q-symmetry %.1e' % rel('Q1', 'Q2'),
          ' (2359) line1 %.1e line2 %.1e' % (rel('L1', 'R1'), rel('L2', 'R2')),
          ' sizes', ' '.join('% .3e' % T[k] for k in T))
