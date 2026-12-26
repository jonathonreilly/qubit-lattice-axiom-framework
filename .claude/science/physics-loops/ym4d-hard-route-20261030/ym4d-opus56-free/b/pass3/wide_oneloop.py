# One-loop curvature of the effective potential of the holonomy angle theta of the loop in direction 2 (P_2 = exp(i theta sigma_3)), at theta = pi/2,
# for a thin direction of n2 sites, three infinite directions; SU(2) Wilson action beta*sum(1 - tr/2).
# V(theta) = 2 sum_k int d^3p/(2pi)^3 log( eps(p) + 4 sin^2((2 pi k + 2 theta)/(2 n2)) )  per (x1,x3,x4) site,
# kinetic term (beta/(2 n2)) (d theta)^2 per site and direction.
# Tree level: theta - pi/2 is antiperiodic in x1 (twist), so its lowest eigenvalue is 4 sin^2(pi/(2 n1)).
# Stability of the flat vacuum of Theorem W needs 4 sin^2(pi/(2 n1)) > -V''(pi/2) n2/beta.
import numpy as np
from math import pi, sin, asinh, sqrt
def V2(n2, L=64):
    q = 2*pi*(np.arange(L)+0.5)/L
    c = 2-2*np.cos(q)
    E = c[:,None,None]+c[None,:,None]+c[None,None,:]
    s = 0.0
    for k in range(n2):
        a = (2*pi*k + pi)/n2          # angle p_2 at theta = pi/2;  d p_2/d theta = 2/n2
        m = 2-2*np.cos(a); m1 = 2*np.sin(a)*(2/n2); m2 = 2*np.cos(a)*(2/n2)**2
        s += 2*np.mean(m2/(E+m) - (m1/(E+m))**2)
    return s
for n2 in (1,2,3,4):
    v = V2(n2); print("n2=%d  V''(pi/2) = %.4f  ->  critical n1 = %.2f sqrt(beta);  aspect n1/n2 = %.2f sqrt(beta)  (continuum value sqrt(3 pi^2/4)=%.2f)"
        % (n2, v, pi/sqrt(-v*n2), pi/sqrt(-v*n2)/n2, sqrt(3*pi*pi/4)))
    for beta in (2,2.5,3,4,8):
        r = -v*n2/beta
        n = 1
        while 4*sin(pi/(2*n))**2 > r: n += 1
        out = []
        for n1 in range(max(2,n-2), n+1):
            d = 4*sin(pi/(2*n1))**2 - r
            out.append("n1=%d: %s" % (n1, ("omega=%.3f"%(2*asinh(sqrt(d)/2))) if d > 0 else "UNSTABLE"))
        print("   beta=%-4g first unstable n1 = %d   (%s)" % (beta, n, ", ".join(out)))
