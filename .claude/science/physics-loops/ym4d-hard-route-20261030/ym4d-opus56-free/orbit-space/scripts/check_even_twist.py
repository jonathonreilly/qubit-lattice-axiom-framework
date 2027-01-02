# Checks (plain Python): (1) referee's field for even L: links q_i on the slice x_i=0, 1 elsewhere, times a Z2 field with all plaquettes -1:
# plaquette count and spectrum of N -> G_L ; (2) G_L for small L, even and odd ; (3) repair of Theorem 2T: nothing to compute.
import itertools
from math import cos, pi
def G(L):
    a=[2-2*cos(2*pi*n/L) for n in range(L)]; b=[2-2*cos(2*pi*(n+0.5)/L) for n in range(L)]
    return sum(1/(x+y+z) for x in a for y in b for z in b)/L**3
print("G_L:",{L:round(G(L),4) for L in (2,3,4,5,6,7,8,9,10,12,16,24)})
def qm(p,q):
    a,b,c,d=p; e,f,g,h=q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)
def qi(p): return (p[0],-p[1],-p[2],-p[3])
Q=[(0,1,0,0),(0,0,1,0),(0,0,0,1)]; one=(1,0,0,0)
for L in (2,4,6):
    def link(x,i):
        s=(-1)**(sum(x[:i]))            # staggered signs: every plaquette -1 for even L
        u=Q[i] if x[i]==0 else one
        return tuple(s*t for t in u)
    sh=lambda x,i: tuple((x[j]+(j==i))%L for j in range(3))
    cnt={}
    for x in itertools.product(range(L),repeat=3):
        for i in range(3):
            for j in range(i+1,3):
                p=qm(qm(link(x,i),link(sh(x,i),j)),qm(qi(link(sh(x,j),i)),qi(link(x,j))))
                cnt[p[0]]=cnt.get(p[0],0)+1
    nP=3*L**3
    print("L",L,"plaquette values",cnt,"V/(2|P|)=",sum((1-k)*v for k,v in cnt.items())/(2*nP),"  1-1/L^2=",1-1/L**2)
