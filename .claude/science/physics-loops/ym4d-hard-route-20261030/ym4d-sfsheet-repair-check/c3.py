from fractions import Fraction as Fr
import math
from math import comb
# Theorem 19
c=Fr(15,16); print('s(15/16)=',2*c/(1-c*c), '>12', 2*c/(1-c*c)>12, ' least eig bound c/(1+c)=',c/(1+c))
eps=Fr(1,2**14); print('-1/31+120eps <= -1/62:', -Fr(1,31)+120*eps<=-Fr(1,62))
print('R_C^2 min',1-c*c,'>=1/64',1-c*c>=Fr(1,64), ' R_Z^2 min', 1-(c+eps)**2, (1-(c+eps)**2)>=Fr(1,64))
print('loss diff eps^2(1/4-1024/128^2)=',Fr(1,4)-Fr(1024,128**2),'>=1/8', Fr(1,4)-Fr(1024,128**2)>=Fr(1,8))
# truncated Haar exponent telescoping: exponent of det C_j collected
r=5;N=17
ex={}
for j in range(1,r+1):
    ex[j]=ex.get(j,0)+(N-j-r); ex[j-1]=ex.get(j-1,0)-(N-j-r)-1
print('telescoped exponents', {k:v for k,v in ex.items() if v!=0}, 'expected det C_r^(N-2r)=',N-2*r)
# Theorem 20
lam_list=[1,2]
for lam in lam_list:
    cphi=Fr(lam,16); print('A =',Fr(12,lam)*cphi)
g=Fr(3,4); print('curv',g*Fr(7,10),'=21/40', -1+2*Fr(21,40))
print('(7/8)^128<2^-16', Fr(7,8)**128<Fr(1,2**16), ' C(256,128)/4^128 >= 1/257', Fr(comb(256,128),4**128)>=Fr(1,257), ' (1/4)/257 > 2^-11', Fr(1,4*257)>Fr(1,2**11))
N=8192
print('gap >= 2^-12:', Fr(1,2**11)-Fr(1,2**16)-Fr(1,N)>=Fr(1,2**12))
print('j>=2 term', Fr(1,2)*Fr(1,128)*Fr(1,2**24)>=Fr(1,2**32), ' j=1: shift', Fr(3,8)/(N-1)<Fr(1,2**13), Fr(1,2)*Fr(1,2**26)>=Fr(1,2**32))
print('(9/64)N^2/(N-1)<=N/2 at N=8192', Fr(9,64)*N*N/(N-1)<=Fr(N,2))
print('2*gamma*pi<=5 (float guide)', 2*0.75*math.pi)
# threshold where (24) nonvacuous: 2^-32 N^2 > N(log N+7)  (float guide)
lo,hi=8192,10**14
f=lambda n: n/2**32-(math.log(n)+7)
while hi-lo>1:
    m=(lo+hi)//2
    if f(m)>0: hi=m
    else: lo=m
print('(24) nonvacuous from N ~', hi, '= %.3e'%hi)
# Cor 21 constants
print('C21 case1', -Fr(1,62)+Fr(24,4096)< -Fr(1,124), ' rate', Fr(1,124)-Fr(1,1024)>=Fr(1,200))
print('C21 case2', Fr(1,20)-Fr(51,20)/128>Fr(1,40), Fr(1,40)-Fr(1,1024)>=Fr(1,80))
t=Fr(1,2**30); print('remainder 2^19 t^2 *2 <= t/1024', 2**19*t*t*2<=t/1024, ' 95t<=1/2', 95*t<=Fr(1,2))
# Cor 17
s=Fr(1,512); print('C17 s^2<=1/512', s*s<=Fr(1,512), ' jac<=gain/2', Fr(32,3)*s**3<=s*s/32, ' exponent', s*s/32, '=1/2^23', s*s/32==Fr(1,2**23))
print('jac exact: 2*(2s)^3/(3(1-2s)) <= (32/3)s^3', 2*(2*s)**3/(3*(1-2*s))<=Fr(32,3)*s**3)
# Theorem 14 algebra
a=Fr(1,1); lamV=1
s2=Fr(1,128) # lam*alpha/(128V^2) with lam=alpha=V=1
print('T14 gain', a*s2/2-32*s2*s2, '= 1/512', a*s2/2-32*s2*s2==Fr(1,512), ' 768/24=',Fr(768,24))
print('alpha=1/4 -> 1/(16*512)=',Fr(1,16*512))
# simultaneous adaptive
print('24*(1/384+1/384)=',24*(Fr(1,384)+Fr(1,384)))
# Theorem 10: 18*p^(1/19)<=1/2 when p=2*exp(-(log2+19log36)) -> p^(1/19)=1/36
print('T10 18/36 =',Fr(18,36))
# SU(2) branching (float guide)
p=1/(1+math.e**2); print('SU2 branching', 18*p**(1/19))
# (18) at N=2,k=2: 2*alpha*N*k
print('(18) lam=1 two colours exponent 2*(1/4)*N*2 = N ; at N=2:', 2*Fr(1,4)*2*2)
