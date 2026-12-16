"""Finite checks of R24 cyclic sewing and cost algebra, not proof verification."""
import itertools
import math
import numpy as np


def check_seam():
    # Three-state positive symmetric transfer. Raw seam ratio exactly joins two circles.
    T = np.array([[2., .3, .2],[.3, 1.2, .4],[.2,.4,1.1]])
    u,m = 4,2
    M = np.trace(np.linalg.matrix_power(T,u))
    moment = np.trace(np.linalg.matrix_power(T,m*u))/M**m
    pairs = np.array(list(itertools.product(range(3), repeat=u*m))).reshape((-1,m,u))
    weight = np.ones(len(pairs))
    for j in range(u):
        weight *= np.prod(T[pairs[:,:,j],pairs[:,:,(j+1)%u]], axis=1)
    weight /= M**m
    old = T[pairs[:,:,-1], pairs[:,:,0]]
    new = T[pairs[:,:,-1], np.roll(pairs[:,:,0],-1,axis=1)]
    W = np.prod(new/old,axis=1)
    assert np.isclose(weight.sum(),1.)
    assert np.isclose(weight @ W,moment)
    assert np.isclose((weight*W/moment).sum(),1.)
    D2=math.log(weight @ (W/moment)**2)
    A=weight @ np.sqrt(W/moment)
    assert D2>=-2*math.log(A)-1e-14
    print("Cyclic spectral moment",round(moment,10),"affinity",round(A,10))


def greedy_independent(vertices, neighbours):
    chosen = set()
    todo = set(vertices)
    while todo:
        v = min(todo)
        chosen.add(v)
        todo.discard(v)
        todo.difference_update(neighbours(v))
    return chosen


def check_gauge_geometry():
    for m in (2,3,5,8):
        I=greedy_independent(range(m), lambda i:{(i-1)%m,(i+1)%m})
        assert len(I)>=m/3 and all((i-1)%m not in I for i in I)
        for n in (4,5):
            def nb(v):
                return {tuple((v[j]+(sign if j==i else 0))%n for j in range(3))
                    for i in range(3) for sign in (-1,1)}
            V=greedy_independent(itertools.product(range(n),repeat=3),nb)
            assert len(V)>=n**3/7
            J = {(i,v) for i in I for v in V}
            faces = []
            for i,v in J:
                w = ((v[0]+1)%n,v[1],v[2])
                # Candidate gauge labels appearing in a new face's temporal and spatial factors.
                # The temporal edges still transform with the *old* preceding replica endpoint.
                support = {(i,v),(i,w),((i-1)%m,v),((i-1)%m,w)}
                assert support & J == {(i,v)}
                faces.append((i,v))
            assert len(set(faces))==len(faces)>=m*n**3/21
    print("Replica/spatial independent-set supports verified at even and odd periods")


def check_majority():
    # Haar S^3 cap exact formula; bound q with example constant 1 for D19 rate.
    beta = 10.0**6
    delta = beta**(-0.5)
    theta = math.acos(1-delta)
    p = (theta-math.sin(theta)*math.cos(theta))/math.pi
    assert p<beta**(-.75)
    logq=15/8*math.log(beta)-math.sqrt(beta)
    J=100
    logP0=J*math.log(2)+J/2*math.log(p)
    logP1=J*math.log(2)+J/2*logq
    logA=np.logaddexp(logP0/2,logP1/2)
    assert -2*logA>0.1*J*math.log(beta)
    print("Gauge-mismatch majority control: -2 log A lower/J",round(-2*logA/J,8))


if __name__=="__main__":
    check_seam()
    check_gauge_geometry()
    check_majority()
