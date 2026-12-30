"""Finite stress tests of corners285.md. Purely Gaussian controls, no Wilson data."""
from itertools import product
import numpy as np

def power(A, exponent):
    h, U = np.linalg.eigh(A)
    return (U * h**exponent) @ U.T

def close(A, B):
    np.testing.assert_allclose(A, B, atol=2e-11, rtol=2e-11)

# Each permutation acts on the four components. The rank-dependent terms
# generate strongly nonuniform jumps. The all-ones term breaks commutation.
I = np.eye(4)
corners = {}
for bits in product((0, 1), repeat=4):
    j = sum(bits)
    corners[bits] = 2*I + np.ones((4,4)) + 3*np.diag(bits) + (0, 1, 5, 80, 84)[j]*I

def vertex(p, t):
    x = np.sin(np.array(p)/2)**2
    return sum(corners[b+(t,)]*np.prod(np.where(b, x, 1-x))
               for b in product((0, 1), repeat=3))

def ratio(A, B):
    V = power(A, -0.5)
    y, U = np.linalg.eigh(V @ B @ V)
    w = V @ U[:,-1] / np.sqrt(y[-1])
    return y[-1], w

def spectrum(B, S):
    W = power(S, -0.5)
    h, U = np.linalg.eigh(W @ B @ W)
    assert min(h)>0 and max(h)<1+1e-12
    r = (1-np.sqrt(h))/(1+np.sqrt(h))
    V = W @ U
    return [ (V * (r**k/np.sqrt(h))) @ V.T for k in range(5) ]

def quadrature(B, S):
    p = 2*np.pi*np.arange(512)/512
    P = B + (S-B)*np.sin(p[:,None,None]/2)**2
    inv = np.linalg.inv(P)
    return [np.mean(np.cos(k*p)[:,None,None]*inv, axis=0) for k in range(5)]

def temporal():
    B = vertex([.5,.31,2.04], 0)
    S = vertex([.5,.31,2.04], 1)
    assert np.linalg.norm(B@S-S@B) > .01
    K = quadrature(B, S)
    close(K, spectrum(B,S))
    close(K[4], K[1] @ np.linalg.solve(K[0], K[3]))
    # Degenerate hopping, including a zero transfer eigenvalue.
    T = B + np.diag([0.,2.,0.,1.])
    close(quadrature(B,T), spectrum(B,T))
    close(spectrum(B,B), [np.linalg.inv(B)]+[np.zeros_like(B)]*4)
    # Reversing the roles of S, B changes the sign at odd lags.
    close(quadrature(S,B)[1], -K[1])
    assert np.linalg.norm(K[1]-quadrature(S,B)[1]) > 1.e-3
    # Missing the inverse square root fails already at the plane.
    assert np.linalg.norm(K[0]-np.linalg.inv(S)) > 1.e-3

def witness():
    levels = [[] for _ in range(4)]
    for b, A in corners.items():
        for i in range(4):
            if b[i]:
                continue
            B = corners[b[:i]+(1,)+b[i+1:]]
            assert min(np.linalg.eigvalsh(B-A))>=0
            levels[sum(b)].append(ratio(A,B)[0])
    J = [max(l) for l in levels]
    for k, l in enumerate(levels):
        close(l, np.full(len(l), J[k]))
    j = int(np.argmax(J))
    b = (1,)*j+(0,)*(3-j)
    S0 = corners[b+(1,)]
    y,w = ratio(corners[b+(0,)],S0)
    close(y, max(J))
    v = S0@w
    close(v@w, 1)
    # Integrate on a finite torus. The lower bound uses an independent
    # time-frequency quadrature for the variance at sampled frequencies.
    m, n = 2, 4
    p0 = np.array(b)*np.pi
    den, num, norm, floor = 0.,0.,0.,0.
    for r in product(range(9),repeat=3):
        p = 2*np.pi*np.array(r)/9
        B, S = vertex(p,0), vertex(p,1)
        z = np.prod(np.cos((p-p0)/2)**2)
        D = np.prod(abs(np.sum(np.exp(1j*(p-p0)[:,None]*np.arange(n)),axis=1))**2/n)
        norm += D / 9**3
        va = v @ quadrature(B,S)[0] @ v
        lower = 1/np.sqrt((w@S@w)*(w@B@w))
        assert va >= lower-1.e-11
        s = v@np.linalg.solve(S,v)
        assert z*s<=1+1.e-11
        a = z*z*D/9**3
        den += a*va
        num += a*m*s
        floor += a*lower
    close(norm,1)
    assert m/np.sqrt(max(J))-1.e-11 <= num/den <= m/floor+1.e-11

def projection():
    # Use a finite periodic time fiber. The metric comparison is independent
    # of the time boundary, and does not assume the projection is scalar.
    p, u = np.array([1.,2.,.3]), np.array([.05,-.1,.16])
    def metric(q):
        B,S = vertex(q,0),vertex(q,1)
        x = np.sin(np.pi*np.arange(8)/8)**2
        return np.linalg.inv(B+(S-B)*x[:,None,None])
    A,B = metric(p),metric(p+u)
    f = np.arange(1,33).reshape(8,4) % 7
    def image(M):
        return np.linalg.solve(M.sum(axis=0),np.einsum('kij,kj->i',M,f))
    def norm(A,f):
        return np.sqrt(np.einsum('ki,kij,kj->',f,A,f))
    a,b = image(A),image(B)
    D = max(max(ratio(x,y)[0],ratio(y,x)[0]) for x,y in zip(A,B))
    assert 0 < norm(A,np.broadcast_to(a-b,f.shape)) <= D*(D-1)*norm(A,f)
    close(np.einsum('kij,kj->i',A,f-a),np.zeros(4))

if __name__ == '__main__':
    temporal()
    witness()
    projection()
    print('Temporal Fourier integral, degenerate hopping, permuted vertices, local smear and metric projection verified on finite examples.')
