"""G12. Own argument N6: 1/(4+k) <= sigma^2(k) <= min(1/4, 1/k), sigma^2 = I_2(k)/(k I_1(k)), k = beta|w| > 0.
Proof idea: r = I_2/I_1 solves r' = 1 - 3r/k - r^2; k/(4+k) is a subsolution, k/4 and 1 are supersolutions.
Fixed before the run: FAIL if either bound is violated at any grid point by more than 1e-40 (60 digits), or if the
Riccati residual by central difference exceeds 1e-15 relative."""
from mpmath import mp, mpf, besseli
mp.dps=60; bad=0; lo=mpf(10); hi=mpf(0); res=mpf(0)
r=lambda k: besseli(2,k)/besseli(1,k)
for e in range(-160,161):
    k=mpf(10)**(mpf(e)/40); s=r(k)/k
    bad+= s<1/(4+k)-mpf(10)**-40; bad+= s>min(mpf(1)/4,1/k)+mpf(10)**-40
    lo=min(lo,s*(4+k)); hi=max(hi,s*max(4,k))
    h=k*mpf(10)**-12; d=(r(k+h)-r(k-h))/(2*h); res=max(res,abs(d-(1-3*r(k)/k-r(k)**2))/abs(d))
print('grid 1e-4..1e4, 321 points, violations',bad); print('min sigma^2 (4+k) = %s, max sigma^2 max(4,k) = %s'%(mp.nstr(lo,8),mp.nstr(hi,8)))
print('Riccati residual, worst relative',mp.nstr(res,3)); bad+= res>mpf(10)**-15; print('FAIL' if bad else 'not refuted')
