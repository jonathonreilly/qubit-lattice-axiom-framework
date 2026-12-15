from math import *
def phi(x,n=0):
    return sum((x/2)**(2*i+n)/factorial(i)/factorial(i+n+1) for i in range(22))
def r(x,n=1):
    return phi(x,n)/phi(x)
for x in [.85,1.7]:
    u=r(x)
    print('Phi',x,phi(x),r(x),r(x,2),u**2)
    print('mu²',9 if x==1.7 else 81,(phi(2*x)/phi(x)**2)**(9 if x==1.7 else 81))
    d=2 if x==1.7 else 3
    N=3
    # cyclic NBW spectra
    from itertools import product
    xs=[2*sum(cos(2*pi*z/N) for z in y) for y in product(range(N),repeat=d)]
    def nb(k):return round((d-1)*N**d*(1+(-1)**k)+sum(sum(((a+t*(a*a-4*(2*d-1))**.5)/2)**k for t in [-1,1]).real for a in xs))
    for z in [u**2,(x/4)**2]:
        t=0;print("price",z)
        for k in range(3,16):
            c=nb(k)/(2*k)
            w=c*z**k
            t+=w
            print(k, c,'haar', f'{w:.4g}', 'cum',f'{t:.6g}', 'Pχ',f'{(phi(2*x)/phi(x)**2)**(d*N**d if d==3 else N**d)*w:.6g}')
        print('basic',t)
