# Exact rational version of the threshold majorant (mirrors R2290.lean); guide to choose constants
from fractions import Fraction as F
from math import factorial
def check(l0,K,K2,B,lost,s,Mlow,k=30):
    q=l0+1
    X=F(factorial(k)*5**k, l0**k)           # >= e^{-l0/5}
    j=1
    while 2**j < 1+24*q**12: j+=1
    ln2=F(7,10); LcH=F(28,10); pi2=10
    emaj=(768000*q**6+128*q**4+6400*K*q**4)*X
    Emaj=2*emaj+32*ln2/q**8+F(192,q**2)*ln2*j+F(8,q**2)*(12+F(3,2)*l0+LcH)
    conds=[4*q**2*X*X<=F(1,32), F(pi2,2)*q**8*(48+4*LcH+6*l0+2*B)*X<=F(1,2), 48*q**16*X<=F(1,2), 2*Emaj<=17*K2]
    # margin
    margin=Mlow-F(628,330000)
    mono = Mlow**2 <= 9*s/(4-s)**5
    a=F(4*lost,1)*B/q**2; b=K*F(4948,100)/q
    rest=margin-a-b
    ok = rest>0 and K2*34*Emaj<rest**2
    return conds,mono,ok,float(margin),float(a+b),float((K2*34*Emaj)**0.5)
print('sharp',check(2**19,F(102,100),F(10404,10000),F(3679,10000),4,F(49,307),F(417,10000)))
print('2273 ',check(2**22,F(3),F(9),F(1),16,F(1,7),F(388,10000)))
s=F(49,307); print('M^2 lower (49/307)=',float(9*s/(4-s)**5)**0.5, ' (1/7)=',float(9*F(1,7)/(4-F(1,7))**5)**0.5)
