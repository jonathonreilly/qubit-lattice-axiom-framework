"""OpenAI GPT-6.3 Astra max gap-20261215-cht58. Rational endpoint controls."""
from fractions import Fraction as Q

lo, hi = Q(15075567, 10**8), Q(15075568, 10**8)
assert lo**2 < Q(1,44) < hi**2
t = Q(1565,10000)
a = Q(15171,10000)
assert 2*(1+hi) < a*a
assert hi+a*t < Q(3882,10000)
assert Q(3882,10000)**2 < lo
assert 2*t/(1-t) < Q(3,8)
z = lo/(2+lo)
bound = 2*sum(z**i/i for i in range(1,10,2)) + 2*sum(t**i/i for i in range(2,11))
assert bound > Q(1678,10000)
assert 2*Q(1,11)>Q(1678,10000) # lower bound for log(1+1/5)
print("log and F sum exceeds 0.1678, endpoint below 0.3882")

b = Q(305,1000)
c = 2*b/(1+b*b)
lower = sum(c**(2*i)/(2*i*(2*i-1)) for i in range(1,15))
upper = lower + c**30/(1-c*c)
assert Q(165,1000)<lower<upper<Q(1651,10000)
assert b**4 < Q(1,44)
print("fair bit information between 0.1650 and 0.1651, x_2M =",b**4)
