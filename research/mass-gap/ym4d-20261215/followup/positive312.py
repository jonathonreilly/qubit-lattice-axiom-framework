"""Finite exact controls for PC312. Run with Python 3."""
from fractions import Fraction as F
from itertools import product

def mm(x, y):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*y)] for r in x]

def tr(x):
    return sum(r[i] for i,r in enumerate(x))

def power(x, k):
    z = [[int(i==j) for j in range(len(x))] for i in range(len(x))]
    for _ in range(k):
        z = mm(z,x)
    return z

def purity(x):
    return tr(mm(x,x))/tr(x)**2

def n2(x):
    return sum(v*v for row in x for v in row)

def sub(x, y):
    return [[a-b for a,b in zip(r,s)] for r,s in zip(x,y)]

# Three true rows with one hidden sign and a duplicate side.
# w_i are the discrete masses relative to the counting reference here.
a = F(1,3)
e = [1,1,1]
v = [1,1,-2]
R = [[F(1,3) + a*i*j/6 for j in v] for i in v]
pins = [0,2]
w = [2,1]
def matrix(j):
    p = power(R,j)
    # Diagonal similarity removes square roots.
    return [[p[i][l]*w[h] for h,l in enumerate(pins)] for i in pins]

for b in [2,3,5]:
    j = b-1
    T = power(R,2*j)
    A = power(R,j)
    G = [[sum(w[h]*A[i][l]*A[m][l] for h,l in enumerate(pins))
          for m in range(3)] for i in range(3)]
    residual = tr(power(matrix(2*j),2))-2*tr(matrix(4*j))+tr(power(R,4*j))
    assert n2(sub(G,T)) == residual == 0
    d = 2*b
    for k,r in product([1,2,4],range(d)):
        z = mm(power(matrix(d),k-1),matrix(d+r))
        assert purity(z) == purity(power(R,k*d+r))
        if r:
            assert purity(z) != purity(power(matrix(d),k))

# Noncommuting, singular columns and residual edge.
U = [[F(1,2),F(1,3),F(1,4)], [F(1,5),F(1,7),F(1,10)]]
V = list(zip(*U))
C = mm(U,V)
W = [[F(4,5),F(1,5)], [F(1,5),F(4,5)]]
assert mm(C,W) != mm(W,C)
for k,r in product([1,2,6],[0,1,3]):
    A = mm(power(C,k),power(W,r))
    D = mm(power(mm(V,U),k-1),mm(V,mm(power(W,r),U)))
    assert tr(D) == tr(A) and purity(A) == purity(D)

for eps,rho,t in product([F(1,2),F(1,10**22)],[F(1,4),F(99999,100000)],[2,4,8]):
    p = [1-eps,eps]
    P = [[(1-rho)*p[j]+rho*(i==j) for j in range(2)] for i in range(2)]
    B = power(P,t//2)
    y = [[B[i][j]/p[j]-1 for j in range(2)] for i in range(2)]
    var = sum(p[i]*p[j]*sum(p[l]*y[i][l]*y[j][l] for l in range(2))**2
              for i,j in product(range(2),repeat=2))
    assert var == rho**(2*t)
    assert purity(power(P,2*t)) == (1+var**2)/(1+var)**2
    assert purity([[p[0]]]) == 1 and var > 0
    # Separate boundary tilts can select the tiny sector.
    K = [[power(P,t)[i][j]/p[j] for j in range(2)] for i in range(2)]
    for l,r in product([eps,F(1,2),1-eps],repeat=2):
        H = [[K[i][j]*[l,1-l][i]*[r,1-r][j] for j in range(2)] for i in range(2)]
        chi = sum(H[i][j]**2/(sum(H[i])*sum(row[j] for row in H))
                  for i,j in product(range(2),repeat=2))
        assert 1 < chi <= 2

# Product versus a shared activation bit and independent label axes.
p = F(79,100)
for r in [2,3,9]:
    assert p > p**r and (1-p)**r < 1-p
    assert p**r*(1-p**r)/(p**r)**2 == 1/p**r-1
assert 79*F(1126,1000)**2>100
print("PC312 rational controls passed")
