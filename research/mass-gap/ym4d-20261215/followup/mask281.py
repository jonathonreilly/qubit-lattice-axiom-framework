"""PM281. Exact finite checks of caps, projections and packed lower."""
from fractions import Fraction as F
regions=[(0,4),(4,12),(12,20),(20,24)]  # Units pi/24
for parity in (0,1):
    right=0
    for i,(l,r) in enumerate(regions):
        if i%2!=parity: continue
        assert (l+1 if l else 0)-5<=right
        right=(r-1 if r<24 else 24)+5
    assert right>=24
assert F(2,3)**2<F(1,2)
assert 3*(F(22,7)/6+F(1,25))**2<1
def span(basis):
    out={0}
    for x in basis: out|={x^y for y in out}
    return out
flats=span([1,2,4])
sub=span([8|64,16|128,32|64|128])
join={z^f for z in sub for f in flats}
dual=[v for v in range(256) if not any((v&x).bit_count()%2 for x in join)]
assert len(dual)==4 and min(v.bit_count() for v in dual if v)>1
for canonical in (0,32,127,211):
    accepted={x for x in range(256) if (x^canonical) in join}
    assert len({min(x^z for z in sub) for x in accepted})==len(flats)
    for x in range(256):
        mask=sum((-1)**((a&(x^canonical)).bit_count()) for a in dual)
        assert mask==4*(x in accepted)
        assert all(((x^z) in accepted)==(x in accepted) for z in join)
for edges in ([8,16,32,64,128],[9,19,68],[8^1,16^2,32^4,64^7]):
    packed=span(edges)
    assert packed&flats=={0}
    image={z for x in packed&join for z in sub if z^x in flats}
    assert len(image)==len(packed&join)
    for y in (F(1,8),F(1,2),F(3,4)):
        total=F(0)
        for m in range(1<<len(edges)):
            word=0
            for i,e in enumerate(edges):
                if (m>>i)&1: word^=e
            if word in join: total+=y**m.bit_count()
        assert total*len(dual)>=(1+y)**len(edges)
print("PM281 cap coverage, flat orbits, mask expansion and packed lower verified")
