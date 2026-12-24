# independent test of (1957)/(1958) in a model with the same structure (axis symmetric, positive transfer matrix):
# 2-d Ising model on t x L tori, exact partition functions by Kaufman's formula (checked against brute force).
import math, itertools
def gam(K,L):
    g=[]
    for l in range(2*L):
        if l==0: g.append(2*K+math.log(math.tanh(K))); continue
        c=math.cosh(2*K)*math.cosh(2*K)/math.sinh(2*K)-math.cos(l*math.pi/L); g.append(math.acosh(c))
    return g
def logZ_e(K,t,L):
    g=gam(K,L); od=[g[2*r+1] for r in range(L)]; ev=[g[2*r] for r in range(L)]
    base=0.5*sum(od) # log(lambda_0) without the prefactor
    def lc(v): return sum(abs(t*x/2)+math.log1p(math.exp(-abs(t*x))) for x in v)
    def ls(v):
        s=1;a=0
        for x in v:
            if x<0: s=-s
            if x==0: return 0,-1e300
            a+=abs(t*x/2)+math.log1p(-math.exp(-abs(t*x)))
        return s,a
    m=t*base; s1,a1=ls(od); s2,a2=ls(ev)
    tot=math.exp(lc(od)-m)+s1*math.exp(a1-m)+math.exp(lc(ev)-m)+s2*math.exp(a2-m)
    pre=L/2*math.log(2*math.sinh(2*K))
    return math.log(tot/2)+t*(base+pre), base+pre
def brute(K,t,L):
    z=0
    for s in itertools.product((1,-1),repeat=t*L):
        e=0
        for i in range(t):
            for j in range(L): e+=s[i*L+j]*(s[((i+1)%t)*L+j]+s[i*L+(j+1)%L])
        z+=math.exp(K*e)
    return math.log(z)
print("Kaufman vs brute (3x4, K=.3):",logZ_e(.3,3,4)[0],brute(.3,3,4),"  symmetric:",logZ_e(.3,4,3)[0])
def S(K,t,L): F,e=logZ_e(K,t,L); return math.expm1(F-t*e)
worst=None;n=0;bad=0;used=0;badcap=0
def phi(X,a,b): return b*math.log1p(X)-a*math.log1p(X**(b/a))
for K in (.15,.25,.35,.42,.4406868,.46):
    for a in range(2,9):
        for b in range(a+1,13):
            for h in range(b,17):
                y=S(K,a,b);x=S(K,a,h);lhs=phi(x,a,b);rhs=h*math.log1p(y);n+=1
                if lhs>rhs*(1+1e-9)+1e-12: bad+=1
                q=lhs/rhs if rhs>0 else 0
                if h>b and (worst is None or q>worst[0]): worst=(q,K,a,b,h,y,x)
                # (1958): smallest X<1 allowed
                if rhs<(b-a)*math.log(2):
                    used+=1; lo,hi=0,1
                    for _ in range(80):
                        m=(lo+hi)/2
                        if phi(m,a,b)<rhs: lo=m
                        else: hi=m
                    if x>hi*(1+1e-9)+1e-12: badcap+=1
print("tests",n,"violations of (1957)",bad," cases where (1958) applies",used,"violations of the cap",badcap)
print("largest lhs/rhs of (1957) for h>b:",worst)
