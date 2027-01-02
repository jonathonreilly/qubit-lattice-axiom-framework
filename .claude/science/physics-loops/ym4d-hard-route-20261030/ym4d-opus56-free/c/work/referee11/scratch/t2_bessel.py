import math
# scaled Bessel integrals e^{-x} I_nu(x) = (1/pi) int_0^pi e^{x(cos t-1)} cos(nu t) dt  (trapezoid = spectral)
def Iall(x,numax,n=None):
    if n is None: n=max(400,int(40*math.sqrt(x+10))+4*numax)
    out=[0.0]*(numax+1)
    for k in range(n+1):
        t=math.pi*k/n; w=0.5 if k in(0,n) else 1.0
        e=math.exp(x*(math.cos(t)-1))*w
        if e<1e-320: continue
        for nu in range(numax+1): out[nu]+=e*math.cos(nu*t)
    return [o/n for o in out]
def r(x,J2):  # r_j, 2j=0..J2
    I=Iall(x,J2+1); return [I[m+1]/I[1] for m in range(J2+1)]
# (c)
mn=None
for i in range(1,4000):
    x=0.05*i
    rr=r(x,1)[1]
    g=-math.log(rr)*x
    if g<1.4: mn=x
print("largest beta_L (grid .05, <=200) with -beta log r_1/2 <1.4:",mn)
for x in (5,10,100,1000,10000):
    print(x,"-b*log r_1/2=",-math.log(r(x,1)[1])*x," b(1-r)=",(1-r(x,1)[1])*x)
bad=0
for x in (0.5,1,2,5,10,30,100,1000):
    R=r(x,12)
    for j2 in range(1,13):
        if R[j2]<=1e-13: continue
        if R[j2]>R[1]**j2*(1+1e-10): bad+=1
print("r_j<=r_1/2^{2j} violations",bad)
# moments under p^{(n)} using class density: p^{(n)}(theta)=sum (2j+1) r_j^n chi_j ; Haar (1/pi) sin^2(theta/2)
def mom(x,n):
    # number of spins needed
    J2=int(8*math.sqrt(x/n)+12)
    R=r(x,J2)
    rn=[max(q,0)**n for q in R]
    # moments of theta^2, theta^4 against chi_j Haar
    NN=4000
    m0=m2=m4=0.0
    for k in range(NN+1):
        th=2*math.pi*k/NN; w=(1 if k in(0,NN) else (4 if k%2 else 2))/3*(2*math.pi/NN)
        h=th/2; s=math.sin(h)
        # density*haar= (1/pi) sum (2j+1) r^n sin((2j+1)h) sin(h)
        dens=sum((j2+1)*rn[j2]*math.sin((j2+1)*h) for j2 in range(J2+1))*s/math.pi
        m0+=w*dens; m2+=w*dens*th**2; m4+=w*dens*th**4
    return m0,m2,m4
print("(a),(b),(d):")
worst=[0,0,0]
for x in (5,10,30,100,300):
    m0,v2,v4=mom(x,1); varpi=v2/m0
    rr=r(x,6)
    okb=all(1-rr[j2]<= (j2/2)*(j2/2+1)*varpi/6*(1+1e-9) for j2 in range(1,7))
    for n in (1,2,3,5,10,30,100,int(3*x)):
        m0n,m2n,m4n=mom(x,n)
        d=(n*varpi-m2n)*x*x/n/n; worst[0]=max(worst[0],d); worst[1]=max(worst[1],m2n*x/n); worst[2]=max(worst[2],m4n*x*x/n/n)
    print(" beta",x," varpi*beta",varpi*x," 4th*beta^2",v4*x*x,"(b) ok",okb," norm",m0)
print(" sup (n varpi - m2) b^2/n^2, m2 b/n, m4 b^2/n^2:",worst)
