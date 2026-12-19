"""Own check of the 17/20 sectors and patch constants of row 2186."""
from fractions import Fraction as Fr
import math, sys
sys.path.insert(0, '.')
from price86 import *
rho85 = Fr(2, 3)*(1 + Fr(17, 20)**2/24)
rs = Fr(687, 1000); g = 12/13
print('rho85', float(rho85), rho85 <= rs)
# factor table: parity^gamma * visit <= A^a B^b, gamma = 12/13
for z in (Fr(2104, 10000), Fr(21125, 100000)):
    p = float(bias(z)); worst = 0
    for a in range(13):
        for b in range(13):
            if a == b == 0: continue
            par = 0.5**g if a > 0 else ((1 + (2*p - 1)**b)/2)**g
            vis = float(rs)**(max(3*a + 2*b - 4, 0)/2)
            worst = max(worst, par*vis/(float(A86)**a*float(B86)**b))
    G, ratio = green(z, A86, B86)
    print('z', float(z), 'p', p, 'worst factor ratio', worst, 'Q*btw', float(ratio), 'G', float(G))
print('2^-gamma', 0.5**g, '<= 0.5274', 0.5**g <= 0.5274)
# sparse sector
z = Fr(21125, 100000); B0 = Fr(1, 30000); delta = Fr(1, 4000000); eta = Fr(99975, 100000)
G, _ = green(z, A86, B86)
L14 = Lprefix(14, vold)
closed = 8*sum(f(o, i)*z**(2*i) for i in range(2, 15)) + 48*z**29*L14*G
print('closed(z)', float(closed), 'delta*closed', float(delta*closed), '< B0', delta*closed < B0, float(B0))
zp = z*(1 - B0)**8
x = Fr(21, 100)
ratio = float(eta*zp/x)
print('eta z\'/x', ratio, 'm/K threshold 1/', math.log(1/float(delta))/math.log(ratio))
print('B0 eta^15000', float(B0)*float(eta)**15000)
# with the NEW tables for L14 (not used in the note; comparison only)
print('L14 old', float(L14), 'L14 new', float(Lprefix(14, vnew)))
# dense sectors
for (u, lam, et, a1, a2, b2) in ((Fr(1986, 10000), Fr(63, 10), Fr(999, 1000), 32, 33, 5), (Fr(1999, 10000), Fr(26, 10), Fr(99905, 100000), 19, 299, 40)):
    s = lam*Amass(u, 1/(1 - 25*u**2))
    H = x/(u*et)
    print('u', float(u), 's', float(s), 's/(1-2s)', float(s/(1 - 2*s)), 'H', float(H), 'H^a<lam', H**a1 < lam, float(H**a1),
          'H^a2 rho^b2<1', float(H**a2*rho85**b2), ' cost', float(s/(1 - 2*s))*float(et)**15000)
print('19/2820+299/40*2/15', 19/2820 + 299/40*2/15)
alloc = Fr(1, 5000) - (6*Fr(23, 100) + Fr(1, 1000))/2**15 - Fr(1, 45000) - Fr(11, 10**6)
print('allowance', float(alloc))
alloc2 = Fr(1, 5000) - (3 + 6*Fr(23, 100) + Fr(1, 1000))/2**15 - Fr(1, 10**6) - Fr(1, 45000)
print('residualRoom', float(alloc2))
# remainder D bound
print('D/K < ', 40/299*(1 - 19/2820), '2/15 =', 2/15)
# wide pole at target
t14 = 1 - prob[5]/(Fr(1607, 1000) + 1/(1 - rho85))
print('5 t14 2040/9889', float(5*t14*Fr(2040, 9889)))
