from math import exp,sqrt,log
def calc(h,show=False):
    a=exp(h/2)-1
    q=(1-sqrt(1-(exp(h)-1)**2))/2 # first q inverted? top x + tail y, x^2+y^2=1 x+y=s, 2xy=s²-1
    for k in range(1,4):
        Q=q/(1-q)
        d=Q+Q**2/2
        a=(1+a)**2/(1-q)-1
        m=2**k
        b=d+(a-d)/m
        A=b*b+(1.5**k-1)*((a-d)/m)**2
        # 2y(1-b-y)<=A
        disc=(1-b)**2-2*A
        if disc<=0: return 
        y=(1-b-sqrt(disc))/2
        yMax=(1-b+sqrt(disc))/2
        if show:print(k, 'a', a, 'd',d,'b',b,'y',y,'ymax',yMax,'crude',a/(1+a))
        if a/(1+a)>=yMax:return
        q=2*y-y*y
    return -2*log(1-q)
if __name__=='__main__':
    for h in (.1,.14,.15,.16,.17,.18,.19,.2,.21,.22,.23,.24,.25,.26,.3):
        print(h,calc(h,True))
