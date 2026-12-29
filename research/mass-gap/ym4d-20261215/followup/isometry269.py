"""TI269: exact rational controls, including nonpositive signed maps."""
from fractions import Fraction as F
from itertools import product

def trans(a):
    return list(map(list, zip(*a)))

def mul(a,b):
    bt = trans(b)
    return [[sum(x*y for x,y in zip(r,c)) for c in bt] for r in a]

def diag(x):
    return [[a*(i==j) for j in range(len(x))] for i,a in enumerate(x)]

def power(a,k):
    b = diag([F(1)]*len(a))
    for _ in range(k):
        b = mul(b,a)
    return b

def trace(a):
    return sum(row[i] for i,row in enumerate(a))

# Two atomic children of equal mass, one wavelet with total mass 1/4.
labels = [0,1,-1]
weights = [F(3,4),F(1,8),F(1,8)]
u = [[F(1+2*s*x,2) for x in (-1,1)] for s in labels]
assert min(map(min,u)) < 0
assert mul(mul(trans(u),diag(weights)),u) == diag([F(1,2)]*2)
# A common sign is essential within one contraction.
read = [sum(a*x for a,x in zip(row,(-1,1))) for row in u]
assert sum(p*x*x for p,x in zip(weights,read)) == 1
assert sum(p*x for p,x in zip(weights,read))**2 == 0
# It must not be shared across independent whole copies.
assert sum(p*x**4 for p,x in zip(weights,read)) == 4

pairs = list(product(range(3),repeat=2))
rows = list(product((-1,1),repeat=2))
w = [weights[i]*weights[j] for i,j in pairs]
U = [[u[i][x]*u[j][y] for x,y in product(range(2),repeat=2)] for i,j in pairs]
assert mul(mul(trans(U),diag(w)),U) == diag([F(1,4)]*4)

def transfer(a):
    def half(x):
        return 1+a*x[0]*x[1]
    return [[half(x)*half(y)*(1+a*x[0]*y[0])*(1+a*x[1]*y[1])
             for y in rows] for x in rows]

for a in [F(1,500), F(1,1000)]:
    t = transfer(a)
    lifted = mul(mul(U,t),trans(U))
    assert min(map(min,lifted)) > 0
    ordinary = mul(t,diag([F(1,4)]*4))
    signed = mul(lifted,diag(w))
    for k in (1,2,4,6):
        raw = trace(power(ordinary,k))
        assert raw == trace(power(signed,k))
        # Evaluate the trace of the actual positive compression.
        keep = [j for j,(x,y) in enumerate(pairs) if not (x and y)]
        cut = [[signed[i][j] for j in keep] for i in keep]
        tm = power(signed,k)
        bad = sum(tm[i][i] for i in range(9) if i not in keep)/raw
        retained = trace(power(cut,k))/raw
        assert 1-k*bad <= retained <= 1
        if k>1:
            assert retained < 1-bad  # one-cut loss alone understates the cost
    print("coupling, lost fraction over six rows", a, float(1-retained))

# A positive one-link PSD factor 1+a*x*y has transformed opposite signs 1-4a.
a = F(1,2)
t = [[1+a*x*y for y in (-1,1)] for x in (-1,1)]
assert min(map(min,t)) > 0 and min(map(min,mul(mul(u,t),trans(u)))) < 0
# Worst graph factors in the deletion proof, with C1*eta = 2^-30.
r = F(2**17,2**30)
assert 256*r < 1 and r/(1-256*r) < F(1,2)
print("isometry, positive trace and adverse controls passed")
