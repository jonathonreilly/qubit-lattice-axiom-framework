"""Finite checks for CTA20.1--2; not proof verification."""
import math
from fractions import Fraction as F
from scipy.special import ive
# Characters in r=Re g: chi0=1, chi2=4r^2-1, chi4=16r^4-12r^2+1.
for num in range(-10,11):
    r=F(num,10)
    assert (4*r*r-1)**2 == 1+(4*r*r-1)+(16*r**4-12*r*r+1)
    assert F(1,2)*r*r==F(1,8)*(1+4*r*r-1)
# Real-quaternion coordinate even Haar moments: E r^{2k}=(2k)!/[4^k k!(k+1)!].
def moment(k):return F(math.factorial(2*k),4**k*math.factorial(k)*math.factorial(k+1))
assert 4*moment(1)-1==0
assert 16*moment(2)-8*moment(1)+1==1
assert 64*moment(3)-48*moment(2)+12*moment(1)-1==1
print("Exact Haar adjoint character first/second/third moments 0,1,1; cosh spatial coefficient identity.")
for beta in (10,100,1000,10000):
    d=ive(3,beta)/ive(1,beta); h=ive(5,beta)/ive(1,beta)
    assert h**4<=d**5
    if beta>=1000:
        assert abs(beta*(1-d)-4)<.01
        assert abs(beta*(1-h)-12)<.08
print("Even-label kinetic asymptotic rates 4,12 and high-sector threshold verified at selected beta.")
# Independent rational small-matrix trace derivative exercise, retaining common top.
cs=(F(1),F(3,4),F(3,4),F(1,2))
S=[[F(v) for v in row] for row in ((0,1,1,0),(1,1,0,1),(1,0,1,0),(0,1,0,-3))]
k=len(cs)
def mm(A,B):return [[sum(A[i][j]*B[j][l] for j in range(k)) for l in range(k)] for i in range(k)]
C=[[cs[i] if i==j else F(0) for j in range(k)] for i in range(k)]
X=[[F(i==j) for j in range(k)]for i in range(k)]
Y=[[F(0)for j in range(k)]for i in range(k)]
CS=mm(C,S)
u=10
# Product jet of C(1+s S), exact first derivative.
for _ in range(u):
    YC=mm(Y,C); XCS=mm(X,CS)
    Y=[[YC[i][j]+XCS[i][j] for j in range(k)]for i in range(k)]
    X=mm(X,C)
assert sum(Y[i][i]for i in range(k))/u==2*cs[1]**u-3*cs[3]**u
assert S[0][0]==0 and 2*cs[1]**u-3*cs[3]**u>0
print("Rational common-period transfer jet: top derivative zero and positive surviving excitation coefficient.")
for n in (2**20,2**24):
    beta=math.log(n); d=ive(3,beta)/ive(1,beta)
    u=2*int(.05*n/2); P=3*n**3
    assert 5*math.log(P)+7.5*math.log(beta)+u*math.log(d)<-100
print("Finite even-PW high-sector bound price at logarithmic beta and short aspect.")
