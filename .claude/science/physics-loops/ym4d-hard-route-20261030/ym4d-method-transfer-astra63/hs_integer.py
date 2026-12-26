from math import prod
from itertools import product
B=2**256
D=500**18*6**9
def trit(h,i):return h//3**i%3
def bag(h):return prod([500,147*B,16*B**2][trit(h,i)] for i in range(3))
def price(i,j,k,l):
    a=i+j;b=k+l
    if (i+k)%2==1 or a+b==1: return 0
    if a==0:return (12 if k>0 else 18) if b==4 else 6
    if a==1:
      if b==3:return 4 if j>0 and k>0 else 6
      return 3 if i==1 else 2
    if b==1:return 3 if k==1 else 2
    return 6
def one(val,x):return int(val==x)
def choices(t,i,x,y,p,q,val):
    a=one(val,x);b=one(val,y);c=one(val,p);d=one(val,q)
    m=0 if t==0 else a if t==1 else a+b
    n=0 if i==0 else c if i==1 else c+d
    return m+n,a+b+c+d
def look(t,i,u,v,p,q):
    x=trit(u,i);y=trit(v,i)
    a=choices(t,i,x,y,p,q,1);b=choices(t,i,x,y,p,q,2)
    return price(a[0],b[0],a[1]-a[0],b[1]-b[0])
def row(t,u,v):
    w=bag(u)*bag(v) if t==0 else bag(v) if t==1 else 1
    h=0
    for k in range(27):
      a=trit(k,0);b=trit(k,1);d=trit(k,2)
      h+=look(t,0,u,v,a,b)*look(t,1,u,v,a,d)*look(t,2,u,v,b,d)*bag(k)
    return w*h
P=[row(k//729,k//27%27,k%27) for k in range(2187)]
values=[sum(P[27*u+v]*P[729+27*u+w]*P[1458+27*v+w] for v,w in product(range(27),repeat=2)) for u in range(27)]
s=sum(values)
if __name__=='__main__':
    print(s%B**3==D)
    print([(i,s//B**i%B/D) for i in range(19)])
    print(sum(s//B**i%B/D for i in range(37)))
    print([sum(s//B**i%B/D for i in range(k,37,2)) for k in [7,8]])
