# Referee L: free photons (two polarisations, no zero modes) on the box time 1, side 2; e_{m+1}(w) and S(2d;(3d)^3).
from decimal import Decimal as D, getcontext
import math
getcontext().prec=60
def logZ(T,L,nmax):
    cnt={}
    for a in range(-nmax,nmax+1):
        for b in range(-nmax,nmax+1):
            for c in range(-nmax,nmax+1):
                s=a*a+b*b+c*c
                if 0<s<=nmax*nmax: cnt[s]=cnt.get(s,0)+1
    pi=D('3.14159265358979323846264338327950288419716939937510582')
    tot=D(0)
    for s,n in cnt.items():
        w=2*pi*D(s).sqrt()/D(L)
        x=(-w*D(T)).exp()
        if x>D(10)**-55: tot-=2*n*(1-x).ln()
    return tot
lz1=logZ(1,2,40)
P=[(logZ(j,2,40)-j*lz1).exp() for j in range(1,10)]
e=[D(1)]
for k in range(1,10):
    e.append(sum(((-1)**(i-1))*e[k-i]*P[i-1] for i in range(1,k+1))/k)
print('photon e_{m+1}(w) at m=1,2,4,8:',['%.3e'%e[m+1] for m in (1,2,4,8)])
print('photon S(2;3^3) = %.4f'%((logZ(2,3,40)).exp()-1), ' S(1;2^3)= %.4f'%(lz1.exp()-1))
