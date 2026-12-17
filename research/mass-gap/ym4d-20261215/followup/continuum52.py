"""Finite identities behind CU52. No trajectory sampling or Wilson input."""
from fractions import Fraction as Q
from itertools import product
from math import exp, sinh

def matrix(n, f):
    return [[Q(f(i,j)) for j in range(n)] for i in range(n)]

def transpose(a):
    return [list(row) for row in zip(*a)]

def combine(a,b,s=1):
    return matrix(len(a), lambda i,j: a[i][j]+s*b[i][j])

def mul(a,*rest):
    for b in rest:
        a = [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)]
             for row in a]
    return a

def tensor(a,b):
    n = len(b)
    return matrix(len(a)*n, lambda i,j:
                  a[i//n][j//n]*b[i%n][j%n])

def diag(v):
    return matrix(len(v), lambda i,j: v[i] if i==j else 0)

def inverse(a):
    n = len(a)
    aug = [row + [Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        pivot = next(i for i in range(j,n) if aug[i][j])
        aug[j],aug[pivot] = aug[pivot],aug[j]
        aug[j] = [x/aug[j][j] for x in aug[j]]
        for i in range(n):
            if i != j:
                aug[i] = [x-aug[i][j]*y for x,y in zip(aug[i],aug[j])]
    return [row[n:] for row in aug]

# Two links per tile. Their positive weights D interact within the tile.
one = diag([1,1])
c = [[Q(3),Q(1)],[Q(1),Q(3)]]
C = tensor(c,c)
D = diag([3,1,1,3])
T = mul(D,C,D)
B = tensor([[Q(0),Q(2)],[Q(1),Q(0)]],one)
J = mul(D,B,inverse(D))
push = mul(C,J,inverse(C))
# Deliberately leave a finite error in one coefficient.
push[1][2] += Q(1,17)
A = mul(D,push,inverse(D))
err = combine(mul(C,J), mul(push,C), -1)
E = matrix(4,lambda i,j:err[i][j]/C[i][j])
resid = matrix(4,lambda i,j:T[i][j]*E[i][j])
left = mul(T,B)
right = mul(A,T)
assert left == combine(right,resid)
bad = mul(D,C,B,inverse(C),inverse(D),T)
assert left != bad
# Compare two independent replacements with a direct double kernel product.
full = mul(tensor(T,T),tensor(B,B))
corrected = combine(combine(full,tensor(resid,left),-1),
                    tensor(left,resid),-1)
both = tensor(resid,resid)
assert corrected != tensor(right,right)
assert combine(corrected,both) == tensor(right,right)
print("cut residual maximum", max(abs(x) for row in E for x in row))
print("omitting the spatial weight or the double residual changes the kernel")

# The tensor product formula uses skew-adjointness before taking norms.
I = diag([1]*4)
skew = combine(A,transpose(A),-1)
source = combine(I,skew,Q(1,9))
assert mul(transpose(source),source) == combine(
    I,mul(transpose(skew),skew),Q(1,81))
symmetric = combine(A,transpose(A))
wrong = combine(I,symmetric,Q(1,9))
assert mul(transpose(wrong),wrong) != combine(
    I,mul(transpose(symmetric),symmetric),Q(1,81))
print("skew cancellation fails for the symmetric perturbation")

# Maximizing one sign per run gives an absolute sum, unlike one common sign.
data = [Q(1), Q(-1,3), Q(-1), Q(1,4)]
costs = [sum(data[:2]),sum(data[2:])]
best = max(sum(s*x for s,x in zip(sign,costs))
           for sign in product((-1,1),repeat=2))
assert best == sum(map(abs,costs)) > abs(sum(costs))
print("two run signs",best,"one sign",abs(sum(costs)))

# Gaussian raw cylinder control. For unit normals of covariance r,
# E sin X sin Y = exp(-1) sinh(r) by the cosine difference identity.
for m in (8,64,512,4096):
    time = exp(-1)*sinh(exp(-1/m))
    space = exp(-1)*sinh(Q(1,2)*exp(-1/m))
    print("mesh",m,"unit-time covariance %.8f half-space shift %.8f" %
          (time,space))


# An infinite list with no successes beyond an enumerated prefix.
# Every prefix with positive total score has a successful maximizer, and
# for any maximum every backward run meets the slope threshold.
count = 0
for success in product((0, 1), repeat=10):
    if sum(success[:6]) < 3:
        continue
    seq = success + (0,)
    scores = [4*sum(seq[:i])-i for i in range(len(seq)+1)]
    ell = max(range(len(scores)), key=scores.__getitem__)
    assert ell >= 2 and seq[ell-1] and not seq[ell]
    assert all(4*sum(seq[ell-b:ell]) >= b for b in range(1,ell+1))
    assert all(4*sum(seq[ell:ell+b]) <= b for b in range(1,len(seq)-ell+1))
    count += 1
print("finite records preserving the doubled failure", count)

# Projection bound for the centered Cesaro signal. Mixture of two static
# means with independent-in-time noise. Fixed sample success by itself
# does not imply concentration over the components.
for shift in (Q(0),Q(1,4)):
    n = 7
    mean_square = sum((shift+sum(row,Q(0))/n)**2
                      for row in product((-1,1),repeat=n))/2**n
    assert mean_square == shift**2 + Q(1,n) >= shift**2
    if shift:
        assert mean_square > Q(1,n)
print("nonzero conditional mean leaves a Cesaro variance floor")
