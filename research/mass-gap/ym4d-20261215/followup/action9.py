"""Finite path enumeration for action9. The test chain is outside Wilson."""
import numpy as np
import itertools

n,m = 4,4
states = np.arange(n)
raw = np.array([10.,4.,1.,4.])
R = raw[(states[:,None]-states)%n]/raw.sum()
assert np.linalg.eigvalsh(R).min() > 0
power = lambda l: np.linalg.matrix_power(R,l)
M = np.trace(power(2*m))
paths = np.array(list(itertools.product(range(n),repeat=2*m)))
weights = R[paths,np.roll(paths,-1,axis=1)].prod(axis=1)/M
assert abs(weights.sum()-1)<1.e-12
q = power(2*m).diagonal()
assert np.allclose(np.bincount(paths[:,m],weights=weights),q/M)
marks = np.array([np.equal.outer(states,x).astype(float) for x in states])
marks = (marks[:,:,None]+marks[:,None,:])/2-1/n
# Centered symmetric edge observable and Fourier modes of spatial translations.
K = np.fft.fft(marks,axis=0,norm='ortho')
D = power(m-1)
for k in states:
    values = K[k][paths,np.roll(paths,-1,axis=1)]
    A = R*K[k]
    pred = (D@A@power(m)).diagonal()/q
    for x in states:
        mask = paths[:,m]==x
        direct = weights[mask]@values[mask,0]/weights[mask].sum()
        assert abs(direct-pred[x])<1.e-12
    C = (weights*values[:,0])@values.conj()
    assert np.max(abs(C.imag)) < 1e-12
    assert C.real.min() > -1e-12
    assert np.allclose(C[m],np.trace(D@A@D@A.conj().T)/M)
    assert np.all(np.diff(C[1:].real,n=2) >= -1.e-12)
    assert (q@abs(pred)**2)/M <= 2*C[m].real+1.e-12
    assert np.max(abs(np.fft.fft(C))) <= C.real.sum()+1.e-12
    assert np.all(np.count_nonzero(abs(np.fft.ifft(np.fft.fft(A,axis=0),axis=1))>1e-10,axis=0) <= 1)
print("Fourier selection, adjacent slabs, convexity and opposite predictions passed")
# Generic nonsymmetric slab marks need not have nonnegative adjacent covariance.
diff = (states[:,None]==0).astype(float)-(states[None,:]==0).astype(float)
values = diff[paths,np.roll(paths,-1,axis=1)]
adjacent = (weights*values[:,0])@values[:,1]
assert adjacent < 0
print("Reflection-odd adjacent covariance %.7f" % adjacent)
# Two-sided Cauchy estimate on random complex insertions, also rank deficient.
rng = np.random.default_rng(917)
for _ in range(50):
    U = rng.normal(size=(9,6))
    R = U@U.T
    R /= np.linalg.eigvalsh(R).max()
    D = power(m-1)
    A = rng.normal(size=(9,9))+1j*rng.normal(size=(9,9))
    q = power(2*m).diagonal()
    numerator = (D@A@power(m)).diagonal()
    lhs = np.sum(abs(numerator)**2/q)
    rhs = 2*np.trace(D@A@D@A.conj().T).real
    assert lhs <= rhs+1.e-10
print("Rank-deficient spectral controls passed")
