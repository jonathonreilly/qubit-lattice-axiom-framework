# Column control (row 2205/2229 isolated capped column), scalar and vector conjugation sectors.
# GUIDE ONLY (floating point). Basis: m = 2j. Multipliers a_m = I_{m+1}(b)/I_1(b).
# Scalar sector: F_mn = sum_k (k+1) a_k N(m,n,k); vector sector (m,n>=1):
# F_mn = sum_k (k+1) a_k N(m,n,k) (c_m+c_n-c_k)/(2 sqrt(c_m c_n)), c_m = m(m+2)  [row 2229 item 3].
# Column operator spectrum = spectrum of C^2 F C^2, C = diag(a_m).
import sys, numpy as np
from scipy.special import ive
def mult(b, M):
    return np.array([ive(m+1, b)/ive(1, b) for m in range(0, 2*M+3)])
def mats(b, M):
    a = mult(b, M)
    Fs = np.zeros((M+1, M+1)); Fv = np.zeros((M, M))
    c = lambda m: m*(m+2)
    for m in range(M+1):
        for n in range(M+1):
            s = 0.0; sv = 0.0
            for k in range(abs(m-n), m+n+1, 2):
                s += (k+1)*a[k]
                if m >= 1 and n >= 1:
                    sv += (k+1)*a[k]*(c(m)+c(n)-c(k))/(2*np.sqrt(c(m)*c(n)))
            Fs[m, n] = s
            if m >= 1 and n >= 1: Fv[m-1, n-1] = sv
    C2s = np.diag(a[:M+1]**2); C2v = np.diag(a[1:M+1]**2)
    return a, C2s@Fs@C2s, C2v@Fv@C2v
def run(b, M):
    a, Ds, Dv = mats(b, M)
    es = np.sort(np.linalg.eigvalsh(Ds))[::-1]; ev, vv = np.linalg.eigh(Dv)
    i = np.argmax(ev); mu0 = ev[i]; ov = vv[0, i]**2
    r, r1 = a[1], a[2]
    return dict(b=b, M=M, r=r, r1=r1, lam0=es[0], lam1=es[1], mu0=mu0, trial=Dv[0,0],
                s=r**4*(1-r1), absa=r**4*(1+r1), ov=ov)
if __name__ == "__main__":
    print("beta  M  r  r1  lam0  lam1/lam0  mu0/lam0  trial=r^4(1-r1)  abs=r^4(1+r1)  mu0/abs  mu0/trial  |<e1,phi0>|^2")
    for b in [0.8, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 6.0, 8.0, 16.0, 32.0, 64.0, 128.0, 256.0, 512.0]:
        M = int(12*np.sqrt(b)) + 30
        d = run(b, M); d2 = run(b, M+20)
        assert abs(d['mu0']-d2['mu0']) < 1e-9*d['mu0'] and abs(d['lam1']-d2['lam1']) < 1e-9*d['lam0']
        print("%6.1f %3d %.6f %.6f %.6e %.6e %.6e %.6e %.6e %.4e %.4e %.4e" % (b, M, d['r'], d['r1'], d['lam0'],
              d['lam1']/d['lam0'], d['mu0']/d['lam0'], d['trial'], d['absa'], d['mu0']/d['absa'], d['mu0']/d['trial'], d['ov']))
    print("harmonic limits: mu0/lam0 -> 3-2sqrt2 =", 3-2*np.sqrt(2), "; lam1/lam0 -> (3-2sqrt2)^2 =", (3-2*np.sqrt(2))**2)
