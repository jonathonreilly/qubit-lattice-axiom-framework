#!/usr/bin/env python3
"""Check 2548, guide G5: the source's "gapped jump" control (source lines 18-35), recomputed.  Not a proof step.

Model: one round S^3 per row, pi(dx) = cosh^2(b u) dx / Z, u = x_0, b = log(1/a); kernel density 1 + z h(x) h(y)
w.r.t. pi, z = exp(-m a), h = tanh(b u)/sqrt(d), d = 1 - 1/Z.
Recomputed here, in the limit of a remote far row (period -> infinity after the mesh, as in the source):
  f_j = z^k h(x), the law of x is pi, D = (1 + 2b) I + Hess log(cosh^2(b u)),
  r_j/S_j = <h, A (A + rho a)^{-1} h>, A = grad^* D^{-1} grad on L^2(pi)   (zonal sector, exact for the discretisation)
and compared with the source's upper bound  b^2/(rho a d Z).
Also printed: z/d (must be < 1 for a positive kernel), and the one-site price 1/gap(A) * rho a, the analogue of
c*tau_0 of (V7): in the Wilson case it tends to 0, here it must blow up for the control to be consistent with (V10).
"""
import math
import mpmath as mp

mp.mp.dps = 50
RHO = mp.mpf(1)
MASS = mp.mpf(1)


def run(a, N=3000):
    a = mp.mpf(a)
    b = mp.log(1 / a)
    h = mp.pi / N
    thc = [(k + mp.mpf(1) / 2) * h for k in range(N)]
    thi = [(k + 1) * h for k in range(N - 1)]
    cosh2 = lambda t: mp.cosh(b * mp.cos(t)) ** 2
    # Z = int cosh^2(b cos t) (2/pi) sin^2 t dt
    Z = mp.quad(lambda t: cosh2(t) * 2 / mp.pi * mp.sin(t) ** 2, mp.linspace(0, mp.pi, 41))
    d = 1 - 1 / Z
    z = mp.e ** (-MASS * a)
    top = mp.cosh(b) ** 2
    rho_c = [cosh2(t) / top for t in thc]
    rho_i = [cosh2(t) / top for t in thi]

    def Drad(t):
        u = mp.cos(t)
        return 1 + 2 * b - 2 * b * u * mp.tanh(b * u) + 2 * b ** 2 * mp.sin(t) ** 2 / mp.cosh(b * u) ** 2
    w = [rho_i[k] * mp.sin(thi[k]) ** 2 / (Drad(thi[k]) * h) for k in range(N - 1)]
    m = [rho_c[k] * mp.sin(thc[k]) ** 2 * h for k in range(N)]
    hv = [mp.tanh(b * mp.cos(t)) for t in thc]                 # sqrt(d) h
    c = RHO * a
    # solve (K + c M) u = M hv, K tridiagonal: diag kd, off -w
    kd = [(w[k] if k < N - 1 else 0) + (w[k - 1] if k > 0 else 0) for k in range(N)]
    diag = [kd[k] + c * m[k] for k in range(N)]
    rhs = [m[k] * hv[k] for k in range(N)]
    # Thomas algorithm
    cp = [mp.mpf(0)] * N
    dp = [mp.mpf(0)] * N
    cp[0] = -w[0] / diag[0]
    dp[0] = rhs[0] / diag[0]
    for k in range(1, N):
        den = diag[k] + w[k - 1] * cp[k - 1]
        cp[k] = (-w[k] / den) if k < N - 1 else mp.mpf(0)
        dp[k] = (rhs[k] + w[k - 1] * dp[k - 1]) / den
    u = [mp.mpf(0)] * N
    u[-1] = dp[-1]
    for k in range(N - 2, -1, -1):
        u[k] = dp[k] - cp[k] * u[k + 1]
    S = sum(m[k] * hv[k] ** 2 for k in range(N))
    # r = <f, A u> = <f, f - c u> = S - c <f, u>
    r = S - c * sum(m[k] * hv[k] * u[k] for k in range(N))
    energy = sum(w[k] * (hv[k + 1] - hv[k]) ** 2 for k in range(N - 1))   # <h, A h> (times d)
    bound = b ** 2 / (RHO * a * d * Z)
    return dict(a=a, b=b, Zinv=1 / Z, z_over_d=z / d, ratio=r / S, cheap=energy / (c * S), bound=bound,
                price=c * S / energy)


if __name__ == "__main__":
    print("a          b       1/Z        1/(a Z)    z/d        r/S (exact, discretised)   <h,Ah>/(rho a)   source bound b^2/(rho a d Z)   rho a / Rayleigh(h)")
    for a in ["1e-1", "1e-2", "1e-3", "1e-4", "1e-6", "1e-8", "1e-12"]:
        o = run(a)
        print(f"{float(o['a']):8.0e}  {float(o['b']):6.2f}  {float(o['Zinv']):9.3e}  {float(o['Zinv'] / o['a']):9.3e}  "
              f"{float(o['z_over_d']):9.6f}  {float(o['ratio']):12.5e}           {float(o['cheap']):12.5e}     "
              f"{float(o['bound']):12.5e}             {float(o['price']):12.5e}")
