import math
def energy(a,n,j):
    xm=(a if j==1 else 2*a)+0.5; xp=xm+a      # I_1={a+1..2a}: x_-=a+1/2, x_+=2a+1/2
    def F(x,y):
        # angle under which [xm,xp]x{0} is seen from (x,y), y>0
        th=(math.atan2(y,x-xp)-math.atan2(y,x-xm))/math.pi
        dx=0 if xm<=x<=xp else min(abs(x-xm),abs(x-xp))
        d=math.hypot(dx,y)
        return th*max(0.0,1-2*d/a)
    f={}
    for t in range(1,n+1):
        for x in range(1,4*a+1): f[t,x]=-F(x,n-t+.5)
    assert all(abs(f[1,x])==0 for x in range(1,4*a+1))
    assert all(f[t,1]==0 and f[t,4*a]==0 for t in range(1,n+1))
    bulk=0; tw=0; mx=0
    for t in range(1,n+1):
        for x in range(1,4*a+1):
            if x<4*a: q=f[t,x+1]-f[t,x]; bulk+=q*q; mx=max(mx,abs(q))
            if t<n: q=f[t+1,x]-f[t,x]; bulk+=q*q; mx=max(mx,abs(q))
    for x in range(1,4*a+1):
        ind=1 if xm<x<xp else 0
        q=ind+f[n,x]; tw+=q*q; mx=max(mx,abs(q))
    return bulk,tw,mx
for a in (8,16,32,64,128,256):
    for n in (a,2*a):
        if a==256 and n>a: continue
        b1,t1,m1=energy(a,n,1); b2,t2,m2=energy(a,n,2)
        print(a,n,"bulk %.4f  twisted %.4f  total/log a %.4f  max|delta| %.3f   (I_2: %.4f)"%(b1,t1,(b1+t1)/math.log(a),max(m1,m2),b2+t2))
