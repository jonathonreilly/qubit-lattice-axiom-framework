from fractions import Fraction as Fr
from price import price, besselUpper, expLower
beta = Fr(812812054, 10**9); x = Fr(200071898, 10**9); c = Fr(4783242978, 10**12)
rho0 = Fr(68502, 10**5)
b = x**14
new = price(x, rho0, Fr(1023, 1000), Fr(22417, 10**6))
noCf = price(x, rho0, Fr(1023, 1000), Fr(22417, 10**6), old=True)
oldt = price(x, rho0, Fr(137, 100), Fr(21, 1000))
print('P new - (c-b)', float(new['P'] - (c - b)))
print('P without C_f tail - (c-b)', float(noCf['P'] - (c - b)), 'pole q', float(noCf['q']))
print('P with row-2178 Q,p - (c-b)', float(oldt['P'] - (c - b)), 'q', float(oldt['q']))
kappa = 2 + Fr(7, 10)*(1 + rho0)
R = (beta/4)/(1 + beta**2/24); h = 4*R**6; f = 4*x**6
Y = kappa*c - Fr(49, 10)*(h + rho0*f) - Fr(77, 20)*(h + f)
Yold = kappa*c
Y163 = kappa*c - Fr(16, 3)*(h + rho0*f)
for name, y in (('Y sharp', Y), ('kappa c (no cube saving)', Yold), ('16/3 saving', Y163)):
    print(name, float(y), 'slack x*expLower - rhi', float(x*expLower(y) - besselUpper(beta)))
