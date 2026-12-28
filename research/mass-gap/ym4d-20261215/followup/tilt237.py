"""AT237. Exact finite controls of the read and the iteration, not Wilson estimates."""
from fractions import Fraction as F
from itertools import product, permutations

def score(x,y):
    return sum((a-c)*(d-f) for (a,b,c),(d,e,f) in zip(x,y))/F(4*len(x))

def read():
    rows=list(product((-1,1), repeat=3))
    # A nearby even shift, including the odd-lag case.
    for b in range(1,41):
        a=2*((b+3)//2)
        assert b+2<=a<=b+3 and a%2==0
        assert sorted(b-i for i in (a,a+b))==[-a,b-a]
        assert [2*(a//2)-(-i) for i in (0,b)]==[a,a+b]
    for x,y in product(rows,repeat=2):
        assert score([x],[y])==score([y],[x])
        assert score([x[::-1]],[y])==-score([x],[y])
    # A first-coordinate reflection alone differs from reflecting both.
    q=rows[1]
    assert score([q[::-1]],[q])!=score([q[::-1]],[q[::-1]])

def iteration():
    eta=F(1,10**9)
    delta=F(1,8)
    e=delta/160
    for b in (1,2,4,8,12):
        for i in range(0,41):
            x=delta/4+i*e
            for p in (eta, 8*eta/delta, F(1,5),F(1)):
                for j in range(0,51):
                    previous=p*j/50
                    left=delta*max(0,previous-eta)**b/p**(b-1)
                    if left <= (x+e)*p+eta:
                        assert max(0,previous-8*eta/delta)**b <= F(3,4)*p**b
        # Dropping the normalizing denominator can let no decay pass.
        if b>1:
            p=F(1,10)
            assert delta*p**b < delta*p/4 < delta*p**b/p**(b-1)
        # Exact geometric lower 1-(3/4)^(1/b) >= 1/(4b).
        assert (1-F(1,4*b))**b >= F(3,4)

def labels():
    # Perfectly orthogonal Walsh rows give the unique threshold matching.
    rows=[[(v,0,-v) for v in ((-1)**((i&k).bit_count()) for k in range(8))]
          for i in range(5)]
    for order in permutations(range(len(rows))):
        pairs=[(i,j) for i,x in enumerate(rows) for j,k in enumerate(order)
               if score(x,rows[k])>F(1,4)]
        assert len(pairs)==len(rows)
        assert all(order[j]==i for i,j in pairs)
    assert 5+5*4==25
read()
iteration()
labels()
print("AT237: exact time, reflection, threshold and permutation controls passed.")
