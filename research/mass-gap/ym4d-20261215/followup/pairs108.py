"""SP108 exact quaternion and tangent-law checks. Run with Python 3."""
from fractions import Fraction as F
from itertools import product, permutations
def mul(p,q):
    a,b,c,d=p
    x,y,z,t=q
    return (a*x-b*y-c*z-d*t,a*y+b*x+c*t-d*z,
            a*z+c*x+d*y-b*t,a*t+d*x+b*z-c*y)
def inv(q):
    return (q[0],)+tuple(-v for v in q[1:])
def com(a,b):
    return mul(mul(a,b),mul(inv(a),inv(b)))
def det(A):
    return sum((-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
               *A[0][p[0]]*A[1][p[1]]*A[2][p[2]]
               for p in permutations(range(3)))
one=(1,0,0,0)
for s in range(2,22):
    c,t=F(s*s-1,s*s+1),F(2*s,s*s+1)
    for i,j in product((1,-1),repeat=2):
        a=(c,i*t,0,0)
        b=(c,0,j*t,0)
        x=com(a,b) if i*j>0 else com(b,a)
        assert x[0]==1-2*t**4 and x[3]>0
        assert com(a,one)==com(one,b)==one
qs=[(F(3,5),F(4,5),0,0),(F(5,13),0,F(12,13),0),(F(8,17),0,0,F(15,17))]
for a,b,c in product(qs,repeat=3):
    x=mul(mul(a,inv(b)),c)[0]
    y=mul(mul(a,c),inv(b))[0]
    assert (x-y)**2==4*det([a[1:],b[1:],c[1:]])**2
M=[[6,-1,0],[-1,6,-1],[0,-1,6]]
v=[1,-1,1]
# Cramer's rule, independent of the printed inverse.
s=sum(v[j]*F(det([[v[i] if k==j else M[i][k] for k in range(3)]
                   for i in range(3)]),det(M)) for j in range(3))
V=F(3,2)*s*s
D=F(4*6,det(M))
print("det, scalar variance, scaled reading variance, mismatch, cosine deficit")
print(det(M),s,V,D,D/(2*V))
print("rare radial test max t:",F(5**2-26,10))
