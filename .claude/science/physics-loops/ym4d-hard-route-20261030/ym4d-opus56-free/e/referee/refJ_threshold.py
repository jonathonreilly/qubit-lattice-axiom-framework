# refJ_threshold.py (referee J): exact linear algebra behind the threshold on the coefficient kappa in C(g) = -kappa L_z P h z.
# Unknown numbers, all from pairing (1893) with h (paired output h z):
#   n = ||h z||^2 , p = <hz,Phz> , M = ||calM lambda h z||^2 , I = ||lambda I m h||^2 , R = Re<h,G(g)> ,
#   c = <hz, (1/2)[lambda,[S,lambda]] hz>.
# (1893) paired:  4(n-p) + 2(M-c) - (4/3) I = -kappa p + 24 R .   ||h||^2 = (3/2) n .   D = ||h||^2 - I .
from fractions import Fraction as Q
import random
random.seed(5)
def D(n,p,M,c,R,kappa):
    I=Q(3,4)*(4*(n-p)+2*(M-c)+kappa*p-24*R)
    return Q(3,2)*n-I
def rnd(): return Q(random.randint(0,40),random.randint(1,9))
ok1=ok2=ok3=True
for _ in range(20000):
    n=rnd()+1; p=n*Q(random.randint(0,12),12); M=rnd(); R=rnd()-rnd(); k=Q(random.randint(0,24),4)
    # (i) equality in (1490) and P a projection, P=1_{lambda=0}:  c = n-p
    if D(n,p,M,n-p,R,k)!=18*R-Q(3,2)*M+(Q(3,2)-Q(3,4)*k)*p: ok1=False
    # (ii) only "<=" in (1490), P a projection: 0<=c<=n-p
    c=(n-p)*Q(random.randint(0,10),10)
    if D(n,p,M,c,R,k)>18*R-Q(3,2)*M+(Q(3,2)-Q(3,4)*k)*p: ok2=False
    # (iii) only "<=" in (1490), nothing about P except 0<=P<=1, kappa=4: 0<=c<=n
    c=n*Q(random.randint(0,10),10)
    if D(n,p,M,c,R,Q(4))>18*R-Q(3,2)*M: ok3=False
print('(i)   D = 18R-(3/2)M+(3/2-3kappa/4)p with equality in (1490), P=1_{lambda=0}      :',ok1)
print('(ii)  D <= same right side with only the upper half of (1490), P=1_{lambda=0}     :',ok2)
print('(iii) kappa=4, only the upper half of (1490), no property of P: D <= 18R-(3/2)M   :',ok3)
print('kappa=4 coefficient of ||Phz||^2:',Q(3,2)-Q(3,4)*4,'; sign changes at kappa =',Q(3,2)/Q(3,4))
