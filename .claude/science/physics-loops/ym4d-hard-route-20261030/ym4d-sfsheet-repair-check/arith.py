from fractions import Fraction as Q
def logb0(x, terms=60):
    # rational bounds lo<=log x<=hi, x>0 rational, via 2*atanh(u), u=(x-1)/(x+1)
    x = Q(x); u = (x-1)/(x+1); s = Q(0); p = u
    for k in range(terms):
        s += p/(2*k+1); p *= u*u
    tail = abs(p)/(2*terms+1)/(1-u*u)
    lo, hi = 2*s - 2*tail, 2*s + 2*tail
    return (lo, hi) if lo <= hi else (hi, lo)
def logb(x):
    x = Q(x); k = 0
    while x >= 2: x /= 2; k += 1
    while x < 1: x *= 2; k -= 1
    l2 = logb0(2); r = logb0(x)
    lo = r[0] + (k*l2[0] if k >= 0 else k*l2[1]); hi = r[1] + (k*l2[1] if k >= 0 else k*l2[0])
    return lo, hi
def LOG(x): return logb(x)[1]  # upper
def LOGlo(x): return logb(x)[0]
# basic constants
D4 = 9*27; assert D4 == 243
K0 = Q(7*D4**4, 192); print('K0', float(K0), K0 < 2**32, 2*K0 < D4**4)
# (13) bracket, upper bound at y in [102400,313600]: log y <= log 313600
def br13(y): return 365 + 4*LOG(2*K0) + 240*LOG(40) + 42*LOG(y) + 318*LOG(8)
for y in (102400, 313600):
    b = br13(y); bound = Q(8,7)*b/y
    print('y', y, 'bracket<=', float(b), 'E S_C <=', float(bound))
assert br13(313600) < 2671
assert Q(8,7)*br13(102400)/102400 < Q(3,100)
assert Q(8,7)*br13(313600)/313600 < Q(1,100)
# derivative sign: f(y)=(c+42 log y)/y decreasing if c+42 log y > 42
# (15)
assert Q(2,3*240)*Q(8,7)*br13(313600) < Q(128,15)
# (16) high-y bracket and the 2^32 bracket
hi = 365 + 4*LOG(64) + 240*LOG(40) + 360*LOG(16); print('high bracket', float(hi)); assert hi < 2351
mid = 365 + 4*LOG(2*K0) + 240*LOG(40) + 42*LOG(2**32) + 318*LOG(8); print('mid bracket', float(mid)); assert mid < 3050
for b in (hi, mid):
    assert Q(8,7)*b*Q(2,720) < 10
    print('y*avg diag cov <=', float(Q(8,7)*b*Q(2,720)))
# K0 e^{-t/2^18} <= z^{-39} at t=2^29: log K0 + 39 log(2^28) < 2^11
assert LOG(K0) + 39*28*LOG(2) < 2**11
# I(z)^136 (16 I^26 + z^-39)^4 <= 17^4 z^-360 <= 32^4 (y/16)^-360 : 17<32
# U(1) twin bracket of (13)
pi_hi = Q(355,113)  # > pi
u1 = 365 + 240*(LOG(2)+LOG(pi_hi)) + 120*LOG(8); print('U(1) bracket', float(u1))
# 5D: K0, bracket
D5 = 729; K05 = Q(7*D5**4,192); print('5D K0 log2', float(LOG(K05)/LOGlo(2)))
assert LOG(K05) + 120*36*LOG(2) < 2**19
b5lo = 1823 + 5*LOG(2*K05) + 968*LOG(40) + Q(105,2)*LOG(102400) + Q(2799,2)*LOG(8)
b5hi = 1823 + 5*LOG(64) + 968*LOG(40) + 1452*LOG(16)
print('5D bracket at 102400', float(b5lo), '5D high', float(b5hi))
print('5D y*avg diag cov at 102400', float(Q(8,7)*b5lo*Q(2,3*968)), 'high', float(Q(8,7)*b5hi*Q(2,3*968)))
# (25) arithmetic
for d, N, b0, Delta in [(4,458,88,20),(5,1700,104,26)]:
    m = 3**(d-1); assert (4*d+1)*m-1 == N and 8*(2*d+3) == b0 and 6*d-4 == Delta
    xi = Q(1, 8*Delta**2); s = 2*xi/(1-2*Delta**2*xi); assert s == Q(1,3*Delta**2)
eps = Q(1,108); Linv = 8*(24/eps**3)**26
assert Linv < 2**679
import math
print('log2 L4^-1', math.log2(Linv))
assert 8*458*89 < 2**19 and Q(1,3200) > Q(1,2**12)
# R1 exponent: e^{16 y*6*81} <= 2^{2*7776 y} since e<4; (K0/L)^15 < 2^{15*(32+679)}
assert 16*6*81*2 == 15552 and 15*(32+679) + 19 + 12*15 == 10864
# series identity check at theta=1/2: sum (n+1)^2 theta^n = (1+theta)/(1-theta)^3 = 12
th = Q(1,2); ps = sum((n+1)**2*th**n for n in range(200)); print('series', float(ps), (1+th)/(1-th)**3)
# (11) constants
for d in (4,5):
    lb = 3 + Q(4*d,3); a = Q(1,3**(d-1))
    print(d, 'l*(1/2d+a)', lb*(Q(1,2*d)+a), float(Q(9,8)*lb*(Q(1,2*d)+a)), '< 25/16', Q(9,8)*lb*(Q(1,2*d)+a) < Q(25,16))
# energy per cell
for d,(z,o,t),E in [(4,(216,216,54),365),(5,(1080,1080,270),1823)]:
    v = (2*z+3*o+25*t)*Q(3,20); print(d,'energy', v, v < E)
# negative result: n sin^2(a)/3 * y >= n/192 with a=1/(4 sqrt y), sin a >= a/2
print('neg', Q(1,4)**2*Q(1,4)/3)
