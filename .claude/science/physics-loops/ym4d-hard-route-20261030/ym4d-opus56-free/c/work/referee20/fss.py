# step scaling: collect (x=xi(L)/L, F=xi(2L)/xi(L)) from the runs behind the transition, interpolate F, iterate to L=infinity
import re
from math import *
rows={}
cur=None
import sys
for l in open("resXi.txt"):
    m=re.match(r"Lx (\d+) Ly (\d+) b (\S+)",l)
    if m: cur=(int(m[2]),float(m[3]),int(m[1])); continue
    m=re.search(r"xi_2nd\(L\) = (\S+) \+- (\S+)",l)
    if m: rows[cur]=(float(m[1]),float(m[2]))
pts=[]
for (Y,b,L),(x,e) in sorted(rows.items()):
    if (Y,b,2*L) in rows:
        x2,e2=rows[(Y,b,2*L)]; pts.append((x/L,x2/x,Y,b,L)); print("Y %d b %.2f L %3d: xi/L %.4f  xi(2L)/xi(L) %.3f +- %.3f"%(Y,b,L,x/L,x2/x,x2/x*hypot(e/x,e2/x2)))
P=sorted((p[0],p[1]) for p in pts if p[4]>=16)
def F(x):
    if x<=0.04: return 1.0
    Q=[(0.04,1.0)]+P
    for (a,fa),(c,fc) in zip(Q,Q[1:]):
        if a<=x<=c: return fa+(fc-fa)*(x-a)/(c-a) if c>a else fa
    return Q[-1][1]
print("extrapolation with the interpolated F:")
for (Y,b) in sorted({(k[0],k[1]) for k in rows}):
    L=max(k[2] for k in rows if k[:2]==(Y,b)); x=rows[(Y,b,L)][0]; s="%d:%.1f"%(L,x)
    for _ in range(14):
        f=F(x/L); x*=f; L*=2; s+=" %d:%.1f"%(L,x)
        if f<1.003: break
    print(" Y %d b %.2f  %s   exp(11.1 b)=%.2g"%(Y,b,s,exp(11.1*b)))
