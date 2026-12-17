"""HF46 rational certificates and controls. No floating-point solver needed."""
from fractions import Fraction as Q
from math import comb
from itertools import product

# Index b = 1 or 2 denotes the raw spatial width in units of m up to o(1).
# Row is (lag coefficients starting at 2*b+1, spatial cap, gap cap).
rows = {
  1: ([-12865,43756,-28326,14713,-34829,9348,-28364,14519,-14453,
       22119,-2623,23973,1170,17897,-2053,7973,-6853,31,-8589,
       -3022,-6561,-2328,-3136,-739,-758], 66800,1100),
  2: ([12095,-41685,31251,-22397,32044,8020,4570,16022,-26217,
       5684,-30449,-2500,-9561,-1897,10563,552,13446,298,5273,
       -747,-1093,-677,-1851,-172,-572], 79200,1050),
}
scale=100000

def plus(a,b,d=1):
    return [(a[i] if i<len(a) else 0)+d*(b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]

def chebyshev(n):
    a,b=[1],[0,1]
    for _ in range(n):
        a,b=b,plus([0]+[2*x for x in b],a,-1)
    return a

def on_unit_interval(coef,start,length):
    # Polynomial in start+length*u to Bernstein coefficients on [0,1].
    n=len(coef)-1
    p=[sum(v*comb(i,k)*start**(i-k)*length**k
           for i,v in enumerate(coef) if i>=k) for k in range(n+1)]
    return [sum(Q(p[k]*comb(i,k),comb(n,k)) for k in range(i+1))
            for i in range(n+1)]

def verify(vals,depth=0):
    if min(vals)>0:
        return 1,depth,min(vals)
    assert depth<25 and min(vals[0],vals[-1])>0, (depth,vals[0],vals[-1])
    a,b=[],[]
    while vals:
        a.append(vals[0])
        b.append(vals[-1])
        vals=[(c+d)/2 for c,d in zip(vals,vals[1:])]
    x,y,z=verify(a,depth+1)
    i,j,k=verify(b[::-1],depth+1)
    return x+i,max(y,j),min(z,k)

for b,(c,A,D) in rows.items():
    assert sum(c)==0
    n=2*b+1
    # A - scale*(1-x^2)^2 + sum c T_{n+l}(x)
    P=[A-scale,0,2*scale,0,-scale]
    for l,w in enumerate(c):
        P=plus(P,chebyshev(n+l),w)
    reports=[verify(on_unit_interval(P,-1,2))]
    # D ± y sum c_l y^l
    for sign in (1,-1):
        reports.append(verify(on_unit_interval([D]+[sign*k for k in c],0,1)))
    assert Q(A+D,scale)<(Q(68,100) if b==1 else Q(805,1000))
    print("width",b,"(leaves,depth,positive slack) in integer scale")
    for leaves,depth,slack in reports:
        print(leaves,depth,slack)
    # Dropping the sum of coefficients condition could retain a wrap
    # contribution from modes whose eigenvalue ratio tends to one.
    assert sum(c[:-1])!=0
