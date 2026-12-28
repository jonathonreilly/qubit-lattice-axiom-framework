"""LF236. Deterministic tests with Python 3 and NumPy."""
from itertools import combinations, product
from math import prod
import numpy as np


def same(a, b):
    np.testing.assert_allclose(a, b, atol=3e-11, rtol=3e-11)


def partition(lengths, goal):
    r = 1
    while prod(min(r, d) for d in lengths) < goal:
        r += 1
    assert r <= goal
    pieces = []
    for d in lengths:
        count = max(1,d//r)
        p = [r]*(count-1) + [d-r*(count-1)]
        assert sum(p)==d and min(p)>=min(d,r) and max(p)<=2*r
        pieces.append(p)
    assert goal <= prod(map(min,pieces)) <= prod(map(max,pieces)) <= 256*goal


def compressed(periodic):
    # A finite rank update per block with both internal and crossing rows.
    k, beta, degree = 17, 7, 5
    j = np.zeros((3*k, 2*k-1+int(periodic)))
    h = np.cos(np.arange(3*k)*.41)
    diagonal = np.zeros(3*k)
    addition = np.zeros((3*k,3*k))
    for i in range(k):
        b = slice(3*i,3*i+3)
        j[b, i] = [1,2,0]
        if i+1<k or periodic:
            j[3*i,k+i]=1
            j[3*((i+1)%k),k+i]=-1
        u, t = (j[:,i]@h)**2/3, h[b]@h[b]/3
        alpha = beta/(1+beta*t)
        addition[b,b] = alpha*(t*np.eye(3)-np.outer(h[b],h[b])/3)
        diagonal[b] = alpha*u/72
    mat = j@j.T + addition
    same(mat@h,j@(j.T@h))
    assert np.min(np.linalg.eigvalsh(mat-np.diag(diagonal)))>=-1.e-12
    # Dominated propagation includes short cyclic distances across the seam.
    def ind(radius):
        return [x for x in range(3*k)
                if min(x//3,k-x//3 if periodic else k)<=radius]
    def act(radius):
        keep = ind(radius)
        m = mat[np.ix_(keep,keep)]
        return (np.linalg.matrix_power(m,degree)@h[keep])[0]
    direct = (np.linalg.matrix_power(mat,degree)@h)[0]
    same(act(degree),direct)
    assert abs(act(degree-1)-direct)>.01
    # Deleting a row crossing the artificial boundary changes its diagonal.
    keep = ind(degree)
    reduced = mat[np.ix_(keep,keep)]
    badrow = j[keep,k+degree]
    assert np.linalg.norm(badrow)==1
    assert not np.allclose(reduced,reduced-np.outer(badrow,badrow))


def mul(a,b):
    r, s = a[0], b[0]
    x, y = a[1:], b[1:]
    return np.r_[r*s-x@y, r*y+s*x+np.cross(x,y)]


def traces():
    # At a flat word a field variation of each geodesic link is
    # cos(t)y - sin(t)<z,y> for unit velocity z in direction 1.
    # The total variation has only frequencies 0 and 2 in t. Its second
    # derivative is exactly twice the difference of the two readings.
    grid = np.array(list(product(range(4),repeat=4)))*np.pi/2
    e = np.exp(1j*grid)
    tr = np.zeros(len(grid))
    I = np.eye(4)
    for i,j in combinations(range(4),2):
        letters = [(i,+1,None),(j,+1,i),(i,-1,j),(j,-1,None)]
        for c in range(4):
            word = letters[c:]+letters[:c]
            derivatives = []
            for turned in (False,True):
                a = np.zeros((len(grid),12,4),complex)
                for b,(direction,sign,shift) in enumerate(word):
                    for mu in (1,2,3):
                        value = I[0]
                        for w,(axis,sgn,_) in enumerate(word):
                            if b==w:
                                link = (-I[0]*int(mu==3)
                                        if turned and axis==0 else sgn*I[mu])
                            else:
                                link = sgn*I[3] if turned and axis==0 else I[0]
                            value = mul(value,link)
                        phase = 1 if shift is None else e[:,shift,None]
                        a[:,3*direction+mu-1,:] += phase*value/2
                derivatives.append(a)
            T, moved = derivatives
            tr += np.real(np.sum(T.conj()*2*(moved-T),axis=(1,2)))
    u = np.abs(1-e)**2
    d = u.sum(axis=1)
    same(tr,-4*(d+2*u[:,0]))
    assert not np.allclose(tr,-4*d)
    # Degree-60 residual on [1,128], including the zero mode separately.
    x = (2*d-129)/127
    tn = np.polynomial.chebyshev.chebval(x,[0.]*60+[1.])
    residual = tn/tn[0]
    p = np.zeros_like(d)
    p[d>0] = (1-residual[d>0])/d[d>0]
    same(np.mean(tr*p),-6*np.mean(1-residual))
    assert np.mean(tr*p)<-5.9


if __name__ == '__main__':
    for lengths in ((6,5,7,100000),(21,75,220,3000),(100,)*4):
        for goal in (101,1003,10017,500005):
            partition(lengths,goal)
    for torus in (False,True):
        compressed(torus)
    traces()
    print("LF236 unequal blocks, compression, boundary control and four-corner trace passed")
