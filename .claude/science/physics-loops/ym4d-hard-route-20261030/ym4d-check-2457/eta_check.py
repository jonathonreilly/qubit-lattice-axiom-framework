# Guide only (floating point, midpoint grids): compare the definitions (230), (248c)-(248d), (266)
# with the closed forms claimed in (230), (248d), (267). Not a proof step.
import numpy as np, sys
def grid(N):
    return (np.arange(N) + 0.5) * 2*np.pi/N - np.pi
def run(N):
    k = grid(N)
    c = 2 - 2*np.cos(k)                      # |z|^2 per axis
    T3 = c[:,None,None] + c[None,:,None] + c[None,None,:]   # three axes
    out = {}
    # 4D quantities by looping over the 4th axis
    G = 0.0; intN_over_D = 0.0
    # (230): N = |z3|^2+|z4|^2, T = |z1|^2+|z2|^2 ; use axes (1,2 | 3,4): T2 + (c3 + c4)
    alpha = 0.0; gamma = 0.0
    T2 = c[:,None,None] + c[None,:,None]      # axes 1,2 ; third index = axis 3
    for c4 in c:
        Nn = c[None,None,:] + c4
        D = T2 + Nn
        G += np.mean(1.0/D)
        alpha += np.mean((1 - Nn/8)**2 / D)
        gamma += np.mean(Nn**2/(16*D) + Nn/16)
    G/=N; alpha/=N; gamma/=N
    out['G'] = G
    out['eta_star_def'] = 0.25 + 4*alpha - gamma
    out['eta_star_closed'] = 4*G - 0.5
    # (248c),(248d): T = 3 axes, N = |z4|^2
    a3 = 0.0; g3 = 0.0
    for c4 in c:
        D = T3 + c4
        a3 += np.mean(2*(1 - c4/4)/D)        # |1+z4/2|^2 = 1 - N/4
        g3 += np.mean((T3 + 3*c4)/D)
    a3/=N; g3/=N
    out['m3_def'] = 0.25 + a3 - g3/4
    out['m3_closed'] = 2*(G - 0.125)
    # (266)-(267) for several h
    om = np.arccosh(1 + T3/2)
    for h in (1,2,3,5,8):
        B = np.sinh(om)/np.sinh(h*om)
        B1 = (B - 1.0/h)/T3
        al = 0.0; ga = 0.0; ch = 0.0; e2 = 0.0
        for kk, c4 in zip(k, c):
            D = T3 + c4
            cosh = np.cos(h*kk)
            al += np.mean(2*(2 + 2*cosh)/(4*D))       # |1+nu|^2 = 2+2cos
            ga += np.mean(2*(2 - 2*cosh)/D)           # |nu-1|^2 = 2-2cos
            ch += np.mean(2*T3*B1*cosh/D)
            e2 += np.mean(2*B*cosh/D)
        al/=N; ga = h + ga/N; ch/=N; e2/=N
        eta_def = 0.25 + al/h - ga/(4*h) + ch
        eta_closed = np.mean(np.exp(-h*om)/np.sinh(h*om))
        # torque-variance form (this check's Ward-identity derivation): int 2 B^2 (g0^2 - gh^2)
        g0 = 1/(2*np.sinh(om)); gh = np.exp(-h*om)/(2*np.sinh(om))
        ward = np.mean(2*B*B*(g0*g0 - gh*gh))
        out['h=%d'%h] = (eta_def, e2, eta_closed, ward, eta_closed*h**3)
    return out
for N in (int(a) for a in sys.argv[1:]):
    o = run(N)
    print('N =', N)
    for key, v in o.items():
        print('  ', key, v)
