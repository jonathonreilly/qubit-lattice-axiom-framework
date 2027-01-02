# Criterion F4 for (23), made explicit: mesh limit first (first-order extrapolation from two halvings), then period.
# Guide only.  Added after the preregistration; uses ratio() and rhs() of ring23.py unchanged.
import sys
sys.path.insert(0,'.')
from ring23 import ratio, rhs
gam=lambda i:1.0/i**2
for t,T in ((2.,1.),(10.,1.),(10.,4.)):
    cut=[rhs(t,T,1.,gam,I) for I in (4000,20000,200000,1000000)]; R=cut[-1]
    print('t=%g T=%g rho=1  right side of (23) with 4e3, 2e4, 2e5, 1e6 modes: %s'%(t,T,' '.join('%.5f'%x for x in cut)))
    for P in (60,240,960):
        v=[ratio(P,a,t,T,1.,gam)[0] for a in (.1,.05,.025)]
        order=(v[0]-v[1])/(v[1]-v[2]); ext=2*v[2]-v[1]
        print('    P=%4d  a=0.1,0.05,0.025: %.5f %.5f %.5f  ratio of differences %.2f (2 = first order)  mesh limit %.5f  minus right side %+.1e'%(P,*v,order,ext,ext-R))
