# SUPERSEDED by cycle_toy2: the eigen-decomposition here loses all accuracy at improbable slices (rows with beta >= 400 are rounding noise, b=5 at beta=40 is off too).
# agentH: can slice-dependent weights always absorb a T7-type end slice?  Exactly solvable test: one spin per slice, S^2, in a field.
# One-step kernel K(x,y) = exp(h (x0+y0)/2 + beta x.y), slab kernel K^b.  Typical slices are near e0; the slice -e0 is the analogue of the
# reversed patch (the path to a typical slice may unwind in any direction of a circle).  Only the axial sectors m = 0, 1 are needed.
# J2(r) = response at an end slice at distance r from -e0 (turned sideways), lower bound with f = w.v, other end e0.
# J1    = velocity that is needed at middle slices near -e0 when both ends are typical (x = z = e0), from the flux through half discs E_r.
# For every positive weight theta: a^2 >= int_{E_r} d_x p / int_{dE_r} p/J2   (minimum of theta taken at e0).
import numpy as np
from numpy.polynomial.legendre import leggauss
def ive01(z):                                   # exp(-z) I_0(z), exp(-z) I_1(z) by quadrature
    t = (np.arange(64)+0.5)*np.pi/64
    c = np.cos(t); e = np.exp(z[...,None]*(c-1)); return e.mean(-1), (e*c).mean(-1)
def bes(z):                                     # large z needs a finer rule: use asymptotics above 200
    i0 = np.empty_like(z); i1 = np.empty_like(z); s = z < 200
    i0[s], i1[s] = ive01(z[s]); y = z[~s]
    i0[~s] = (1+1/(8*y)+9/(128*y*y))/np.sqrt(2*np.pi*y); i1[~s] = (1-3/(8*y)-15/(128*y*y))/np.sqrt(2*np.pi*y); return i0, i1
def setup(beta, h, n=700):
    x, w = leggauss(n); al = 0.5*np.pi*(x+1); w = w*0.5*np.pi*np.sin(al)          # polar angle, measure sin(al) d al
    c, s = np.cos(al), np.sin(al); z = beta*np.outer(s, s); i0, i1 = bes(z)
    expo = 0.5*h*(c[:,None]+c[None,:]-2) + beta*(np.cos(al[:,None]-al[None,:])-1)
    E = np.exp(expo); return al, w, c, s, E*i0*2*np.pi, E*i1*2*np.pi                # integrated over azimuth with 1 resp. cos
def mpow(A, w, k):                              # k-fold kernel composition, normalised to avoid overflow
    S = np.sqrt(w); M = S[:,None]*A*S[None,:]; lam, U = np.linalg.eigh(0.5*(M+M.T)); lam0 = lam[-1]
    return (U*(np.clip(lam,0,None)**k))@U.T/(S[:,None]*S[None,:])
def run(beta, om, bs):
    h = beta*om*om; al, w, c, s, K0, K1 = setup(beta, h); top = np.linalg.eigvalsh(np.sqrt(w)[:,None]*K0*np.sqrt(w)[None,:])[-1]
    K0 = K0/top; K1 = K1/top; rho = np.linalg.eigvalsh(np.sqrt(w)[:,None]*K1*np.sqrt(w)[None,:])[-1]
    k0 = np.exp(0.5*h*(c-1)+beta*(c-1))/top     # K(e0, y), y at polar angle al
    for b in bs:
        P0 = mpow(K0, w, b-1); P1 = mpow(K1, w, b-1)
        A = P0@(w*k0)                            # K^b(e0, w)  (m = 0)
        B = P1@(w*k0*beta*s)                     # d_v K^b(x,w) at x = e0, coefficient of cos(phi)
        # J2: end slice x at polar angle al, other end e0
        Q0 = mpow(K0, w, b); Q1 = mpow(K1, w, b); R1 = Q1@(w*s*A)/(Q0@(w*A)); J2 = R1/s
        # typical response at x = z = e0 with f = w.v
        typ = np.sum(w*0.5*s*B*A)/np.sum(w*A*A)
        dist = np.pi-al; o = np.argsort(dist); r = dist[o]; p = (A*A)[o]; sc = (B/A)[o]; j2 = J2[o]; wr = w[o]
        num = 2*np.cumsum(wr*p*sc); dr = np.gradient(r); chord = 2*np.cumsum(p/j2*dr); arc = np.pi*np.sin(r)*p/j2
        LB = num/(arc+chord); m = r < 1.2; i = np.argmax(LB[m])
        print("beta=%g omega=%g b=%d (omega b=%.1f): rate^b=%.4f  typical response=%.4f  sup end-slice response=%.3f  every weight: a >= %.3f (at r=%.3f)"
              % (beta, om, b, om*b, rho**b, typ, J2.max(), np.sqrt(LB[m][i]), r[m][i]))
run(40, 0.2, [5, 10, 15, 20])
run(400, 0.1, [10, 20, 30, 40, 50])
run(1600, 0.1, [20, 30, 40, 50])
