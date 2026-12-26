# agentH: numerical sanity check of the weighted form of row 2055 (1)-(3) and of the averaged count.
# One circle per slice (d = 1, one tangent direction, so G_m = ||D_m||^2 without the factor 3), trivial group.
# Slab kernel K(x,w) = exp(V(x)/2 + beta cos(x-w) + V(w)/2).  Bad slices: a steep bump added to the coordinate-free
# potential of the pin score, i.e. the kernel is composed with a map phi that is steep on a small arc.
import numpy as np
np.set_printoptions(precision=4, suppress=True)
N = 720
s = 2*np.pi*np.arange(N)/N - np.pi          # coordinate of the slice variable
ds = 2*np.pi/N
def run(beta, kappa, steep, width, center=1.0):
    # phi: circle -> circle, phi' = 1 + steep on an arc around `center`, renormalised to total 2 pi
    dphi = 1 + steep*np.exp(-0.5*((np.angle(np.exp(1j*(s-center))))/width)**2)
    dphi *= 2*np.pi/(dphi.sum()*ds)
    # phi by exact Fourier integration of the smooth periodic function dphi - 1
    f = np.fft.fft(dphi-1); k = np.fft.fftfreq(N, 1/N); g = np.zeros(N, complex); nz = k != 0
    g[nz] = f[nz]/(1j*k[nz]); per = np.real(np.fft.ifft(g)); phi = s + per - per[N//2]
    # kernel in the new coordinate; reference measure sigma = phi'(s) ds/2pi would make this a pure relabelling, but we keep
    # sigma = ds/2pi and put the potential V alone, so the chain is a genuinely different one
    V = kappa*np.cos(phi)
    lk = 0.5*V[:,None] + beta*np.cos(phi[:,None]-phi[None,:]) + 0.5*V[None,:]
    K = np.exp(lk); w0 = ds/(2*np.pi)
    lam, vec = np.linalg.eigh(K*w0); lam = lam[::-1]; vec = vec[:, ::-1]; rho = lam/lam[0]
    Om = np.abs(vec[:,0])/np.sqrt(w0)
    # two-ended bridge velocity J(x,z;w) for the left pin
    dxlogK = beta*np.sin(phi[None,:]-phi[:,None])*dphi[:,None]          # d/dx log K(x,w) without the pin potential (constant in w)
    Jmax_un = 0; a_theta = 0
    theta = dphi.copy(); theta /= theta.min()
    idx = sorted(set(range(0, N, 15)) | set(int(i) for i in np.where(np.abs(np.angle(np.exp(1j*(s-center)))) < 0.07)[0]))
    for xi in idx:
        for zi in idx:
            p = K[xi]*K[:,zi]; p = p/(p.sum()*ds)
            sc = dxlogK[xi]; g = p*(sc - (p*sc).sum()*ds)              # d_x p
            # -(p J)' = g  ->  p J = -cumulative integral + c ; choose c to minimise the weighted sup (scan)
            G = np.fft.fft(g); h = np.zeros(N, complex); h[nz] = G[nz]/(1j*k[nz]); F = -np.real(np.fft.ifft(h))
            wt = theta/p                                             # |J| theta(w) = |F + c| wt ; smallest sup over c
            lo, hi = -F.max(), -F.min()
            for _ in range(60):
                m1 = lo + (hi-lo)/3; m2 = hi - (hi-lo)/3
                if np.max(np.abs(F+m1)*wt) < np.max(np.abs(F+m2)*wt): hi = m2
                else: lo = m1
            c = 0.5*(lo+hi); a_theta = max(a_theta, np.max(np.abs(F+c)*wt)/theta[xi])
            lo, hi = -F.max(), -F.min()
            for _ in range(60):
                m1 = lo + (hi-lo)/3; m2 = hi - (hi-lo)/3
                if np.max(np.abs(F+m1)/p) < np.max(np.abs(F+m2)/p): hi = m2
                else: lo = m1
            Jmax_un = max(Jmax_un, np.max(np.abs(F+0.5*(lo+hi))/p))
    out = [Jmax_un, a_theta, rho[1]]
    if a_theta < 0.5:
        q = 2*a_theta/(1+np.sqrt(1-4*a_theta**2)); rows = []
        for m in (1,2,3,4):
            S = np.sum(np.clip(rho[1:],0,None)**(2*m)); rows.append((m, S/(1+S), q**(2*m)))
        out += [q, rows]
    # averaged count: one-ended velocity for P = K(Om .)/(lam0 Om), thermal average over K(x,y)^2 / Tr K^2, weights cancel in the bound
    P = K*Om[None,:]*w0/(lam[0]*Om[:,None]); pd = P/ds
    Kx = K; Z = (K*K).sum()*w0*w0
    avg = 0
    for xi in range(N):
        p = pd[xi]; sc = dxlogK[xi]; g = p*(sc - (p*sc).sum()*ds)
        G = np.fft.fft(g); h = np.zeros(N, complex); h[nz] = G[nz]/(1j*k[nz]); F = -np.real(np.fft.ifft(h))
        # minimise int K^2 (F+c)^2/p^2 over c
        W = K[xi]**2/p**2; c = -(W*F).sum()/W.sum(); avg += (W*(F+c)**2).sum()*w0*w0/Z
    S = np.sum(rho[1:]**2)
    return out, (S/(1+S), avg)
for par in [(0.15, 0.0, 40.0, 0.02), (0.2, 0.0, 40.0, 0.02)]:
    o, a = run(*par)
    print("beta=%.1f kappa=%.1f steep=%.0f width=%.2f" % par)
    print("   unweighted sup |J| = %.3f   weighted envelope a = %.4f   rho_1 = %.4f" % tuple(o[:3]))
    if len(o) > 3:
        print("   q = %.4f ;  (m, s/(1+s), G_m):" % o[3], [(m, float('%.3g' % x), float('%.3g' % y)) for m, x, y in o[4]])
    print("   averaged count: s(2)/(1+s(2)) = %.6g  <=  thermal mean of |J|^2 = %.6g" % a)
