# GUIDE for row 2299 (floating point; never a proof step).
# Exact 2D SU(2) Wilson torus: Z(n,m)/z0^{nm} = sum_{d>=1} lam_d^{nm}, lam_d = I_d(beta)/I_1(beta).
import mpmath as mp
mp.mp.dps = 40
def lam(beta, dmax=None):
    # lam_d = I_d/I_1 = prod_{k=2}^d r_k, r_k = I_k/I_{k-1} = 1/(2k/beta + r_{k+1}) (backward recurrence;
    # replaces direct besseli calls, which do not converge in mpmath at beta > 1e4). Criteria unchanged.
    b = mp.mpf(beta)
    kmax = int(40 * mp.sqrt(b) + b / 2 + 400)
    r = [mp.mpf(0)] * (kmax + 2)
    for k in range(kmax, 1, -1):
        r[k] = 1 / (2 * k / b + r[k + 1])
    out = [mp.mpf(1)]; l = mp.mpf(1)
    for k in range(2, kmax):
        l *= r[k]; out.append(l)
        if l < mp.mpf(10) ** (-45): break
    return out
def S(beta, A, ls=None):
    ls = ls or lam(beta)
    return mp.fsum(mp.e ** (A * mp.log(l)) for l in ls if l > 0)
def Phi(n, beta):
    ls = lam(beta)
    return 4 * mp.log(S(beta, n * n, ls)) - mp.log(S(beta, 4 * n * n, ls)), ls
print("G1: sum_d lam_d^{n^2} <= exp(Phi/2)")
bad = 0
for n in (2, 4, 8, 16, 32):
    for beta in (0.5, 2, 8, 32, 128, 512, 2048, 8192):
        ph, ls = Phi(n, beta)
        N1 = S(beta, n * n, ls); rhs = mp.e ** (ph / 2)
        ok = N1 <= rhs * (1 + mp.mpf(10) ** -9)
        bad += (not ok)
        print(f" n={n:3d} beta={beta:7} Phi={float(ph):10.5f} N1={float(N1):12.6f} exp(Phi/2)={float(rhs):14.6f} {'ok' if ok else 'VIOLATION'}")
print("G1", "PASS" if bad == 0 else f"FAIL ({bad})")
print("G2: fixed kappa = beta/n^2")
g2 = True
for kappa in (0.25, 1, 4, 16, 64):
    vals = [float(Phi(n, kappa * n * n)[0]) for n in (4, 8, 16, 32)]
    d = abs(vals[3] - vals[2]); g2 &= d < 0.01
    print(f" kappa={kappa:6} Phi(n=4,8,16,32)=", ["%.5f" % v for v in vals], "diff=%.2e" % d)
print("G2", "PASS" if g2 else "FAIL")
p1 = float(Phi(4, 2048)[0]); p2 = float(Phi(4, 8192)[0])
sl = (p2 - p1) / float(mp.log(4))
print("G3: slope at n=4 between beta=2048 and 8192 =", "%.4f" % sl, "PASS" if 1.4 <= sl <= 1.6 else "FAIL")
