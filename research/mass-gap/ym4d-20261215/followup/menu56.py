"""MT56. Finite quaternion enumeration and counts."""
from itertools import product
from collections import Counter
from math import pi,log

q=[1,-1,2,-2,3,-3,4,-4]
table=[[1,2,3,4],[2,-1,4,-3],[3,-4,-1,2],[4,3,-2,-1]]
def mul(a,b):
    return (1 if a*b>0 else -1)*table[abs(a)-1][abs(b)-1]
def inv(a):
    return a if abs(a)==1 else -a


def face(mask,k,g):
    x=1
    for i,which in enumerate(mask):
        a=q[(3*i+which+2)%8]
        if not which:
            if i==k:
                a=mul(g,a)
            if (i+1)%4==k:
                a=mul(a,inv(g))
        x=mul(x,a)
    return x


all_masks=[x for x in product((0,1),repeat=4) if 0<sum(x)<4]
for x in all_masks:
    k=next(i for i in range(4) if x[i-1]!=x[i])
    assert Counter(face(x,k,g) for g in q)==Counter(q)
    assert len(set((face(x,k,g),face(x,k,h)) for g,h in product(q,repeat=2)))==64
    assert len(set((face(x,k,g),face(x,k,g)) for g in q))==8
print('14 proper masks, 64 independent outputs, 8 with a shared gauge')
for n,b in [(8,2),(12,3),(16,4),(24,6)]:
    edges=list(product(range(0,n,2), range(0,n,b),range(0,n,2)))
    points={(x+i,y,z) for x,y,z in edges for i in [0,1]}
    assert len(points)==2*len(edges)==n**3//(2*b)
    print('side, spacing, disjoint witnesses',n,b,len(edges))
for beta in (100,10**6,10**12):
    per=(63/6+log(2/pi)/2+1.5*log(12/beta))/2
    print("beta, log fixed-mask upper per witness",beta,format(per,'.8f'))
