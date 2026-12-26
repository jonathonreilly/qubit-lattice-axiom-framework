import math
from itertools import product
from fractions import Fraction as Q
def count(k,d):
    V=3**d
    tr=0
    for j in range(d+1):
        a=2*d-3*j
        t,v=2,a
        for i in range(2,k+1):
            t,v=v,a*v-(2*d-1)*t
        tr+=math.comb(d,j)*2**j*v
    return Q(tr+(d-1)*V*(1+(-1)**k),2*k)
def prices(y,m,r,d):
    y=Q(str(y))
    s=[Q(0)]*(r+1)
    for i in range(3,r+1):s[i]=4*count(i,d)*y**i
    t=[Q(1)]
    for i in range(1,r+1):t.append(sum(j*s[j]*t[i-j] for j in range(1,i+1))/i)
    print('d',d,'price',float(y),'total',float(sum(t)))
    for k in range(3,m+1):
        print(k,str(count(k,d)),float(t[k]),'rest',float(sum(t[k:])),'mark',float(sum(t[i]*i**2/3/(3**d*d) for i in range(k,r+1))))
for q in [.04260,.0354,.04261]:
    for d in [2,3]:prices(q,9,80,d)
