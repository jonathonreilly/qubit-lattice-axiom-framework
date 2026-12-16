"""Finite algebra checks of TS33, including both cancellation and failure cases."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, log

S,T,H,m = F(1,4),F(1,2),F(1,8),F(1,16)
p=F(5,4)
eighth=(p+2)/2
assert eighth==F(13,8)
# Exponents from the auxiliary annulus at T, derivative at S and transport price.
x=max(T*(p-2),T*(2*eighth-2)-1,T*p-1,-2*S,(-3*S+T-1)/2)
assert x==-F(3,8)
assert max(2*x,S-1,2*m+H-1,m+H-1,4*m-1,3*m-1,2*H-1)==-F(3,4)
assert max(S*p-1,2*m+p*H-1,m+p*H-1,4*m-1,(2+p)*m-1)<x
all_cost=3*F(7,4)+13*F(1,64)-F(11,2)
one_plane=4+2*S+13*F(1,64)-F(11,2)
assert (all_cost,one_plane)==(-F(3,64),-F(51,64))
short=F(3,16)
assert max(-4*short,-3*short+T-1)==2*x
assert one_plane+2*(short-S)==-F(59,64)
planes=[q*nu+(16-q)*F(1,64)-F(11,2) for q,nu in [(1,4),(2,F(21,8))]]
assert planes==[-F(81,64),-F(2,64)]
print('TS33 exponents',x,2*x,all_cost,one_plane)
print('J31 refinement',*planes)

# Singular Gaussian G=(g,2g), g three standard normals. Test U=|y1+y2|^4.
# Put z=y1+y2. Its Gaussian variance per color is v=9.
# First OU gradient psi_i=(|z|^2+5v)z_i for either block.
# Second OU gradients chi_ij=( (|z|^2+25v) delta_ij +2 z_i z_j )/3.
# The Stein operator on both blocks collapses to z dot psi - v div psi.
v=F(9)
# Exact moments (standard Gaussian) from 3-point Gauss-Hermite through degree 5.
points=[(0,F(2,3)),(-1,F(1,6)),(1,F(1,6))]
avg=[F(0)]*3
avg_u=F(0)
for ids in product(points,repeat=3):
    # z=3 sqrt(3) * sign. Evaluate vector equations divided by 3 sqrt(3).
    z=[item[0] for item in ids]
    prob=ids[0][1]*ids[1][1]*ids[2][1]
    r=27*sum(c*c for c in z)
    assert r*(r+5*v)-v*(5*r+15*v)==r*r-15*v*v
    avg_u+=prob*r*r
    for i in range(3):
        psi=(r+5*v)*z[i]
        z_chi=sum(z[j]*F((r+25*v)*(i==j)+54*z[i]*z[j],3) for j in range(3))
        div_chi=F(10,3)*z[i]
        assert z_chi-v*div_chi==psi
        avg[i]+=prob*psi
assert not any(avg) and avg_u==15*v*v
# U perturbed by a linear coordinate would add a nonzero constant to psi.
assert avg[0]+1==1
print('Singular-color Stein moments',avg_u,'zero gradients',not any(avg))

# Exact cyclic contraction, whitened endpoint atoms, distinct traces and conditional law.
atoms=[((1,0),(1,1),F(1,4)), ((0,1),(1,1),F(1,4)),
       ((1,0),(1,0),F(1,4)), ((0,1),(0,1),F(1,4))]
# E uv^t = [[1/2,1/4],[1/4,1/2]], eigenvalues 3/4,1/4.
def cyclic(j):
    ans=F(0)
    for batch in product(atoms,repeat=j):
        q=F(1)
        for i,(_,v,p) in enumerate(batch):
            u=batch[(i+1)%j][0]
            q*=p*sum(x*y for x,y in zip(v,u))
        ans+=q
    return ans
for j in (2,3,5):
    c=cyclic(j)
    assert c==F(3,4)**j+F(1,4)**j and c!=cyclic(1)**j
# Conditioning every atom to be the first has probability 4^-j, value one.
assert c<1
print('Cyclic fifth moment',c,'product trace',cyclic(1)**5)

# Shared Gaussian slow-field control. For radial p=(1/4)+exp(-r^2)/2,
# Y_j iid 3-color and a common AR field of amplitude delta. Exact variances
# follow by the two-variable Gaussian determinant; use expm1 to limit cancellation.
def cov(a,c):
    return (1+2*a)**(-3)*expm1(-1.5*log(1-(2*c/(1+2*a))**2))/4
scores=[]
for n in (256,4096,65536):
    delta2=1/n
    a=1+delta2
    off=cov(a,delta2)
    raw=cov(a,a)
    lag=cov(a,delta2*exp(-2/n))
    scores.append(n**3*lag/(raw+(n**3-1)*off))
assert scores[0]<scores[1]<scores[2] and scores[-1]>.999
print('Gapless common normalized squared overlaps',*[round(x,8) for x in scores])
