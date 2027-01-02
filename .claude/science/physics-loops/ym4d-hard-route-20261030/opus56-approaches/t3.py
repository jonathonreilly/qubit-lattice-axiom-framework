import math,random,cmath,sys
N=int(sys.argv[1]);h=float(sys.argv[2]);random.seed(N)
import time
t0=time.time()
th=[random.uniform(-1,1) for _ in range(N)]
z=[cmath.exp(1j*t) for t in th]
step=2.5/math.sqrt(N)/max(1,h**.5) if N>1 else 1
S=[0]*4;n=0;sw=0;S2=[0]*4;bl=[0]*4;nb=0;B=[]
while time.time()-t0<40:
    for i in range(N):
        t=th[i]+random.uniform(-step,step);y=cmath.exp(1j*t);r=1.0
        for j in range(N):
            if j!=i: r*=abs(y-z[j])**2/abs(z[i]-z[j])**2
        r*=math.exp(2*N*h*(math.cos(t)-math.cos(th[i])))
        if random.random()<r: th[i]=t;z[i]=y
    sw+=1
    if sw>200:
        w=[1]+[sum(x**k for x in z)/N for k in range(1,5)]
        for k in (1,2,3):
            R=sum(w[j]*w[k-j] for j in range(k))+h*(w[k+1]-w[k-1])
            S[k]+=abs(R)**2
        n+=1
print("N=%2d h=%.2f n=%d  N^2 E|R_k|^2 ="%(N,h,n)," ".join("%.4f"%(N*N*S[k]/n) for k in (1,2,3)))
