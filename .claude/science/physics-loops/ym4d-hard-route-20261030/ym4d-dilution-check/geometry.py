"""Count candidate lattice embeddings modulo translations, preserving all axes."""
from collections import Counter
from itertools import combinations, permutations, product


def shift(p,axis,step):
    return tuple(x+(step if j==axis else 0) for j,x in enumerate(p))


def cell(axes):
    return frozenset(p for p in product(range(2), repeat=4)
                     if all(p[j]==0 for j in range(4) if j not in axes))


def normalize(points):
    corner=tuple(min(p[j] for p in points) for j in range(4))
    return frozenset(tuple(x-y for x,y in zip(p,corner)) for p in points)


def subcells(points,dimension):
    for p in points:
        for axes in combinations(range(4),dimension):
            part=frozenset(tuple(i+j for i,j in zip(p,offset)) for offset in cell(axes))
            if part<=points:
                yield part,axes


def triples():
    seen={}
    for axes in combinations(range(4),3):
        centre=cell(axes)
        neighbours=set()
        for face,coords in subcells(centre,2):
            for j in range(4):
                if j not in coords:
                    for d in (-1,1):
                        other=face|frozenset(shift(p,j,d) for p in face)
                        if other!=centre:
                            neighbours.add(other)
        assert len(neighbours)==18
        for left,right in combinations(neighbours,2):
            points=normalize(centre|left|right)
            if len(points)!=16 or points in seen:
                continue
            cells=[c for c,_ in subcells(points,3)]
            common=frozenset.intersection(*cells)
            seen[points]=('tesseract' if len(cells)==8 else
                          'book' if len(common)==4 else 'chain')
            assert len(cells) in (3,8)
    counts=Counter(seen.values())
    assert counts=={'chain':420,'book':24,'tesseract':1}
    return counts


def leaves():
    whole=cell(range(4))
    seen={}
    parents=[]
    for p,q in combinations(sorted(whole),2):
        d=sum(i!=j for i,j in zip(p,q))
        if d in (1,4):
            parents.append(('loop' if d==1 else 'sphere',whole-{p,q}))
    parents.extend(('tetrahedron',whole-{p}) for p in whole)
    for name,parent in parents:
        for face,axes in subcells(parent,2):
            for j in range(4):
                if j in axes:
                    continue
                level=next(iter(face))[j]
                out=1 if level else -1
                points=normalize(parent|frozenset(shift(p,j,out) for p in face))
                assert points not in seen
                seen[points]=name
    counts=Counter(seen.values())
    assert counts=={'loop':960,'sphere':192,'tetrahedron':576}
    return counts


def fans():
    seen=set()
    root=(0,0,0,0)
    for axis in range(4):
        rays=[shift(root,j,d) for j in range(4) if j!=axis for d in (-1,1)]
        for cycle in permutations(rays,4):
            links=list(zip(cycle,cycle[1:]+cycle[:1]))
            if any(sum(i*j for i,j in zip(p,q)) for p,q in links):
                continue
            base={root,*cycle}
            base.update(tuple(i+j for i,j in zip(p,q)) for p,q in links)
            seen.add(normalize(base|{shift(p,axis,1) for p in base}))
    assert len(seen)==60
    return len(seen)


def middle_sevens():
    seen=set()
    for axis in range(4):
        cube=cell(set(range(4))-{axis})
        for missing in cube:
            mid=cube-{missing}
            faces=[p for p,_ in subcells(mid,2)]
            assert len(faces)==3
            panels=[a|b for a,b in combinations(faces,2)]
            for a,b in permutations(panels,2):
                points=normalize(mid|{shift(p,axis,-1) for p in a}|{shift(p,axis,1) for p in b})
                assert len(points)==19
                seen.add(points)
    assert len(seen)==192
    return len(seen)


if __name__=='__main__':
    print('rank 16', sorted(triples().items()))
    print('square ends', sorted(leaves().items()))
    print('rank 18 four-cycle', fans())
    print('rank 19 middle seven', middle_sevens())
