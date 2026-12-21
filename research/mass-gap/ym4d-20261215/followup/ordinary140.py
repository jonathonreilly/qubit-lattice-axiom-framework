"""OC140: all inequalities use rationals."""
from fractions import Fraction as F
from math import factorial
assert __debug__

def upper(x):
    return sum(x**i/factorial(i) for i in range(20))+x**20/factorial(20)/(1-x/21)

d=F(1,625)
p=1/(1+d)
assert p**2+(1-p)**2 < F('.997')
assert (1+F(2,64))**3*d < F('.002')
assert 1/(1-F('.002')/2) < F('1.01')
assert upper(F('6.43'))<625
assert F('6.43')-F('6.06')*(1+F(1,64))>F('.27')
assert F('.27')-F('3.03')/64>F('.2')
assert F('.27')-F('6.06')/64<F('.2')
assert upper(F(44,7))<625
# A charge with persistent weight defeats the full test.
assert (1+F(1,2)**2)/(1+F(1,2))**2<F('.997')
print('OC140: threshold, growth, odd sides and adverse tests passed')
