"""OF104 positive split, conditioning, and selection costs. No Wilson simulation."""
from fractions import Fraction as Q
from itertools import product
from math import prod, comb

bits = (0,1)
C = ((37,39),(35,41))
# Use counting marginals. Multiplying by product probability factors cancels.
Ew = max(Q(C[x][y]*C[a][b], C[x][b]*C[a][y])
         for x,y,a,b in product(bits, repeat=4))
rows = [sum(row) for row in C]
cols = [sum(row[j] for row in C) for j in bits]
slack = Q(97,100)                 # exp(-eta)

def kernel(i,j,flag):
    split = Q(rows[i]*cols[j],sum(rows))*slack/Ew
    assert slack/Ew**2 <= split/C[i][j] <= slack
    return C[i][j]-split if flag else split

states = list(product(bits, repeat=3))
def weight(x,y):
    # Endpoint correlations couple the boxes within each side.
    return (1+13*(sum(x)==2))*(1+19*(sum(y)==1))
def joint(x,y,flag=None):
    return weight(x,y)*prod(C[a][b] if flag is None else kernel(a,b,f)
                            for a,b,f in zip(x,y,flag or (0,0,0)))
def determinant(x,z,y,t,flag):
    return joint(x,y,flag)*joint(z,t,flag)-joint(x,t,flag)*joint(z,y,flag)

for x,y in product(states,repeat=2):
    assert sum(joint(x,y,f) for f in states) == joint(x,y)
for f in states:
    for x in states:
        # All minors through first row and column suffice by strict positivity.
        z = tuple(a if mark else 0 for a,mark in zip(x,f))
        for y in states:
            assert determinant(x,z,y,states[0],f) == 0
# Without conditioning flags on endpoints the zero pattern retains dependence.
assert determinant(states[0],states[1],states[0],states[1],None) != 0
# For a rank-one kernel the flag probabilities are independent of the endpoints.
p = Q(1,10000)
for k in [1,10,100,101,500]:
    h = (k+99)//100
    tail = sum(comb(k,i)*p**i*(1-p)**(k-i) for i in range(h,k+1))
    assert tail <= comb(k,h)*p**h <= Q(3,100)**h
    assert sum(comb(k,i) for i in range(h)) <= 2**k
print("exp(w)",Ew,"patterns",len(states),"rank-one conditional tables passed")
print("unconditioned determinant",determinant(states[0],states[1],states[0],states[1],None))
print("count and overflow bounds passed")
