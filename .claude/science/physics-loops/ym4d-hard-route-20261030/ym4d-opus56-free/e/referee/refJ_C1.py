# Test of (1893)/(2158) in the free MASSIVE improved scalar (two-particle states), where P=0 (so C(g)=0) but d_z != 0.
# Every term is computed separately from the definitions; then (i) the balance is printed, (ii) the coefficients are
# re-determined by least squares from several (mu,s_o), without assuming the values 4,1,1,-4/3 ; 24,24,48.
from math import exp, cosh, cos, sin, sqrt, pi, log
import sys

def kn(n, w):                       # K_n by the trapezoidal rule on int_0^oo e^{-w cosh t} cosh(n t) dt
    if w > 700: return 0.0
    h = 0.06; s = 0.5*exp(-w); k = 1
    while True:
        t = k*h; a = w*cosh(t)
        if a > 740: break
        term = exp(-a)*cosh(n*t); s += term
        if term < 1e-18*s and k > 5: break
        k += 1
    return s*h

def jn01(w):                        # J_0, J_1 by the trapezoidal rule on (1/pi) int_0^pi cos(n th - w sin th) dth
    N = int(24 + 1.2*abs(w)); h = pi/N
    s0 = 1.0; s1 = 0.0              # end points: th=0 -> cos0=1, th=pi -> cos(n pi)
    a0 = 0.5*(1+1); a1 = 0.5*(1-1)
    for i in range(1, N):
        th = i*h; ws = w*sin(th)
        a0 += cos(ws); a1 += cos(th-ws)
    return a0/N, a1/N

def g(r):   return exp(-(r*r+1/(r*r)))
def g1(r):  return g(r)*(-2*r+2/r**3)
def g2(r):  return g(r)*((-2*r+2/r**3)**2-2-6/r**4)
def lap(r): return g2(r)+g1(r)/r

def gl(n):                          # Gauss-Legendre nodes
    xs = []; ws = []
    for i in range(1, n+1):
        x = cos(pi*(i-0.25)/(n+0.5))
        for _ in range(100):
            p0 = 1.0; p1 = x
            for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
            dp = n*(x*p1-p0)/(x*x-1); dx = p1/dp; x -= dx
            if abs(dx) < 1e-16: break
        xs.append(x); ws.append(2/((1-x*x)*dp*dp))
    return xs, ws
X20, W20 = gl(28)

# integrals over r of g against K_n : trapezoid in log r
RG = []
hl = 0.04
i = -200
while i*hl < 3.0:
    r = exp(i*hl)
    if r > 1e-3:
        v = g(r)
        if v > 1e-40: RG.append((r, v*r*hl))    # weight includes dr = r dlog r
    i += 1
def hder(s):
    u = sqrt(s); I0 = I1 = I2 = 0.0
    for r, w in RG:
        I0 += w*r*kn(0, u*r); I1 -= w*r*r*kn(1, u*r)/(2*u); I2 += w*r**3*kn(2, u*r)/(4*s)
    h = 6*s*s*I0; hs = 12*s*I0+6*s*s*I1; hss = 12*I0+24*s*I1+6*s*s*I2
    return h, hs, hss

def terms(mu, so):
    h, hs, hss = hder(so); v = sqrt(1-4*mu*mu/so); b = 2*mu*mu/3
    T = [0.0]*7
    for t, wt in zip(X20, W20):
        x = 0.5*(1-v*t); X = x*(1-x); a = 1.0/3-2*X; z = a+b/so; k2 = max(X*so-mu*mu, 0.0); k = sqrt(k2)
        w = wt*0.5*v; c = so-mu*mu/X
        T[0] += w*z*z*h
        # lambda^2 h z : F = a h + b h/s
        F_s = a*hs+b*(hs/so-h/so**2); F_ss = a*hss+b*(hss/so-2*hs/so**2+2*h/so**3)
        T[1] += w*so*z*(-4)*(c*F_ss+F_s)
        # lambda^2 s h z : F = a s h + b h
        F_s = a*(h+so*hs)+b*hs; F_ss = a*(2*hs+so*hss)+b*hss
        T[2] += w*z*(-4)*(c*F_ss+F_s)
        # m_o L_i lambda^2 m h I_i
        T[3] += w*(2*(0.5-x))**2*k2*(-4)*(c*hss+2*hs)
        # exterior data
        R1 = R2 = R3 = 0.0; hr = 0.02; j = int(log(0.05)/hr)
        while True:
            rho = exp(j*hr); j += 1
            if mu*rho > 40 or rho*min(x, 1-x) > 7: break
            r1 = (1-x)*rho; r2 = x*rho
            g_a = g(r1) if r1 > 0.12 else 0.0; g_b = g(r2) if r2 > 0.12 else 0.0
            if g_a < 1e-30 and g_b < 1e-30: continue
            l_a = lap(r1) if g_a else 0.0; l_b = lap(r2) if g_b else 0.0
            d_a = g1(r1) if g_a else 0.0; d_b = g1(r2) if g_b else 0.0
            j0, j1 = jn01(k*rho); q = rho*rho*hr*b*X*kn(0, mu*rho)
            R1 += q*j0*(x*g_a+(1-x)*g_b); R2 += q*j0*(x*l_a+(1-x)*l_b); R3 += q*j1*(x*d_a-(1-x)*d_b)
        T[4] += w*so*z*R1; T[5] += w*z*R2; T[6] += -w*2*(0.5-x)*k*R3      # i*i = -1
    return T

rows = []
for mu, so in [(0.5, 1.6), (0.5, 3.0), (0.8, 4.0), (0.8, 9.0), (1.0, 6.0), (1.0, 12.0), (1.3, 9.0), (0.3, 2.0), (0.3, 0.8), (1.7, 16.0)]:
    T = terms(mu, so); rows.append(T)
    L = 4*T[0]+T[1]+T[2]-4.0/3*T[3]; R = 24*T[4]+24*T[5]+48*T[6]
    print("mu=%.1f s_o=%5.1f  4Lz h z=%+.8e  LHS(1893)=%+.10e  24..,24..,48i.. = %+.10e   rel.diff=%.1e   (without d_z the defect would be %.0f%%)" % (mu, so, 4*T[0], L, R, abs(L-R)/max(abs(L), abs(4*T[0])), 100*abs(L)/abs(4*T[0])))

# least squares for the coefficients (c0 of L_z h z fixed by nothing: normalise the coefficient of s_o L_z lambda^2 h z to 1)
def solve(A, y):
    n = len(A[0]); M = [[sum(r[i]*r[j] for r in A) for j in range(n)]+[sum(r[i]*yy for r, yy in zip(A, y))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[p] = M[p], M[i]
        for k in range(n):
            if k != i:
                f = M[k][i]/M[i][i]; M[k] = [u-f*v for u, v in zip(M[k], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
sc = [max(abs(r[i]) for r in rows) for i in range(7)]
A = []; y = []
for r in rows:
    nrm = max(abs(r[1]), abs(r[2]), abs(r[3]))
    A.append([r[i]/nrm/sc[i] for i in (0, 2, 3, 4, 5, 6)]); y.append(-r[1]/nrm)
c = solve(A, y); c = [ci/sc[i] for ci, i in zip(c, (0, 2, 3, 4, 5, 6))]
print("fitted coefficients (normalised to 1 for s_o L_z lambda^2 h z):")
print("  L_z h z: %.6f [4]   L_z lambda^2 s h z: %.6f [1]   m_o L_i lambda^2 m h I_i: %.6f [-1.333333]" % (c[0], c[1], c[2]))
print("  s_o L_z w(g) d_z: %.6f [24]   L_z w(Lap g) d_z: %.6f [24]   i m_o L_i w(d_i g) d_z: %.6f [48]" % (-c[3], -c[4], -c[5]))
