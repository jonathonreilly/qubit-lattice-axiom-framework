"""SE37. Two-time sensitivity, finite switch controls only."""
from itertools import product
from functools import reduce
from math import sqrt
import numpy as np
from scipy.special import ive

m,c,J = 256,.25,4
z = np.array(list(product([1.,-1.],repeat=J)))
j = np.arange(1,J+1)
h,w = 2.**(-j),2.**(-j-3)
odd = np.array([[1.,-1.],[-1.,1.]])/2
q = reduce(np.kron,[np.eye(2)+np.expm1(-e/(2*m))*odd for e in h])
def block(rho):
    b = c*m/(.75+rho*(z@w))
    return q@np.diag((ive(2,b)/ive(1,b))**4)@q
r0 = block(0.)
unit = np.ones(len(z))/sqrt(len(z))
center = np.eye(len(z))-np.outer(unit,unit)
for rho in (0.,1.,.25,.0625,.015625):
    r = block(rho)
    costs = [np.linalg.norm(np.linalg.matrix_power(r,k)-np.linalg.matrix_power(r0,k),2)
             for k in [0,1,2,8,32,128,256,2048,2**20]]
    assert max(costs) <= 2*rho*sum(w)+1.e-12
    # Variance divided by square of the visible plaquette's second moment.
    image = np.linalg.matrix_power(r,m//8)@unit
    v = np.linalg.norm(center@image)**2
    single = np.dot(unit*z[:,0],image)
    assert single**2 <= v+1.e-15 and v<=rho**2/4+1.e-15
    if rho:
        assert single<0 and 1.e-5<v/rho**2<1.e-2
    else:
        assert v<1.e-25
    print(f"strength {rho:.6f}  max power change {max(costs):.7f}  scaled variance {v:.10f}")
