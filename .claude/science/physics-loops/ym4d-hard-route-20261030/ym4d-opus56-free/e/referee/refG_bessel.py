# independent: character coefficients of exp(t x), x = tr U /2, normalized Haar on SU(2)
# exp(t x) = sum_n a_n(t) chi_n ; a_n = int chi_n e^{tx} = 2(n+1) I_{n+1}(t)/t ; Phi=a_0 = 2 I_1(t)/t ; r_n = a_n/((n+1)Phi) = I_{n+1}/I_1
from decimal import Decimal, getcontext
getcontext().prec = 40
import math
def I(m,t,N=60):
    t=Decimal(t); h=t/2; s=Decimal(0); 
    for k in range(N):
        s+= h**(m+2*k)/(Decimal(math.factorial(k))*Decimal(math.factorial(m+k)))
    return s
def Phi(t): return 2*I(1,t)/Decimal(t)
def r(n,t): return I(n+1,t)/I(1,t)
if __name__=="__main__":
    # check by quadrature: Haar density (2/pi) sin^2 th, x = cos th
    def quad(f,N=20000):
        s=0.0
        for i in range(N):
            th=(i+0.5)*math.pi/N
            s+=f(th)*2/math.pi*math.sin(th)**2*math.pi/N
        return s
    for t in ("0.85","1.7","3.4"):
        print("t",t,"Phi",Phi(t)," quad ",quad(lambda th:math.exp(float(t)*math.cos(th))))
        for n in range(1,9):
            print("   r_%d = %s"%(n, +r(n,t)), " quad", quad(lambda th: math.exp(float(t)*math.cos(th))*math.sin((n+1)*th)/math.sin(th))/(n+1)/float(Phi(t)))
    b="0.85"
    print("2 r1 = <chi_1> single plaquette", 2*r(1,b))
