from csupport import *
from itertools import permutations
from math import exp,sqrt,prod
from collections import defaultdict
def trit(v,i):return v//(3**i)%3
def move(v,i,j=1):return v+(((trit(v,i)+j)%3)-trit(v,i))*(3**i)
def edge_index(x): # convert guide positive edge to missing site
    v,i=divmod(x,3)
    return 3*move(v,i,-1)+i
def edge_data(e):
    z,i=divmod(e,3)
    return move(z,i),move(z,i,2),i
def grouped(l):
    groups=[]
    for e in l:
        x,y,i=edge_data(e)
        t={x,y}
        new=[]
        for k in groups:
            if k&t:t.update(k)
            else:new.append(k)
        new.append(t);groups=new
    return groups
def images(l):
    for e in l:
        z,i=divmod(e,3)
        for j in ((i+1)%3,(i+2)%3):
            dirs=[i,j,3-i-j]
            for signs in product([1,-1],repeat=3):
                def f(u):
                    v,d=divmod(u,3)
                    p=sum(((trit(v,g)-trit(z,g))*s%3)*3**q for q,(g,s) in enumerate(zip(dirs,signs)))
                    return 1<<(3*p+dirs.index(d))
                yield sum(map(f,l))
def classify(l):
    groups=grouped(l)
    G=[set(y for y,b,h in a) for a in graph]
    for e in l:
        x,y,i=edge_data(e)
        G[x].remove(y);G[y].remove(x)
    V=set.union(*groups)
    def forward(V,n=6):
        yy=[int(x in V) for x in range(27)]
        r=[]
        for j in range(1,n+1):
            w=[sum(yy[y] for y in G[x]) for x in range(27)]
            if j>1:w=[z-(len(G[x])-int(j>2))*xx[x] for x,z in enumerate(w)]
            r.append(sum(w[x] for x in V)//2)
            xx,yy=yy,w
        return r
    counts=forward(V)
    p1,p2=map(sum,zip(*(forward(t,2) for t in groups)))
    return [len(V),len(groups),p1,counts[0]-p1,p2,counts[1]-p2]+counts[2:]
def candidates(k):
    with (root/f'guide_co{k}.pkl').open('rb') as f:S=pickle.load(f)
    out=[]
    for x,n in S:
        l=sorted(edge_index(s) for s in bits(x))
        orb=list(images(l));c=min(orb);m=orb.count(c)
        assert m*n==1296
        l=list(bits(c))
        out.append((c,l,m,n,classify(l)))
    return sorted(out)
def constant(k,v):
    d=k-v
    A=[1.217,1.263,1.307][min(d,2)]
    J=[1.106,1.19,1.275][min(d,2)]
    f=1.00011**(27-v)*1.00171**v*1.008**(k-v)
    return A,J,f
u=.2064;q=.04261;R=4.01
def evals(k,T,detail=0):
    v,p,i,o,j,b,m,n,s,t=T
    r=k-v+p
    A,J,f=constant(k,v)
    y=A*q
    L=[0,i+o,j+b,m,n,s,t]
    if k==4:L[3]-=4
    x=A*y*i;z=A*y*o
    xx=A*y**2*j;zz=A*y**2*b
    wc=R*(27*y**3+81*y**4+324*y**5+1148*y**6+5508*y**7+26366*y**8+108405*y**9+81*5**8*y**10/10/(1-5*y))
    long=v*8*5**5*y**7*A/(1-5*y)
    g0=wc+long+sum(A*y**j*L[j] for j in range(1,7))
    G=exp(g0)-(z+zz)*(1+x+xx+wc)
    W=0
    if k==4:
        G-=1+xx+A*y**3*L[3]+R*27*y**3
        W=2*f*u**10*J**4*L[3]
    if k==6:
        G-=1+x+xx+(x*x+z*z)/2+R*27*y**3
        G+=q*q*(j*J**3+(comb(i,2)+comb(o,2))*J**4)+27*R*(q*J)**3
        W=2*(u**6*.0012*int(r==2)+u**8*.121*i)
    if k==8:
        G-=1+x
        G+=q*i*J**2
        W=2*u**8*.121*int(r==2)
    if k>=10:G-=2/2**r
    out=2**r*G*f*u**k+W
    if detail:print('case',k,T,'exp',round(g0,6),'rem',round(G,6),'price',round(out,10),'W',round(W,10))
    return out
if __name__=='__main__':
    import json
    total=0;certs={}
    for k in [4,6,8,10]:
        S=candidates(k);certs[k]=S
        e=[(evals(k,T,k<=6),n,k-T[0]+T[1]) for c,l,m,n,T in S]
        print('k',k,'#',len(S),'N',sum(n for z,n,r in e),'rmax',max(r for z,n,r in e))
        if k==4:
            cp=.45*81*e[0][0];print('cost4',cp);continue
        J=sum(z*z*n for z,n,r in e);total+=J
        print('sum squares',J,'piece',7.9*sqrt(J),'cum',7.9*sqrt(total))
    a=.003317+.000219+.000312+cp+7.9*sqrt(total+4e-8)
    print('total, S',a,((sqrt(a)+.00069)/1.0228)**2)
    with (root/'guide_orbits.json').open('x') as f:json.dump(certs,f)
