"""LA273 finite controls. Integer and rational arithmetic. Run with Python 3."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

def edge(a,b):
    return tuple(sorted((a,b)))

def nbr(a):
    for i in range(len(a)):
        for r in (-1,1):
            yield a[:i]+(a[i]+r,)+a[i+1:]

def surviving(radius):
    """Connected sets anchored at an edge, on a local patch of Z^3."""
    root = edge((0,0,0),(1,0,0))
    inside = set(root)
    for _ in range(radius):
        inside |= {u for v in inside for u in nbr(v)}
    level = {frozenset([root])}
    ans = []
    for count in range(1,5):
        passing, nxt = set(), set()
        for patch in level:
            degrees = Counter(v for e in patch for v in e)
            if not any(k == 1 and v in inside for v,k in degrees.items()):
                passing.add(patch)
            if count < 4:
                for a in degrees:
                    for b in nbr(a):
                        e = edge(a,b)
                        if e not in patch and (a in inside or b in inside):
                            nxt.add(patch | {e})
        level = nxt
        ans.append(passing)
    return ans

def local_support():
    p = surviving(2)
    assert list(map(len,p)) == [0,0,0,4]
    for patch in p[-1]:
        vertices = set(v for e in patch for v in e)
        assert len(vertices)==4
        assert sorted(max(x)-min(x) for x in zip(*vertices)) == [0,1,1]
    # Freezing everything outside just the two endpoints permits open paths.
    assert len(surviving(0)[2]) == 25

def mul(x,y):
    a,b,c,d = x
    w,u,v,z = y
    return (a*w-b*u-c*v-d*z,a*u+b*w+c*z-d*v,
            a*v-b*z+c*w+d*u,a*z+b*v-c*u+d*w)
def conj(x):
    return (x[0],-x[1],-x[2],-x[3])
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def real_loop(x):
    return mul(mul(x[0],x[1]),mul(conj(x[2]),conj(x[3])))[0]

def orbit():
    # Q8 integrates the quadratic polynomial in each vertex gauge exactly.
    q8 = [tuple(s*int(j==i) for j in range(4)) for s in (-1,1)
          for i in range(4)]
    for i,j in product(range(4),repeat=2):
        assert sum(x[i]*x[j] for x in q8) == 2*int(i==j)
    pairs = [(0,1),(1,2),(3,2),(0,3)]
    v = ((1,1,1,0),(2,0,0,0),(0,1,1,0),(1,0,-1,1))
    y = ((0,1,1,0),(1,1,1,0),(1,-1,0,0),(2,1,0,0))
    tally = 0
    for gauges in product(q8,repeat=4):
        term = 1
        for k,(a,b) in enumerate(pairs):
            term *= dot(y[k],mul(mul(gauges[a],v[k]),conj(gauges[b])))
        tally += term
    exact = real_loop(v)*real_loop(y)
    assert exact != 0
    assert F(tally,8**4)==F(exact,64)
    assert F(tally,8**4)!=F(exact,256)  # A fourth independent contraction fails.

def prism():
    # Columns 0:4 and 4:8 are cyclic lower and upper links. The last four
    # point vertically from the lower vertices to the corresponding upper ones.
    lower = Counter({i:1 for i in range(4)})
    for bits in product((0,1),repeat=4):
        direct = Counter()
        via_faces = lower.copy()
        for i,s in enumerate(bits):
            direct[4*s+i] += 1
            direct[8+i] += s-bits[i-1]
            if s:
                via_faces[i] -= 1
                via_faces[4+i] += 1
                via_faces[8+i] += 1
                via_faces[8+(i+1)%4] -= 1
        assert all(direct[i]==via_faces[i] for i in range(12))
        if bits==(1,0,0,0):
            assert direct[8] and direct[9]  # Dropping connectors is wrong.

def curl(h):
    # A full rank minor over F_2 also has full real rank.
    vertices = list(product(range(h+1),repeat=4))
    def step(x,i):
        return x[:i]+(x[i]+1,)+x[i+1:]
    active, columns = set(), {}
    for x in vertices:
        for i in range(4):
            if x[i]<h and all(0<x[k]<h for k in range(4) if k!=i):
                active.add((x,i))
                if i!=3 or x[3]==h-1:
                    columns[x,i] = len(columns)
    assert len(active) == 4*h*(h-1)**3
    d = (3*h+1)*(h-1)**3
    assert len(columns)==d
    rows, pivots = 0, {}
    for x in vertices:
        for i in range(4):
            for j in range(i):
                if x[i]==h or x[j]==h:
                    continue
                rows += 1
                links = [(x,i),(x,j),(step(x,i),j),(step(x,j),i)]
                r = sum(1<<columns[e] for e in links if e in columns)
                while r:
                    key = r.bit_length()
                    if key not in pivots:
                        pivots[key] = r
                        break
                    r ^= pivots[key]
    assert len(pivots)==d
    assert rows==6*h*h*(h+1)**2
    assert 0 <= rows//2-d <= 16*h**3

def powers():
    a,b = F(1,17),F(37,72)
    assert 11*a-F(1,2)<3*a
    assert 4*b-2-a==-F(1,306)
    assert 2-4*b==-F(1,18)
    assert 4*F(9,17)-2-a > 0  # Enlarging the window can spend the whole gain.
    assert 4*F(1,2)-2==0      # A bounded face cost alone is insufficient.

def grid_prediction(bypass=False):
    # Two first displays share one bit a. The record b separates that bit
    # from the opposite display unless bypass=True.
    def channel(x,y,p):
        return p if x == y else 1-p
    rows = []
    for b,a,d0,d1,e in product((0,1),repeat=5):
        mass = (F(1+2*b,4) * channel(a,b,F(4,5)) *
                channel(d0,a,F(2,3)) * channel(d1,a,F(3,4)) *
                channel(e,a if bypass else b,F(5,6)))
        rows.append(((b,d0,d1),(d0,e),a,mass))
    assert sum(row[3] for row in rows) == 1
    fine = {}
    for u in {row[0] for row in rows}:
        den = sum(p for x,y,a,p in rows if x==u)
        fine[u] = sum(a*p for x,y,a,p in rows if x==u) / den
    return all(sum((fine[x]-a)*p for x,y,a,p in rows if y==v)==0
               for v in {row[1] for row in rows})

def shared_record():
    assert grid_prediction()
    assert not grid_prediction(True)
    # Frozen weights 1/4 and 3/4 on uniform base. Exponentiate four times
    # the expected log-normalizer surplus to avoid floating-point logs.
    assert F(1,2)*F(3,2)**3 == F(27,16) > 1
    # Reversing the averaging measure can change the sign.
    assert F(1,2)*F(3,2) < 1

def hidden_orbit():
    # One admissible angle with cosine 4/5. Check orientations and radii.
    u = (F(4,5),F(3,5),0,0)
    one = (1,0,0,0)
    rows = [(u,one,conj(u),one),(u,one,u,one)]
    assert [real_loop(x) for x in rows] == [F(7,25),1]
    assert all(dot(x,x)==1 for row in rows for x in row)
    assert [real_loop(tuple(tuple(2*a for a in link) for link in row))
            for row in rows] == [F(112,25),16]

if __name__=="__main__":
    local_support()
    orbit()
    prism()
    for h in (2,3,4):
        curl(h)
    powers()
    shared_record()
    hidden_orbit()
    print("LA273 local support, quaternion contraction, prisms, compact curls, powers, shared grid and hidden orbit passed")
