from math import log,exp,log1p,isfinite
from itertools import product
def upper(z,p,s):
    if z<=0 or z>=1:return 2.
    t=s*log1p(z)
    h=lambda x:log1p(x)-log1p(x**p)/p
    if h(1)<=t:return 2.
    x=t
    for _ in range(12):
        r=1-x**(p-1)
        if r<=0:return 2.
        y=x+(t-h(x))*(1+x)*(1+x**p)/r
        if abs(y-x)<=1e-12*y:return y
        x=y
    return x
def pred(T=60,z=.00813):
    src={(2,3):(z,None)}
    for j in range(3,2*T+1):
        for i in range(2,min(T+1,j)):
            if not (i,j) in src:continue
            y,_=src[i,j]
            if i<T and i+1<j:
                q=(i+1,j)
                e=y**((i+1)/i)
                if e<src.get(q,(1,None))[0]:src[q]=(e,(i,j))
            for k in range(j+1,min(2*T+1,j*2+20)):
                q=(i,k)
                if y*(k/j)**3>=src.get(q,(1,None))[0]:continue
                e=y
                for _ in range(3):
                    e=upper(e,j/i,k/j)
                    if e>1:break
                if e>1:break
                if e<src.get(q,(1,None))[0]:src[q]=(e,(i,j))
    return src
def path(src,t,h):
    x=(t,h)
    p=[]
    while x:
        p.append((x,src[x][0]));x=src[x][1]
    p=p[::-1]
    return [(i,round(-log(z)/i[0],6),z) for j,(i,z) in enumerate(p) if j==0 or j==len(p)-1 or (p[j+1][0][0]==i[0] and p[j+1][0][1]>i[1])]
if __name__=='__main__':
    import sys
    T=int(sys.argv[1]) if len(sys.argv)>1 else 64
    src=pred(T)
    for i in (16,24,32,48,64,96,128):
        if i>T:continue
        print(i,[(j,round(-log(src[i,j][0])/i,6),round(-log(100*src[i,j][0])/i,6)) for j in (i+1,int(i*1.25),int(i*1.5),2*i)])
    for t in (32,64,128):
        if t<=T:print('p',t,path(src,t,2*t))
