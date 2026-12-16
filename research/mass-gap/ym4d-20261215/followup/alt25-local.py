"""Exact rational endpoint checks using AS25's independently enumerated K,J constants."""
from fractions import Fraction as Q
K=Q(1633563704622535988509, 201476156311074679938)
J=Q(13753703113099945693492262443053317404184293, 2922670192455691025936009267126098057236768)
AA=Q(1,2)-2/K
BB=Q(1,24)-4*J/(3*K**4)

# Strong-angle tilted block localization: outside the interval [1.6,2.4].
def ff(x):
    return 2-AA*x+BB*x*x-x**3/720

def df(x):
    return -AA+2*BB*x-x*x/240

xl, xr = Q(8,5)**2, Q(12,5)**2
assert 2*BB-xl/120 > 0 and df(xl)<0
assert df(xr)>0 and df(Q(10))>0  # df concave on [xr,10]
assert ff(xl)>Q(159,100) and ff(xr)>Q(159,100)
print('Outside central ordinary angle (8/5,12/5): exact F endpoint values:',float(ff(xl)),float(ff(xr)), '> 159/100')
