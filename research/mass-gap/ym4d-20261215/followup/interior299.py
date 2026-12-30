"""IR299. Exact finite controls. These tests supply no limiting Wilson estimate."""
from fractions import Fraction as F

# For two independent Haar quaternions u,v, the vector-part radius r has
# E r^2=3/4, E r^4=5/8. cos(angle) is uniform on [-1,1]. For the
# commutator real part s=1-2 r_u^2 r_v^2 sin(angle)^2 this gives
s1=1-2*F(3,4)**2*(1-F(1,3))
s2=1-4*F(3,4)**2*(1-F(1,3))+4*F(5,8)**2*(1-F(2,3)+F(1,5))
assert (s1,s2)==(F(1,4),F(1,3))
aa=(1+2*s1+s2)/4      # scalar square of the averaged quaternion
vv=(1-s2)/12          # one vector component square by isotropy
for u in [F(0),F(1),F(-3,5),F(5,13)]:
    scalar_sq=u*u
    length_sq=F(1)
    for t in range(1,25):
        scalar_sq,length_sq=(aa*scalar_sq+vv*(length_sq-scalar_sq),
                             (aa+3*vv)*length_sq)
        if t%4==0:
            # b=2 chi_2 = 4 times the real part, four independent edges.
            pred=4*F(5,8)**t + 4*F(29,72)**t*(4*u*u-1)
            assert 16*scalar_sq == pred
            if u==1:
                assert pred != 4*F(5,8)**t   # omitting the triplet

for z,zp in [(F(1),F(9,10)),(F(-1,3),F(1,5)),(F(1),F(0))]:
    diff=4*z*(z-zp)-2*(z*z-zp*zp)
    assert diff==2*(z-zp)**2
    assert diff != 4*z*(z-zp)           # omitting the quadratic

# An independent display time may protect the entire test. A single
# exceptional time reveals a rare endpoint. The others show no data.
for n in (6,23,55):
    p=F(1,n**3)
    total=p*(1-p)
    explained=(p*(1-p)**2+(1-p)*p**2)/n
    assert explained/total==F(1,n)
    assert n*explained/total==1

# If the two-pin bound is dropped, revealing an intermediate sign of a
# gapped positive two-state transfer loses a fixed part of the real loss.
for M in (6,18,60,180):
    r=F(M-1,M)
    times=range(M//3,2*M//3+1)
    cost=sum(r**(2*(M-j))*(1-r**(2*j)) for j in times)/len(times)
    assert F(1,5)<cost/(1-r**(2*M))<F(2,5)
    q=F(M*M-1,M*M)
    assert 1-q**(2*M) <= F(2,M)
print("IR299 exact quaternion, normalization, random-time and hidden-sign checks passed")
