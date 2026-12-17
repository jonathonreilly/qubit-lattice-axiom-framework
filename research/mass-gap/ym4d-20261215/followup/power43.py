"""PW43 finite coefficient, scale and support checks. No lattice sampling."""
from fractions import Fraction as Fr
from math import comb, factorial, log

checks = 0
for p in (1,2,3,5,8,13,21):
    # Restrict U to a real scalar x, plain power coefficients exactly.
    c = [Fr(0)]*(2*p)
    for j in range(p):
        for r in range(j+1):
            c[2*r+1]+=Fr(comb(2*j,j)*(-1)**r*comb(j,r),4**j)
    for r in range(1,2*p):
        c=[(i+1)*u for i,u in enumerate(c[1:])]
        for a in range(17):
            y=Fr(a,16)
            z=Fr(0)
            for coeff in reversed(c):
                z=coeff+y*z
            assert abs(z) <= (8*p)**r
            checks+=1
print("scalar derivative evaluations",checks)
# Chain-rule majorant over partitions with labelled positions.
st=[1]
for q in range(1,37):
    st=[0]+[st[j-1]+j*st[j] for j in range(1,q)]+[1]
    for j in range(1,q+1):
        assert st[j]<=comb(q,j)*j**(q-j)
    for k in (1,4,32):
        for p in (1,5,11):
            assert sum(st[j]*(8*k*p)**j for j in range(1,min(q,8*k*p)+1)) <= (16*k*p)**q
print("partition bounds through order",q)
# If a single path is reused within one derivative class, its intersection
# is the same random variable at repeated positions, not a new iid draw.
for q in (2,3,10):
    assert Fr(1,2)>Fr(1,2)**q
# At B=L^20, h=L^r.  The coefficients reduce to powers of L.
for r in (Fr(0),Fr(1,4),Fr(7,8),Fr(1)):
    exponent=Fr(20,4)-4-r
    assert (exponent>0)==(r<1)
    assert 2*(-3-r)+2+2==-2-2*r
    assert (-2-2*r)-(-1-2*r)==-1
    assert (Fr(20,2)-2)+Fr(20,2)+(1-20)==-1
    print("h exponent, rank exponent, controlled time multiplier exponent",
          str(r),str(exponent),str(1+2*r))
