"""Diagnostic: check exact integral of (b nu)' = dnu without FFT noise on BOTH rank-2 and Schrödinger double-well S^1!"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"
import numpy as np

# Check where E[N_b^2] came from in test_rank2_coex.py at D = 36!
n = 1024
th = 2 * np.pi * np.arange(n) / n
h = 1.0 / n
kf = np.fft.fftfreq(n, 1.0 / n); kf[n // 2] = 0.0
Dx = lambda F, ax=0: np.real(np.fft.ifft(1j * (kf[:,None] if (ax==0 and F.ndim==2) else (kf[None,:] if (ax==1 and F.ndim==2) else kf)) * np.fft.fft(F, axis=ax), axis=ax))

raw_eta = np.maximum(np.cos(th) - 0.5, 0.0)**8
eta_m = raw_eta / (np.sum(raw_eta) * h)
eta_p = np.roll(eta_m, n // 2)
u = 18.0

for D in (18, 36, 54):
    m = D // 18
    delta = np.exp(-0.3 * D)
    # Wait: in psi_m = sqrt((1-d^2)eta_m + d^2), what was eps = <psi_m, psi_p>?!
    # On supp(eta_m) (measure 1/3), psi_m ~ sqrt(eta_m) and psi_p = delta => integral = delta * int sqrt(eta_m) ~ O(delta) = exp(-0.3 D)!!
    # NOT delta^2!! Look! psi_m * psi_p ~ sqrt(eta_m) * delta ~ delta (NOT delta^2!!)!
    # So eps ~ delta, whereas nu(neck) = psi_m(neck)^2 = delta^2!!
    # AHA!! eps WAS delta (NOT delta^2!), SO dnu WAS O(D^5 eps^2) = O(D^5 delta^2) ON WELL +,
    # WAIT: ON WELL -, dOm = c * Psi1 ~ (D^4 eps) * psi_p = D^4 delta * delta = D^4 delta^2, TIMES Om ~ sqrt(eta_m) = O(1) => dnu ~ D^4 delta^2?
    # NO!! On well -, Psi1 = - eps e0 + e1 ~ - delta psi_m + delta = O(delta), TIMES Om = O(1), TIMES c = Tp_{10}/(l0-l1) ~ D^4 delta => dnu(well -) ~ D^4 delta^2!
    # CHECK WHAT eps AND Tp_{10}/(l0-l1) ACTUALLY WERE!!
    psi_m = np.sqrt((1.0 - delta**2) * eta_m + delta**2)
    psi_p = np.sqrt((1.0 - delta**2) * eta_p + delta**2)
    eps = float(np.sum(psi_m * psi_p) * h)
    a = np.exp(-u / D); ap = (D**3) * a
    s_orth = np.sqrt(1.0 - eps**2)
    e0, e1 = psi_m, (psi_p - eps * psi_m) / s_orth
    T2 = np.array([[1.0 + a * eps**2, a * eps * s_orth], [a * eps * s_orth, a * (s_orth**2)]])
    Tp2 = ap * np.array([[eps**2, eps * s_orth], [eps * s_orth, s_orth**2]])
    lam, V2 = np.linalg.eigh(T2); lam = lam[::-1]; V2 = V2[:, ::-1]
    if V2[0, 0] < 0: V2[:, 0] *= -1
    l0, l1 = lam[0], lam[1]; r1 = l1 / l0
    Om = V2[0, 0] * e0 + V2[1, 0] * e1
    Psi1 = V2[0, 1] * e0 + V2[1, 1] * e1
    Tp_eig = V2.T @ Tp2 @ V2
    dOm = (Tp_eig[1, 0] / (l0 - l1)) * Psi1
    nu = Om**2; dnu = 2.0 * Om * dOm

    # Exact trapezoidal integration from pi backwards on [0, pi] (avoiding FFT ringing of 1e-16 / 1e-16!):
    # Wait: with FFT on 512 pts, dnu had O(1) values near 0 -> FFT Gibb's/machine-precision floor 1e-16, divided by nu = delta^2 = 1e-14 gave HUGE SPURIOUS b = 100 IN THE NECK!!
    # Let's check max |ac[k]| at k=250 vs delta^2!!
    ac = np.real(np.fft.rfft(dnu)) * (2.0 / n)
    # Instead of FFT (which adds 1e-16 roundoff to dnu everywhere!), integrate dnu directly from pi to th on [pi/2, pi] and from 0 to th on [0, pi/2]:
    # Better: center dnu exactly and use cumulative trapezoidal rule from 0 on [0, pi/2] and from pi backwards on [pi/2, pi]!
    b_nu_exact = np.zeros(n)
    half = n // 2
    # On [0, half]: integrate from 0, Wait: int_0^pi dnu = 0! Let's check int_0^{half} dnu vs -int_{half}^pi dnu:
    # From 0 to j (j <= half//2):
    from scipy.integrate import cumulative_trapezoid
    th_2pi = 2 * np.pi * np.arange(n + 1) / n
    dnu_ext = np.append(dnu, dnu[0])
    # Integrate from 0 up to pi/2, and from pi backwards down to pi/2!
    q1 = n // 4
    q2 = n // 2
    p_left = cumulative_trapezoid(dnu_ext[:q1 + 1], dx=1.0/n, initial=0.0)
    p_right = -cumulative_trapezoid(dnu_ext[q2:q1 - 1:-1], dx=1.0/n, initial=0.0)[::-1]
    print(f"D={D} | delta^2={delta**2:.2e} | eps={eps:.2e} | max|dnu|={np.max(np.abs(dnu)):.2e} | p_left(pi/2)={p_left[-1]:.2e} vs p_right(pi/2)={p_right[0]:.2e} | FFT high-freq noise={np.abs(ac[-5]).max():.2e}")
