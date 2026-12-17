"""QV50. Rational domination kernels and signed failures, no Wilson simulation."""
from fractions import Fraction as F
from itertools import product

def transpose(a):
    return tuple(zip(*a))

def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(u, v))
                       for v in transpose(b)) for u in a)

def norm_test(k):
    a, b = mul(k, transpose(k))
    return a[0] <= 1 and b[1] <= 1 and (1-a[0])*(1-b[1]) >= a[1]**2

count = [0, 0]
for p in (F(1,2), F(2,3), F(99,100), F(1)):
    r = ((p, 1-p), (1-p, p))
    for j in range(-10, 11):
        t = F(j, 1000)
        k = ((p, (1-p)*(1+t-32*t*t)), ((1-p)*(1-t-32*t*t), p))
        assert norm_test(k)
        count[0] += 1
    for entries in product((-1, 0, 1), repeat=4):
        a = tuple(tuple(r[i][j] * entries[2*i+j] for j in range(2))
                  for i in range(2))
        b, c = mul(r,r), mul(a,transpose(a))
        minus, plus = [tuple(tuple(b[i][j]+sign*c[i][j]/4 for j in range(2))
                            for i in range(2)) for sign in (-1,1)]
        assert min(map(min, minus)) >= 0 and norm_test(minus)
        if set(entries) == {1}:
            assert not norm_test(plus)
        count[1] += 1
t = F(1, 200)
assert t - 64*t*t > 0
assert not norm_test(((0,1+t-32*t*t),(1-t-32*t*t,0)))
print("rational single and double domination kernels", *count)
print("wrong reflection and negative-spectrum flip detected")
print("positive flip exponent", t-64*t*t)
