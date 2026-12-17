"""LB51 rational checks of conditioning and the grid. No field simulation."""
from fractions import Fraction as Q
from itertools import product, combinations

def frame():
    signs=(-1,1)
    A=Q(3,5)
    col=lambda x,w:(1+A*x*w)/2
    weight=lambda x,y: 5 if (x,y)==(1,-1) else 1
    total=private=reused=Q(0)
    for x,y in product(signs,repeat=2):
        base=[col(x,w)*col(y,w)/2 for w in signs]
        tilted=[u*weight(x,y) for u in base]
        assert sum(base)==(1+A*A*x*y)/4
        for w,p,q in zip(signs,base,tilted):
            assert p/sum(base)==q/sum(tilted)
            for z in signs:
                t=q*col(z,w)
                total+=t
                private+=t*(x+z==0)
                reused+=t*(x+y==0)
    assert private!=reused
    print("zero sum, private vs reused",private/total,reused/total)

def test(n,step):
    def up(x,i):
        return tuple((v+(j==i))%n for j,v in enumerate(x))
    def sq(x,i,j):
        return {(x,i),(x,j),(up(x,i),j),(up(x,j),i)}
    def roots():
        return product(range(0,n//step*step,step),repeat=3)
    table={}
    for r in roots():
        for e in sq(r,0,1):
            assert e not in table
            table[e]=r
    for x in product(range(n),repeat=3):
        for i,j in combinations(range(3),2):
            if len({table[e] for e in sq(x,i,j) if e in table})>1:
                return False
    return True

if __name__=="__main__":
    frame()
    for n in range(4,15,2):
        assert test(n,4)
        assert not test(n,2)
    print("adaptive edges, sides 4 to 14: stride 4 passes, stride 2 fails")
