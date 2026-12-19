# Independent exact-rational rebuild of the constants of row 2486 (cmtey-crux-astra63-mini.md).
# Written from the text of the return, not from its Lean file. Fractions only for the proof-relevant checks;
# mpmath Bessel values are printed as GUIDES.
from fractions import Fraction as Fr
import math

b0 = Fr(816009490, 10**9)
x  = Fr(20065024, 10**8)
c0 = Fr(45458565, 10**10)
t0 = 1 + b0**2/24
rho = 2*t0/3
h  = 4*(b0/(4*t0))**6
f  = 4*x**6
p  = Fr(26315, 10**6)
Q  = Fr(1607, 1000)
t  = 1 - p/(Q + 1/(1-rho))
w  = x*Fr(1001,1000)
C  = Fr(458, 10**5); b = Fr(1, 10**5); d = Fr(1, 40000)
beta = Fr(8165, 10**4); R = Fr(198682, 10**6)
ws = h + rho*f; wu = h + f
s = (1+rho)*C - 7*ws - wu/2
u = 2*C - 15*wu/2
Y = (Fr(1,2)+Fr(2,50))*s + u + 4*wu
def hi(z): return z/(4 + z**2/(6 + z**2/8))
def lowExp(z): return 1 - z + z**2/2 - z**3/6
zeta = Fr(1,10**14); eta = Fr(1,10**8); delta = Fr(2,10**6)

def show(name, lhs, rhs, rel='<'):
    ok = {'<': lhs < rhs, '<=': lhs <= rhs, '>': lhs > rhs}[rel]
    print(f"{name:55s} {float(lhs):.12g} {rel} {float(rhs):.12g}  margin={float(rhs-lhs) if rel in '<=' else float(lhs-rhs):.4g}  {'OK' if ok else 'FAIL'}")

print("--- first-entrance (1) ---")
show("5 x t <= 1", 5*x*t, Fr(1), '<')
show("5 w t < 1", 5*w*t, Fr(1), '<')
hit = 4*t0*6*w*(1+Q*(1-rho))
show("hit price at w < 15/2", hit, Fr(15,2))
unm = hit/(rho*(1-5*w*t))
show("unrestricted sum at w < 10000", unm, Fr(10000))
hitx = 4*t0*6*x*(1+Q*(1-rho))
print("hit price at x (1):", float(hitx))
print("--- Bessel / caps ---")
show("hi(0.8165) < R", hi(beta), R)
show("beta/4 < R t0", beta/4, R*t0)
show("h < 4 R^6", h, 4*R**6)
show("0 < Y", Fr(0), Y, '<')
show("R < x lowExp(Y+d)", R, x*lowExp(Y+d))
print("Y =", float(Y), " Y+d =", float(Y+d), " log(x/R) =", math.log(float(x/R)))
print("--- footprint / rooted ---")
show("12h+b < C", 12*h+b, C)
show("wu/2 < ws", wu/2, ws)
show("ws <= wu", ws, wu, '<=')
show("0<s", Fr(0), s); show("0<u", Fr(0), u)
show("(1+2/50)s+u+15wu/2+C < 1/40", (1+Fr(2,50))*s+u+15*wu/2+C, Fr(1,40))
show("2s/50+2C < 1/40", 2*s/50+2*C, Fr(1,40))
show("rho c0 + delta < rho C", rho*c0+delta, rho*C)
show("(c0+delta)/(1-s) < C-b", (c0+delta)/(1-s), C-b)
print("--- ordinary / components ---")
show("c0+40x^8+3728x^12 < 1/100", c0+40*x**8+3728*x**12, Fr(1,100))
show("1/500 < 32 x^6", Fr(1,500), 32*x**6)
show("15/4+1/40+1/10+10000 zeta < 4", Fr(15,4)+Fr(1,40)+Fr(1,10)+10000*zeta, Fr(4))
show("16*4*8000 zeta < eta", 16*4*8000*zeta, eta)
show("eta/(1/11-eta)^2 < delta", eta/(Fr(1,11)-eta)**2, delta)
print("--- cell class (5) ---")
e_lo = Fr(8,3)
show("7/((8/3)^36-16384) < zeta", 7/(e_lo**36-16384), zeta)
print("exact e^36 version:", 7/(math.exp(36)-16384))
print("--- fold (4) ---")
# 128 C D^4 e^{-D/160000} at D=10^9 ; log10 value
D = 10**9
val_log10 = math.log10(128*float(C)) + 4*9 - (D/160000)/math.log(10)
print("log10 of 128 C D^4 e^{-D/160000} at D=1e9:", val_log10)
print("--- adjoint (xi chi_2) ---")
a = beta**2/4
upper2 = beta**2/16*(1+(a/4)/(1-a/10))/(1+a/2+a**2/12)
show("upper2 + 1/2000 < R^2 t0", upper2+Fr(1,2000), R**2*t0)
# Original row-2186 per-face exponent for comparison
Yorig = (2+Fr(7,10)*(1+rho))*c0 - 49*ws/10 - 77*wu/20
print("--- comparison with row 2186 ---")
print("Y_orig(row 2186, c=c0) =", float(Yorig), " new Y+d =", float(Y+d))
try:
    import mpmath as mp
    mp.mp.dps = 40
    for z in [mp.mpf('0.816009490'), mp.mpf('0.8165')]:
        r = mp.besseli(2,z)/mp.besseli(1,z)
        print(f"GUIDE I2/I1({z}) = {r}")
    z = mp.mpf('0.8165'); r = mp.besseli(2,z)/mp.besseli(1,z)
    print("GUIDE R - I2/I1(0.8165) =", mp.mpf(198682)/10**6 - r)
    print("GUIDE x*exp(-(Y+d)) - R =", mp.mpf(x.numerator)/x.denominator*mp.e**(-(mp.mpf((Y+d).numerator)/(Y+d).denominator)) - mp.mpf(198682)/10**6)
    # largest beta with I2/I1(beta) <= R and beta/4 <= R t0
    print("GUIDE 4 R t0 =", float(4*R*t0))
except ImportError:
    print("mpmath not available")
