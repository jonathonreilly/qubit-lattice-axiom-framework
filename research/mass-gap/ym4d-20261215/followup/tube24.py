"""Finite exact checks for TS24 compact tube trial; not analytic proof verification."""
from fractions import Fraction as F
from itertools import product, combinations


def shift(v, mu, k=1):
    return tuple(x + (k if i == mu else 0) for i, x in enumerate(v))


def face_edges(face):
    v, i, j = face
    return {(v, i), (v, j), (shift(v, i), j), (shift(v, j), i)}


def incident_faces(edge):
    v, i = edge
    return {
        (w, min(i, j), max(i, j))
        for j in range(4) if j != i for w in (v, shift(v, j, -1))
    }


for ell in [1, 2, 3, 7]:
    e = set()
    selected = set()
    central = set()
    for t in range(ell):
        v=(0,0,0,t)
        f=(v,0,1)
        central.add(f)
        e |= face_edges(f)
        selected.add((shift(v,1) if t % 2 else v,0))
    faces = set().union(*(incident_faces(x) for x in e))
    assert all(len(face_edges(f)&selected) <= 1 for f in faces)
    spatial = {f for f in faces if f[2] != 3}
    temporal = faces-spatial
    assert len(central)==ell
    assert len(spatial-central)==12*ell
    assert all(len(face_edges(f)&e)==1 for f in spatial-central)
    assert sum(len(face_edges(f)&e)==1 for f in temporal)==8
    assert sum(len(face_edges(f)&e)==2 for f in temporal)==4*(ell-1)
    # Bypass all selected links via the spatial third coordinate, avoiding E.
    for v,i in e:
        assert (v,2) not in e and (shift(v,2),i) not in e
        assert (shift(v,i),2) not in e
print("exact spatial/temporal face incidences and alternating selection checked")

c=F(63,64)
cos4=8*c**4-8*c*c+1
E=1+cos4+12*(1-c)
B=8*(1-c)
gamma=2-E-B/3
assert E==F(4083457,2097152)
assert B==F(1,8)
assert gamma==F(70397,6291456)>0
assert 2-E-B/2<0 # the same trial cannot certify its claimed ell>=3 gain at ell=2
assert 3*E+B < 6
print("exact tail gain", gamma)

c=F(3,4)
c3=4*c**3-3*c
c4=8*c**4-8*c*c+1
Ebase=1-c4+12*(1-c)
assert Ebase==F(159,32)
assert 8*(1-c)==2
expected={1:(F(281,16),F(487,16)),2:(F(63,4),F(121,4))}
for r in [1,2]:
    k2=(5-r)**2+r*r+2*r*(5-r)*c
    a_dot_k=(5-r)*c3+r*c4
    s2=k2+1+2*a_dot_k
    spr2=k2+1-2*a_dot_k
    assert (s2,spr2)==expected[r]
    p=(5-r)*c+r+c4
    if r==1:
        assert Ebase+p == 8
        assert F(21,5)**2 > s2
        assert F(11,2)**2 < spr2
        assert Ebase+p+F(21,5)-11==F(6,5)
    else:
        assert Ebase+p == F(33,4)
        assert 16 > s2
        assert F(11,2)**2 == spr2
        assert Ebase+p+4-11==F(5,4)
for ell in range(2,20):
    assert 2*F(6,5)+(ell-2)*F(5,4)+2 <= ell*F(11,5)
assert F(16,7)-F(11,5)==F(3,35)>0
# No sign-flip (or reversed ratio) destroys the positive second-moment gain calculation.
assert Ebase+F(97,32)+11-F(21,5)>F(11,5)
print("exact integrated-collar second-moment gain", F(3,35))
print("TS24 finite checks passed (not proof verification)")
