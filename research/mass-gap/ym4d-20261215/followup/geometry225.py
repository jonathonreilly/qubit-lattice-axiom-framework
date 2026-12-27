"""Coordinate check of detours and strict inequalities, standard library."""
from itertools import product, combinations, permutations
from fractions import Fraction as F
from collections import Counter
from math import sqrt

O=(0,)*4
def shift(x, a, t=1):
    v=list(x)
    v[a]+=t
    return tuple(v)

def rectangle(base, steps):
    out={base}
    for a,t in steps:
        out |= {shift(x,a,t) for x in out}
    return frozenset(out)

def boundary(cube):
    out=[]
    for j in range(4):
        coords={x[j] for x in cube}
        if len(coords)==2:
            for t in coords:
                out.append(frozenset(x for x in cube if x[j]==t))
    assert len(out)==6 and all(len(item)==4 for item in out)
    return out

def check(axis,time):
    i=axis
    orig={rectangle(O,[(i,1),(time,1)])}
    rim=Counter()
    cubes=[]
    for j in set(range(4))-{i,time}:
        for sign in (1,-1):
            center=rectangle(O,[(i,1),(time,1),(j,sign)])
            orig.update(boundary(center))
            for f in boundary(center):
                if len({x[j] for x in f})==1 and all(x[j]==0 for x in f):
                    continue
                # Extrude every outer face of the central cube along its normal.
                n,=[axis for axis in (i,time,j) if len({x[axis] for x in f})==1]
                direction=next(iter(f))[n]-next(x[n] for x in center-f)
                out_cube=f|{shift(x,n,direction) for x in f}
                others=set(boundary(out_cube))-{f}
                assert len(others)==5
                rim.update(others)
                cubes.append((f,others))
    assert len(orig)==21 and len(cubes)==20 and not (orig & set(rim))
    assert len(set(f for f,_ in cubes))==20
    assert Counter(rim.values())==Counter({1:84,4:4}) and len(rim)+21==109
    assert Counter(sum(rim[t]==4 for t in fs) for f,fs in cubes)=={0:4,1:16}
    assert max(sum(rim[t] for t in fs) for f,fs in cubes)==8
    vertices=set().union(*orig,*rim)
    span=sorted(max(x[k] for x in vertices)-min(x[k] for x in vertices)
                for k in range(4))
    assert span==[3,3,4,4]
    for s in (8,9,12):
        assert len({frozenset(tuple(v%s for v in x) for x in f)
                    for f in orig|set(rim)})==109

for axis,time in permutations(range(4),2):
    check(axis,time)
print("12 ordered axial choices, 21 original and 88 new faces")
print("84 singles and four multiplicity-four faces, spans 3,3,4,4")

def mass(ks,coeff=F(9,8)):
    a=1+sum(coeff/(1+k) for k in ks)
    b=1+sum(coeff/(4-k) for k in ks)
    return a*b

admissible=[k for k in product(range(4),repeat=4) if set(k)&{0,3}]
worst=min(mass(k) for k in admissible)
theta=F(199,200)
assert worst==F(4697,512) and worst>(1+2/theta)**2
assert min(mass(k) for k in product(range(4),repeat=4))==F(65,8)
rho=float(theta)*(sqrt(float(worst))-1)/2
kappa=rho/(2*rho-1)
print(len(admissible),"extreme cases, min product",worst,
      "rho",rho,"kappa",kappa,"1/kappa",1/kappa)
for r,di,dj in product(range(12),(1,2),(1,2)):
    offsets=(4,4+di,dj) if r<6 else (-4-dj,-4+di-dj,-dj)
    assert all(0<=r+d<12 and (d>0)==(r<6) for d in offsets)
for n in range(8,25):
    assert 12*((n+11)//12)<=2*n
print("scan offsets include wrapped base increments")

# Optional independent extension: two extra detours per parallel temporal face.
extra=Counter()
for j in (1,2):
    k=3-j
    for sign,sig2 in product((-1,1),repeat=2):
        f=rectangle(shift(O,j,sign),[(0,1),(3,1)])
        cube=f|{shift(x,k,sig2) for x in f}
        other=set(boundary(cube))-{f}
        extra.update(other)
orig={rectangle(O,[(0,1),(3,1)])}
rim=Counter()
for j,sign in product((1,2),(-1,1)):
    c=rectangle(O,[(0,1),(3,1),(j,sign)])
    orig.update(boundary(c))
    for f in boundary(c):
        if all(x[j]==0 for x in f):continue
        n,=[v for v in (0,3,j) if len({x[v] for x in f})==1]
        dr=next(iter(f))[n]-next(x[n] for x in c-f)
        rim.update(set(boundary(f|{shift(x,n,dr) for x in f}))-{f})
assert not (set(extra) & (orig|set(rim)))
assert Counter(extra.values())=={1:32,2:4}
assert len(orig|set(extra)|set(rim))==145
print('extra detours', Counter(extra.values()))
def better(mask):
    A=B=F(1)
    for spoke,par in mask:
        A+=1/(F(8,9)*(1+spoke)+F(15,23)*par)
        B+=1/(F(8,9)*(3-spoke)+F(15,23)*(1-par))
    return A*B
masks=[m for m in product(list(product(range(3),range(2))),repeat=4) if any(sum(v) in (0,3) for v in m)]
lo=min(map(better,masks))
print('145-face min',lo,float(lo),'theta-delta',.995*(sqrt(float(lo))-1),
      'inverse exponent',2-2/(.995*(sqrt(float(lo))-1)))
print('minimizer',min(masks,key=better))
scan=[]
for r,a,b,c,d,e in product(range(12), *([range(1,3)]*5)):
    shifts=[(4,4+a,b),(4-c,4+a-c,-c),(-4,-4+a,d),(-4-e,-4+a-e,-e)]
    m=tuple((sum((r+x)%12<r for x in p[:2]),int((r+p[2])%12<r)) for p in shifts)
    scan.append(m)
lowest=min(map(better,scan))
print('scan min', lowest,float(lowest),.995*(sqrt(float(lowest))-1),
      2-2/(.995*(sqrt(float(lowest))-1)))
print('minimizer',min(scan,key=better))
assert lo == F(17818283,1842992) > F(966,100)
assert lowest == F(2098357219,213787072) > F(981,100)
for q, p in [(F(966,100),F(26,25)),(F(981,100),F(21,20))]:
    assert q > (1 + 2 / ((2-p)*theta))**2
# Positive-measure distortion exponent with the original 109 faces as well.
assert F(4697,512) > (1 + 2 / ((2-F(201,200))*theta))**2
