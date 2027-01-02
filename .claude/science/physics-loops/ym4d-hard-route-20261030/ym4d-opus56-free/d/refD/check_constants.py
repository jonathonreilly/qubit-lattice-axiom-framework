# refD: constants used in Section 4 (plain python)
import math
def ive(nu_max, y):
    # exp(-y) I_nu(y), nu=0..nu_max by downward recurrence (Miller)
    M = int(max(nu_max+40, 2*math.sqrt(40*max(y,1))+nu_max+40, 60))
    f=[0.0]*(M+2); f[M]=1e-300
    for n in range(M,0,-1):
        f[n-1]=f[n+1]+2*n/y*f[n]
        if f[n-1]>1e250:
            for j in range(n-1,M+2): f[j]*=1e-250
    s=f[0]+2*sum(f[1:M+1])      # = e^{y}
    return [x/s for x in f[:nu_max+1]]
print("doubling constants")
def K(D,x):
    Q=x; tot=0
    for k in range(1,D+1):
        tot+=2**(D-k+1)*(math.exp(Q)-1)**2
        Q=2*Q+2*(math.exp(Q)-1)**2
    return tot/x**2
for D,x in [(2,1/50),(3,1/1000),(4,1/1000)]: print(D,x,K(D,x))
print("eigenvalues of convolution: direct integral versus I_{l+1}/I_1")
def direct(l,eps,n=20000):
    # c_l = int rho chi_l/(l+1), Haar on S^3: (2/pi) sin^2 phi dphi
    num=den=0.0
    for i in range(1,n):
        p=math.pi*i/n; w=math.exp((math.cos(p)-1)/eps)*math.sin(p)**2
        num+=w*math.sin((l+1)*p)/math.sin(p)/(l+1); den+=w
    return num/den
for eps in (0.5,0.1,0.02):
    I=ive(12,1/eps)
    print(eps,[ (l,round(direct(l,eps),10),round(I[l+1]/I[1],10)) for l in (0,1,2,5)])
print("(4.4): worst ratio of -log c_l to 0.4 eps l(l+2) for l+1/2<=1/eps, and -eps log c_l beyond")
for eps in (0.5,0.2,0.1,0.05,0.02,0.01,0.002):
    y=1/eps; L=int(3*y)+3; I=ive(L+1,y)
    worst=1e9; worst2=1e9; dec=True; prev=1.0
    for l in range(1,L):
        if I[l+1]<=0: break
        c=I[l+1]/I[1]; dec=dec and c<=prev*(1+1e-14); prev=c
        if l+0.5<=y: worst=min(worst,-math.log(c)/(eps*l*(l+2)))
        else: worst2=min(worst2,-math.log(c)*eps)
    print(eps,"min -log c/(eps l(l+2)) =",round(worst,4),"(claimed >=0.4)  min over larger l of -eps log c =",round(worst2,4),"(claimed >=0.3) decreasing:",dec)
print("Amos: max of ratio/bound over nu in 0..60")
mx=0
for y in (0.1,0.5,1,2,5,10,50,200,1000):
    I=ive(62,y)
    for nu in range(0,60):
        if I[nu+1]<=1e-280: break
        r=I[nu+1]/I[nu]; b=math.exp(-math.asinh((nu+0.5)/y)); mx=max(mx,r/b)
print("max ratio/bound =",mx)
print("moments: E phi^2/(3 eps), E phi^4/eps^2, w_eps/eps^{3/2}, rho(1) eps^{3/2}")
for eps in (0.2,0.05,0.01,0.002,0.0005):
    n=200000; pm=min(math.pi,12*math.sqrt(eps)); a=b=c=0.0
    for i in range(1,n):
        p=pm*i/n; w=math.exp((math.cos(p)-1)/eps)*math.sin(p)**2; a+=w; b+=w*p*p; c+=w*p**4
    W=a*(pm/n)*2/math.pi
    print(eps,b/a/(3*eps),c/a/eps**2,W/eps**1.5,eps**1.5/W)
print("asinh(1)=",math.asinh(1)," min asinh(x)/x on (0,1]=",min(math.asinh(i/1000)/(i/1000) for i in range(1,1001)))
print("(1-e^-y)/y at log2 =",0.5/math.log(2), "0.72*0.4 =",0.72*0.4)
print("sum_{l>=1} e^{-0.14 t l(l+2)} <= 2 e^{-0.42 t} for t>=",end=" ")
t=0.1
while sum(math.exp(-0.14*t*l*(l+2)) for l in range(1,200))>2*math.exp(-0.42*t): t+=0.01
print(round(t,2))
print("lambda part of base box 128/506^2 =",128/506**2)
