"""WF193 finite controls. Uses only deterministic algebra, Python 3 and NumPy."""
import itertools
import math
import numpy as np

def near(x, y, tol=2e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)

def mul(a, b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:], a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]

def inv(a):
    return a*np.array([1.,-1.,-1.,-1.])

def rot(v, angle):
    return np.r_[math.cos(angle),math.sin(angle)*v/np.linalg.norm(v)]

def adj(a):
    return np.stack([mul(mul(a,e),inv(a))[1:] for e in np.eye(4)[1:]], axis=1)

def loop(U, i):
    result = np.array([1.,0.,0.,0.])
    for n in range(4):
        result = mul(result,U[(i+n)%4])
    return result

def flow(U, t):
    # Four independently variable positively oriented links in one plaquette.
    new = []
    for i,u in enumerate(U):
        h = loop(U,i)
        a = math.acos(h[0])
        b = 2*math.atan(math.exp(-4*t)*math.tan(a/2))
        new.append(mul(rot(h[1:],(b-a)/4),u))
    return np.array(new)

def force(U):
    force = []
    for i,u in enumerate(U):
        z = inv(mul(mul(U[(i+1)%4],U[(i+2)%4]),U[(i+3)%4]))
        force.append(z-(z@u)*u)
    return np.array(force)

def test_flow():
    U = np.array([rot(np.array(v),t) for v,t in [([1,2,0],0.4),([2,0,3],0.26),
                      ([0,1,3],0.5),([1,0,0],0.15)]])
    t = 0.13
    V = flow(U,t)
    h = 2e-6
    near((flow(U,t+h)-flow(U,t-h))/(2*h),force(V),1e-8)
    near(flow(V,-t),U)
    J = np.zeros((12,12))
    for i,e in enumerate(itertools.product(range(4),np.eye(3))):
        k,v=e
        plus,minus = U.copy(),U.copy()
        plus[k] = mul(rot(v,h),U[k])
        minus[k] = mul(rot(v,-h),U[k])
        derivative = (flow(plus,t)-flow(minus,t))/(2*h)
        J[:,i] = np.concatenate([mul(d,inv(u))[1:] for d,u in zip(derivative,V)])
    sign,logdet = np.linalg.slogdet(J)
    assert sign == 1
    u,w = np.polynomial.legendre.leggauss(12)
    integral = sum(wi*loop(flow(U,t*(ui+1)/2),0)[0] for ui,wi in zip(u,w))*t/2
    near(logdet,-12*integral,2e-8)
    assert abs(logdet+3*integral) > 0.1
    assert math.exp(-logdet) > 1 > math.exp(logdet)

def test_tree():
    for d in (3,4):
        K=3
        verts = list(itertools.product(range(K),repeat=d))
        unit = np.array([1.,0.,0.,0.])
        frames = {v:rot(np.array([1.,v[0],v[-1]]),sum(v)/3) for v in verts}
        color = np.array([1.,0.,0.])
        sec = {v:adj(inv(frames[v]))@color for v in verts}
        paths = {(0,)*d:unit}
        edges = []
        for v in verts:
            for j,x in enumerate(v):
                if x == K-1:
                    continue
                w = tuple(y+(i==j) for i,y in enumerate(v))
                tree = j == max(i for i,y in enumerate(w) if y)
                g = unit if tree else rot(np.array([1.,0.,0.]),0.77)
                U = mul(mul(inv(frames[v]),g),frames[w])
                near(sec[v],adj(U)@sec[w])
                if tree:
                    paths[w] = mul(paths[v],U)
                else:
                    edges.append((v,w,U))
        assert len(paths)==K**d
        assert len(edges)==d*(K-1)*K**(d-1)-K**d+1
        for v,w,U in edges:
            hol = mul(mul(paths[v],U),inv(paths[w]))
            near(adj(hol)@color,color)
            assert np.linalg.norm(hol-unit)>0.4
        # A common axis matters. A different per-loop vector gives a false pass.
        A = np.eye(3)-adj(hol)
        B = np.eye(3)-adj(rot(np.array([0.,1.,0.]),0.7))
        assert np.linalg.matrix_rank(A,tol=1e-10)==2
        assert np.linalg.matrix_rank(B,tol=1e-10)==2
        assert np.linalg.eigvalsh(A.T@A+B.T@B)[0]>0.5

def test_dimensions():
    # Geometric tangent ranks and the per-site balance with all faces counted.
    v = np.array([0.,1.,0.])
    e = np.eye(4)[1:]
    u = rot(np.array([1.,2.,3.]),0.3)
    assert np.linalg.matrix_rank([mul(z,u) for z in e])==3
    assert np.linalg.matrix_rank([np.cross(z[1:],v) for z in e])==2
    for d, q, limit in [(3,2,2/45),(3,3,1/15),(4,2,1/36),(4,3,1/24)]:
        cost = 12*math.comb(d,2)
        budget = 2*q*(d-1)/(d+2)
        near(budget/cost,limit)
        assert cost*(limit+1e-5)>budget>cost*(limit-1e-5)

if __name__=="__main__":
    test_flow()
    test_tree()
    test_dimensions()
    print("WF193 finite flow Jacobian, tree, axis and duration controls passed.")
