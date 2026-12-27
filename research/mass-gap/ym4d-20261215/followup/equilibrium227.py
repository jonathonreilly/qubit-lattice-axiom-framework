"""Tree, curl, cell and exponent checks for EQ227. Python 3 only."""
from itertools import product, combinations
from fractions import Fraction as Q

def shift(x,j):
    return tuple(v+(i==j) for i,v in enumerate(x))

def rank_mod_two(rows):
    basis={}
    for x in rows:
        while x:
            p=x.bit_length()
            if p not in basis:
                basis[p]=x
                break
            x^=basis[p]
    return len(basis)

def square(x,i,j):
    return [(x,i),(shift(x,i),j),(x,j),(shift(x,j),i)]

for b in (2,3,4,5):
    vertices=list(product(range(b),repeat=4))
    edges=[(x,i) for x in vertices for i in range(4) if x[i]+1<b]
    tree=[(x,i) for x,i in edges if not any(x[i+1:])]
    assert len(tree)==b**4-1
    free=set(edges)-set(tree)
    assert len(free)==4*(b-1)*b**3-b**4+1
    bit={e:1<<n for n,e in enumerate(sorted(free))}
    curls=[sum(bit.get(e,0) for e in square(x,i,j))
           for x in vertices for i,j in combinations(range(4),2)
           if max(x[i],x[j])+1<b]
    assert rank_mod_two(curls)==len(free)
    boundary=[(x,i) for x,i in free if any(j!=i and x[j] in (0,b-1)
                                          for j in range(4))]
    assert len(boundary)<=24*b**3
    print('side, scalar rank, boundary',b,len(free),len(boundary))

# On a periodic array each face is credited by four unit cells.
b=4
counts={}
for x in product(range(b),repeat=4):
    count=0
    for i,j in combinations(range(4),2):
        others=sorted(set(range(4))-{i,j})
        for a,c in product(range(2),repeat=2):
            y=list(x)
            for m,t in zip(others,[a,c]):
                y[m]=(y[m]+t)%b
            key=(tuple(y),i,j)
            counts[key]=counts.get(key,0)+1
            count+=1
    assert count==24
assert len(counts)==6*b**4 and set(counts.values())=={4}

B=Q(1,40)
r=-Q(1,2)+Q(2,25)
k=Q(1,10)
eps=-Q(1,100)
assert 1+3*(2*B+r)==-Q(11,100)
assert 2*(2*B+r)<r
assert 4*B<1+2*r
assert -B<2*eps<0<k+2*eps
assert 1+4*k-3==-Q(8,5) and 1+4*k-3+1<eps
print('four shares, cubic remainder, tail and seam exponents')
