"""Own recomputation of FirstPrice.lean's witness (old tables only) and load-bearing tests of the final price."""
from fractions import Fraction as Fr
import sys
sys.path.insert(0, '.')
from price86 import *
beta = Fr(813210, 10**6); x = Fr(200118, 10**6); c = Fr(47074, 10**7)
rho = Fr(2, 3)*(1 + beta**2/24)
t = 1 - Fr(22417, 10**6)/(Fr(1023, 1000) + 1/(1 - rho))
w = 25*x**2; q = w*t**2
front = sum(w**j for j in range(5)); allT = front + w**5/(1 - q)
before = lambda k: front + w**5*(1 - q**(k - 5))/(1 - q)
z = Fr(2101, 10000)
G489, _ = green(z, Fr(617, 1000), Fr(964, 1000))
markHigh = 6*z**29*Lprefix(14, vold)*489
marked = d(z_, 24)*x**48*before(106) + markHigh*(x/z)**260
U = 2*(sum(f(o, i)*x**(2*i) for i in range(2, 29)) + d(o, 29)*x**58*allT) - 48*x**6
C = min(U, 2*(sum(f(v_, i)*x**(2*i) for i in range(2, 24)) + d(v_, 24)*x**48*allT) - 48*x**6)
J = min(U, 2*(sum(min(f(o, i) - (24 if i == 3 else 0), d(v_, i))*x**(2*i) for i in range(2, 24)) + d(v_, 24)*x**48*allT))
H = 4*(sum(peak(i)*x**(2*i) for i in range(4, 11)) + sum(d(z_, i)*x**(2*i) for i in range(11, 24)) + marked)
Z = 2*(sum(f(z_, i)*x**(2*i) for i in range(2, 24)) + marked)
pair = 32*(1 - rho**4)*x**8 + 1152*(1 - rho**6)*x**12
P = Z + U*(H + 32*x**6)/(1 - 2*U) + (4*x**4 - 32*x**6)*(C + 2*U*J/(1 - 2*U)) - pair
b = x**14; R = (beta/4)/(1 + beta**2/24); h = 4*R**6; fc = 4*x**6
ws = h + rho*fc; wu = h + fc
Y = (2 + Fr(7, 10)*(1 + rho))*c - Fr(49, 10)*ws - Fr(77, 20)*wu
print('FirstPrice: G(2101e-4, row2182 consts)', float(G489), 'markHigh', float(markHigh), '< 2.11', markHigh < Fr(211, 100))
print('  U', float(U), 'P', float(P), 'c-P-b', float(c - P - b), 'bessel slack', float(x*expLower(Y) - besselUpper(beta)), 'Y', float(Y))
print('  q', float(q), '2U', float(2*U))
# load-bearing tests of the final witness
beta = Fr(816009490, 10**9); x = Fr(20065024, 10**8); c = Fr(45458565, 10**10)
base = price(beta, x, c, verbose=False)
print('final slack c-P-b', float(base['slackP']))
nr = price(beta, x, c, verbose=False, refunds=False)
print('without any short refund: c-P-b', float(nr['slackP']))
print('  refund parts: pair', float(base['pair']), 'known', float(base['known']))
nw = price(beta, x, c, verbose=False, Qw=None) if False else None
