# Guide only. Direct rational evaluation from the chosen scalar inputs.
from fractions import Fraction as F
from pathlib import Path
import re
S=Path(__file__).resolve().parent
src=(S/'PivotEndpoint.lean').read_text()
for k in ['Us','Ul','Cs','Cl','Js','Z','D','Dp','M','Mp','c','rho','s','beta','x']:
 globals()[k]=F(re.search('^def '+k+r' : Rat := ([0-9]+/[0-9]+)',src,re.M).group(1))
# iteration with (absent,present residue zero) states.
d0=d1=p0=p1=F(0)
for j in range(80):
 d0,d1,p0,p1=tuple(z.limit_denominator(10**14) for z in (
 (D+2*((Us+Ul-Js-Cl)*d0+(Js+Cl)*d1))/(2*s-1),
 (M+2*((Us+Ul-Js-Cl)*d0+(Js+Cl)*d1))/(2*s-1),
 Dp+2*((Us-Js)*p0+Js*p1+(Ul-Cl)*d0+Cl*d1),
 Mp+2*((Us-Js)*p0+Js*p1+(Ul-Cl)*d0+Cl*d1)))
cost=Z+(Us-Cs)*p0+Cs*p1+(Ul-Cl)*d0+Cl*d1
b=x**14
r=beta/12
for k in [10,8,6,4]:r=beta/(k+beta*r)
R=beta/(4+beta**2/6)
h=4*R**6
wu=h+4*x**6
ws=h+4*rho*x**6
y=(2+F(7,10)*(1+rho))*c-F(49,10)*ws-F(77,20)*wu
for name,val in [('D0',d0),('P0',p0),('P',cost),('priceSlack',c-cost-b),('link',c-b-12*h),('Y',y),('besselSlack',x*(1-y+y*y/2-y**3/6)-r)]:
 print(name,float(val))
