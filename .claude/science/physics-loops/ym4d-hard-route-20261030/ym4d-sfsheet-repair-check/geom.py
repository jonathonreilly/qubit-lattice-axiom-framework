# Independent contact counts. Objects are explicit sets of plaquettes; links derived from plaquettes.
import itertools, sys
from fractions import Fraction as Q
DIM=int(sys.argv[1]) if len(sys.argv)>1 else 4
def add(p,v): return tuple(a+b for a,b in zip(p,v))
def e(i): return tuple(1 if k==i else 0 for k in range(DIM))
def plaq_links(pl):
    base,(i,j)=pl
    return {(base,i),(add(base,e(j)),i),(base,j),(add(base,e(i)),j)}
def cube_faces(base,axes):
    out=set()
    for f in axes:
        rest=tuple(a for a in axes if a!=f)
        for side in (0,1):
            b=add(base,e(f)) if side else base
            out.add((b,rest))
    return frozenset(out)
def cuboid_faces(base,axes,long):
    # 2x1x1 box boundary = symmetric difference of two cubes
    c1=cube_faces(base,axes); c2=cube_faces(add(base,e(long)),axes)
    return frozenset(c1^c2)
def links(faces):
    s=set()
    for f in faces: s|=plaq_links(f)
    return frozenset(s)
def centre2(faces):
    # doubled geometric centre of the vertex bounding box
    pts=set()
    for (b,ax) in faces:
        for s in itertools.product((0,1),repeat=2):
            p=list(b)
            for a,si in zip(ax,s): p[a]+=si
            pts.add(tuple(p))
    return tuple(min(p[k] for p in pts)+max(p[k] for p in pts) for k in range(DIM))
R=range(-3,4)
triples=list(itertools.combinations(range(DIM),3))
cubes=[cube_faces(b,ax) for b in itertools.product(R,repeat=DIM) for ax in triples]
cuboids=[cuboid_faces(b,ax,l) for b in itertools.product(R,repeat=DIM) for ax in triples for l in ax]
O=tuple([0]*DIM)
C0=cube_faces(O,(0,1,2)); R0=cuboid_faces(O,(0,1,2),0)
L={}
def L_(x):
    if x not in L: L[x]=links(x)
    return L[x]
def touch(a,b): return bool(L_(a)&L_(b))
def ftouch(a,b): return bool(a&b)
if DIM==5:
    print("5D cube-cube link contacts",sum(touch(C0,c) for c in cubes))
    # face contacts 5D
    print("5D cube face neighbours incl self",sum(ftouch(C0,c) for c in cubes))
    sys.exit()
row=lambda root,objs,rel: sum(rel(root,o) for o in objs)
print("M:",row(C0,cubes,touch),row(C0,cuboids,touch),row(R0,cubes,touch),row(R0,cuboids,touch))
def earlier(root,objs):
    c=centre2(root); return sum(touch(root,o) and centre2(o)<c for o in objs)
print("L:",earlier(C0,cubes),earlier(C0,cuboids),earlier(R0,cubes),earlier(R0,cuboids))
