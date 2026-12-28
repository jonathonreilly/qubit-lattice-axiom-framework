"""FS236. Exact checks of projected density and independent mixed cycles."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product


def box(side):
    v = list(product(range(side),repeat=4))
    edges, faces = [], []
    for x in v:
        good = [j for j in range(4) if x[j]+1<side]
        for j in good:
            edges.append((x,step(x,j)))
        for i,j in combinations(good,2):
            a,b = step(x,i), step(x,j)
            c = step(a,j)
            faces.append(((x,a),(x,b),(a,c),(b,c)))
    return v,edges,faces


def step(x,j):
    return x[:j]+(x[j]+1,)+x[j+1:]


def all_vertex_sets():
    # Verify the projected edge count over every subset of the four-cube.
    v, edges, _ = box(2)
    index = {x:1<<i for i,x in enumerate(v)}
    bits = [index[x]|index[y] for x,y in edges]
    for a in range(1,1<<16):
        n = a.bit_count()
        e = sum(a&b==b for b in bits)
        assert (4*n-e)**4>=256*n**3


def rank(rows):
    pivots = {}
    for r in rows:
        while r:
            k = r.bit_length()-1
            if k not in pivots:
                pivots[k] = r
                break
            r ^= pivots[k]
    return len(pivots)


def mixed(v,edges,faces,labels):
    # Compute components by connectivity. Recover their mixed-cycle count
    # independently as the rank of all face constraints over binary gauges.
    neighbors = defaultdict(list)
    for (x,y),c in zip(edges,labels):
        neighbors[c,x].append((c,y))
        neighbors[c,y].append((c,x))
    unseen = set(neighbors)
    sizes, edgecounts = [], []
    while unseen:
        pending = [unseen.pop()]
        n, count = 0,0
        while pending:
            a = pending.pop()
            n += 1
            count += len(neighbors[a])
            for b in neighbors[a]:
                if b in unseen:
                    pending.append(b)
                    unseen.remove(b)
        sizes.append(n)
        edgecounts.append(count//2)
    k = len(sizes)
    rate = Fraction(len(v),len(edges))
    sigma = [n-e*rate for n,e in zip(sizes,edgecounts)]
    assert min(sigma)>=0 and sum(s<2-rate for s in sigma)<=1
    r = sum(sizes)-k-len(v)+1
    assert r>=(1-rate)*(k-1)
    frame = {a:1<<i for i,a in enumerate(neighbors)}
    links = {(x,y):frame[c,x]^frame[c,y] for (x,y),c in zip(edges,labels)}
    equations = []
    for face in faces:
        z = 0
        for e in face:
            z ^= links[e]
        equations.append(z)
    assert rank(equations)==r
    return k,r


if __name__ == "__main__":
    all_vertex_sets()
    v,edges,faces = box(4)
    assert len(edges)==4*3*4**3 and len(faces)==6*3**2*4**2
    assert mixed(v,edges,faces,[0]*len(edges))==(1,0)
    # One exceptional edge gives only one independent constraint.
    assert mixed(v,edges,faces,[1]+[0]*(len(edges)-1))==(2,1)
    k,r = mixed(v,edges,faces,range(len(edges)))
    assert k==len(edges) and r==len(edges)-len(v)+1
    assert r>len(faces[:1])
    for q in (2,3,11,79):
        mixed(v,edges,faces,[(17*i*i+5*i+2)%q for i in range(len(edges))])
    axes = [next(j for j in range(4) if x[j]!=y[j]) for x,y in edges]
    k,r = mixed(v,edges,faces,axes)
    assert k==4*4**3 and k>len(set(axes))
    assert 3**3*4**4 > 9**4 and 3**3*5**4 > 4**3*4**4
    print("FS236 projected density, disconnected colors, mixed-cycle ranks and controls passed")
