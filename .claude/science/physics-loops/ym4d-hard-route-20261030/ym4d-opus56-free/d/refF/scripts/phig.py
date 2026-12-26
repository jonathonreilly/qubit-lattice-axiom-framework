from math import *
def om(k1,k2,k4): return 2*asinh(sqrt(sin(k1/2)**2+sin(k2/2)**2+sin(k4/2)**2))
def PG(M3,M4,n):
    s=0.0
    for (e1,e2) in ((0,1),(1,0),(1,1)):
        for a in range(n):
            k1=pi/n*(2*a+e1)
            for b in range(n):
                k2=pi/n*(2*b+e2)
                for c in range(M4):
                    x=exp(-M3*om(k1,k2,2*pi*c/M4))
                    s+=2*(log1p(x)-log1p(-x))
    return s
def PhiG(M,n): return 2*PG(M,M,n)+PG(M,2*M,n)
for n in (1,2,3,4,8,12): print("n",n,"M=3n",PhiG(3*n,n),"M=4n",PhiG(4*n,n),"M=5n",PhiG(5*n,n) if n<=2 else "")
for n in (24,40): print("n",n,"M=4n",PhiG(4*n,n))
