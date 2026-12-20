"""RU105. Only geometry, constants and previsible coin logic."""
from itertools import product
from fractions import Fraction as Q

for n in (8, 9, 11, 13):
    a = {}
    last = set()
    for v in product(range(n),repeat=3):
        near = {tuple((x+h)%n for x,h in zip(v,d))
                for d in product(range(-2,3),repeat=3)}
        assert len(near)==125
        used = {a[w] for w in near if w in a}
        c = min(set(range(125))-used)
        assert c not in used
        a[v] = c
        for k in range(3):
            e = (v,k)
            assert e not in last
            last.add(e)
    assert len(last)==3*n**3
    print('side',n,'colors used',max(a.values())+1)
assert 3*2**2*3+6*2==48
assert Q(10**6,24)-31*48-1 > 12*3*125
assert 18000 == 12*12*125
assert sum(Q(5)**i / __import__('math').factorial(i) for i in range(10)) > 100
# Each round offers either one or two good coins depending on earlier results.
# Include every trial even after a head. A bad coin outcome may change the future.
for r in range(1,9):
    n_ok = 0
    for bits in product((0,1),repeat=10):
        observed = []
        for i in range(0,10,2):
            observed.append(bits[i])
            if not i or bits[i-1]:
                observed.append(bits[i+1])
        n_ok += len(observed)>=r and not any(observed[:r])
    assert Q(n_ok,2**10)<=Q(1,2)**r
print('exponent and 8 adaptive trial checks passed')
