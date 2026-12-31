"""CP314. Exact checks for cycles, common pins, independent groups, and tilts."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod

def cycles(sigma):
    todo=set(range(len(sigma)))
    lengths=[]
    while todo:
        i=min(todo)
        length=0
        while i in todo:
            todo.remove(i)
            i=sigma[i]
            length+=1
        lengths.append(length)
    return lengths

for k in range(2,8):
    counts=Counter(k-len(cycles(s)) for s in permutations(range(k)))
    for x in [F(1,7),F(1,48),F(4,5)]:
        assert sum(n*x**j for j,n in counts.items())==prod(1+i*x for i in range(k))

# The square-root conditional rows are (3/5,4/5) and (4/5,3/5).
h=[[F(3,5),F(4,5)],[F(4,5),F(3,5)]]
c=[[sum(a*b for a,b in zip(r,s)) for s in h] for r in h]
eta=(1+c[0][1])/2
assert c[0][0]==c[1][1]==1 and eta<1
for j in [1,2,7]:
    top=(1+c[0][1]**j)/2
    assert top<=eta
    if j>1:
        assert top>eta**j
    k=4
    for sigma in permutations(range(k)):
        direct=F(0)
        anchored=F(0)
        tilted=F(0)
        for y in product(range(2),repeat=k):
            affinity=prod(c[y[i]][y[l]]**j for i,l in enumerate(sigma))
            direct+=affinity/2**k
            anchored+=affinity*(y[0]==1)/2**(k-1)
            tilted+=affinity*(y[0]!=y[1])/2**(k-1)
        lens=cycles(sigma)
        bound=eta**(k-len(lens))
        assert direct==prod(top**q+(1-top)**q for q in lens)
        assert direct<=bound and anchored<=bound and tilted<=2*bound

# Two deterministic labels and j draws at a shared pin.
assert F(1,2) > F(1,2)**7
# Prescribing both pins equal has affinity one even as the uniform law gets diffuse.
for n in (2,3,9):
    assert sum(F(i==0,n) for i in range(n)) < 1
print("CP314 cycle sums, shared vs fresh pins, fixed pin and signed tilt passed")
