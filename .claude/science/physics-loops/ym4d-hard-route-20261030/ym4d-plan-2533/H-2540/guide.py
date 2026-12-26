"""Midpoint guide. Constants independent of time are immaterial within each row."""
from math import log, exp, fsum, log1p

def add(a,b):
    return max(a,b)+log1p(exp(-abs(a-b)))

def flat(t,m,n):
    # ds on s>=m^2, x=t(E-m)
    def integrand(x):
        z=(x/t)*(2*m+x/t)
        return z**3.5*(m*m+2*z/9)*exp(-x)
    h=70/n
    return -t*m+log(h/t*fsum(integrand(h*(j+.5)) for j in range(n)))

def thin(t,n):
    # ds exp(-1/s), u=t^(1/3) sqrt(s), x=t(E-sqrt(s))
    b=2**(1/3)+2**(-2/3)
    w=t**(2/3)
    du=9/n
    dx=50/n
    def along(u):
        r=u*t**(-1/3)
        def g(x):
            return (x/t*(2*r+x/t))**2.5*exp(-x)
        return u**3*exp(-w*(u+u**(-2)-b))*fsum(g(dx*(j+.5)) for j in range(n))
    return -w*b-(7/3)*log(t)+log(dx*du*fsum(along(du*(j+.5)) for j in range(n)))

def show(label,t,fun):
    p,q,r=[fun(t*i) for i in (1,2,3)]
    print(f'{label:25s} {t:6g} {p-q:13.7f} {p+r-2*q:13.7f} {(p+r-2*q)/(p-q):11.7f} {q-r:12.7f}')

for n in (240,480):
    print('n',n,'                       t             d             A         A/d          d-A')
    show('radiation',1,lambda t: flat(t,0,n))
    for t in (16,512,4096):
        show('thin',t,lambda t: thin(t,n))
    show('threshold 1',512,lambda t: flat(t,1,n))
    for m in (0,1):
        b=flat(2,500,n)-flat(2,m,n)
        print('log coefficient', b)
        for t in (0.5,1,2,4,32):
            show(f'500 + tiny {m}',t,lambda v: add(flat(v,500,n),b+flat(v,m,n)))
