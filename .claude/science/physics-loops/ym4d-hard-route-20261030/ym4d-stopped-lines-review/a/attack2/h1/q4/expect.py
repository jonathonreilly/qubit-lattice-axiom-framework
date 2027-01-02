# strong-coupling expectation for the measured nodes. F ~ 2 Tr(C^2)/M^2 with C = covariance of the short circuits in the slice measure at coupling bs.
# circuits on the 3^3 torus: 27 triangles, 81 squares, 324 pentagons (1148 hexagons and 351 pairs of triangles only roughly).
from math import sqrt
def I(n,x):
    t=1.0
    for k in range(1,n+1): t*=x/2/k
    s=t
    for k in range(1,60): t*=(x/2)**2/(k*(k+n)); s+=t
    return s
r=lambda n,b:I(n+1,b)/I(1,b)
def F(s,bs):
    u=r(1,s); v=r(1,bs) if bs>0 else 0.0; w=r(2,bs) if bs>0 else 0.0
    mean=2*v*(1+2*v**4) ; var=1+3*w-mean**2                      # one plaquette in the slice, small surface correction
    S=27*u**6+(81*var**2+648*(v**2+v**4))*u**8+324*(1+2*v*v+4*v**4)*u**10+(1148+351)*u**12
    M=1+81*u**4*mean**2
    return 2*S/M**2-27*u**12
h=1e-4
def d(s,bs,both):
    return (F(s+h,s+h)-F(s-h,s-h))/(2*h) if both else (F(s+h,bs)-F(s-h,bs))/(2*h)
print("F(.85) expected about %.5f ; measured path 1 0.00474 +- 0.00023, path 2 0.00585 +- 0.00049"%F(.85,.85))
rows=[("path 1",.81838977,.85,0,.030196,.001035),("path 1",.68686955,.85,0,.011962,.000971),("path 1, run 1",.46166644,.85,0,-.000296,.000627),("path 1, run 2",.46166644,.85,0,.001012,.000609),("path 1, run 3",.46166644,.85,0,324*(.114660428-.114658412),324*sqrt(1.51e-6**2+1.18e-6**2)),
 ("path 2",.81838977,0,1,.032493,.002013),("path 2",.68686955,0,1,.015037,.001724),("path 2",.46166644,0,1,.001916,.001261),("bs=0",.81838977,0,2,.025645,.001659)]
c=0
for n,s,bs,b,m,e in rows:
    x=.027912 if b==2 else d(s,bs,b); p=(m-x)/e; c+=p*p; print("%-14s s=%.4f measured %9.6f +- %.6f expected %.6f pull %+.2f"%(n,s,m,e,x,p))
print("chi2 = %.1f for %d values"%(c,len(rows)))
