# size of the quantities (5.1) in the 7.4 version, C:=1, for sample beta_M,R,M0: do they tend to 0, with b(k), k-1>=b etc.
import math
def show(bM,R,M0):
    out=[]
    for k in (6,10,20,40,60,80,120,200):
        b=next(b for b in range(60) if 4*k<=2**b<8*k); M=2**b*M0; la=k*math.log(2)+math.log(R); D2=(1+bM)*la
        lg=lambda x: x/math.log(10)
        q=[2*math.log(D2)+6*math.log(M)-k*math.log(2), math.log(D2)+3*math.log(M)+2**b/6*math.log(.4), math.log(D2)+3*math.log(M)-2.0**(k-1)/3*math.log(5) if k<60 else -1e300, D2*M**3-0.225*2.0**k if k<900 else -1e300, k*math.log(4)-2**b*math.log(5), 2*math.log(M)-0.9*M]
        out.append((k,b,k-1>=b,4*M*M<=(2.0**k*R)**2,round(lg(max(q)),1)))
    print("bM",bM,"R",R,"M0",M0,": (k,b,k-1>=b,|Y|<=a^2,log10 max of (5.1))",out)
show(1,8,8); show(10,1e13,8); show(3,64,1000)
