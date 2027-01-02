# GUIDE only (floating point, no proof weight).
# Twin: class chain of the Wilson theory on a ring = Brownian motion on [0,pi] killed at the ends
# (heat-kernel limit).  Half-line version: q(al,th) = g(th-al) - g(th+al), g Gaussian of variance tau=1.
# Bridge law nu(th) ~ q(al,th) q(al2,th) on th>0.  Score s = d/d al log q(al,th).
# a^2 = <s,(-L)^{-1} s>_nu, computed from phi'(th) = -(1/nu) int_0^th (s-Es) nu.
import numpy as np
def a_of(al, al2, n=200001, top=None):
    top = top or max(al, al2) + 12.0
    th = np.linspace(1e-9, top, n); d = th[1]-th[0]
    q = lambda a: np.exp(-(th-a)**2/2) - np.exp(-(th+a)**2/2)
    dq = lambda a: (th-a)*np.exp(-(th-a)**2/2) + (th+a)*np.exp(-(th+a)**2/2)
    nu = q(al)*q(al2); Z = nu.sum()*d; nu /= Z
    s = dq(al)/q(al); s = s - (s*nu).sum()*d
    w = s*nu*d
    Il = np.cumsum(w); Ir = -(w.sum() - Il)        # the two agree exactly in exact arithmetic
    Ir = -np.cumsum(w[::-1])[::-1] + w             # stable in the right tail
    k = np.argmax(np.cumsum(nu)*d > 0.5)
    I = np.where(np.arange(n) <= k, Il, Ir)
    mask = nu > 1e-200
    return np.sqrt((I[mask]**2/nu[mask]).sum()*d)
for al in [0.05,0.2,0.5,1,1.5,2,3,5]:
    print(al, [round(float(a_of(al, b)),5) for b in [0.05,0.5,1,2,3,5,8]])
