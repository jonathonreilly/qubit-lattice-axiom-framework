import random, math
random.seed(5)
N=2000000
s1=s2=s12=s11=s22=0.0
g=random.gauss
for _ in range(N):
    v=[g(0,1) for _ in range(4)]
    r=math.sqrt(sum(x*x for x in v)); n=[x/r for x in v]
    S12=S34=0.0
    for c in range(2):
        b=[g(0,math.sqrt(0.5)) for _ in range(4)]
        d=sum(x*y for x,y in zip(b,n))
        b=[x-d*y for x,y in zip(b,n)]
        S12+=(n[0]*b[1]-n[1]*b[0])**2
        S34+=(n[2]*b[3]-n[3]*b[2])**2
    s1+=S12; s2+=S34; s12+=S12*S34; s11+=(S12*S34)**2
m1=s1/N; m2=s2/N
cov=s12/N-m1*m2
err=math.sqrt((s11/N-(s12/N)**2)/N)
print('means',round(m1,5),round(m2,5),'cov',round(cov,5),'+-',round(err,5),'target',round(-1/12,5))
