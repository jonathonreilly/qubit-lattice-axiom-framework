"""Conditional score and complete-sweep controls. Python 3 with NumPy."""
import numpy as np

# The eight signed coordinate axes integrate quadratics exactly under round Haar.
q = np.vstack((np.eye(4),-np.eye(4)))
u = np.array([1.,-2.,3.,4.])/np.sqrt(30.)
f = q@u
assert abs(f.mean())<1e-15 and abs((f@f)/8-.25)<1e-15
for beta in (1.,10.,100.):
    def tilt(z):
        w = np.exp(beta*z*f)
        return (w@f)/w.sum()
    h = 1.e-5/beta
    assert abs((tilt(h)-tilt(-h))/(2*h)-beta*.25)<1.e-8
    if beta==100:
        assert (beta*.25)**2 > beta*.25

# Gaussian analogue of (2). The score term alone restores a neighboring
# slope after a coordinate update. Ignoring it gives a zero full sweep.
for a in (.01,.1,1.):
    n = 13
    I = np.eye(n)
    H = 2*np.cosh(a)*I-np.roll(I,1,0)-np.roll(I,-1,0)
    C = np.linalg.inv(H)
    v = np.ones(n)
    loss = 0.
    for i in [*range(0,n,2),*range(1,n,2)]:
        start = v@C@v
        step = v[i]**2/H[i,i]
        loss += step
        v -= v[i]*H[i]/H[i,i]
        assert abs(start-v@C@v-step)<1.e-8
    assert abs(C.sum()-v@C@v-loss)<1e-7
    assert 0 < v@v <= 4*loss
print("Conditional score, weak limit and complete-sweep controls passed")
