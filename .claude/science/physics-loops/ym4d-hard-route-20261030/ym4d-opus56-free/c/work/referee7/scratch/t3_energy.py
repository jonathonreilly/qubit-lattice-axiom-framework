# Lemma 3.4: E(f_j) = sum of delta_j^2 over all bonds of the (t,x) plane, for the explicit f_j; conditions f=0 at t=1,x=1,x=4a; |delta|<=1
import math
def theta(x,y,xm,xp): return (math.atan2(x-xm,y)-math.atan2(x-xp,y))/math.pi
def F(x,y,xm,xp,a):
    dx=max(xm-x,0,x-xp); d=math.hypot(dx,y); eta=max(0.0,1-2*d/a)
    return theta(x,y,xm,xp)*eta if eta>0 else 0.0
print("  a    n   j   E(f_j)    E/log a   max|delta|  boundary max|f|")
for a in (8,16,32,64,128,256):
    for n in (a,2*a):
        for j in (1,2):
            lo=j*a+1; hi=(j+1)*a; xm=lo-.5; xp=hi+.5
            X=range(1,4*a+1)
            f={}
            prev=None; E=0; mxd=0; bd=0
            rows=[]
            for t in range(1,n+1):
                row=[-F(x,n-t+.5,xm,xp,a) for x in X]
                if t==1: bd=max(bd,max(abs(v) for v in row))
                bd=max(bd,abs(row[0]),abs(row[-1]))
                for i in range(len(row)-1):
                    d=row[i+1]-row[i]; E+=d*d; mxd=max(mxd,abs(d))
                if prev is not None:
                    for i in range(len(row)):
                        d=row[i]-prev[i]; E+=d*d; mxd=max(mxd,abs(d))
                prev=row
            for i,x in enumerate(X):
                d=(1 if lo<=x<=hi else 0)+prev[i]; E+=d*d; mxd=max(mxd,abs(d))
            print("%4d %4d  %d  %8.4f  %8.4f  %8.4f  %g"%(a,n,j,E,E/math.log(a),mxd,bd))
