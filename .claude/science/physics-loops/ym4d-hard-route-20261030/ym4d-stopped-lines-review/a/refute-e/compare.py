"""Side facts for the comparison section."""
import math
from fold import thr,P,a0,I,r
b0=.8245;R=r(b0);u=b0/6
print('B_k (1420):',[round((k+1)*R*u**(k-1),7) for k in range(1,6)])
R1=.198682;t1=1+.81600949**2/24
print('crux-mini class (2):',[round(2**k*R1**k*t1**(k-1)/math.factorial(k),7) for k in range(1,6)],' contained:',all(2**k*R1**k*t1**(k-1)/math.factorial(k)<=(k+1)*R*u**(k-1) for k in range(1,80)))
c2=3*I(3,.8165)/I(1,.8165); print('3 I3/I1 at .8165 = %.6f, plus 1/1000 = %.6f, B_2 = %.6f'%(c2,c2+.001,3*R*u))
print('Phi<=1/1000 from D =',thr(4*a0,128*P,3,.001))
# single-plaquette perturbation sizes allowed: homogeneous potential on every plaquette (n=1, |D_X|=4)
mt=min(1e-11/6*math.exp(-10),1e-6/6*math.exp(-10)); cx=1e-14/6*math.exp(-16)
print('homogeneous plaquette term: MT (1406) sup norm <= %.2e ; crux-mini (3) <= %.2e ; effkp at .816 e^-24108/2'%(mt,cx))
# loop of l links counted as l link cells: number per site ~ const; compare weights
for l in (4,6,8,12,20): print('  link-cell loop of',l,'links: MT weight 1e-11 e^{-10 l}=%.1e , crux-mini 1e-14 e^{-4 l}=%.1e'%(1e-11*math.exp(-10*l),1e-14*math.exp(-4*l)))
