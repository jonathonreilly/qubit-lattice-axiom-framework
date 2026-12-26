"""CL193 finite checks. Python 3 and NumPy. No Wilson sampling or continuum fit."""
import itertools
import math
import numpy as np

def near(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, rtol=tol, atol=tol)

def unit(x):
    return np.array(x, dtype=float) / np.linalg.norm(x)

def fund(q):
    a, b, c, d = q
    return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]])

axes = [fund(e) for e in np.eye(4)[1:]]
def adj(U):
    return np.array([[np.trace(A.conj().T @ U @ B @ U.conj().T).real / 2
                      for B in axes] for A in axes])

def test_pair():
    # Matrices constructed by color conjugation, checked via the quaternion areas.
    pairs = [(unit(x), unit(y)) for x, y in [
        ([2, 3, 1, 4], [5, 1, 3, 2]), ([0, 1, 0, 0], [0, 0, 1, 0]),
        ([1, 1, 0, 0], [1, 3, 0, 0]), ([1, 1, 0, 0], [1, 20, 0, 1])]]
    for a, b in pairs:
        x, y = a[1:], b[1:]
        M = np.zeros((3, 3))
        for q in (a, b):
            A = np.eye(2) - fund(q)
            near(A.conj().T @ A, 2*(1-q[0])*np.eye(2))
            D = np.eye(3) - adj(fund(q))
            near(np.linalg.eigvalsh(D.T @ D)[0], 0)
            M += D.T @ D
        bottom = np.linalg.eigvalsh(M)[0]
        area2 = np.linalg.norm(np.cross(x, y))**2
        near(np.linalg.det(M), 64*area2*(x@x+y@y))
        assert bottom + 1e-12 >= 4*area2/(x@x+y@y)
        if area2 == 0:
            near(bottom, 0)
        else:
            assert bottom > 0
    # Checking only the larger vector's distance to the smaller line can fail.
    a, b = unit([100, 1, 0, 0]), unit([0, 0, 1, 0])
    M = sum((np.eye(3)-adj(fund(q))).T @ (np.eye(3)-adj(fund(q))) for q in (a, b))
    assert np.linalg.eigvalsh(M)[0] < 0.001
    assert np.linalg.norm(b[1:]) == 1

def test_tilt():
    # Polar Haar normalizer vs integration in the two orthogonal disks.
    t, weights = np.polynomial.legendre.leggauss(112)
    angle = np.pi*(t+1)/2
    for k in (0., 0.1, 2., 19., 88.):
        norm = weights @ (np.sin(angle)**2 * np.exp(k*(np.cos(angle)-1)))
        assert norm >= 8*math.exp(-0.5)/(3*math.pi**3)*(1+k)**(-1.5)
        for p in (0., 0.2, 0.75, 1.):
            def mass(r):
                u = (t+1)*r*r/2
                return (r*r/2)*math.exp(-k) * (weights @
                    (np.i0(k*p*np.sqrt(u))*np.i0(k*np.sqrt((1-p*p)*(1-u)))))
            near(mass(1), norm)
            r = 1/(40*math.sqrt(1+k))
            assert 0 < mass(r)/norm <= 64*(1+k)*r*r
            if k == 0:
                near(mass(r)/norm, r*r)
    # Haar anti-concentration cannot be used without the tilt factor.
    p = 0.
    assert mass(r)/norm > 10*r*r

def test_boxes():
    for d in [3, 4]:
        for n, b in [(11, 10), (21, 10), (29, 10), (43, 13)]:
            intervals = list(range(0, n-b+1, b))
            spans = list(zip(intervals, intervals[1:]+[n]))
            assert sum(y-x for x, y in spans) == n
            assert all(b <= y-x < 2*b for x, y in spans)
            center1 = [x+j+2 for x, y in spans for j in range(0, y-x-4, 5)]
            centers = itertools.product(*([center1]*d))
            free = set()
            roots = list(centers)
            assert len(roots) >= (n/10)**d
            for z in roots:
                for sign in (-1, 1):
                    edge = (z[0]+sign, z[1]+min(0, sign), *z[2:])
                    assert edge not in free
                    free.add(edge)
            # Parallel direction-2 edges in a common face differ by one transverse step.
            for e in free:
                for j in [0, *range(2, d)]:
                    e2 = list(e)
                    e2[j] = (e2[j]+1) % n
                    assert tuple(e2) not in free

def test_graph():
    # One 5 by 5 tile face. All unmarked links are identity. Two distinct flux axes.
    verts = list(itertools.product(range(5), repeat=2))
    edges = [(i,j) for i,u in enumerate(verts) for j,v in enumerate(verts)
             if j > i and sum(abs(a-b) for a,b in zip(u,v)) == 1]
    special = {((3,2),(3,3)): fund(unit([1,1,0,0])),
               ((1,1),(1,2)): fund(unit([1,0,1,0]))}
    links = [special.get((verts[i],verts[j]),np.eye(2)) for i,j in edges]
    g = [fund(unit([3,i%5,1,i//5])) for i in range(len(verts))]
    for dim, rep in [(2, lambda u:u), (3, adj)]:
        def lap(mats):
            A = np.zeros((len(edges)*dim,len(verts)*dim),dtype=complex)
            for k, ((i,j), U) in enumerate(zip(edges,mats)):
                A[dim*k:dim*(k+1),dim*i:dim*(i+1)] = np.eye(dim)
                A[dim*k:dim*(k+1),dim*j:dim*(j+1)] = -rep(U)
            return A.conj().T @ A
        L = lap(links)
        vals = np.linalg.eigvalsh(L)
        assert vals[0] > 0
        near(vals,np.linalg.eigvalsh(lap([g[i] @ U @ g[j].conj().T
                      for (i,j), U in zip(edges,links)])))
        anchor = np.zeros_like(L)
        anchor[12*dim:13*dim,12*dim:13*dim] = np.eye(dim)
        assert np.linalg.eigvalsh(4*L-0.5*anchor)[0] >= -1e-12
        # Continuous time walk path expansion after adding holding probability at edges.
        t = 0.47
        P = np.eye(len(L)) - L/4
        path = np.eye(len(L))
        value = path.trace()
        for n in range(1, 31):
            path = path @ P * (4*t/n)
            value += path.trace()
        near(value*math.exp(-4*t), np.exp(-t*vals).sum())
        assert np.exp(-t*(vals-vals[0])).max() == 1
        near(np.exp(-t*(vals-0.7)).sum(),math.exp(0.7*t)*np.exp(-t*vals).sum())
        if dim == 3:
            one_axis = [U if abs(U[0,1]) < 0.1 else np.eye(2) for U in links]
            near(np.linalg.eigvalsh(lap(one_axis))[0],0)

def test_projection():
    # Equal rare-event probability. Only the first model has small conditional sup.
    p = 1/128
    weights = np.array([1-p,p])
    for prob, expected in [(np.array([p,p]),p),(np.array([0.,1.]),1.)]:
        near(weights@prob,p)
        ratio2 = weights@(prob**2)/(weights@prob)
        near(ratio2,expected)
        assert ratio2 <= prob.max()+1e-14
    assert ratio2 > 100*p
    # Fair sign product, fixed physical time two.
    m = 31
    v = np.array([1.,-1.])
    for energy in (1., 1/m):
        K = (np.ones((2,2))+math.exp(-energy/m)*np.outer(v,v))/2
        near(v@np.linalg.matrix_power(K,2*m)@v/2, math.exp(-2*energy))

if __name__ == "__main__":
    for check in (test_pair, test_tilt, test_boxes, test_graph, test_projection):
        check()
    print("CL193 finite tilt, tile, flux, path, projection and adverse controls passed.")
