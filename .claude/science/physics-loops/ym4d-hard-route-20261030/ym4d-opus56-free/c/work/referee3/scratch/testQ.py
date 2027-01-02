import math,cmath
from testT_prof import phi2
# (iii): Q=sum S(f,fbar) = -i lambda_N htilde on every edge, full family of four groups
def lam(N):
    s=0.0
    for r in range(1,N+1):
        s+=N*r**-3*(2*sum(math.sin(math.pi*p/(8*N)) for p in range(1,r))+(2*r+1)*math.sin(math.pi*r/(8*N)))
    return s
for N in (2,3,5):
    D=[(a,b) for a in range(-2*N,2*N+1) for b in range(-2*N,2*N+1) if N<=max(abs(a),abs(b))<=2*N]; Ds=set(D)
    ph={(m,s):{x:phi2(m,s,x[0]/N,x[1]/N) for x in D} for m in (1,2) for s in (1,-1)}
    L=lam(N); worst=0;mx=0
    for x in D:
        for j in (0,1):
            y=(x[0]+(j==0),x[1]+(j==1))
            if y not in Ds: continue
            q=0j
            for m in (1,2):
                for s in (1,-1):
                    for p1 in range(-N,N+1):
                        for p2 in range(-N,N+1):
                            p=(p1,p2)
                            if s*p[m-1]<=0: continue
                            a=max(abs(p1),abs(p2))**-1.5; k=2*math.pi/(16*N)
                            fx=a*ph[(m,s)][x]*cmath.exp(1j*k*(p1*x[0]+p2*x[1])); fy=a*ph[(m,s)][y]*cmath.exp(1j*k*(p1*y[0]+p2*y[1]))
                            q+=0.5*(fx*fy.conjugate()-fx.conjugate()*fy)
            ht=(ph[(j+1,1)][x]*ph[(j+1,1)][y]-ph[(j+1,-1)][x]*ph[(j+1,-1)][y])/N
            worst=max(worst,abs(q+1j*L*ht)); mx=max(mx,abs(q))
    print("N=%d  max|Q+i lambda ht|=%.2e  (max|Q|=%.3f)"%(N,worst,mx))
print("min over N=2..1500 of lambda_N/(0.5 log N):",min(lam(N)/(0.5*math.log(N)) for N in list(range(2,60))+[100,300,1000,1500]))
print("lambda_N/log N at 1500: %.4f ; 3 pi/8=%.4f"%(lam(1500)/math.log(1500),3*math.pi/8))
