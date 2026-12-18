"""AR60. Finite exact sums and entropy diagnostics. No Wilson simulation."""
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt


def dot(a, b, w):
    return sum(t*x*y for x, y, t in zip(a, b, w))


def entropy(d):
    return -sum(float(x)*log(float(x)) for x in d.values() if x)


def experiment(p):
    # A four-record comparison with repeated observations of a rare state.
    # Using uncorrelated fake prefixes changes both the raw residual and cost.
    c = F(3, 4)
    w = [1-p, p]
    B = 1/sqrt(float(p*(1-p)))
    A = [-p, 1-p]
    tr = [[c*(i==j)+(1-c)*w[j] for j in range(2)] for i in range(2)]
    n = 4
    coins = list(product((-1,1), repeat=n))
    def cond(x, i):
        y = F(1)
        for z in x:
            y *= (1+z*A[i])/2
        return y
    def prefix(x):
        top = sum(w[i]*cond(x,i)*A[i] for i in range(2))
        return top/sum(w[i]*cond(x,i) for i in range(2))
    law = {x:sum(w[i]*cond(x,i) for i in range(2)) for x in coins}
    joint = {(x,j):sum(w[i]*cond(x,i)*tr[i][j] for i in range(2))
             for x in coins for j in range(2)}
    assert sum(joint.values()) == sum(law.values()) == 1
    info = entropy(law)+entropy(dict(enumerate(w)))-entropy(joint)
    line = {x:sum(w[i]*cond(x,i) for i in range(2)) for x in product((-1,1),repeat=2)}
    split = 2*entropy(line)-entropy(law)
    diff = total = F(0)
    for a in range(n):
        full = {x:prefix(x[:a]) for x in coins}
        local = {x:prefix(x[2*(a//2):a]) for x in coins}
        diff += sum(law[x]*(full[x]-local[x])**2 for x in coins)
        D = [sum(cond(x,i)*(A[i]-full[x]) for x in coins) for i in range(2)]
        assert dot(D, D, w) <= dot(A, A, w)
        val = sum(joint[x,j]*(x[a]-full[x])*D[j] for x in coins for j in range(2))
        assert val == sum(w[i]*D[i]*tr[i][j]*D[j] for i in range(2) for j in range(2))
        if a >= 2:
            assert val != sum(joint[x,j]*(x[a]-local[x])*D[j] for x in coins for j in range(2))
        total += val
    assert float(diff) <= 2*split+1e-13
    # Residual D uses the scale F/B. Restoring the raw scale costs B twice.
    raw = float(total)*B**2
    upper = B*sqrt(2*n*info)
    assert 0 < raw <= upper
    print('p', p, 'split, I, response, upper', *(f'{v:.8g}' for v in (split,info,raw,upper)))
    return raw, sqrt(2*n*info)


for p in (F(1,2), F(1,20), F(1,1000)):
    lhs, wrong = experiment(p)
assert wrong < lhs   # dropping the one remaining amplitude price fails
for t in (0, 32, 512):
    def log_return(s):
        a, b = -s, -30-s/10000
        return max(a,b)+log(1+exp(-abs(a-b)))
    print('wait', t, 'visible, mixture', *(f'{v:.8g}' for v in
          (exp(-1),exp(log_return(t+1)-log_return(t)))))
