"""Exact finite surface weights for one negative plaquette. No Wilson sampling."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

assert __debug__
P=(1,1,0,0)
SIGNS=(-1,1)
def step(x,i,s):
    return x[:i]+(x[i]+s,)+x[i+1:]

def boundary(c):
    assert sum(a%2 for a in c)==3
    return tuple(step(c,i,s) for i,a in enumerate(c) if a%2 for s in SIGNS)

def incident(f):
    assert sum(a%2 for a in f)==2
    return tuple(step(f,i,s) for i,a in enumerate(f) if a%2==0 for s in SIGNS)

def seed():
    W=defaultdict(F)
    for c in incident(P):
        for f in boundary(c):
            if f==P:
                continue
            cap=(f[:2]==P[:2])
            q=F(9,26) if cap else F(1,9)
            W[f]+=(1-q)/4
            next_cubes=([u for u in incident(f) if u!=c] if cap
                        else [tuple(2*a-b for a,b in zip(f,c))])
            for u in next_cubes:
                assert f in boundary(u) and P not in boundary(u)
                for g in boundary(u):
                    if g!=f:
                        W[g]+=q/(4*len(next_cubes))
    return dict(W)

def refine(W,radius=5,passes=16,other=None):
    D=936*2**28
    w=defaultdict(int)
    for f,v in W.items():
        w[f]=int(D*v)
        assert v*D==w[f]
    cubes=[]
    for delta in product(range(-radius,radius+1),repeat=4):
        u=tuple(x+y for x,y in zip(P,delta))
        if sum(a%2 for a in u)==3:
            faces=boundary(u)
            if P not in faces and other not in faces:
                cubes.append(faces)
    before=sum(a*a for a in w.values())
    saving=0
    moves=0
    for _ in range(passes):
        for faces in cubes:
            a=max(faces,key=w.__getitem__)
            excess=2*w[a]-sum(w[f] for f in faces)
            change=excess//6
            if change<=0:
                continue
            assert w[a]>=change
            for f in faces:
                w[f]+=change if f!=a else -change
            saving+=change*(2*excess-6*change)
            moves+=1
    assert P not in w and other not in w and min(w.values())>=0
    assert before-saving==sum(a*a for a in w.values()) and saving>0
    print("cubes, moves, final support",len(cubes),moves,sum(a>0 for a in w.values()))
    return [F(a,D) for a in w.values() if a]

def bound(values):
    z=[F(3,2)*v for v in values]
    assert min(z)>=0 and max(z)<=F(1,3)
    loss=sum(t*t/2+t**4/24+t**6/60 for t in z)
    estimate=1+F(3,4)*F(333,106)-loss
    print("lower bound in millionths (rounded down)", (estimate*10**6).__floor__())
    return estimate

def pair_bound():
    def neighbors(p):
        return {f for c in incident(p) for f in boundary(c) if f!=p}
    def list_for(p,q):
        return [f for c in incident(p) if q not in boundary(c)
                for f in boundary(c) if f!=p]
    Q=(2,1,1,0)
    candidates=set.union(*(neighbors(g) for g in neighbors(P)))-{P}
    assert neighbors(P)<=candidates
    cases=Counter()
    for q in candidates:
        a,b=list_for(P,q),list_for(q,P)
        assert len(a)==len(set(a))==len(b)==len(set(b))
        cases[len(a)//5,len(set(a)&set(b))]+=1
    assert cases=={(3,0):4,(3,2):16,(4,1):84,(4,2):4,(4,3):32,(4,4):20}
    # Nonincident pairs and incident parallel pairs use the first lists directly.
    def cost(y):
        return y*y/2+y**4/24+y**6/60
    for n,h,t in [(4,4,F(1)),(3,0,F(9,10))]:
        loss=(10*n-2*h)*cost(t/n)+h*cost(2*t/n)
        assert 2+t*F(333,106)-loss>F(346,100)
    W=Counter(list_for(P,Q)+list_for(Q,P))
    assert P not in W and Q not in W and Counter(W.values())=={1:26,2:2}
    A=refine({f:F(a,3) for f,a in W.items()},3,8,Q)
    z=[F(8,9)*a for a in A]
    assert max(z)<=F(8,15)
    ans=2+F(8,9)*F(333,106)-sum(map(cost,z))
    assert ans>F(346,100)
    print("perpendicular pair lower bound in millionths", (ans*10**6).__floor__())

if __name__=="__main__":
    W=seed()
    assert Counter(W.values())=={
        F(2,9):16,F(1,36):64,F(1,9):4,
        F(17,104):4,F(3,104):52,F(3,52):4}
    # Machin identity and alternating bounds, independently of the face counts.
    assert 16*sum(F((-1)**i,(2*i+1)*5**(2*i+1)) for i in range(4))-F(4,239)>F(333,106)
    # (1-s)(1+s/2+s^2/2)^2−1 >= 0 on [0,64/225].
    s=F(8,15)**2
    assert 1-3*s-s*s-s**3>0
    # Changing the redistribution sign or omitting merged faces invalidates the test.
    assert 16*F(1,36)**2!=4*F(1,9)**2
    assert sum(a*a for a in [7,1,1,1,1,1]) > sum(a*a for a in [6,0,0,0,0,0])
    assert P not in W and sum(w*w for w in W.values())==F(985,936)
    b0=bound(list(W.values()))
    b1=bound(refine(W))
    assert b0>F(2162,1000) and b1>F(2171,1000) and b1>b0
    pair_bound()
