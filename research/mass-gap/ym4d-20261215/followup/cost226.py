"""Exact checks for CM226, including a sign control. Python 3, SymPy."""
import sympy as s

def check(T, F):
    B = T.inv()*F*T
    A = F-B
    D = T*F**2 + F**2*T-2*F*T*F
    assert A.T*T == -T*A
    assert D == -A.T*T*A + T*(F*B-B*F)
    assert D != -A.T*T*A - T*(F*B-B*F)
    assert all(x >= 0 for x in D)
    assert min(D.eigenvals()) < 0
    for z in [s.eye(T.rows)[:,0], s.ones(T.rows,1), s.Matrix([1,-1]*int(T.rows/2))]:
        g = T*z
        second = 2*((T*F*z).dot(T*F*z)-g.dot(T*F**2*z))
        assert second == ((B.T-B)*g).dot((B.T-B)*g)+(B.T*g).dot(B.T*g)-(B*g).dot(B*g)

# Exact tensor law with one-site ratio 1/2 and counting measure.
k = s.Matrix([[3,1],[1,3]])/4
f = s.diag(1,-1)
check(k, f)
K = s.kronecker_product(k,k)
F = s.kronecker_product(f,s.eye(2))+s.kronecker_product(s.eye(2),f)
check(K,F)
B = K.inv()*F*K
u = s.ones(4,1)/2
w = s.Matrix([1,1,-1,-1])/2
assert K*u == u and K*w == w/2
assert w.dot(F*u) == w.dot(B*u)/2
assert w.dot((F*K-K*F)*u) == w.dot(B*u)/4 != 0
print("CM226 exact identities and adverse sign test passed")
