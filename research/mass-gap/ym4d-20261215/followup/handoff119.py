"""Round 119. Exact comparisons only. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product


def product_matrix(A, B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def power(A, n):
    out = [[F(i==j) for j in range(len(A))] for i in range(len(A))]
    for _ in range(n):
        out = product_matrix(out,A)
    return out


def rare_reset():
    p, r, s, k = F(1,200), F(7,8), 12, 3
    mu = (1-p,p)
    P = [[(1-r)*mu[j]+(i==j)*r for j in range(2)] for i in range(2)]
    a = (1-p/s)*P[0][0]
    states = list(product((0,1),(-1,1)))
    T = [[(P[i][j]+x*y*a*(i==j==0))/2 for j,y in states] for i,x in states]
    assert all(min(t)>0 and sum(t)==1 for t in T)
    X = power(T,k)
    Y = power(T,s-k)
    Z = sum(X[i][j]*Y[j][i] for i,j in product(range(4),repeat=2))
    assert Z==1+r**s+a**s
    total = sum((states[i][0]-p)*(states[j][0]-p)*X[i][j]*Y[j][i]
                for i,j in product(range(4),repeat=2))/(p*(1-p))
    assert total==r**k+r**(s-k)+r**s*(1-2*p)**2/(p*(1-p))+a**s*p/(1-p)
    assert total != r**k*Z


def flat():
    # Three loops at one vertex: regular flat action with one copy per character.
    group = list(product((0,1),repeat=3))
    chars = [[(-1)**sum(x*y for x,y in zip(a,b)) for b in group] for a in group]
    assert product_matrix(chars,chars)==[[8*(i==j) for i in range(8)] for j in range(8)]
    q = F(9999,10000)
    levels = [q**sum(label) for label in group]
    assert levels[0]==1 and sum(t**100 for t in levels)>7
    assert max(abs(t-1) for t in levels)<=3*(1-q)


def recursion():
    K=F(19)
    q=K/(1+K)
    g=initial=F(31)
    defects=[F(i,100) for i in (1,2,0,4,0,6)]
    for a in defects:
        g=(K*g+2*a)/(1+K)
    assert g==q**len(defects)*initial+2*sum(q**j*a for j,a in enumerate(defects[::-1]))/(1+K)
    assert g>q**len(defects)*initial


rare_reset()
flat()
recursion()
print("Centered rare sign, flat character multiplicities and discounted defects pass")
