"""Finite controls for AG193. NumPy, no fitted estimates or sampling."""
from itertools import product
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


def values(P):
    return np.linalg.eigvalsh(P)[::-1]


def chain():
    # Binary phases, resampled tag and its nontrivial bias.
    p = 1/64
    for step, bias in product([1e-10, .003, .13, .49], [1e-10, .004, p]):
        R = np.array([[1-step, step], [step, 1-step]])
        q = np.array([[1-p,p], [1-bias,bias]])
        J = np.zeros((4,2))
        J[:2,0], J[2:,1] = np.sqrt(q)
        T = J @ R @ J.T
        close(values(T)[:2], values(R))
        M = np.diag([1.,0,1.,0])
        A = M @ T @ M
        tau = values(A)
        D = np.diag(np.sqrt(q[:,0]))
        close(tau[:2], values(D @ R @ D))
        close((np.eye(4)-M) @ np.ones(4), np.array([0,1,0,1]))
        assert np.max(np.abs(tau/tau[0]-values(T))) <= p+1e-12
        if bias == p:
            close(tau/tau[0],values(T))
        if bias == step == 1e-10:
            assert values(T)[1] - tau[1]/tau[0] > .99999*p
        for k in (1, 7, 15):
            ratio = (tau**k).sum()/(values(T)**k).sum()
            assert 1-k*p-1e-12 <= ratio <= 1+1e-12
        # Non-indicator and nonstationary band test, via direct diagonalization.
        W = np.array([1.,50.,2.,120.])
        top = J @ np.ones(2)
        a = np.max((T @ (top * W))/top)
        for lam in (.01, .5, .999):
            v, U = np.linalg.eigh(T)
            block = U[:,v>=lam]
            assert values(block.T @ (W[:,None]*block))[0] <= a/lam+1e-11
    # Marginal probability fails even with strict entry positivity.
    prob = np.array([.9999,.0001])
    T = .999*np.eye(2)+.001*np.outer(np.sqrt(prob),np.sqrt(prob))
    assert values(T)[1] > 1000*prob[1]


def energy():
    # A noncommuting SU(2) graph. Verify the weighted identity and horizontal projector.
    edges = [(0,1),(1,2),(2,3),(3,0),(0,2)]
    qs = np.array([[1.,2,3,4],[2.,1,1,1],[0.,1,0,0],
                   [3.,1,1,2],[0.,0,1,0]])
    qs /= np.linalg.norm(qs,axis=1)[:,None]
    A = np.zeros((3*len(edges),12))
    for i,((u,v),q) in enumerate(zip(edges,qs)):
        w,x,y,z=q
        C = np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
        O = np.eye(3)+2*w*C+2*C@C
        close(O.T @ O, np.eye(3))
        A[3*i:3*i+3,3*u:3*u+3] = np.eye(3)
        A[3*i:3*i+3,3*v:3*v+3] = -O
    L = A.T@A
    G = np.linalg.inv(L)
    proj = A@G@A.T
    close(proj@proj,proj)
    close((np.eye(len(A))-proj)@A, np.zeros_like(A))
    k = np.zeros(12)
    k[:3] = [1, -2, 3]
    u = G@k
    F = np.repeat(np.exp([0,.23,.41,.15]),3)
    term = sum((F[3*i]-F[3*j])**2 * u[3*i:3*i+3]
               @(-L[3*i:3*i+3,3*j:3*j+3]) @u[3*j:3*j+3] for i,j in edges)
    lhs = np.linalg.norm(A@(F*u))**2
    close(lhs,(F**2*u)@k + term)
    assert abs(lhs-(F**2*u)@k + term) > .01


def latent():
    # Positive feature order must precede spectral subtraction.
    F = np.array([[2.,3,1,.5],[.1,4,3,2],[1,2,6,1]])
    F /= np.linalg.norm(F,ord=2)
    W = np.array([0.,2.,8.,1.])
    a = np.max(((F*W)@F.T)/(F@F.T))
    y,U = np.linalg.eigh(F.T@F)
    for cut in (.001,.1,.7):
        S = U[:,y>=cut]
        assert values(S.T@(W[:,None]*S))[0] <= a/cut+1e-12
    # There is no positive pointwise control on a selected signed difference.
    v = np.array([1.,0.,-1.])
    w = np.array([1.,1.,1.])
    w -= v @ (F@F.T) @ w / (v @ (F@F.T) @ v) * v
    close(v@(F@F.T)@w,0)
    assert abs(v@((F*W)@F.T)@w) > .1


if __name__ == "__main__":
    chain()
    energy()
    latent()
    print("AG193 weighted energy, projection, deletion, rare phase and latent controls passed")
