"""Exact finite checks for LP281. No Wilson estimate is inferred from numbers."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod


def geometry(r,h):
    V = list(product(range(-r,r+1),repeat=4))
    def step(x,i):
        return tuple(a+int(j==i) for j,a in enumerate(x))
    edges = {(x,i) for x in V for i in range(4) if
             max(map(abs,x)) == max(map(abs,step(x,i))) == r}
    faces = [{(x,i),(x,j),(step(x,j),i),(step(x,i),j)}
             for x in V for i in range(4) for j in range(i)]
    conflict = {e:set() for e in edges}
    for face in faces:
        for e in face & edges:
            conflict[e].update(face-{e})
    used = set()
    for x,i in sorted(edges):
        if x[i] != -r:
            continue
        line = []
        for _ in range(2*r):
            line.append((x,i))
            x = step(x,i)
        assert all(not (set(line)&conflict[e]) for e in line)
        lengths = [h]*(2*r//h)
        lengths[-1] += 2*r%h
        for k in lengths:
            new = set(line[:k])
            assert h<=k<=2*h and len(new)==k and not (new&used)
            used |= new
            line = line[k:]
        assert not line
    assert edges==used


def bessel(a,n,N=28):
    # Positive power series. Geometric majorant for the omitted tail.
    terms = [F(a,2)**(n+2*i)/(factorial(i)*factorial(n+i)) for i in range(N+1)]
    s = sum(terms)
    q = F(a*a,4*(N+1)*(N+n+1))
    assert q<1
    return (s,s+terms[-1]*q/(1-q))


def check_bessel():
    for a in [1,4,6,12]:
        vals = [bessel(a,i) for i in range(1,9)]
        assert all(x[0]>y[1]>0 for x,y in zip(vals,vals[1:]))
        for i in range(1,7):
            lo,hi=vals[i]
            k=F(2*(i+1),a)
            assert vals[i-1][0]-vals[i+1][1] <= k*hi
            assert vals[i-1][1]-vals[i+1][0] >= k*lo
    # The genuine dimension-two coefficient is not its square.
    assert vals[1][1]**2 < vals[0][0]*vals[1][0]


def adaptive():
    # Independent binary group increments biased by previous product answers.
    for h in range(1,5):
        r=F(1,2)**h
        M=6
        mass=F(0)
        moment=F(0)
        for s in product((-1,1),repeat=M):
            likelihood=prod(1+r*x*(s[i-1] if i else 1) for i,x in enumerate(s))
            mass+=likelihood
            moment+=likelihood**2
        assert mass==2**M and moment==2**M*(1+r*r)**M
        # If the h factors coincide their product can even be deterministic.
        if h%2==0:
            assert sum(F(1+x*F(1,2),2)*x**h for x in (-1,1))==1>r


if __name__=='__main__':
    geometry(2,2)
    geometry(3,4)
    check_bessel()
    adaptive()
    print('LP281 exact surface cover, Bessel ratios, adapted likelihood and overlap controls OK')

"""Exact aligned-grid tests for LP281 Section 5."""
from itertools import product


def aligned(parts):
    r=sum(parts)
    cuts=[0]
    for h in parts:
        cuts.append(cuts[-1]+h)
    def add(x,i):
        return tuple(t+(i==j) for j,t in enumerate(x))
    labels={}
    endpoints=set()
    for x in product(range(r+1),repeat=4):
        for i in range(4):
            if x[i] not in cuts[:-1] or not any(t in (0,r) for j,t in enumerate(x) if j!=i):
                continue
            key=tuple(None if t in cuts else t for t in x)
            color=(i,(sum(x)-x[i])%2)
            a=cuts.index(x[i])
            y=x
            for z in range(parts[a]):
                assert (y,i) not in labels
                labels[y,i]=(color,key,0<z<parts[a]-1)
                y=add(y,i)
            assert tuple(None if t in cuts else t for t in y)==key
            par=lambda w:sum(cuts.index(t) for t in w if t in cuts)%2
            assert par(y)!=par(x)
            assert (x,y) not in endpoints
            endpoints.add((x,y))
    # No coincident marks in one color or one endpoint component.
    crosses=0
    for x in product(range(r+1),repeat=4):
        for i in range(4):
            for j in range(i):
                face=[(x,i),(x,j),(add(x,j),i),(add(x,i),j)]
                active=[labels[e] for e in face if e in labels and labels[e][2]]
                assert len({u for u,v,_ in active})==len(active)
                assert len({v for u,v,_ in active})==len(active)
                crosses+=len(active)>1
    assert crosses>0  # Counting all different endpoint components as independent fails.


if __name__=='__main__':
    aligned((3,4))
    aligned((4,4))
    print('LP281 aligned segment grid, bipartition, eight colors, transverse crossing control OK')
