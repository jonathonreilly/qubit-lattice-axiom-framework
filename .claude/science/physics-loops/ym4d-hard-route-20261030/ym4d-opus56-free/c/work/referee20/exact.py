# exact numbers for tests: I_n by power series; cycles by the convolution eigenvalues lambda_n = 2 I_n(b)/b (mult n^2)
from math import factorial
def I(n,x):
    s=0.0; t=(x/2)**n/factorial(n); k=0
    while True:
        s+=t; k+=1; t*= (x/2)**2/(k*(k+n))
        if t<1e-18*s: return s
def u(b): return I(2,b)/I(1,b)
def ecycle(n,b,h=1e-4):
    # x on cycle of n sites, y on two sites joined by ONE edge: Z=sum_d d^2 lambda_d^n ; e = (1/n) d log Z/db
    from math import log
    def lz(b): return log(sum(d*d*(2*I(d,b)/b)**n for d in range(1,60)))
    return (lz(b+h)-lz(b-h))/(2*h)/n
if __name__=="__main__":
    for b in (0.2,0.3,0.5,1.0,2.0): print("b",b,"u=I2/I1",u(b),"u+4u^3",u(b)+4*u(b)**3)
    for n,b in ((3,1.0),(3,3.0),(4,1.0),(4,2.5),(5,2.0)): print("cycle",n,"b",b,"e",ecycle(n,b))
