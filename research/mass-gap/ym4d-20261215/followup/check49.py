"""CK49. Exact quaternion transport and exponent prices."""
from fractions import Fraction as F

def mul(A,B):
    a,b,c,d=A
    w,x,y,z=B
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)
def inv(A):
    return (A[0],)+tuple(-v for v in A[1:])

c,s=F(3,5),F(4,5)
p=(c,s,0,0)
q=(c,0,s,0)
reflected=mul(inv(p),inv(q))
transport=mul(mul(inv(p),inv(mul(p,q))),p)
bare=inv(mul(p,q))
unshifted=inv(inv(q))
assert reflected==transport and reflected!=bare and reflected!=unshifted
print("reflected, untransported, wrong base (imaginary, x25)",
      *[tuple(int(25*v) for v in z[1:]) for z in (reflected,bare,unshifted)])

M,b,l=map(F,('0.999','0.30','0.09'))
K=F('0.022')
assert 3*b+M<2 and 3*b<1+M and 5*b<2 and 3*l<b and 4*l<M
costs=[1-F(1,40)-6*K-M/2-F(1,3),
       1-F(1,20)-16*K-M/2-l, l-4*K, K+M-F('1.02')]
assert min(costs)>0
assert 4*F('0.023')>l
print("power margins",*costs)
