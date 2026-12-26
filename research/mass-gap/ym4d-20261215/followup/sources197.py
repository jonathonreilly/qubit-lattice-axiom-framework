"""Normalized insertions on all slow inputs in a finite product chain."""
import numpy as np

def trial(eps, steps=2):
    # First factor is nearly stationary. The reading changes only the second.
    slow = np.array([[1-eps, eps], [eps, 1-eps]])
    ref = np.array([[.83, .17], [.17, .83]])
    transfer = np.kron(slow, ref)
    vacuum = np.ones(4)/2
    span = np.kron(np.eye(2), (np.ones(2)/np.sqrt(2))[:, None])
    mark = np.diag([1.,-1.,1.,-1.])
    centered = (np.eye(4)-np.outer(vacuum,vacuum)) @ mark
    columns = np.linalg.matrix_power(transfer, steps) @ centered @ span
    target = .66**(2*steps)
    error = np.linalg.norm(columns.T@columns-target*np.eye(2), 2)
    assert error <= target*4*steps*eps + 1e-13
    # Projection can erase an entire unseen input if the mark is constant.
    bad = (np.eye(4)-np.outer(vacuum,vacuum))@span
    assert np.linalg.svd(bad, compute_uv=False)[-1] < 1e-12
    # Finite gapped control. The waiting ratio does not go to one.
    assert np.linalg.norm(transfer@columns[:,0]) <= .66*np.linalg.norm(columns[:,0])+1e-13
    return error


if __name__ == '__main__':
    assert trial(1e-7) < trial(1e-4)
    print('Fixed-increment, full-column and erased-direction controls passed')
