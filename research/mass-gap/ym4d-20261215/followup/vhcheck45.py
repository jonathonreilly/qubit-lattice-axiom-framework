"""VC45. Exact toy identities only. No estimate of a Wilson heat."""
from itertools import product
import sympy as s

I=s.eye
J=lambda n:s.ones(n)/n
kron=s.kronecker_product
trace=s.trace
flips=[s.Matrix(8,8,lambda i,j:int((int(i)^a)==int(j))) for a in range(8)]
partial=(I(8)+flips[1])/2
neutral=sum(flips,s.zeros(8))/8
assert neutral==J(8)
assert trace(partial)==4*trace(neutral)>3*trace(neutral)
# Crossing a noninvariant insertion with a fresh projection loses a factor 8.
D=s.diag(1,*([0]*7))
assert trace(neutral*D*D)==8*trace(neutral*D*neutral*D)
print("flat identity ratio",trace(partial)/trace(neutral),
      "noninvariant projection error",trace(neutral*D*D)/trace(neutral*D*neutral*D))

S=(I(8)+J(8))/2
H=(I(2)+J(2))/2
R=kron(S,H)
P=kron(partial,I(2))
Pi=kron(neutral,I(2))
K=[s.diag(1,0)*H,s.diag(0,1)*H]
A=[kron(S,k) for k in K]
assert A[0]*R!=R*A[0] and sum(A,s.zeros(16))==R
assert all(k*Pi==Pi*k for k in A)
Z=trace(P*R**10)
total=s.S.Zero
d2=(H**2)[0,0]
assert d2==(H**2)[1,1] and 2*d2==trace(H**2)
for a,b,c in product((0,1),repeat=3):
    B=A[a]*R**2*A[b]*R**2*A[c]*R**3
    small=K[a]*H**2*K[b]*H**2*K[c]*H**3
    price=d2**3*s.prod(sum(K[t]) for t in (a,b,c))
    assert trace(Pi*B)==trace(small)
    assert 0<trace(P*B)<4*trace(small)<=4*price
    total+=trace(P*B)
assert total==Z
# The ordinary top stays in the chosen projection in the slab comparison.
v=s.ones(16,1)/4
assert P*v==v and R*v==v
for val in (-2,-1,0,1,2):
    Kf=A[0]+val*A[1]
    W=Kf*R**4*P
    assert (v.T*Kf*v)[0]**2<=trace(W.T*W)<=trace(P*(A[0]+val**2*A[1])*R**9)
print("8 word numerators sum to",Z,"projected comparison OK")

# Translate a cyclic difference on each factor, or repeat it on one axis.
n=5
U=s.Matrix(n,n,lambda i,j:int((i+1)%n==j))
T=(I(n)-U)**2/4
assert T.rank()==n-1 and (T.T*T).applyfunc(abs)[0,:].norm(1)==1
for M,rank in [(kron(T,T,T),(n-1)**3),(kron(J(n),J(n),T),n-1)]:
    assert M.rank()==rank
print("three-axis and repeated-row ranks",(n-1)**3,n-1)
