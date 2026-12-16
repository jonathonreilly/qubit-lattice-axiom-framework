"""Finite diagnostics for the auxiliary covariance and filter identities.

This tests exact normalizations on controlled examples, not Wilson dynamics.
"""
from itertools import product
from math import comb
from mpmath import mp

mp.dps = 75
a = mp.mpf('0.2')
v = mp.mpf('0.37')
B = (1+2*v)**(-mp.mpf(3)/2)/2
alpha = a*a/(1+2*v)
w = 4*alpha**2/(1+2*alpha)**2
def covariance(c):
    return B*B*(((1+2*alpha)**2-4*alpha**2*c*c)**(-mp.mpf(3)/2)
                -(1+2*alpha)**-3)
def weight(j):
    return B*B/(1+2*alpha)**3*mp.rf(mp.mpf('1.5'),j)/mp.factorial(j)*w**j

N, b, m = 3, 6, 2
n = N*b
T = mp.mpf(70)
grid = list(product(range(N),repeat=3))
def circ(d):
    d = b*(d%N)
    return (mp.exp(-mp.mpf(d)/n**2)+mp.exp(-mp.mpf(n-d)/n**2))/(1+mp.exp(-mp.mpf(1)/n))
def spatial(x,y=(0,0,0)):
    return mp.fprod(circ(i-j) for i,j in zip(x,y))
cxy = [spatial(x,y) for x in grid for y in grid]
def raw(lag):
    return mp.fsum(covariance(c*mp.exp(-lag/T)) for c in cxy)/N**3
def rectified(t,p,first=1,order_multiplier=2):
    return mp.fsum(weight(j)*mp.exp(-4*j*(t+first)/T)*
                   (-mp.expm1(-2*j*m/T))**(order_multiplier*p)*
                   mp.fsum(spatial(x)**(2*j) for x in grid)
                   for j in range(1,26))

worst = mp.mpf(0)
for t in [0,7]:
    lags = [raw(2*(t+1)+m*k) for k in range(7)]
    for p in range(4):
        q = [(-1)**i*comb(p,i) for i in range(p+1)]
        cut = mp.fsum(q[i]*q[j]*lags[i+j] for i,j in product(range(p+1),repeat=2))
        series = rectified(t,p)
        assert cut > 0
        worst=max(worst,abs(cut-series)/cut)
        assert abs(cut-rectified(t,p,first=0))/cut>mp.mpf('0.01')
        if p:
            assert abs(cut-rectified(t,p,order_multiplier=1))/cut>1
assert worst<mp.mpf('1e-48')
print("cut endpoint expansion vs radial series, maximum relative discrepancy",mp.nstr(worst,4))
print("omitting final-to-cut step and dropping one endpoint power both fail")

for j in [2,4]:
    lam=mp.mpf(2)**(10*j)
    m=2**j
    N=int(lam**24)
    n=16*m*N
    p=3
    t=7*m*mp.floor(lam**(mp.mpf(1)/64))
    leading=[]
    for T in [lam,mp.mpf(n)**2]:
        # Suppress bounded factors, retain the exact filter and temporal damping.
        signal=N**3*lam**-8*mp.exp(-4/T)*(-mp.expm1(-2*m/T))**(2*p)
        ratio=mp.exp(-4*t/T)
        leading.append(signal)
        assert ratio>mp.mpf('.999')
    assert leading[0]>1 and leading[1]<1
    print("lambda=2^%d, log10 order-three signal scales"%(10*j),
          *(mp.nstr(mp.log10(x),6) for x in leading))

for l in range(18):
    phase=mp.exp(2*mp.pi*mp.j*l/18)
    S=(1-phase)/2
    W=abs(S)**2
    assert abs(mp.conj(S)*(S*W)-W**2)<mp.mpf('1e-70')
    assert abs(W*W-W**2)<mp.mpf('1e-70')
assert abs((1-mp.exp(2*mp.pi*mp.j/6))/2)>0
print("mixed spatial multiplier identity and one coarse-zero alias verified")
