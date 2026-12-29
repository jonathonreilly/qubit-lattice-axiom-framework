"""ST277. NumPy checks on finite half kernels and exact rational controls.
These matrices do not sample a Wilson trajectory.
"""
from fractions import Fraction as F
import numpy as np

def test_half(K, j, a, repeats):
    P = np.array([[.5,.5,0,0],[.5,.5,0,0],[0,0,.5,.5],[0,0,.5,.5]])
    K = K / np.linalg.norm(K,2)
    R, Q = P@K@K.T@P, K.T@P@K
    assert np.linalg.norm(P@K@K.T - R) < 1e-12
    E, sigma, Wt = np.linalg.svd(P@K, full_matrices=False)
    E, x, W = E[:,:2], sigma[:2]**2, Wt.T[:,:2]
    assert sigma[2] < 1e-12 and x[1] > .1
    def power(A, n):
        return np.linalg.matrix_power(A,int(n))
    r = int(a-.5)
    A = power(R,r)@K
    L = power(R,j-r-1)@K
    Z = np.trace(power(R,j))
    f = np.sqrt(np.diag(power(R,j)))
    g = np.sqrt(np.diag(power(Q,j)))
    px, p = f*f/Z, g*g/Z
    joint = A*L/Z
    assert np.max(np.abs(joint.sum(0)-p)) < 1e-12
    assert np.max(np.abs(joint.sum(1)-px)) < 1e-12
    H = W*x**(j/2)/g[:,None]
    Y = E*x**(j/2)/f[:,None]
    mixed = (joint*((Y*x**(-a))@H.T)).sum()
    assert abs(mixed-(A*L**2/np.outer(f,g)).sum()/Z)<1e-11
    assert mixed>=1-1e-11
    plain = (joint*(Y@H.T)).sum()
    forward = (x**(j+a/2)).sum()/Z
    assert plain >= 2*forward**2-1-1e-11
    # Conjugate all operators on the two probabilities to counting measure.
    M = joint/np.sqrt(np.outer(px,p))
    U = power(M.T@M,repeats)
    C = power(Q,j//2)**2/np.outer(g,g)
    Cp = U@C@U
    assert np.linalg.norm(Cp@np.sqrt(p)-np.sqrt(p))<1e-11
    D = repeats*a
    s = int(j/4-2*D)
    rho = 2/(1+8*D/j)
    B = power(Q,s)
    HV = W*x**(j/4)/np.sqrt(Z)
    diag = np.diag(W.T@U@W)
    lower = ((B@U@HV)**2).sum()
    assert (x**(j-2*D)*diag).sum() >= Z-1e-10
    assert lower >= 1-1e-10
    test = np.trace(B@B@Cp)
    mass2 = ((B@np.sqrt(p))**2).sum()
    assert test >= Z*lower**2/mass2-1e-10
    assert (np.maximum(np.linalg.eigvalsh(Cp),0)**rho).sum() >= Z-1e-10
    # An unconditional global redraw defeats (1).
    reset = np.sqrt(np.outer(p,p))
    assert np.linalg.norm(reset@C@reset-reset)<1e-11
    assert Z>1+1e-8

# The two pairs of rows are exchanged by a permutation on the display.
K = np.array([[15.,13.,1.,.2,.8],[13.,15.,.2,1.,.8],
              [1.,.2,14.,12.,.6],[.2,1.,12.,14.,.6]])
for j in (8,16,24):
    for lag2 in range(1,j//4+1,2):
        for repeats in range(1,j//(4*lag2)+1):
            test_half(K,j,lag2/2,repeats)

# j=8, lag one half-step, t=v^2, N=t^(-8).
# At exponent 2 > 4/3 the residual tends to zero despite unit heat excess.
for b in (3,5,10):
    v = F(1,b)
    t = v*v
    N = b**16
    c = 2*t**4/(1+t**8)
    m = (v+v**15)/(1+t**8)
    nu = c*m**4
    assert N*t**8 == 1
    assert N**3*nu**4 >= 1
    assert N*nu**2 <= 5*v**8 < F(1,100)
    # One sign with no re-lift would have eigenvalue c instead of nu.
    assert 0 < nu < c

# Rational margins for even massless control. Bound cosh by 12 terms
# and a geometric tail, using 3.14 < pi < 22/7.
def cosh_bounds(x):
    val = term = F(1)
    for n in range(1,13):
        term *= x*x/(2*n*(2*n-1))
        val += term
    ratio = x*x/(26*25)
    return val, val+term*ratio/(1-ratio)
den = cosh_bounds(F(11,7))[1]
num = cosh_bounds(F(314,100)*3/8)[0]
assert num/den > F(69,100) and 1/den > F(38,100)
assert 21*(F(38,100)*F(69,100)**4)**2>F(1,9)
print("ST277 mixed kernels, independent lifts, trace dual, reset, weak signs and even modes passed")
