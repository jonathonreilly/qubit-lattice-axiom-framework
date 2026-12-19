# Guide only (not a proof step). G(r) = r^-8 / log(1/r)^2. From (r^4 B)' = -r^4 G'/3 with B(r0)=0:
# r^4 B(r) = -(1/3) r^4 G(r) - (4/3) int_r^r0 rho^3 G drho + (1/3) r0^4 G(r0).  Print B/G.
import math
def G(r): return r**-8 / math.log(1/r)**2
def integral(r, r0, N=200000):
    a, b = math.log(r), math.log(r0)          # t = log rho, rho^3 G drho = rho^4 G dt
    h = (b - a) / N
    f = lambda t: math.exp(-4*t) / (t*t)      # rho^4 G = rho^-4 / log(1/rho)^2, log(1/rho) = -t
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i*h) for i in range(1, N))
    return s * h / 3
r0 = 0.1
for e in [3, 6, 12, 24, 48]:
    r = 10.0**(-e)
    B = (-(r**4) * G(r) / 3 - 4 * integral(r, r0) / 3 + r0**4 * G(r0) / 3) / r**4
    print(e, round(B / G(r), 6), "  L =", round(math.log(1/r), 2))
