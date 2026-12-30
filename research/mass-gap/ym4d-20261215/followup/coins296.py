"""CC296. Exact controls on finite product releases and stationary signs."""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict


def levels(row):
    c=min(row)
    return [(0, (c,c)),(1,tuple(v-c for v in row))]


# One binary exterior spin u, one private spin x, nonuniform joint weights.
w=((1,2),(2,5))
z=sum(map(sum,w))
correct=defaultdict(Q)
wrong=defaultdict(Q)
for u,a,b in product(range(2),repeat=3):
    base=w[u][a]*w[u][b]
    for x in (a,b):
        correct[u,x]+=Q(base,2*z*sum(w[u]))
        wrong[u,x]+=Q(base,2*sum(sum(row)**2 for row in w))
assert all(correct[u,x]==Q(w[u][x],z) for u,x in correct)
assert correct!=wrong

# Exhaust level draws of overlapping factors. Each retained cell is uniform.
by_record=defaultdict(lambda:defaultdict(Q))
for (i,f),(j,g) in product(levels((2,5)), levels((4,1))):
    for x in range(2):
        record=(max(i,j),x if max(i,j) else None)
        by_record[record][x]+=f[x]*g[x]
assert by_record[0,None][0]==by_record[0,None][1]==2
assert [sum(r[x] for r in by_record.values()) for x in range(2)]==[8,5]

for d in (1,2,3,4):
    # Product parity, each candidate fair. Averaging over hidden private coins.
    ss=0
    for a in product((-1,1),repeat=2*d):
        t=1
        for i in range(d):
            t*=Q(a[2*i]+a[2*i+1],2)
        ss+=t*t
    assert Q(ss,4**d)==Q(1,2**d)

for rho in (Q(0),Q(2,3),Q(999,1000)):
    for M in (1,3):
        for r in (2,3,4):
            target=1-rho**(2*M)
            p=(1+rho**M)/2
            value=0
            for bits in product((0,1),repeat=r):
                k=sum(bits)
                value+=p**k*(1-p)**(r-k)*(1-Q(2*k-r,r)**2)
            assert value==Q(r-1,r)*target>0
            # Sharing one candidate would leave zero conditional variance.
print('CC296: normalization, dyadic cells, private coin powers, shared endpoint')
