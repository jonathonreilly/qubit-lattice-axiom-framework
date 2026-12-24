# constants of Section 1, 3, 4 (independent recomputation)
from math import *
def Psi(D,x):
    Q=x; s=0.0; 
    for k in range(1,D+1):
        s+=2**(D-k+1)*(exp(Q)-1)**2
        Q=2*Q+2*(exp(Q)-1)**2
    return s
for D,x,K in ((2,1/50,13),(3,1/1000,57),(4,1/1000,244)):
    print("Psi",D,x,Psi(D,x)/x**2,"<=",K, "limit",2**D*(2**D-1))
print("theta max",13/50,57/1000,244/1000)
print("(c) 8/3/13",8/3/13, "e^{.21*.26}-1 over .26",(exp(.21*.26)-1)/.26)
print("(d) 16/3/244",16/3/244, 13*16/3/244)
print("Thm3: Phi<=",1/2000+128/550**2, "K4*",244*(1/2000+128/550**2))
print("log(1/.226)",log(1/.226), "2/..",2/log(1/.226))
k4=8*(2/15)/244
print("8E:",k4,"*.226",k4*.226,"57x",57*k4,"theta1 max",.226/4)
k3=4*(2/7)/57
print("4E':",k3,"13x",13*k3, "times .0565",k3*.0565)
print("Cor3.2",13*2**-20,1/64000)
print("sec4: arcsinh(1)",asinh(1),"0.44*(1-0.5/..)", "0.72:",.5/log(2),"A>=",4/log(1/.26))
print("sec2: asinh(sqrt3)/sqrt3",asinh(sqrt(3))/sqrt(3),"0.279:",2*asinh(sqrt(3))/3/pi)
print("n omega_n:",[ (n,2*n*asinh(sin(pi/2/n))) for n in (1,2,3,4,8,16,100)])
print("5: log(50/13)",log(50/13), "e^-1.35/13",exp(-1.35)/13)
