"""Deterministic checks for MP112. No draws, no Wilson asymptotics inferred."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

I = (1, 0, 0, 0)

def mul(p, q):
    a,b,c,d = p
    u,v,w,x = q
    return (a*u-b*v-c*w-d*x, a*v+b*u+c*x-d*w,
            a*w-b*x+c*u+d*v, a*x+b*w-c*v+d*u)

def inverse(p):
    return (p[0], -p[1], -p[2], -p[3])

def dot(p, q):
    return sum(a*b for a,b in zip(p,q))

def power(p, n):
    y = I
    for _ in range(n):
        y = mul(y,p)
    return y

def shift(x, i):
    return tuple(y + int(j == i) for j,y in enumerate(x))

def face(x, i, j):
    return {(x,i),(x,j),(shift(x,i),j),(shift(x,j),i)}

target = face((0,)*4,0,1)
inc = Counter(len(target & face(x,i,j)) for x in product(range(-1,2), repeat=4)
              for i in range(4) for j in range(i+1,4))
assert inc[1] == 20 and inc[4] == 1 and inc[2] == inc[3] == 0
print('face incidence', sorted(inc.items()))

half = Q(1,2)
roots = [I, (0,1,0,0), (0,0,1,0), (half,-half,half,half), (Q(3,5),Q(4,5),0,0)]
normals = [(0,1,0,0), (0,Q(1,3),Q(2,3),Q(2,3))]
count = 0
for triple in product(roots,repeat=3):
    frames = (I,)+triple+(I,)
    for n in normals:
        A = B = 0
        for j in range(4):
            l,r = inverse(frames[j]),frames[j+1]
            for k in range(5):
                staple = roots[(j+k)%5]
                A += dot(mul(l,r),staple)
                B += dot(mul(mul(l,n),r),staple)
        assert A <= 20
        for t in (Q(0),Q(1,20),Q(1,10),Q(1,6),Q(1,5)):
            # Rational parametrization of cos(theta/4), sin(theta/4)
            c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
            for sign in (-1,1):
                a = (c,)+tuple(sign*s*y for y in n[1:])
                x = I
                score = 0
                for j in range(4):
                    link = mul(mul(inverse(frames[j]),a),frames[j+1])
                    x = mul(x,link)
                    assert x == mul(power(a,j+1),frames[j+1])
                    score += sum(dot(link,roots[(j+k)%5]) for k in range(5))
                assert dot(x,x)==1 and x==power(a,4)
                assert score == A*c+sign*B*s
                count += 1
print('exact noncommuting frames, partial products and signed staples', count)

# One-coordinate seam counts and their four independent Cartesian products.
cases = 0
for m in (16,32,64):
    R = m*m
    for dx in (0,m//8,m,4*m+1,8*m-1):
        bad = sum(any((u+x)//(4*m) != (u+x+m//4)//(4*m) for x in (0,dx))
                  for u in range(4*m))
        assert Q(bad,4*m) <= Q(1,8)
        assert (1-Q(bad,4*m))**4 >= Q(1,2)
        assert 4*R % (4*m) == 0
        cases += 1
print('grid offset and seam cases',cases)

# A phase mixture has a nondecaying invariant component. A stationary
# single phase with summable covariance has a vanishing grid average.
for j in (2,4,8,16,32):
    # Exact equal-mixture Bernoulli means 1/4 and 3/4.
    within = Q(3,16*j**4)
    mixed = within+Q(1,16)
    assert within <= Q(1,j*j) and mixed >= Q(1,16)
    # One independent two-state factor with r=1-j^(-3), B=j.
    y = (1-Q(1,j**3))**j
    assert 1+y<=2 and 1-y<=Q(1,j*j)
    assert (1+y*y)/(1+y)**2 >= Q(1,2)
print('phase variance and disappearing-level controls',5)

# Exponent arithmetic in AR60. The x-line penalty is stricter than
# the time-information penalty at E strictly below (3-gamma)/C.
cases = 0
for k in range(20):
    gamma = Q(k,20)
    assert gamma-1<0
    for h in range(1,11):
        eC = (3-gamma)*Q(h,11)
        assert eC+gamma-3 < 0
        cases+=1
print('strict exponent controls',cases)

# Two reductions in the action exponents, then the pressure comparison.
a = Q(3)
for tilt in (Q(1,3),Q(4,9)):
    assert a-1+2*tilt == 3-tilt
    a = 3-tilt
assert a == Q(23,9) and Q(33,5)-(4+a) == Q(2,45)
print('two-shell log cost power and margin',4+a,Q(33,5)-(4+a))
