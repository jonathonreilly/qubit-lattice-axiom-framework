"""AR106: exact cyclic sign and power tests, independent of any vacuum sampling."""
from fractions import Fraction as F
from itertools import product
import numpy as np

K = np.array([[5,2,1],[2,7,2],[1,2,5]],dtype=object)
H = np.array([[1,0,1],[0,2,0],[1,0,1]],dtype=object)
T = K @ H
assert (K@H==H@K).all() and (H@H==2*H).all()
J = np.array([[0,1,-2],[-1,0,3],[2,-3,0]],dtype=object)
A = K*J
def moment(U,k,t):
    return np.trace(U@np.linalg.matrix_power(K,k)@U@np.linalg.matrix_power(T,t))
for k,t in product(range(8),range(1,9)):
    assert moment(A,k,t) <= 0 < moment(abs(A),k,t)
print("64 nonpositive odd traces and 64 positive even controls")
for n in (2,8,19):
    w = [np.array([i*(i+2),3*i-1]) for i in range(n)]
    y = [np.array([(-1)**i,2-i]) for i in range(n)]
    a = sum(u@v for u,v in zip(w,y))
    b = sum((w[i]-(w[i-1] if i else 0))@sum(y[i:]) for i in range(n))
    assert a==b
for p,e in [(4,F(39,16)),(6,F(9,4))]:
    w = (F(1,p)-F(1,18))/(F(1,2)-F(1,18))
    assert 2+w==e
for r in (12,24,120):
    powers = [3*(r+l)+min(-F(39,8)*r,-F(9,4)*(r+2*l)) for l in range(r+1)]
    assert max(powers)==powers[7*r//12]==-F(r,8)
    assert 6*r-F(39,8)*r>0
assert 2*F(39,112)==F(39,8*7)
print("variation identity, L4 and L6 interpolation, dyadic power -1/8, far count")
