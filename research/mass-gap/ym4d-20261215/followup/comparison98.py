"""CG98 self-check. Python 3 with NumPy. No Wilson simulation."""
from itertools import product
from fractions import Fraction as Q
import numpy as np

# Asymmetric two-state cut. Enumerate both seam assignments and the
# connected score directly. Compare the integrated answer with eigenvalues.
X = np.array([1., -1.])
A = X[:, None] + X[None, :]
b = np.array([1., .9375])
beta, B = 2., 6
T = np.outer(b,b)*np.exp(beta*(np.outer(X,X)-1))
K = np.linalg.matrix_power(T,B-1)
r = np.linalg.eigvalsh(T)
p = (r[0]/r[1])**B
exact = 2*np.log1p(p)-np.log1p(p*p)

def comparison(order):
    # Compact interval Gauss-Legendre quadrature on the normal variable
    # split at zero, resolving the crossover between the two signs.
    x,w = np.polynomial.legendre.leggauss(order)
    z = np.r_[7*(x-1),7*(x+1)]
    m = np.tile(w*7,2)*np.exp(-z*z/2)/np.sqrt(2*np.pi)
    total = np.zeros(3)
    for u,du in zip(beta*(x+1)/2,beta*w/2):
        g = z*np.sqrt(u)
        S = np.outer(b,b)*np.exp((beta-u)*np.outer(X,X) +
                                  g[:,None,None]*A-(beta+u))
        V = np.zeros((5,len(z)))
        for i,j,k,l in product(range(2),repeat=4):
            a,c = A[i,j],A[k,l]
            V += np.array([1.,a,a*c,a*a,(a-c)**2])[:,None]*(
                S[:,i,j]*K[j,k]*S[:,k,l]*K[l,i])
        Z,L,J,W,D = V
        cov = J/Z-(L/Z)**2
        var = W/Z-(L/Z)**2
        assert np.min(cov)>-1e-12 and np.max(cov-var)<1e-12
        assert np.max(abs(2*(var-cov)-D/Z)) < 1e-12
        q = m*np.sqrt(Z)
        # Wrong alternatives change the power or reuse the same seam.
        total += du*np.array([q@cov/q.sum(),(m*Z)@cov/(m@Z),q@var/q.sum()])
    return total

old = comparison(64)
good,wrong,pasted = comparison(96)
assert abs(good-exact) < 1.e-9 and abs(good-old[0]) < 1.e-8
assert min(abs(wrong-exact),abs(pasted-exact))>1.e-3
print('D2 spectral %.11g, connected %.11g' % (exact,good))
print('wrong field weight %.11g, copied seam %.11g' % (wrong,pasted))

# At an edge of a square the gradient of Re(g1 g2 g3 g4) is a signed
# quaternion coordinate vector on each triple of basis inputs.
def basis(i,j):
    if not i or not j:
        return 1,i+j
    if i == j:
        return -1,0
    return (1 if j==i%3+1 else -1),6-i-j

grad = 0
for j,k,l in product(range(4), repeat=3):
    a,p = basis(j,k)
    c,q = basis(p,l)
    grad += sum((a*c*basis(i,q)[0])**2 for i in range(4) if basis(i,q)[1]==0)
# Four edges, two independent open corridors and integral of u^3.
coef = Q(4*2*grad,4*64**2)
assert coef == Q(2,64)
print('gradient second moment',grad,'and open-corridor multiplier',coef)
