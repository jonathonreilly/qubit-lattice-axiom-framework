"""Small exact tests of LT215. Requires Python 3 and sympy. No Wilson data."""
from itertools import product
from sympy import Matrix, Rational as R, ones, diag, eye, trace, zeros

# A toy row measure. Good bonds linear per variable. Two good neighbors
# require degree 2. The high term has degree 3 per variable.
x = (-2, -1, 0, 1, 2)
q = {-2: R(1, 4), 0: R(1, 2), 2: R(1, 4)}
u = R(1, 100)
def low(a, b):
    return 1 + R(a*b, 16) + u*R(a+b, 16)
def high(a, b):
    return u*(1 - R(a+b, 16) + R(a*b, 2)**3/16)
def full(a, b):
    return low(a, b) + high(a, b)
def avg(f):
    return sum(f(y) for y in x)/R(5)

one = ones(5, 1)
T = Matrix([[full(a, b) for b in x] for a in x])/(5*(1+u))
L = Matrix([[low(a, b) for b in x] for a in x])/(5*(1+u))
assert T*one == one and T == T.T
# PSD is explicit from the constant, linear and cubic Gram factors.
assert all(0 <= high(a,b)/full(a,b) <= R(1,40) for a,b in product(x,repeat=2))
def kernel(a, b):
    return 1 + R(a*b, 2) + R(5,14)*(a*a-2)*(b*b-2)
for j in range(3):
    assert avg(lambda y:y**j) == sum(p*z**j for z,p in q.items())
    for z in q:
        assert avg(lambda y:kernel(z,y)*y**j) == z**j
assert min(kernel(z,y) for z,y in product(q,x)) < 0

# Observe at -1 and 1 when all four intervening bonds from -2 to 2
# are low. Otherwise record a single erasure. Take the boundary at 3.
cols, dec = [], []
for i,j in product(q, repeat=2):
    left = avg(lambda y: low(y,i))
    middle = avg(lambda y: low(i,y)*low(y,j))
    col = Matrix([q[i]*q[j]*left*middle*avg(
        lambda y: low(j,y)*full(y,z))/(1+u)**5 for z in x])
    # Different computation via signed lift in the original alphabet.
    def K(a):
        return diag(*(q[a]*kernel(a,y) for y in x))
    assert col == T*L*K(j)*L*L*K(i)*L*one
    cols.append(col)
    dec.append([low(i,y)*low(y,j)/(5*middle) for y in x])
cols.append(one-sum(cols, zeros(5,1)))
dec.append([0]*5)
C, D = Matrix.hstack(*cols), Matrix(dec)
p = (one.T*C/5).T
assert min(p) > 0 and min(C) >= 0
Cs = diag(*[1/t for t in p])*C.T/5
assert Cs*one == ones(len(cols),1)
B = C*D
assert B == T*L**2*diag(*(L**2*one))
assert len(set(B*one)) > 1
err = R(4,40)
assert min(T**3-B) >= 0 and min(B-(1-err)*T**3) >= 0
assert min(one.T/5 - p.T*D) >= 0 and max(D*one) <= 1
S = Matrix.hstack(*C.columnspace())
proj = S*(S.T*S).inv()*S.T
assert proj*one == one and proj*proj == proj and proj.T == proj
for k in (0, 2, 3, 7):
    U = Cs*T**k*C
    assert U*ones(len(cols),1) == ones(len(cols),1)
    assert diag(*p)*U == U.T*diag(*p)
    assert trace(U) <= trace(proj*T**k) <= trace(T**k)
    raw = trace(T**(6+k))
    assert 0 <= raw-trace(proj*T**(6+k)) <= err**2*raw
    assert trace((T**3-B).T*T**k*(T**3-B)) <= err**2*raw
# Replacing all high links by the same rule changes the ordinary heat.
Tq = Matrix([[full(i,j)*q[j]/(1+u) for j in q] for i in q])
assert trace(T**4) != trace(Tq**4)
print('Exact signed lift, decoder and projected heat. Record rank', S.cols)
