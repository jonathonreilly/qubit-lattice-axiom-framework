import math
def Psi(D,x):
    Q=[x]
    for m in range(1,D): Q.append(2*Q[-1]+2*math.expm1(Q[-1])**2)
    return sum(2**(D-k+1)*math.expm1(Q[k-1])**2 for k in range(1,D+1))
for D,x,K in ((2,1/50,13),(3,1/1000,57),(4,1/1000,244)):
    print(D,"Psi/x^2 at eps =",Psi(D,x)/x**2,"claimed <=",K,"limit",2**D*(2**D-1))
print("theta D=4:",244/1000,"log(1/theta)=",math.log(1/0.244), "2/log=",2/math.log(1/0.244))
print("32/64000 =",32/64000,"128/506^2 =",128/506**2,"sum",32/64000+128/506**2)
print("13*2^-20 =",13*2.0**-20,"1/64000 =",1/64000)
th=0.244
print("(16/3)/244 =",16/3/244,"13*that =",13*16/3/244)
print("d=3: theta_3 = 57*4/64000 =",57*4/64000)
print("(8/3)/244=",8/3/244)
