"""AC280 finite tests for the exceptional sets, twisted closure and trace loss."""
from fractions import Fraction as F
from itertools import product

def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]

def mm(X,Y):
    return [[sum(x*y for x,y in zip(u,v)) for v in zip(*Y)] for u in X]

def tr(X):
    return sum(X[i][i] for i in range(len(X)))

def test_angles():
    # Work in Z/53, with cosets d and -d representing the same cosine.
    turn=53
    for n,phase,twist in ((2,7,11),(3,9,17),(4,10,23)):
        N=0
        bad=0
        for offsets in product(range(phase),repeat=n):
            diffs=[offsets[0]]+[b-a for a,b in zip(offsets,offsets[1:])]
            for psi in (0,twist):
                d=diffs+[psi-offsets[-1]]
                raw=[min(x%turn,(-x)%turn) for x in d]
                answer={s for s in product((-1,1),repeat=len(d))
                        if (sum(a*b for a,b in zip(s,raw))-psi)%turn==0}
                expected=2 if psi==0 else 1
                assert len(answer)>=expected
                bad+=len(answer)>expected
                N+=1
        assert 0<bad<N
    # A flip on a full block is invisible for a singular closing axis.
    assert (-0)%turn==0 and (-11)%turn!=11
    for twist in (0,11):
        d=[1,2,5,twist-8]
        count=sum((sum(x*y for x,y in zip(d,s))-twist)%turn==0
                  for s in product((-1,1),repeat=4))
        assert count==(1 if twist else 2)

def test_trace():
    # Mixtures of independent averaging and identity are positive semidefinite.
    # Use a projection not commuting with the second mixture component.
    n=4
    Q=[[F(1,2) if i//2==j//2 else 0 for j in range(n)] for i in range(n)]
    w=(1,-1,2,-2)
    v=(1,1,1,-3)
    R=[[F(1,4)+F(1,6)*(i==j)-F(1,24)+F(w[i]*w[j]+v[i]*v[j],120)
        for j in range(n)] for i in range(n)]
    assert all(sum(row)==1 and min(row)>0 for row in R)
    assert mm(Q,R)!=mm(R,Q)
    S=mm(Q,mm(R,Q))
    assert mm(Q,Q)==Q
    X=Y=identity(n)
    losses=[]
    for j in range(1,14):
        X=mm(X,R)
        Y=mm(Y,S)
        lost=tr(X)-tr(mm(Q,X))
        assert 0<=tr(X)-tr(Y)<=j*lost
        if j>1:
            losses.append(tr(X)-tr(Y)>lost)
    assert any(losses) # Removing the factor j is unsafe.

if __name__=="__main__":
    test_angles()
    test_trace()
    print("AC280 finite sign ambiguity, closure and noncommuting trace controls passed")
