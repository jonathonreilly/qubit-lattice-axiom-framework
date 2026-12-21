"""Rational checks for EC140. No input about the size of Wilson heat."""
from fractions import Fraction as Q
from math import comb

def bernstein(a, b):
    # certify (6-5v)v^3(.6+3/P(v)) <= b on [0,a]
    coefficients = [Q(0)]*9
    for i in range(5):
        coefficients[i] += b*(i+1)
        z = Q(3,5)*(i+1) + 3*(i == 0)
        coefficients[i+3] -= 6*z
        coefficients[i+4] += 5*z
    return min(sum(coefficients[i]*a**i*Q(comb(j,i),comb(8,i))
                   for i in range(j+1)) for j in range(9))

def P(v):
    return sum((i+1)*v**i for i in range(5))

h=Q(1,5000)
assert bernstein(Q('.6'),Q('.8'))>0
assert Q('21.6')*Q('.17')**3<Q('.11')
for bound,q,y,t,l in [
    ('.98',Q(4,3),'.60','.79','.60'),
    ('.80',Q('1.16'),'.18','.95','.17')]:
    bound,y,t,l=map(Q,[bound,y,t,l])
    assert 20*q*(1+h)*h+bound*(y+4*q*h/Q('.77'))**2 < y*y
    assert (1-t)**2*P(t)>y*y
    assert y*y*(Q('.6')+3/P(t)) < (l-4*q*h)**2
assert Q('.60')**2<15*Q('.16')**2 and Q('.18')**2<15*Q('.05')**2
assert 20*Q('1.05')*(1+h)+Q('.11')*(5+Q('4.2')/(70*Q('.77')))**2 < 25
assert (1-Q('.98'))**2*P(Q('.98'))>25*h
assert 25*(Q('.6')+3/P(Q('.98')))<(Q('4.6')-Q('4.2')/70)**2
assert 1+3/(1+Q('.98')+Q('.98')**2)**2<Q('1.17')**2
for a,b in [('4.6','3.2'),('3.2','2.7')]:
    assert Q('1.17')**2*(4+2*Q(a)**3/70)<(Q(b)-Q('4.2')/70)**2
assert 4+2*Q('2.7')**3/70<Q('2.15')**2
assert 1+Q('2.15')/70<Q('1.031')
assert (1+h)*(1+Q('2.7')**3/140)/(1-h)+1 < 3
assert 1+Q('2.7')**2/4<3
assert 2+Q('2.031')**2*(1+Q('2.7')**3/140)+Q('2.7')**12*h**5/4<7
d=Q(1,4**9)
C=7**3
assert 49*d<h and C*C*d<Q(1,2)
assert 49*Q(1,4**8)>h  # this proof cannot simply change 9 to 8
assert Q(128,54)**3>13
assert (4**9)*Q(67,100)**32<1
assert (4**9)*Q(68,100)**32>1
print("EC140: tail, extension, power and adverse controls passed")

z=Q(67,100)
assert (1+z*z)/(1+z)**2 == Q(14489,27889) < Q('.52')
assert Q(1,10)<Q(3,4)**5<Q(1,4)
