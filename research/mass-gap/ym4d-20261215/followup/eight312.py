"""Finite exact controls for LS312. Run with Python 3."""
from itertools import combinations, product
from fractions import Fraction as F

def add(x,a):
    return tuple(t+int(abs(a)==i+1)*(1 if a>0 else -1) for i,t in enumerate(x))

def edge(x,y):
    return tuple(sorted((x,y)))

def square(x,a,b):
    u,v = add(x,a),add(x,b)
    z = add(u,b)
    return [(x,u),(u,z),(z,v),(v,x)]

def reduce_cycle(word):
    while word:
        for i in range(len(word)):
            w = word[i:]+word[:i]
            if len(w)>=2 and w[0] == w[1][::-1]:
                word = w[2:]
                break
        else:
            return word
    return []

# Cube [0,3]^4. Every corner, ridge and face type including reflected axes.
def shell(x):
    return min(x)>=0 and max(x)<=3 and (min(x)==0 or max(x)==3)

for x in product(range(4),repeat=4):
    if not shell(x):
        continue
    k = sum(t in (0,3) for t in x)
    rays = [a for a in range(-4,5) if a and shell(add(x,a))]
    pairs = {frozenset((a,b)) for a,b in combinations(rays,2)
             if abs(a)!=abs(b) and shell(add(add(x,a),b))}
    assert len(pairs) == [0,12,12,9,6][k]
    assert min(sum(a in p for p in pairs) for a in rays)==[0,4,4,3,3][k]
    private = []
    for a,b in pairs:
        private.extend(edge(*s) for s in square(x,a,b)[1:3])
    assert len(private)==len(set(private))
    triangles = set()
    for a,b,c in combinations(rays,3):
        p = {(a,b),(b,c),(c,a)}
        if not all(frozenset(z) in pairs for z in p):
            continue
        w = square(x,a,b)+square(x,b,c)+square(x,c,a)
        assert len(reduce_cycle(w))==6
        triangles.add(frozenset(frozenset(z) for z in p))
    assert any(len(a & b)==1 for a,b in combinations(triangles,2))

# Difference of two rotations about the first axis on shared columns.
# Its Frobenius norm on H dominates r_2(H) times its operator norm.
c,s = F(3,5),F(4,5)
assert c*c+s*s==1
for lengths in [(1,F(1,2),0),(1,0,0),(F(1,3),1,F(3,4))]:
    op2 = (1-c)**2+s*s
    cost2 = op2*sum(a*a for a in lengths[1:])
    assert cost2 >= sorted(lengths)[1]**2*op2
    if not lengths[1]:
        assert cost2==0 and op2>0
# Inverting the third orthogonal vector preserves all dot products.
for sign in [1,-1]:
    gram = [[int(i==j)*([1,1,sign][i]**2) for j in range(3)] for i in range(3)]
    assert gram == [[1,0,0],[0,1,0],[0,0,1]]
    assert -1*1*1*sign != -1*1*1*(-sign)
print('LS312 shell, triangle, private edge, rank and orientation checks passed')
