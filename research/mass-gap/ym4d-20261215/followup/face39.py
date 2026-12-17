"""Exact small checks of the PA37 mixed face argument, no Wilson sampling."""
from fractions import Fraction
from itertools import product

def geometry(n, reverse):
    def edge(a, b):
        return tuple(sorted((a,b)))

    def path(x):
        z = [n-1 if reverse else 0, 0, 0]
        distance = [abs(a-b) for a,b in zip(x,z)]
        word = []
        for r in range(n.bit_length()-2,-1,-1):
            for j in range(3):
                for _ in range(distance[j] & (1 << r)):
                    y = tuple(z)
                    z[j] += -1 if reverse and j==0 else 1
                    word.append(edge(y,tuple(z)))
        assert tuple(z) == x
        return word

    faces, peels = [], 0
    for i,j,k in product(range(n-1),range(n-1),range(n)):
        v = ((i,j,k),(i+1,j,k),(i+1,j+1,k),(i,j+1,k))
        boundary = {edge(v[a-1],v[a]) for a in range(4)}
        word = path(v[0])
        if set(word) & boundary:
            assert reverse and word.pop()==edge(v[0],v[1])
            assert word==path(v[1])
            peels += 1
        assert not (boundary & set(word))
        faces.append((set(v),boundary,set(word)))
    assert bool(peels)==reverse
    pairs = contacts = 0
    for v,e,p in faces:
        for w,f,q in faces:
            if v & w:
                continue
            if len(p)>=len(q):
                pairs += 1
                assert not (e & q)
            contacts += bool(e & q)
    assert contacts  # Dropping the depth order is not justified.
    print(f'reverse={reverse} peels={peels}, ordered pairs={pairs}, opposite contacts={contacts}')

def mul(x,y):
    a,b,c,d = x
    e,f,g,h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def bar(x):
    return (x[0], -x[1], -x[2], -x[3])

def face(u, reverse):
    t = mul(mul(u[0],u[1]),bar(mul(u[3],u[2])))
    return bar(t) if reverse else t

def drift(peel, reverse):
    # All noise quaternions have integer numerators with denominator 5.
    law = [(3,)+tuple(s*int(i==j) for i in range(3)) for s in (-4,4) for j in range(3)]
    one = (1,0,0,0)
    u = [one,(0,1,0,0),(0,0,1,0),one]
    a = face(u,reverse)
    total = [0]*4
    for w in product(law, repeat=4):
        q = [mul(t,r) for t,r in zip(w,u)]
        mix = tuple(b-c-5**4*d for b,c,d in zip(face(q,reverse),face(w,reverse),a))
        if peel:
            mix = mul(mul(bar(w[0]),mix),w[0])
        total = [r+s for r,s in zip(total,mix)]
    expect = [Fraction(t,6**4*5**(4+2*peel)) for t in total[1:]]
    gamma4 = Fraction(3,5)**4
    s = 1-Fraction(4,3)*Fraction(16,25)
    assert expect == [(gamma4-s**peel)*t for t in a[1:]]
    if peel:
        assert expect != [(gamma4-1)*t for t in a[1:]]
    print(f'peel={peel}, reversed face={reverse}, signed k component={expect[-1]}')

if __name__ == '__main__':
    for flip in [False,True]:
        geometry(8,flip)
        for t in [0,1]:
            drift(t,flip)
