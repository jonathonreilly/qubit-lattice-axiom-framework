"""DR275. Python 3, exact transfer and test controls, floating affinity checks."""
from fractions import Fraction as F
from math import exp, factorial, log, pi, sqrt


def tr(A):
    return list(zip(*A))


def mul(A, B):
    return [[sum(x*y for x,y in zip(a,b)) for b in tr(B)] for a in A]


def power(A, j):
    B=A
    for _ in range(1,j):
        B=mul(B,A)
    return B


def trace(A):
    return sum(row[i] for i,row in enumerate(A))


def product(A, B):
    return [[x*y for x in a for y in b] for a in A for b in B]


# A non-symmetric half with singular values 1 and 3/4, and an extra
# gauge coordinate. Both gauge directions survive if P is omitted.
K=product([[F(19,20),F(1,20)],[F(1,20),F(19,20)]],
          [[F(3*20,145)+F(3*4*21,4*145),F(3*21,145)-F(3*4*20,4*145)],
           [F(4*20,145)-F(3*3*21,4*145),F(4*21,145)+F(3*3*20,4*145)]])
P=product([[F(1,2)]*2]*2,[[1,0],[0,1]])
assert min(map(min,K))>0 and mul(P,P)==P
R0=mul(K,tr(K))
R=mul(P,R0)
Q=mul(mul(tr(K),P),K)
assert R==mul(R0,P)
I=range(4)
j,d=8,4
D=power(R,j-1)
U=mul(power(R,d-1),K)
V=power(Q,d)
assert mul(U,tr(U))==D and mul(tr(K),U)==V
assert power(mul(tr(K),K),d)!=V
Z=trace(power(R,j))
assert Z==1+F(9,16)**j==sum(a*a for row in V for a in row)
assert sum(K[i][z]*K[k][z]*D[i][k] for i in I for k in I for z in I)==Z

# Directly reconstruct the two different conditional laws at each z.
f=[sqrt(D[i][i]) for i in I]
g=[[float(a)/f[i] for a in U[i]] for i in I]
p=[[float(a*a/Z) for a in row] for row in V]
w=[sum(row) for row in p]
h=[[sqrt(a/w[z]) for a in row] for z,row in enumerate(p)]
C=0.
second=0.
loss=0.
for z in I:
    a=[f[i]*float(K[i][z]) for i in I]
    b=sum(a)
    m=[sum(a[i]*g[i][t] for i in I)/b for t in I]
    length=sqrt(sum(v*v for v in m))
    assert max(abs(m[t]/length-h[z][t]) for t in I)<1e-12
    C+=b*b
    second+=b*b*length*length
    loss+=sum(a[i]*b*sum((g[i][t]-h[z][t])**2 for t in I)/2 for i in I)
    actual=[[K[i][z]*K[k][z]*D[i][k] for k in I] for i in I]
    assert actual[0][0]*actual[1][1]>actual[0][1]*actual[1][0]
assert float(Z)<C<float(trace(D)) and abs(second-float(Z))<1e-12
assert 0<loss/C<1-float(Z/trace(D))


def affinity(p):
    a=[sum(row) for row in p]
    b=[sum(row) for row in tr(p)]
    return sum(sqrt(p[i][t]*a[i]*b[t]) for i in I for t in I)


# A nonuniform, nonreversible degradation. The second conditional vector
# must be pushed through the first channel as a square root of a density.
L=[[.6*int(i==z)+.4*(z+1)/10 for z in I] for i in I]
out=mul(tr(L),p)
both=mul(out,L)
h2=[[sqrt(out[t][z]/w[z]) for t in I] for z in I]
assert abs(sum(map(sum,both))-1)<1e-12
assert max(abs(h2[z][t]-mul(h,L)[z][t]) for z in I for t in I)>.01
assert affinity(p)<=1/sqrt(float(Z))
for target,old,new in [(h,p,out),(h2,out,both)]:
    loss=sum(w[i]*L[i][z]*sum((target[i][t]-target[z][t])**2 for t in I)
             for i in I for z in I)
    diff=affinity(new)-affinity(old)
    assert 0<diff<sqrt(loss)
    if target is h:
        initial=loss
    else:
        assert loss<initial
marg=[sum(row) for row in both]
info=sum(both[i][t]*log(both[i][t]/(marg[i]*marg[t])) for i in I for t in I)
assert exp(-info/2)<=affinity(both)
assert exp(-info/2)>1/sqrt(float(Z))  # fails if the degradation cost is deleted

# n=2 and rho=2. For standard noise U=exp(-|N|^2/2) is uniform.
# Under doubled variance its CDF is sqrt(u). The likelihood is 1/(2 sqrt(u)).
# At threshold 5/2 the upper set has U<=1/25. Check all grid step tests.
N=10
q1=[F(2*i+1,N*N) for i in range(N)]
q2=[F(1,N)]*N
tail1,tail2=sum(q1[:2]),sum(q2[:2])
assert (tail1,tail2)==(F(1,25),F(1,5))
for mask in range(1<<N):
    a,b=[sum(p for i,p in enumerate(q) if mask>>i&1) for q in (q1,q2)]
    assert b<=F(5,2)*a+tail2
assert tail2>F(5,2)*tail1+tail1  # using the wrong tail law fails
assert tail2>F(5,2)*tail1       # deleting the tail fails

# Fixed margin in (2), using the exponential upper on the normal tail.
e8=sum(F(8**k,factorial(k)) for k in range(22))
assert e8>2900 and (F(19,20)-F(3,2900))**2>F(9,10)
# Hidden bit: shrinking stationary weight changes its matrix but not the trace.
r=F(999,1000)
for a in (F(1,2),F(1,10**12)):
    B=[[r*int(i==k)+(1-r)*v for k,v in enumerate((a,1-a))] for i in range(2)]
    assert trace(power(B,32))==1+r**32>F(10,9)
assert -6*log(1-exp(-pi))>log(10/9)
print("DR275 projected arms, both degradations, likelihood, margin and controls passed")
