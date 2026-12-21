"""Local Pontryagin weight, cochain normalization and error budgets. Python 3."""
from itertools import combinations, permutations, product
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise RuntimeError('enable assertions')

# Every ordered 4-simplex. Check the commutator identity for closed C
# on spanning exact cocycles and every basis 2-cochain X.
triangles=list(combinations(range(5),3))
def boundary(a):
    return [a[:i]+a[i+1:] for i in range(len(a))]

for edge in combinations(range(5),2):
    C=lambda *a: int(edge in boundary(a))
    for t in triangles:
        X=lambda *a: int(a==t)
        def cup1(a,b,c,d):
            return C(a,c,d)*X(a,b,c)+C(a,b,d)*X(b,c,d)
        def dx(a,b,c,d):
            return sum(X(*s) for s in boundary((a,b,c,d)))
        d1=sum(cup1(*s) for s in boundary(tuple(range(5))))
        cdx=C(0,3,4)*dx(0,1,2,3)+C(0,1,4)*dx(1,2,3,4)
        assert (d1-cdx-C(0,1,2)*X(2,3,4)-X(0,1,2)*C(2,3,4))%2==0

# Triangulate a periodic 3^4 toy torus. Link coboundaries supply a
# nonclosed integral lift of a closed mod-two field. A fixed simplex
# is indexed by its starting site and permutation of the four axes.
side=3
axes=range(4)
pairs=list(combinations(axes,2))
def flip(x,i):
    return x[:i]+((x[i]+1)%side,)+x[i+1:]

def sign(seq):
    return (-1)**sum(x>y for x,y in combinations(seq,2))

def evaluate(bits,seed):
    @lru_cache(None)
    def link(x,i):
        h=seed+1
        for v in (*x,i):
            h=(h*1103515245+12345+v)%2**31
        return (h>>21)&1 if seed else 0
    def face(x,i,j):
        term=bits[pairs.index(tuple(sorted((i,j))))] if x[i]==x[j]==side-1 else 0
        return (term+link(x,i)+link(flip(x,i),j)+link(flip(x,j),i)+link(x,j))%2
    @lru_cache(None)
    def C(x,left,right):
        # Sort two concatenated increasing coordinate paths using squares.
        word=list(left+right)
        val=0
        while True:
            y=x
            for k in range(len(word)-1):
                i,j=word[k:k+2]
                if i>j:
                    val+=face(y,i,j)
                    word[k:k+2]=[j,i]
                    break
                y=flip(y,i)
            else:
                return val%2
    raw=corrected=0
    for x in product(range(side),repeat=4):
        for perm in permutations(axes):
            vertices=[x]
            for i in perm:
                vertices.append(flip(vertices[-1],i))
            def f(i,j,k):
                return C(vertices[i],tuple(sorted(perm[i:j])),tuple(sorted(perm[j:k])))
            def df(i,j,k,l):
                n=f(j,k,l)-f(i,k,l)+f(i,j,l)-f(i,j,k)
                assert n%2==0
                return n
            w=f(0,1,2)*f(2,3,4)
            raw+=sign(perm)*w
            corrected+=sign(perm)*(w+f(0,3,4)*df(0,1,2,3)+f(0,1,4)*df(1,2,3,4))
    pf=sum(bits[i]*bits[5-i] for i in range(3))%2
    assert corrected%4==2*pf
    return raw%4!=corrected%4

assert any(evaluate(z,k) for k in range(1,11)
           for z in [(1,0,0,0,0,1),(0,)*6,(1,)*6])
for z in [(1,0,0,0,0,1),(0,)*6,(1,)*6,(0,1,1,1,1,0)]:
    for k in (0,2,9):
        evaluate(z,k)

# Reference counts and limiting signs.
for V in (81,256):
    assert 8*Q(1,2**(3*V+3))==Q(1,2**(3*V))
assert sum((-1)**sum(z[i]*z[5-i] for i in range(3))
           for z in product(range(2),repeat=6))==8
assert 24/Q('2.226')-4>Q('6.7')
r=Q(1,570)
assert (1+12*r/(1-8*r))**2*Q('0.957')<1
assert (1+Q(1,316))**2*Q('0.957')<1
print('Local phase: coboundary, lift correction, periods, sign and heat budgets passed')
