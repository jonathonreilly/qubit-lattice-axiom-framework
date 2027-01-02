"""Guide only (row 2544). Tests of INPUT section 3 last part, (12) and (13) on explicit spin-two spectra.
Direct radial/energy quadrature (numpy) for (13); Bessel by own trapezoid for the long dyadic orbit."""
import random
import numpy as np
from mpmath import mp, mpf, exp, cosh, quad, findroot, log, sqrt, inf
mp.dps = 25
def K(nu, x):
    x = mpf(x); h = mpf(1)/12; s = exp(-x)/2; k = 1
    while True:
        t = exp(-x*cosh(k*h))*cosh(nu*k*h); s += t
        if t < mpf(10)**(-mp.dps-4)*s: return h*s
        k += 1
def cm(m, w):  # orbit reading of mass m at time w, up to a constant common to all masses times m^? (s-weight included separately)
    return K(3, m*w)/(m*w)**3*m**6 if m*w > mpf(10)**-8 else 8/mpf(w)**6
A = lambda m: cm(m,1)/cm(m,2); Y = lambda m: 6+2*m*K(2,2*m)/K(3,2*m)

print("== section 3: one spectrum with readings (a,G) in the region Psi>1/a and no later dyadic gain")
a = mpf(2)**mpf('10.5'); G = mpf('12.3')
root_eps = mpf('0.02'); M0 = mpf(18)
def soft(w):  # rescaled: u=m*w, soft(w)=w^{-10} int_0^{w*root_eps} 2 u^6 K_3(u) du (first version integrated in m and lost the peak at large w)
    top = min(mpf(w)*root_eps, mpf(70)); pts = [mpf(0)]+[p for p in map(mpf,(1,3,6,12,25,45)) if p < top]+[top]
    return quad(lambda u: 2*u**6*K(3,u) if u > 0 else mpf(0), pts)/mpf(w)**10
def tail(w): return quad(lambda m: 2*m**3*cm(m,w), [M0, M0+2/mpf(w), M0+8/mpf(w), M0+60/mpf(w)])
def gslope(f, w): 
    h = mpf(10)**-8; return -(log(f(w*(1+h)))-log(f(w*(1-h))))/(2*h)
s2, u2 = soft(2), tail(2)
As, Ys = soft(1)/s2, gslope(soft, mpf(2)); Au, Yu = tail(1)/u2, gslope(tail, mpf(2))
wu = mpf(10)**-3*a/Au
a1 = (a-wu*Au)/(1-wu); G1 = (G-wu*Yu)/(1-wu)
k = findroot(lambda m: (A(m)-As)*(G1-Ys)-(a1-As)*(Y(m)-Ys), (mpf('4.7'), mpf('4.9')))
q = (G1-Ys)/(Y(k)-Ys)
def C(w):
    return (1-wu)*((1-q)*soft(w)/s2 + q*cm(k,w)/cm(k,2)) + wu*(tail(w)/u2 if w < 40 else mpf(0))
print(" soft means A,y:", mp.nstr(As,8), mp.nstr(Ys,8), " heavy mass", mp.nstr(k,8), "weight", mp.nstr(q,6), "uv weight", mp.nstr(wu,4))
print(" check readings: a =", mp.nstr(C(1)/C(2),10), "target", mp.nstr(a,10), " G =", mp.nstr(gslope(C, mpf(2)),8))
d = [log(C(mpf(2)**j)/C(mpf(2)**(j+1))) for j in range(0, 45)]
print(" d(1)/log2 =", mp.nstr(d[0]/log(2),8), " max_{1<=j<=44} d(2^j)/log2 =", mp.nstr(max(d[1:])/log(2),8), " last:", mp.nstr(d[-1]/log(2),10))
print(" any later gain:", any(x > d[0] for x in d[1:]))
# (12) on this trapped visit
aa = C(1)/C(2); ok = True
def mu_below(z):  # time-2 probability of m <= z (t=1, x=m^2)
    s = (1-wu)*(1-q)*(quad(lambda u: 2*u**6*K(3,u) if u>0 else mpf(0), [0, 2*min(root_eps, z)])/mpf(2)**10/s2)
    if k <= z: s += (1-wu)*q
    return s
for j in range(2, 20):
    lhs = mu_below(2*log(2*aa)*mpf(2)**-j); rhs = (64/aa)**(j-1)/2
    ok &= lhs >= rhs
print(" (12) at j=2..19:", ok)

print("== (13): random finite spectra, direct radial quadrature")
random.seed(7); rng = np.random.default_rng(7)
def readings(masses, weights, w, r):
    p = np.linspace(1e-6, 80/w, 200001); dp = p[1]-p[0]
    C1 = Cg = C2 = Ch = Pn = 0.0
    for m, c in zip(masses, weights):
        E = np.sqrt(m*m+p*p); f = c*m*m*p**6/E
        e1 = np.exp(-w*E)
        C1 += np.sum(f*e1)*dp; Cg += np.sum(f*E*e1)*dp
        C2 += np.sum(f*np.exp(-2*w*E))*dp; Ch += np.sum(f*np.exp(-w*E/2))*dp
        z = p*r*w; Pn += np.sum(f*e1*np.sinc(z/np.pi))*dp
    return Pn/C1, w*Cg/C1, np.log(C1/C2), np.log(Ch/C1)
worst = [9e9, 9e9, 9e9]
for _ in range(120):
    n = random.randint(1, 4); ms = [10**random.uniform(-2, 1.2) for _ in range(n)]
    cs = [10**random.uniform(-6, 6)*np.exp(m) for m in ms]
    w = 10**random.uniform(-.5, .5); r = random.uniform(0.02, 6**.5)
    P, g, dw, dh = readings(ms, cs, w, r); J = 1-P
    worst = [min(worst[0], J-(1-np.exp(-r*r*dw/6))), min(worst[1], 7/6*r*r*g-J), min(worst[2], 7/3*r*r*dh-7/6*r*r*g)]
print(" smallest margins (lower, middle, upper):", ["%.3e" % v for v in worst])
