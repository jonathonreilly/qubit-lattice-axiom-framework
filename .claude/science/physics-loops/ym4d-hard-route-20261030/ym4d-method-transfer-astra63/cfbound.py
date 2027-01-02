from csupport import *
from math import sqrt,exp,factorial,ceil
from collections import Counter
u=.2064;q=u*u
w=.029;v=.09;v0=.0076
R=4.01;vtx=1.34
T=[(1+v)**i*(1+v0)**(6-i) for i in range(7)]
f=[sqrt(1+.49**2*(T[i]-1-i*v-(6-i)*v0)) for i in range(7)]
d=[sqrt(T[i])/f[i] for i in range(7)]
a=[max(r,sqrt(r*vtx)) for r in d]
def cn(s,detail=False):
    D=[(e&s).bit_count() for e in touch];V={i for i in range(27) if D[i]}; l=len(V);k=s.bit_count()
    comp={};p=0
    for x in V:
        if x in comp:continue
        Q=[x];comp[x]=p
        while Q:
            j=Q.pop()
            for y,b,g in graph[j]:
                if b&s and y not in comp:comp[y]=p;Q.append(y)
        p+=1
    r=k-l+p;L=len([x for x in V if D[x]>2])
    # #paths through unselected links, endpoint both in V
    b=set(i for i in range(27))
    pi=[0]*5;po=[0]*5
    def grow(x,y,z,t):
        if y in comp and t>0 and x<y:
            (pi if comp[x]==comp[y] else po)[t]+=1
        if t==4:return
        for w,e,i in graph[y]:
            if not s&e and w!=z:grow(x,w,y,t+1)
    for x in V:grow(x,x,-1,0)
    return tuple(sorted(D,reverse=True)),p,r,tuple(pi),tuple(po)
def val(h,exact=1):
    D,p,r,pi,po=h;l=sum(x>0 for x in D);k=sum(D)//2
    A=max(a[x] for x in D)
    g=math.prod(f[i] for i in D);y=A*q
    z=27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8
    z+=27*6*5**7*y**9/18/(1-5*y)
    z*=R
    tail=l*4*5**3*4/2*y**5*A/(1-5*y)
    x=[A*y**i*pi[i] for i in range(5)];o=[A*y**i*po[i] for i in range(5)]
    G=exp(sum(x)+z+tail)*(exp(sum(o))-sum(o))
    # sum exponents with minimal |B| >=h
    G1=G-1
    G2=G1-x[1]
    G3=G2-x[2]-x[1]**2/2-o[1]**2/2
    Gh={4:G3,6:G2,8:G1}.get(k,G1+1-(2/2**r))
    return g*2**r*Gh*u**k, (z,sum(x),sum(o),tail,g,Gh)
import math
if __name__=='__main__':
    print('vertex prices',f,d,a)
    for k in [4,6,8,10]:
        with (root/f'guide_co{k}.pkl').open('rb') as file:S=pickle.load(file)
        groups=defaultdict(lambda:[0,0,0])
        for s,n in S:
            z=cn(s)
            F,(tau,X,O,tail,g,Gh)=val(z)
            D,p,r,pi,po=z
            if k<=8:print(k,n,p,r,D.count(4),pi[1:4],po[1:3],'G',round(Gh,3),'F',round(F,10),'l2',round(10.5*F*sqrt(n),7))
            for key in [('k',k),('r',r),('p,r',p,r)]:
                v=groups[key];v[0]+=n;v[1]+=n*F;v[2]+=n*F*F
        for key,(n,u1,l2) in groups.items():print(key,n,round(u1,7),round(sqrt(l2)*10.5,7))
