"""Small deterministic checks for TK45. No Wilson sampling."""
from fractions import Fraction as Q
from itertools import product
from math import exp, log

def projection_check(pairs):
    assert len({a-b for a,b in pairs}) == len(pairs)
    n = max(len({r*a+s*b for a,b in pairs}) for r,s in [(1,0),(0,1),(1,1),(1,2)])
    triples = [(a,b,c) for a,b in pairs for x,c in pairs if a == x]
    encoded = set()
    for a,b,c in triples:
        for x,y,z in triples:
            if c != z or a+2*b != x+2*y:
                continue
            tag = a+b, a+c, y
            assert tag not in encoded and 2*tag[0]-2*y-tag[1] == x-z
            encoded.add(tag)
    assert len(triples)**2 <= len(encoded)*n*n <= n**5
    assert len(pairs)**4 <= n**7
    return len(encoded)

# The four-range example of Katz and Tao, p. 3, and its base-nine product.
base = [(4,0),(2,1),(3,1),(4,1),(0,2),(2,2),(0,3),(2,3)]
assert len({a+2*b for a,b in base}) == 4
print('collision codes',projection_check(base),projection_check(
    [(9*a+x,9*b+y) for (a,b),(x,y) in product(base,repeat=2)]))

tot = 0
for length in (2,3,5):
    for choices in product((0,5,14),repeat=4):
        sets = {v:set() for v in (9,-3,3,1)}
        pairs = []
        for i,k in enumerate(choices):
            j = i*length
            a,b = (k+9*j)//length,(k-3*j)//length
            assert 2*((k+3*j)//length)-1 <= a+b <= 2*((k+3*j)//length)+1
            assert abs(a+2*b-3*((k+j)//length)) <= 2
            pairs.append((a,b))
            for v in sets:
                sets[v].update(k+v*r for r in range(j,j+length))
        assert all(len(S)>=length for S in sets.values())
        projection_check(pairs)
        tot += 1
print('coarsened words',tot)
# A good temporal change is a signed diagonal change. At bad rows it may vanish.
good = bad = 0
for a,b,c in product((-1,1),repeat=3):
    if a==b: continue
    if b==c:
        assert a*(a-c)==2
        good+=1
    else:
        assert a*(a-c)==0
        bad+=1
assert good==bad==2
assert (1-Q(3,10))*Q(3,7)==Q(3,10)
assert Q(7,10)*Q(1,4)==Q(7,40)
assert Q(7,40)/(1+Q(7,40))==Q(7,47)
print('diagonal good/bad',good,bad,'short power',Q(7,47))
for L in (16,64,256):
    lag = 16*log(L)
    def ret(t):
        return exp(-t)+L**-8*exp(-t/L**2)
    assert ret(1)/ret(0)<0.38 and ret(lag+1)/ret(lag)>0.99
    assert exp(-1/(2*L))>0.96
    assert log(1+exp(-lag/L**2)) <= log(2)
print('hidden two-level reversal and independent frozen factor cost <= log(2)')
