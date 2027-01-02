# Exact symbolic re-derivation (sympy, integers/rationals only) of the algebraic identities INPUT uses.
# Written by the checker from the statements in INPUT's text, not from INPUT's Lean files.
# Quaternion q = (q0, q1, q2, q3), i j = k. phi = scalar part. No floats.
import sympy as sp

def qmul(a, b):
    a0,a1,a2,a3 = a; b0,b1,b2,b3 = b
    return (a0*b0 - a1*b1 - a2*b2 - a3*b3,
            a0*b1 + a1*b0 + a2*b3 - a3*b2,
            a0*b2 - a1*b3 + a2*b0 + a3*b1,
            a0*b3 + a1*b2 - a2*b1 + a3*b0)
def conj(a): return (a[0], -a[1], -a[2], -a[3])
def nsq(a): return sum(x*x for x in a)
def im(a): return sp.Matrix(a[1:])
def cross(u, v): return u.cross(v)
def dot(u, v): return (u.T*v)[0]
def Q(*names): return tuple(sp.symbols(' '.join(n+str(i) for i in range(4)))) if len(names)==1 else None
def quat(n): return sp.symbols(' '.join(n+str(i) for i in range(4)))
def vec(n): return sp.Matrix(sp.symbols(' '.join(n+str(i) for i in range(1,4))))
def Z(e): return sp.expand(e) == 0

A, B, W, V, Dq, E = quat('a'), quat('b'), quat('w'), quat('v'), quat('d'), quat('e')
a, b = im(A), im(B)
res = {}

# (8): for unit A,B: (1/2)[1 - phi(A B A^-1 B^-1)] = |a x b|^2.  Homogeneous form with A^-1 -> conj(A):
#      |A|^2|B|^2 - phi(A B conj(A) conj(B)) = 2 |a x b|^2.
comm = qmul(qmul(qmul(A, B), conj(A)), conj(B))
res['(8) commutator'] = Z(nsq(A)*nsq(B) - comm[0] - 2*dot(cross(a,b), cross(a,b)))
# also: A B - B A = (0, 2 a x b)
d = [x - y for x, y in zip(qmul(A,B), qmul(B,A))]
res['AB-BA = 2 a x b'] = Z(d[0]) and all(Z(d[i+1] - 2*cross(a,b)[i]) for i in range(3))

# (13): D(A,B,W) = (1/2){phi(A W B) - phi(A B W)} = (a x b).Im W
D_ABW = sp.Rational(1,2)*(qmul(qmul(A,W),B)[0] - qmul(qmul(A,B),W)[0])
res['(13a) D=(axb).ImW'] = Z(D_ABW - dot(cross(a,b), im(W)))
# D(A,B,AB) = h(A,B) = |a x b|^2 (no unit condition needed)
AB = qmul(A,B)
D_AB = sp.Rational(1,2)*(qmul(qmul(A,AB),B)[0] - qmul(qmul(A,B),AB)[0])
res['(13b) D(A,B,AB)=|axb|^2'] = Z(D_AB - dot(cross(a,b), cross(a,b)))
# D(A,B,ABV)+D(A,B,AB conj V) = 2 |a x b|^2 phi(V)   (V^-1 = conj V for unit V)
def Dfun(X): return sp.Rational(1,2)*(qmul(qmul(A,X),B)[0] - qmul(qmul(A,B),X)[0])
res['(13c) sum = 2 h phi(V)'] = Z(Dfun(qmul(AB,V)) + Dfun(qmul(AB,conj(V))) - 2*dot(cross(a,b),cross(a,b))*V[0])
# Im(AB) = a0 b + b0 a + a x b
res['Im(AB)'] = all(Z(im(AB)[i] - (A[0]*b[i] + B[0]*a[i] + cross(a,b)[i])) for i in range(3))

# sec 7.5 subroutine: Im(W^2) = 2 phi(W) Im W ; hence |Im(W^2) x v|^2 = 4 phi(W)^2 |Im W x v|^2
W2 = qmul(W,W)
res['Im(W^2)=2 phi(W) Im W'] = all(Z(im(W2)[i] - 2*W[0]*im(W)[i]) for i in range(3))
vv = im(V)
res['square probe'] = Z(dot(cross(im(W2),vv),cross(im(W2),vv)) - 4*W[0]**2*dot(cross(im(W),vv),cross(im(W),vv)))
# (29): phi(conj(D) E)^2 - phi(D E)^2 = 4 phi(D) phi(E) (Im D . Im E)
res['(29) dot probe'] = Z(qmul(conj(Dq),E)[0]**2 - qmul(Dq,E)[0]**2 - 4*Dq[0]*E[0]*dot(im(Dq),im(E)))

# (32): polarization. q(a,b) = |a x b|^2 ; S(a,c;b,d) = sum_{s,t=+-1} s t q(a+s c, b+t d)
va, vb, vc, vd = vec('p'), vec('q'), vec('r'), vec('s')
def q(u, v): return dot(cross(u,v), cross(u,v))
def S(a_, c_, b_, d_): return sum(s*t*q(a_+s*c_, b_+t*d_) for s in (1,-1) for t in (1,-1))
pair = dot(cross(va,vb), cross(vc,vd))
res['(32a) S = 8[(axb).(cxd)-(axd).(bxc)]'] = Z(S(va,vc,vb,vd) - 8*(pair - dot(cross(va,vd),cross(vb,vc))))
res['(32b) S(a,c;b,d)-S(a,d;b,c) = 24 (axb).(cxd)'] = Z(S(va,vc,vb,vd) - S(va,vd,vb,vc) - 24*pair)
# is 24 the only constant?  coefficient check: ratio at a generic integer point
pt = dict(zip(list(va)+list(vb)+list(vc)+list(vd), [1,2,3, -2,5,1, 4,-1,2, 3,3,-7]))
res['(32b) ratio at an integer point'] = sp.Rational((S(va,vc,vb,vd) - S(va,vd,vb,vc)).subs(pt), pair.subs(pt))

# sec 8.1: D_v = (a1 x a2, a2 x a3, a3 x a1) has det = det(a1,a2,a3)^2
a1, a2, a3 = vec('x'), vec('y'), vec('z')
Dm = sp.Matrix.hstack(cross(a1,a2), cross(a2,a3), cross(a3,a1))
res['det D_v = det(a1,a2,a3)^2'] = Z(Dm.det() - sp.Matrix.hstack(a1,a2,a3).det()**2)
# rotation commutes with cross product is standard; mixed Gram entries are (a_i x a_j).(R a'_k x R a'_l).

# sec 8.1 even average: sum over the four sign choices of q(a+s b, c+t d) = 4[q(a,c)+q(b,c)+q(a,d)+q(b,d)]
res['even average'] = Z(sum(q(va+s*vb, vc+t*vd) for s in (1,-1) for t in (1,-1)) - 4*(q(va,vc)+q(vb,vc)+q(va,vd)+q(vb,vd)))

for k, v in res.items(): print(f'{k:48s} {v}')
