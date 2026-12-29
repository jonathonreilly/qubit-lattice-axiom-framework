"""CT280 exact finite tests. No measured or sampled Wilson data."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)

def adj(q,v):
    return mul(mul(q,(0,)+v),(q[0],-q[1],-q[2],-q[3]))[1:]

def det(m):
    a,b,c=m
    return (a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+
            a[2]*(b[0]*c[1]-b[1]*c[0]))

def parity(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def wick(slots,cov):
    if not slots:
        return 1
    return sum(cov(slots[0],slots[i])*wick(slots[1:i]+slots[i+1:],cov)
               for i in range(1,len(slots)))

def paired(C,strip_signs=False):
    def cov(x,y):
        face,col=x
        other,colour=y
        if col!=colour:
            return 0
        if face>other:
            face,other=other,face
        if face<3 and other>=3:
            return C[face][other-3]
        return 10 if face!=other else 100
    out=0
    for u in permutations(range(3)):
        for v in permutations(range(3)):
            slots=list(enumerate(u+v))
            assert wick(slots[:3]+[(4,1),(4,1)],cov)==0
            out+=(1 if strip_signs else parity(u)*parity(v))*wick(slots,cov)
    return out

def check():
    q=tuple(F(x,5) for x in (1,2,-2,4))
    assert dot(q,q)==1
    r,x=q[0],q[1:]
    y=(2,-1,5)
    z=(-3,5,8)
    left=dot(adj(q,y),z)-dot(adj((r,)+tuple(-a for a in x),y),z)
    assert left==4*r*det([x,y,z])!=0
    assert left!=4*det([x,y,z])
    c=((1,2,3),(3,1,4),(1,0,-2))
    assert paired(c)==6*det(c)!=0
    assert paired(c,True)!=6*det(c)
    for h in (0,1,3,7):
        # Covariance in units of pi^{-2}. Squared prefactor in units of pi^6.
        t=8+h
        C=tuple(tuple(F(i==j,t**4) for i in range(3)) for j in range(3))
        value=paired(C)*F(8**12,6)
        assert value==F(8,t)**12 and value!=6*F(8,t)**12
        assert value==F(factorial(11)*8**12,factorial(11)*t**12)
    variance=F(12,8**2)
    assert 1-variance/F(1,2)**2==F(1,4)
    print("CT280 ordered detour, determinant, Wick signs and return controls passed")

if __name__=="__main__":
    check()
