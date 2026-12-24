"""CCVII: numerical character coefficients of exp(b chi1/2 + g chi2/3)/normalization against B_k=(k+1)R u^{k-1};
(1423), moments, (1422)."""
import math
from fractions import Fraction as F
from itertools import combinations_with_replacement
be=.8245; u=be/6; t0=1+be**2/24
def rhi(b,n=4):
    w=b/(2*(n+2))
    for k in range(n,0,-1): w=b/(2*(k+1)+b*w)
    return w
R=rhi(be)
N=400
th=[math.pi*(i+.5)/N for i in range(N)]
wt=[2*math.sin(t)**2/N for t in th]      # Haar: (2/pi) sin^2 dtheta on [0,pi]; midpoint rule is spectrally accurate
def chi(k,t): return math.sin((k+1)*t)/math.sin(t)
CH=[[chi(k,t) for t in th] for k in range(0,13)]
def coeffs(b,g,K=12):
    w=[math.exp(b*math.cos(t)+g*(4*math.cos(t)**2-1)/3) for t in th]
    Z=sum(a*c for a,c in zip(w,wt))
    return [sum(a*c*e for a,c,e in zip(w,wt,CH[k]))/Z for k in range(0,K+1)]
worst=[0]*13; arg=[None]*13
gr=[i/40 for i in range(-40,41)]
for bb in gr:
    for gg in gr:
        b=.8*bb; g=gg/64
        c=coeffs(b,g)
        for k in range(1,9):
            r=abs(c[k])/((k+1)*R*u**(k-1))
            if r>worst[k]: worst[k]=r; arg[k]=(b,g)
print('max |c_k|/B_k on |beta|<=.8,|gamma|<=1/64:',[(k,round(worst[k],6),arg[k]) for k in range(1,9)])
# how far gamma may go at beta=.8 and at beta=.8245 before the class (1420) is left
for b in (.5,.7,.8,.81,.82,.8245):
    lo,hi=0,2.
    f=lambda g:max(max(abs(coeffs(s*b,sg*g)[k])/((k+1)*R*u**(k-1)) for k in range(1,9)) for s in (1,) for sg in (1,-1))
    if f(0)>1+1e-12: print('beta',b,'outside already',f(0)); continue
    for _ in range(40):
        m=(lo+hi)/2
        if f(m)<=1: lo=m
        else: hi=m
    print('beta=%.4f: true admissible |gamma| for (1420) up to about %.5f (text uses 1/64=%.5f)'%(b,lo,1/64))
# original Wilson heads in (1420)
print('Wilson at .8245:',max(abs(coeffs(be,0)[k])/((k+1)*R*u**(k-1)) for k in range(1,9)))
# (1422)
H=lambda k:F(1) if k==0 else F(math.factorial(k+1),2*3**(k-1))
for k in range(1,60):
    lhs=(k+1)*R*u**(k-1)*math.factorial(k)/2.**k; rhs=R**k*t0**(k-1)*float(H(k))
    assert lhs<=rhs*(1+1e-12),(k,lhs,rhs)
# (1423) all partitions of 2m into parts <= m, m<=14
cnt=0
def parts(n,mx):
    if n==0: yield (); return
    for a in range(min(n,mx),0,-1):
        for r in parts(n-a,a): yield (a,)+r
for m in range(1,14):
    for pt in parts(2*m,m):
        pr=F(1)
        for a in pt: pr*=H(a)
        assert pr<=H(m)**2,(m,pt); cnt+=1
print('(1423) checked on',cnt,'partitions; (1422) for k<60')
# link weight identity (1424)
for m in range(1,30):
    a=F(2)**m*F(3,2)**(m-1)/math.factorial(m+1)*H(m)   # with t0^{m-1} removed and (2/3)^{m-1} divided out
    assert a==1
# moments: X = |N(0,I_4/3)| ; E X^k >= sqrt(H(k)); tilted covariance 3/5: E' X^k <= 2^k k!
mom=lambda k,s2:(2*s2)**(k/2)*math.gamma(2+k/2)/math.gamma(2)
r1=min(mom(k,1/3)/math.sqrt(float(H(k))) for k in range(0,120)); r2=max(mom(k,3/5)/(2.**k*math.factorial(k)) for k in range(0,120))
print('min E X^k/sqrt(H(k)) =',r1,' max tilted moment/(2^k k!) =',r2)
print('tilt factor per slot',(1-4/3/3)**-2,'=(9/5)^2=',(9/5)**2)
