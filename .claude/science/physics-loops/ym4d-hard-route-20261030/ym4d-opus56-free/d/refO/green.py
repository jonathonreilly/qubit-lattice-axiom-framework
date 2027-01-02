# G(R) for W = w.1 : Fourier coefficient at R e_3 of (4 sin^2(q1/2)+4 sin^2(q2/2))/lap(q)
# = 4 g(R e_3) - 4 g(R e_3 + e_1), g = lattice Green function of Z^4 = int_0^inf prod_i e^{-2t} I_{x_i}(2t) dt
import math

def ive_seq(nmax, x):
    # e^{-x} I_n(x), n=0..nmax by downward recurrence
    if x == 0.0:
        return [1.0] + [0.0]*nmax
    if x > 2000.0:
        # asymptotic expansion
        out = []
        for n in range(nmax+1):
            mu = 4.0*n*n
            term = 1.0; s = 1.0
            for k in range(1, 30):
                term *= -(mu-(2*k-1)**2)/(k*8.0*x)
                s += term
                if abs(term) < 1e-18: break
            out.append(s/math.sqrt(2*math.pi*x))
        return out
    N = int(max(nmax+20, 20 + 1.5*x**0.5*8 + nmax))
    if N < x**0.5*12+nmax+20: N = int(x**0.5*12+nmax+20)
    a = 0.0; b = 1e-280
    vals = [0.0]*(N+2)
    vals[N+1] = 0.0; vals[N] = b
    for n in range(N, 0, -1):
        vals[n-1] = vals[n+1] + 2.0*n/x*vals[n]
        if vals[n-1] > 1e250:
            for j in range(n-1, N+1): vals[j] *= 1e-250
    s = vals[0] + 2*sum(vals[1:N+1])
    return [v/s for v in vals[:nmax+1]]

def green_pair(Rmax, h=0.01, umin=-9.0, umax=16.0):
    # substitute t = e^u, trapezoid in u
    n = int(round((umax-umin)/h))
    g0 = [0.0]*(Rmax+1); g1 = [0.0]*(Rmax+1)
    for i in range(n+1):
        u = umin + i*h; t = math.exp(u)
        w = h*(0.5 if i in (0,n) else 1.0)*t
        s = ive_seq(max(Rmax,1), 2*t)
        a = s[0]**2; b = s[0]*s[1]
        for R in range(Rmax+1):
            g0[R] += w*a*s[0]*s[R]
            g1[R] += w*b*s[0]*s[R]
    # tails: t<e^umin: only R=0 contributes about e^umin ; large t: integrand ~ (4 pi t)^-2
    T = math.exp(umax); tail = 1/(16*math.pi**2*T)
    g0 = [x+tail for x in g0]; g1 = [x+tail for x in g1]
    g0[0] += math.exp(umin)
    return g0, g1

if __name__ == "__main__":
    g0, g1 = green_pair(40)
    print("g(0) =", g0[0], "(known 0.15493339)")
    print("G(0) =", 4*(g0[0]-g1[0]), "(exact 1/2)")
    for R in list(range(1,13))+[16,20,24,30,40]:
        G = 4*(g0[R]-g1[R])
        print(R, "%.6e" % G, "ratio to 1/(pi^2 R^4): %.5f" % (G*math.pi**2*R**4))
