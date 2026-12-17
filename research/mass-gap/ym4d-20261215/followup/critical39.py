"""Finite falsification tests for WM39. No sample from Wilson."""
from fractions import Fraction as Q

def margins(lam):
    # Exponents of m, with T=m^.9 in the smaller lambda regime.
    g,t,d,e = map(Q, ('.88','.9','.01','.02'))
    a=2+max(g,t)-1
    scale=3-2*lam
    return {'reversed short': 2-2*lam,
            'long times short': 2*a+Q('.5')-3*lam,
            'bracket and face': 2*a-3*lam,
            'curl': Q('.5')+g-lam, 'curl transport': a+g-2*lam,
            'inner tail': scale-min(d,2*t-Q('1.61'),lam/3),
            'seams': scale+max(-d/2,g-1),
            'boundary': scale+d-e+d/2,
            'cubic': scale+d+4*e-Q('.62'),
            'Taylor': scale+d+6*e-lam,
            'linear': scale+2*e-Q('.9'),
            'long prefix reset': scale+2*e+g-lam,
            'real terms': scale+max(-Q('.62'),g-lam),
            'direct': 1-lam}, 2*a-2*lam

marg,crude=margins(Q('1.499'))
assert max(marg.values())<0
assert crude>0 and margins(Q('1.49'))[0]['seams']>0
print('largest error powers',sorted(marg.items(), key=lambda z:-z[1])[:4])
print('crude gradient and lower coupling seam budgets',crude,margins(Q('1.49'))[0]['seams'])

# Exact contractions for the local derivative in a moving frame.
def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def vec(a,v): return [dot(r,v) for r in a]
def trans(a): return list(map(list,zip(*a)))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return [a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3)]
def rotation(i,t):
    r=[[Q(j==k) for k in range(3)] for j in range(3)]
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    r[i-2][i-2]=r[i-1][i-1]=c
    r[i-2][i-1],r[i-1][i-2]=-s,s
    return r

I=rotation(0,Q(0))
R=mm(rotation(2,Q(2,5)),rotation(1,Q(3,10)))
color=[Q(2),Q(-1),Q(3)]
def contraction(t,reset=False,drop_frame=False):
    V=rotation(0,t)
    S=mm(rotation(1,2*t),R)
    if reset: S=R
    # b=(Ad_V-I)c. One rotating generator Su acts on Ad_V.
    # A separately varied transport of Ru has generator H u.
    H=mm(rotation(2,t),R)
    C=vec(V,color)
    b=[x-y for x,y in zip(C,color)]
    full=sum(dot(cross(vec(S,u),C),vec(R,u))+
             (0 if drop_frame else dot(b,cross(vec(H,u),vec(R,u)))) for u in I)
    # Independently sum in the R frame, contracting S R^t.
    alt=sum(dot(cross(vec(mm(S,trans(R)),u),C),u)+
            (0 if drop_frame else dot(b,cross(vec(mm(H,trans(R)),u),u))) for u in I)
    assert full==alt
    return full

assert contraction(Q(0))==0
x=Q(1,10**5)
a=contraction(x)
assert abs(a-2*contraction(x/2))<200*x*x
assert abs(a-contraction(x,reset=True))>x
assert contraction(x,drop_frame=True)!=a
print('linear coefficient, premature reset',round(float(a/x),6),
      round(float(contraction(x,reset=True)/x),6))

# (Re U - 1) Im Q for quaternions with tangent of the half-angle t.
for k in [10,100,1000]:
    t=Q(1,k)
    real=(1-t*t)/(1+t*t)
    imag=2*t/(1+t*t)
    val=(real-1)*imag/t**3
    assert abs(val+4)<9*t*t and abs(val)>3
print('real-product scaled limit',round(float(val),6))
