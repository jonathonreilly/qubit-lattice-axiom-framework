"""Exact finite self-checks for the algebra in MC103. No sampling."""
from fractions import Fraction as Q
from itertools import product, combinations
from functools import reduce

def tr(a):
    return sum(row[i] for i, row in enumerate(a))

def tp(a):
    return tuple(zip(*a))

def mul(a,b):
    bt=tp(b)
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in bt) for row in a)

def lin(*terms):
    return tuple(tuple(sum(c*a[i][j] for c,a in terms)
                       for j in range(len(terms[0][1][0])))
                 for i in range(len(terms[0][1])))

def dot(a,b):
    return sum(sum(x*y for x,y in zip(u,v)) for u,v in zip(a,b))

def mm(a,b):
    w,x,y,z=a
    h,i,j,k=b
    return (w*h-x*i-y*j-z*k, w*i+x*h+y*k-z*j,
            w*j+y*h+z*i-x*k, w*k+z*h+x*j-y*i)

def conj(a):
    return (a[0],)+tuple(-x for x in a[1:])

basis=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
unit=basis[0]
def rotation(a):
    assert mm(a,conj(a))==unit
    return tp(tuple(mm(mm(a,u),conj(a))[1:] for u in basis[1:]))

g=((Q(3,5),Q(4,5),0,0),(Q(5,13),0,Q(12,13),0),
   (Q(8,17),0,0,Q(15,17)),(Q(1,2),Q(-1,2),Q(1,2),Q(1,2)))
sgn=(1,1,-1,-1)
hol=tuple(q if i<2 else conj(q) for i,q in enumerate(g))
loop=reduce(mm,hol,unit)
S=tuple(rotation(reduce(mm,hol[:i+int(i>=2)],unit)) for i in range(4))
I=rotation(unit)

# Raw mixed derivatives of 1-Re(g0 g1 g2^-1 g3^-1). Build exp(t b) exp(s a) g by two left multiplications.
def raw_derivative(i,a,j,b):
    entries=list(hol)
    for edge,color in ((i,a),(j,b)):
        if edge<2:
            entries[edge]=mm(basis[color+1],entries[edge])
        else:
            entries[edge]=mm(entries[edge],conj(basis[color+1]))
    return -reduce(mm,entries,unit)[0]

M=tuple(tuple(raw_derivative(*divmod(i,3),*divmod(j,3))
              for j in range(12)) for i in range(12))
assert M!=tp(M)
# For left multiplication the vector fields are right invariant.
# [X_a,X_b]=-2 X_c on a cyclic triple. Use a single insertion from raw links.
brackets=0
for i in range(4):
    for a,b,c in ((0,1,2),(1,2,0),(2,0,1)):
        row=list(hol)
        row[i]=(mm(basis[c+1],hol[i]) if i<2 else mm(hol[i],conj(basis[c+1])))
        first=-reduce(mm,row,unit)[0]
        v=M[3*i+a][3*i+b]-M[3*i+b][3*i+a]
        assert v==-2*first
        brackets+=v!=0
assert brackets>0
print('ordered same-link commutators against first derivatives checked')
adverse=0
for i,j in product(range(4),repeat=2):
    block=tuple(row[3*j:3*j+3] for row in M[3*i:3*i+3])
    in_frame=mul(mul(S[i],block),tp(S[j]))
    expected=lin((2*sgn[i]*sgn[j]*loop[0],I))
    assert lin((1,in_frame),(1,tp(in_frame)))==expected
    adverse+=lin((1,block),(1,tp(block)))!=expected
assert adverse>0

# A symmetric test on a noncommuting link. Compare the two contractions directly.
A=tuple(tuple((3+i if i==j else (i+2*j+i*j+2*i+j)%5-2)
              for j in range(12)) for i in range(12))
assert A==tp(A)
z=sum(A[k][l]*A[i][j]*M[l][i]*M[k][j]
      for k,l,i,j in product(range(12),repeat=4))
am=mul(A,M)
assert z==tr(mul(am,mul(A,tp(M))))
assert z!=tr(mul(am,am))
print('16 ordered Hessian blocks, missing frame and missing transpose rejected')

# Two opposite parallel edges per face. Test cross terms using actual rotations.
def opp(P,Q0,U,V,f):
    B=mul(tp(P),Q0)
    dU=lin((1,U),(-1,P))
    dV=lin((1,V),(-1,Q0))
    w,x,y,z=f
    a=w-x-y+z
    L=lin((z-y,mul(tp(dU),Q0)),(z-x,mul(tp(P),dV)))
    N=lin((z,mul(tp(dU),dV)))
    direct=lin((w,B),(-x,mul(tp(P),V)),(-y,mul(tp(U),Q0)),(z,mul(tp(U),V)))
    assert direct==lin((a,B),(1,L),(1,N))
    assert dot(B,L)==-((z-y)*dot(dU,dU)+(z-x)*dot(dV,dV))/2
    return direct,a,L,N
P,Q0,U,V=map(rotation,g)
direct,a,L,N=opp(P,Q0,U,V,(2,3,5,13))
assert direct!=lin((a,mul(tp(P),Q0)),(1,L))
assert opp(P,Q0,U,V,(2,2,5,5))[1]==0
print('mixed difference, quadratic rotation trace and dropped product checked')

# Flat four-dimensional periodic coboundary. Build every face before taking traces.
points=list(product(range(2),repeat=4))
def shift(x,i):
    return x[:i]+(1-x[i],)+x[i+1:]
def delta(x,y):
    return tuple(a^b for a,b in zip(x,y))
def kernel(x):
    return {0:13,1:2,2:-1}.get(sum(x),0)
def lap(x):
    return sum(2*(kernel(x)-kernel(shift(x,j))) for j in range(4))
links=list(product(points,range(4)))
D=[]
for x in points:
    for i,j in combinations(range(4),2):
        pos={(x,i),(shift(x,i),j)}
        neg={(x,j),(shift(x,j),i)}
        D.append([int(e in pos)-int(e in neg) for e in links])
B=mul(tp(D),D)
G=[[kernel(delta(x,y))*int(i==j) for y,j in links] for x,i in links]
gb=mul(G,B)
assert 3*tr(gb)==9*len(points)*lap(points[0])
assert 3*tr(mul(gb,gb))==9*len(points)*sum(lap(x)**2 for x in points)
assert 3*tr(gb)!=12*len(points)*lap(points[0])
print('flat first and second traces, unprojected count rejected')
