# Exact 2D SU(2) Wilson theory: neutral levels E_j = -log(I_{2j+1}(b)/I_1(b)) per plaquette, j = 1,2,...
# Transport rate of the lowest neutral level at fixed lattice size: kappa(b) = - d/db log E_1(b).
from math import log
def I(n,x):
    s=0.0; t=(x/2)**n
    f=1.0
    for k in range(1,n+1): f*=k
    t/=f; k=0
    while True:
        s+=t; k+=1; t*=(x/2)**2/(k*(k+n))
        if t<1e-18*s: return s
E=lambda b: -log(I(3,b)/I(1,b))
mx=0
for b in (0.816,1,1.5,2,3,5,8,12,20,40):
    h=1e-5*b; k=-(log(E(b+h))-log(E(b-h)))/(2*h); mx=max(mx,k)
    print('b=%6.3f  E1=%.5f  kappa=%.4f  b*kappa=%.4f'%(b,E(b),k,b*k))
print('largest rate for b>=0.816:',round(mx,3))
