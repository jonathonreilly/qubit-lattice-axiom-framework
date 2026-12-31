"""Exact finite controls for the two thermal laws and the ranking trial."""
from fractions import Fraction as F
from itertools import product
from math import comb

def mul(A,B):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]

def power(A,k):
    out = [[F(i==j) for j in range(len(A))] for i in range(len(A))]
    for _ in range(k):
        out = mul(out,A)
    return out

def diag(A):
    return [v[i] for i,v in enumerate(A)]

def normalized(u):
    return [x/sum(u) for x in u]

R = [[F(x,12) for x in row] for row in [[10,1,1],[1,7,4],[1,4,7]]]
assert all(sum(row)==1 for row in R)
Q,S=power(R,2),power(R,6)
nu=normalized(diag(Q))
assert nu == [F(17,39),F(11,39),F(11,39)]
# Nonuniform counts. Grouping the label matrix across equal pins and
# moving one diagonal square root by similarity gives S times G.
def comparison(counts):
    group=normalized(counts)
    g=[a/b for a,b in zip(group,nu)]
    G=[[g[i] if i==j else 0 for j in range(3)] for i in range(3)]
    L=power(R,3)
    LL=mul(mul(L,G),L)
    diff=sum(abs(LL[i][j]-S[i][j]) for i,j in product(range(3),repeat=2))
    assert diff<F(1,1000)
    for p in [4,8]:
        actual=diag(power(mul(S,G),p))
        raw=diag(power(R,6*p))
        desired=[g[i]*raw[i] for i in range(3)]
        assert sum(abs(a-b) for a,b in zip(actual,desired))<=p*diff*(1+diff)**(p-2)*(2+diff)
        if diff==0:
            assert actual==desired
            assert normalized(actual)!=nu
            assert normalized(actual)!=normalized([x*q for x,q in zip(raw,nu)])
comparison([17,11,11])
comparison([170001,109999,110000])

def pos(x):
    return max(x,F(0))

def ranking(p,q,c,n):
    # Exact Bayes success under one random cold index and n-1 warm.
    ratio=[x/y for x,y in zip(p,q)]
    h=[F(0)]*(n+1)
    for row in product(range(len(q)),repeat=n):
        a=F(1)
        for x in row:
            a*=q[x]
        r=sorted([ratio[x] for x in row],reverse=True)
        for j in range(1,n+1):
            h[j]+=a*sum(r[:j])/n
    score=max(x-c*j/n for j,x in enumerate(h))
    goal=sum(pos(x-c*y) for x,y in zip(p,q))
    a=max(max(ratio),c)
    mass=sum(q[i] for i,t in enumerate(ratio) if t>c)
    assert h[n]==1 and score<=goal
    assert (goal-score)**2<=a*a*(mass*(1-mass)/n+F(1,4*n*n))
    return score,h

for n in range(1,6):
    for c in [F(1,3),F(1),F(3,2)]:
        ranking(normalized(diag(power(R,48))),normalized(diag(power(R,24))),c,n)
        ranking([F(3,4),F(1,4)],[F(1,8),F(7,8)],c,n)
# A repeated common competitor would make the probability j/n by ties.
score,h=ranking([F(3,4),F(1,4)],[F(1,8),F(7,8)],F(1),3)
assert score>0 and h[1]>F(1,3)
# Position information can be cheaper than naming the whole subset.
assert comb(512,5)>2**20 and F(1,2**5)>F(1,comb(512,5))
# The large-message control. Test inequalities after squaring positives.
z=1+20*F(3,100)**2
a=1+20*F(3,100)
assert (1/z-F(65,100))**2>F(33,100)**2/z
assert F(32,100)**2*a*a/z>F(1,4)
assert 1/z**4-(1/z-1/z**2)**2/2>F(92,100)
assert 1-(a*a/z-1)**2/2<0
# Equal duplicated levels halve the purity even with rare stationary weights.
for x in (F(1,10000),F(9999,10000)):
    purity=(1+x**4)/(1+x*x)**2
    assert (purity>F(79,100))==(x<F(1,2))
# Only one pin is cold. Losing the full joint normalization or giving
# every competing coordinate a fresh cold bit changes the experiment.
p,q=F(3,4),F(1,8)
assert p*(1-q)+(p*q+(1-p)*(1-q))/2==F(1,2)+(p-q)/2
assert p*(1-q)+(p*q+(1-p)*(1-q))/2>F(1,2)
# Check the positive-part flag on a two-coordinate decision. A single
# parity bit can reveal which sign to select after one coordinate is exposed.
records=list(product([0,1], repeat=2))
cost=F(0)
for i,j in records:
    parity=i^j
    decoded=i^parity
    assert decoded==j
    cost+=F(decoded*(2*j-1),4)
assert cost==F(1,2)
# Conditional mutual information is log(2), bounded below by 1/2.
assert cost*cost<=F(1,2)/2
# On the sharp competition family an undersized list forces every
# positive count to cost more than the unit success bound.
N=100**3
a0=1+N*F(1,100**2)
q0=1+N*F(1,100**4)
assert a0*a0>q0*30**2
assert F(1,q0)-F(1,3)>F(13,20)
print("Exact controls passed for repeated pins, perturbed frequencies, ranking, and slow signs.")
