# Lemma 4.1 numerics
import math
def ive(n,x,K=6000):
    s=0.5*(1+math.exp(-2*x)*(-1)**n)
    for k in range(1,K):
        t=math.pi*k/K; s+=math.exp(x*(math.cos(t)-1))*math.cos(n*t)
    return s/K
print("beta*(1-I2/I1):")
prev=None; ok=True
for b in (4,4.5,5,5.5,6,8,10,16,32,64,256,1024):
    v=b*(1-ive(2,b)/ive(1,b)); print(b,round(v,6),end="; ")
print()
# Neumann formula check
def neum(mu,nu,x,K=4000):
    s=0
    for k in range(K):
        p=(k+.5)*math.pi/2/K
        y=2*x*math.cos(p)
        s+=ive(mu+nu,y,400)*math.exp(y-2*x)*math.cos((mu-nu)*p)
    return s/K   # (2/pi)*int over (0,pi/2) = mean
for (m,n,x) in ((1,3,2.0),(2,2,5.0)):
    print("Neumann",m,n,x,neum(m,n,x,400),ive(m,x)*ive(n,x))
# character/Haar checks: r_j = int p chi_j/(2j+1) with Haar (1/pi) sin^2(theta/2) dtheta on [0,2pi]
def moments(b,nmax=6,K=20000):
    Z=0; mom=[0]*4; ch=[0]*(nmax+1)
    for k in range(K):
        th=(k+.5)*2*math.pi/K
        w=math.sin(th/2)**2*math.exp(-b*(1-math.cos(th/2)))
        Z+=w
        for i in range(1,4): mom[i]+=w*th**(2*i)
        for m in range(1,nmax+1):
            ch[m]+=w*math.sin(m*th/2)/math.sin(th/2)/m
    return [x/Z for x in mom],[x/Z for x in ch]
for b in (5.,20.,100.,1000.):
    mom,ch=moments(b)
    r=[ive(m,b)/ive(1,b) for m in range(1,7)]
    print("b",b,"tau*b",mom[1]*b,"m4*b^2",mom[2]*b*b,"max |r_j - Bessel|",max(abs(ch[m]-r[m-1]) for m in range(1,7)),
      " r_j<=r_half^{2j}:",all(ch[m]<=ch[2]**(m-1)+1e-12 for m in range(1,7)),
      " 1-r_j<=j(j+1)tau/6:",all(1-ch[m]<=((m-1)/2)*((m+1)/2)*mom[1]/6+1e-12 for m in range(1,7)),
      " r_half<=exp(-1.4/b)",ch[2]<=math.exp(-1.4/b))
# (d): second and fourth moments of p^{(n)} from characters; compare with n tau
def conv_mom(b,n,jm=200,K=4000):
    r=[ive(m,b,3000)/ive(1,b,3000) for m in range(1,jm)]
    s2=s4=s0=0
    for k in range(K):
        th=(k+.5)*2*math.pi/K; sh=math.sin(th/2)
        f=sum(m*(r[m-1]**n)*math.sin(m*th/2)/sh for m in range(1,jm))
        w=f*sh*sh*2/K
        s0+=w; s2+=w*th**2; s4+=w*th**4
    return s0,s2,s4
for b,n in ((50.,1),(50.,2),(50.,10),(200.,10),(200.,40)):
    mom,_=moments(b); s0,s2,s4=conv_mom(b,n,120,1500)
    print("b,n",b,n,"norm",round(s0,8),"int v^2 p^n",s2,"n tau",n*mom[1],"diff*b^2/n^2",(s2-n*mom[1])*b*b/n**2,"m4*b^2/n^2",s4*b*b/n**2)
