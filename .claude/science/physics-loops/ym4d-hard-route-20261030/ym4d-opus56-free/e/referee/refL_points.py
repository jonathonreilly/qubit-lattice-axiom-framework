# Referee L: single values quoted in the report.
#  (1) Appendix 1, step 4, by hand at r = 7/4;  (2) size of K_5 in Lemma 6 when the number k of derivatives may depend on the band (k >= 8);
#  (3) thresholds against ceilings (line 607);  (4) S alone in line 843;  (5) numbers of Lemma P and of its 1/59 version.
import math
from math import log,exp,lgamma,log1p,expm1
r=1.75; u=-6.815/r+2.7/2000
x=exp(u); q=x**r; l=log1p(x); X=x/(1+x); Q=q/(1+q); M=l+abs(u)*Q; k=X-Q; G=M/k
print('(1) x=%.7f q=%.8f M=%.7f k=%.7f G=%.6f T=%.6f'%(x,q,M,k,G,3*r*(1+1/2000)*G))
def triv(n): return (n+1)*2*(2.0+n)**5
def lf(n,k): return lgamma(k+1)+k*log(16.0)-log(2)-k*log(n-1.0) if n>=2 else 0.0
print('(2) K_5 >= %.3g'%sum(triv(n)*exp(min(0.0,min(lf(n,k) for k in range(8,400)))) for n in range(0,6000)))
for nm,t,c in (('E2, d',.024,.0890),('E2, even',.0275,.0890),('E3 with .064',.064,.1661),('E3 with 1/18',1/18,.1661),('E4',1/84,.0399),('2d,3d',.0086,.0300),('d,3d',.092,.3713),('d,4d',.165,1.0),('3d,4d',.0045,.0183)): print('(3) %-14s ceiling/threshold = %.2f'%(nm,c/t))
for nm,ra,fo in (('4/3',4/3,.0061),('3/2',1.5,.0145),('5/3',5/3,.0266),('2',2,.0641),('3',3,.293),('4',4,.668)): print('(4) b/a=%s: exp(fold a/b)-1 = %.5f'%(nm,expm1(fo/ra)))
for c in (91,59):
    h=-expm1(-1/c)/2; xx=(1-math.sqrt(1-4*h))/2; print('(5) 1/%d: x <= %.7f, a = x/(1-x) <= %.7f, (3/2) log(1+a) = %.7f'%(c,xx,xx/(1-xx),1.5*log1p(xx/(1-xx))))
