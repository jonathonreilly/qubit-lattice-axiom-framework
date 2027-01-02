import math
from pilot_flow import g,step
def rate(x,b=3,a=2):
    lo=0.;hi=10
    for _ in range(72):
        t=(lo+hi)/2
        if g(a*t)-a/b*g(b*t)>math.log1p(x):
            lo=t
        else:hi=t
    return lo
def grow(x,N=96,show=False,r=0):
    mu=rate(x)
    b,a=3,2
    if show:print('start',b,mu,x)
    for b in range(3,N):
        seq=[]
        for j in range(3):
            if r:mu,a=step(mu,b,max(a,min(b-1,round(b*r)))),max(a,min(b-1,round(b*r)))
            else:mu,a=max((step(mu,b,i),i) for i in range(a,b))
            seq.append(a)
        if show and (b<12 or b in [15,23,31,47,63,95]):print('turn',b+1,seq,round(mu,7),round(mu*(b+1),7),round(mu*a,7))
        if mu*(b+1)<6.6:return 0
    return mu
if __name__=='__main__':
    for x in [.00813,.0086,.009,.0095,.01,.0105,.011,.012]:
        print(x,grow(x,96,True))
    for r in [.56,.60,.625,.65,.7,.75,.8,0]:
        print('r',r)
        for x in [.00813,.0086,.009,.0095,.01,.0105,.011,.012]:
            u=grow(x,48,False,r)
            print(x,round(u,6))
