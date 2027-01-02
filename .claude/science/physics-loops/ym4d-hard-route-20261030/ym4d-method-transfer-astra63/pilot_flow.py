import math
g=lambda x:math.log1p(math.exp(-x))
def step(mu,b,a,dh=1):
    lhs=(b+dh)*g(mu*a)-a*g(mu*(b+dh))
    def f(z):return b*g(z*a)-a*g(z*b)-lhs
    if f(0)<=0:return 0.
    l=0;h=mu
    for _ in range(48):
        m=(l+h)*.5
        if f(m)<0:h=m
        else:l=m
    return h
def start(n,p):
    lo=0.;hi=100
    for _ in range(60):
        x=.5*(lo+hi)
        if 2*g(x)-g(2*x)>p:lo=x
        else:hi=x
    return lo/n
def solve(n,p,lim=1000,show=False):
    mu=start(n,p)
    b=2*n
    a=n
    if show:print('h=',p,'length*gap=',b*mu)
    for l in range(lim):
        s=[]
        for _ in range(3):
            mu,a=max((step(mu,b,i),i) for i in range(a,b))
            s.append(a)
        b+=1
        if show and (l<5 or l%10==0):print(b,s,b*mu,round(a*mu,8))
        if b*mu<6.6:return False,b
        if a*mu>=10 and a<=b*2/3:return True,b
        if b*mu>=18:return True,b
        if b>500 and b*mu>=7:return True,b
    return None,b
if __name__=='__main__':
    for p in [.064,.063,.0625,.061,.06,.058,.055,.05]:
        print(solve(12,p,320,True))
