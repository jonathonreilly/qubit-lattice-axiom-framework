"""Exact small-circle checks for the two comparisons. No Wilson simulation."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import prod

states = tuple(product((-1, 1), repeat=2))
pairs = tuple(product(states, repeat=2))

def parity(x):
    return x[0] * x[1]

def kernel(a, b):
    return {(x,y): (1+a*parity(x)*parity(y)+b*x[0]*y[0])/4 for x,y in pairs}

def circle(k):
    p = Counter()
    for x in product(states, repeat=4):
        p[x] = prod(k[x[i-1],x[i]] for i in range(4))
    t = sum(p.values())
    return {x:w/t for x,w in p.items()},t

def project(p, f):
    q = Counter()
    for x,w in p.items():
        q[f(x)] += w
    return q

def opposite(k, n):
    w = k
    for _ in range(n-1):
        w = {(x,y): sum(w[x,z]*k[z,y] for z in states) for x,y in pairs}
    t = sum(c*c for c in w.values())
    return {x:c*c/t for x,c in w.items()},t

def test_squares():
    errors, defects = [], []
    for a,b in ((F(1,4),F(1,3)),(F(1,2),F(0)),(F(2,3),F(1,5))):
        k = kernel(a,b)
        p,z = circle(k)
        for j in (1,2):
            q = project(p, lambda x: (x[0],x[j]))
            u,t = opposite(k,j)
            v,s = opposite(k,4-j)
            for pair in pairs:
                errors.append(q[pair]**2/(u[pair]*v[pair])-s*t/z**2)
                if j==1:
                    defects.append(q[pair]**2/u[pair]**2-s*t/z**2)
    assert not any(errors)
    assert any(defects)
    print("two square denominators", len(errors), "max absolute error", max(map(abs,errors)))
    print("duplicated short square", len(defects), "max absolute error", max(map(abs,defects)))

def test_conditioning():
    for a in (F(1,4), F(1,2), F(2,3)):
        p,_ = circle(kernel(a,F(0)))
        row = project(p,lambda x: x[0])
        assert set(row.values()) == {F(1,4)}
        remote = project(p,lambda x: (x[1],x[3]))
        for i in (0,1):
            joint = project(p, lambda x: (x[0][i],x[1],x[3]))
            assert all(2*w==remote[y,z] for (_,y,z),w in joint.items())
        checked = project(p, lambda x: (parity(x[1])==parity(x[3]),
                                       parity(x[0])==parity(x[1])))
        agree = checked[True,False]+checked[True,True]
        posterior = checked[True,True]/agree
        assert checked[False,True] == checked[False,False]
        assert agree == (1+2*a*a/(1+a**4))/2
        assert posterior == F(1,2)+a/(1+a*a)
        assert posterior != (1+a)/2
        print("sign",a,"agreement",agree,"posterior",posterior,"one-sided", (1+a)/2)


def multiply(u,v):
    a,b,c,d=u
    e,f,g,h=v
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def check_wilson_seams():
    # Four-dimensional Wilson plaquettes on the original and tiled tori.
    # The two marked temporal links carry the SU(2) unit quaternion i.
    s,b,t = 8,4,4
    unit = (1,0,0,0)
    field = {((x,2,2,0),3): (0,1,0,0) for x in (0,s-1)}
    def shift(x,axis,tiled):
        span = t if axis==3 else b if tiled else s
        offset = 1-span if x[axis]%span==span-1 else 1
        return x[:axis]+(x[axis]+offset,)+x[axis+1:]
    def face(x,i,j,tiled):
        return ((x,i),(shift(x,i,tiled),j),(shift(x,j,tiled),i),(x,j))
    def half_trace(edges):
        u=unit
        for pos,e in enumerate(edges):
            a,b1,c,d=field.get(e,unit)
            v=(a,b1,c,d) if pos<2 else (a,-b1,-c,-d)
            u=multiply(u,v)
        return u[0]
    change = Counter()
    delta = Counter()
    for x in product(range(s),range(s),range(s),range(t)):
        for i,j in combinations(range(4),2):
            raw=face(x,i,j,False)
            cut=face(x,i,j,True)
            if raw!=cut:
                category = "temporal" if j==3 else "spatial"
                change[category]+=1
                delta[category]+=half_trace(raw)-half_trace(cut)
    # A temporal plaquette uses one spatial shift. A spatial one uses two.
    n=t*s**3
    assert change["temporal"] == 3*n//b
    assert change["spatial"] == 3*n*(2*b-1)//(b*b)
    # Splitting the pair breaks one shared face into two isolated incidences.
    assert sum(delta.values()) == 2
    assert delta["spatial"] != sum(delta.values())
    print("Wilson seams spatial",change["spatial"],"temporal",change["temporal"],
          "half trace sum change",sum(delta.values()),"spatial only",delta["spatial"])

if __name__ == "__main__":
    test_squares()
    test_conditioning()
    check_wilson_seams()
