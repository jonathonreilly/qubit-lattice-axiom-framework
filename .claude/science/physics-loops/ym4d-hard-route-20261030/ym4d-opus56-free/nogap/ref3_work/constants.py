# referee 3: constants used in Theorem 5 and Theorem 6 of attack.md 9.1
from mpmath import mp, mpf, log, exp, sqrt, pi, sin
mp.dps = 30
def X(u):
    E = exp(u) - 1
    return E/(1 + sqrt(1 - E*E))
phi = lambda x: 2*log(1+x) - log(1+x*x)
u = mpf(1)/46
print('X(1/46) =', X(u), ' phi(X(1/46))-1/46 =', phi(X(u))-u)
print('X(1/46)*46 =', X(u)*46, ' (claimed <= .5056)')
print('90 X(1/46) =', 90*X(u))
y = mpf(1)/90
x1 = X(4*log(1+y)); x2 = X(4*log(1+x1)); x3 = X(4*log(1+x2))
print('x_i/y at 1/90:', x1/y, x2/y, x3/y, ' (x3/y)^2 =', (x3/y)**2)
# monotone in y
prev = 0
for k in range(1, 400):
    yy = y*k/399
    a = X(4*log(1+yy)); b = X(4*log(1+a)); c = X(4*log(1+b))
    r = c/yy
    assert r >= prev - mpf(10)**(-20); prev = r
print('x3/y increasing on (0,1/90]: ok, sup =', prev)
print('A2 hypothesis: log(1+x2) < log2/4 :', log(1+x2) < log(2)/4)
C = 2*mpf('83.6')*mpf('.5056')**2
print('2*83.6*.5056^2 =', C, ' log 42.8 =', log(mpf('42.8')), ' log 46 =', log(46))
print('log46 - 3.76 =', log(46)-mpf('3.76'))
print('9 pi^2/22 =', 9*pi**2/22, '  3 pi^2/11 =', 3*pi**2/11, ' 11/(9 pi) =', 11/(9*pi), ' pi/(2*(11/(9pi))) =', pi/(2*(11/(9*pi))))
C0 = 3*pi**2/11
print('angle pi/2 -> |Im beta| =', pi/(2*C0), '; angle pi/4 ->', pi/(4*C0), '; angle pi/8 ->', pi/(8*C0))
# Caratheodory factor with s = R/2, Re f <= 0 : (R+s)/(R-s)
print('Caratheodory factor =', (1+mpf(1)/2)/(1-mpf(1)/2), ' 3*12 =', 36, ' 2*36*8+36*16 =', 2*36*8+36*16)
# worst case over arg f(0): |g(z)| <= sqrt(b^2+25a^2/9)+4a/3 with a=cos t, b=sin t
import math
print('max over arg f(0) of the sharp bound:', max(math.sqrt(math.sin(t)**2+25/9*math.cos(t)**2)+4/3*math.cos(t) for t in [k*math.pi/2/1000 for k in range(1001)]))
# E1, E2
q = 90*X(u)
print('0.036 q^1024 =', mpf('.036')*q**1024, '  2 (61*4.8e-7)^8 =', 2*(61*mpf('4.8e-7'))**8, '  61*2^-13 =', 61*mpf(2)**-13)
