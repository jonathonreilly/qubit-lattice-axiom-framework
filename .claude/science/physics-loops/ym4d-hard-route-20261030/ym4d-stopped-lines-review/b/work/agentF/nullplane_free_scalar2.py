# Second test on the free massive scalar: the odd-row identity (2176) of T56 (which with (2170) gives (2172), (2359)),
# and the second-moment sum rule (2418)+(2419): int |y|^2 dtau = (16/9) c Delta_ang  for free massive scalar and Dirac field.
import numpy as np
from scipy.special import jv, kv
import importlib.util, os, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('npfs', os.path.join(here, 'nullplane_free_scalar.py'))
N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
ws, cw, ls, cl, xs, cx = N.ws, N.cw, N.ls, N.cl, N.xs, N.cx

def polys(a, c):
    def dP(P):
        o = {}
        for p, q in P.items():
            o[p-1] = o.get(p-1, 0) + p*q
            o[p-3] = o.get(p-3, 0) + 2*a*q
            o[p+1] = o.get(p+1, 0) - 2*c*q
        return o
    def ev(P):
        def f(r):
            r = np.asarray(r, float); q = np.maximum(r, 1e-3)
            return np.where(r > 1e-3, np.exp(-a/q**2 - c*q**2), 0.0) * sum(v*q**p for p, v in P.items())
        return f
    def shift(P, k, s=1.0): return {p+k: s*q for p, q in P.items()}
    def add(A, B):
        o = dict(A)
        for p, q in B.items(): o[p] = o.get(p, 0) + q
        return o
    P0 = {0: 1.0}; P1 = dP(P0); P2 = dP(P1)
    L = add(P2, shift(P1, -1)); L1 = dP(L); GG = add(P2, shift(P1, -1, -1.0))
    return [ev(P) for P in (P0, P1, L, L1, GG)]

def odd_row(a, c, av):
    g, g1, lap, lap1, G = polys(a, c)
    v = lambda m: np.exp(-av*m**2)*m**2
    Lh = Rh = 0.0
    for x, wx in zip(xs, cx):
        mu2 = 1/(x*(1-x)); m = np.sqrt(ws**2+mu2)
        h = 6*N.bessel_moment(0, 4, g, m)
        z = 1/3-2*x*(1-x)+2/(3*m**2); kap = 2*(0.5-x)*np.sqrt(x*(1-x)); cc = x*(1-x)*ws**2/m**2
        ze = lambda f: N.J0 @ (cw*ws*z*f); et = lambda f: N.J1 @ (cw*ws*(ws/m)*f); ga = lambda f: N.J2 @ (cw*ws*cc*f)
        dz = (2/3)*kv(0, np.sqrt(mu2)*ls)
        y1 = ls*np.sqrt((1-x)/x); y2 = ls*np.sqrt(x/(1-x))
        E = lambda f: x*f(y1)+(1-x)*f(y2); O = lambda f: x*f(y1)-(1-x)*f(y2)
        W = wx*cl*2*ls; vm = v(m)
        Lh += (2/3)*(2*1.5*np.sum(W*ze(m*vm)*ze(h)) + np.sum(W*ls**2*kap**2*(et(m**2*vm)*et(m*h)+et(vm)*et(m**3*h)))) \
              - 1.5*np.sum(W*ls**2*ze(m*vm)*ze(m**2*h)) - np.sum(W*ls**2*ga(m*vm)*ga(m**2*h))/3
        Rh += 24*(-np.sum(W*kap*et(m**2*vm)*O(g1)*dz) - np.sum(W*kap*et(vm)*O(lap1)*dz)
                  + 1.5*np.sum(W*ze(m*vm)*E(lap)*dz) + np.sum(W*ga(m*vm)*E(G)*dz))
    return Lh, Rh

for p in ((0.3, 0.6, 0.30), (0.1, 1.1, 0.15), (1.0, 0.4, 0.5)):
    L, R = odd_row(*p)
    print('(2176)', p, 'left % .10e right % .10e rel.diff % .2e' % (L, R, (L-R)/max(abs(L), abs(R))))

# sum rule, in units C0 = 1 (c_scalar = 1/30, c_Dirac = 6/30), mass 1
t, ct = N.graded(4000, 40.0, 2)
k0 = np.sum(ct*t**3*kv(0, t)**2); k1 = np.sum(ct*t**3*kv(1, t)**2)
X, C = N.gl(200, 0, 1)
A_s = (8/9)*np.sum(C*(X*(1-X))**2)*k0
A_d = 2*(4/9)*np.sum(C*X*(1-X)*((1-2*X)**2*k0 + k1))
lg = np.log(X/(1-X))
D = lambda w: 0.5*np.sum(C*w*(2*X-1)*lg)/np.sum(C*w)
for name, A, c, w in (('scalar', A_s, 1/30, (X*(1-X))**2), ('Dirac', A_d, 6/30, X**3*(1-X)+X*(1-X)**3)):
    # for the pair of legs the weight x on leg 1 and 1-x on leg 2 gives (1/2)(2x-1)log(x/(1-x))
    print(name, 'second moment of tau', A, ' (16/9) c Delta_ang', 16/9*c*D(w), ' Delta_ang', D(w))
