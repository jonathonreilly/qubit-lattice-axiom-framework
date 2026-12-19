"""Small path, chart and Gaussian checks for DT/PC/CY/TH/BA96."""
from itertools import product
from math import atan2, cos, cosh, exp, log, sin, sinh
import os
import resource
import sys
import numpy as np


def guard():
    assert sys.platform == "darwin" and __debug__
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        assert os.environ[key] == "1"
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_500_000_000


def qexp(z):
    a = np.linalg.norm(z)
    return np.r_[cos(a), z*(sin(a)/a if a else 1.)]


def qlog(x):
    a = np.linalg.norm(x[1:])
    assert a > 0
    return x[1:]*atan2(a, x[0])/a


def times(x,y):
    return np.r_[x[0]*y[0]-x[1:]@y[1:],
                 x[0]*y[1:]+y[0]*x[1:]+np.cross(x[1:],y[1:])]


def inv(x):
    return x*np.array([1.,-1.,-1.,-1.])


def word(items):
    a = np.array([1.,0.,0.,0.])
    for b in items:
        a = times(a,b)
    return a


def maxabs(a):
    return float(np.max(np.abs(a)))


def geometry():
    # A square in the x,z plane. Horizontal paths on two layers, vertical joins.
    v = list(product(range(2),repeat=2))
    edges = [(0,2),(2,3),(1,3),(0,1)]
    signs = np.array([1.,1.,-1.,-1.])
    grad = np.zeros((4,4))
    for i,(x,y) in enumerate(edges):
        grad[i,x], grad[i,y] = -1., 1.
    def crossing(available):
        connected = {0}
        for _ in v:
            for i in available:
                x,y = edges[i]
                if x in connected or y in connected:
                    connected.update((x,y))
        return len(connected) == 4
    assert crossing({0,1,2,3}) and not crossing({0,2})
    errors, wrong, jac = [], [], []
    for trial in range(1,10):
        # Direct virtual links at y=0 are missing. Use y=1 as representatives.
        axis = np.arange(1.,37.).reshape(12,3)
        data = 0.23*np.sin(axis*trial/3)+0.14*np.cos(axis*0.37)
        low, up, conn = np.split(data,3)
        detour = np.array([conn[x]+up[i]-conn[y] for i,(x,y) in enumerate(edges)])
        flux = np.array([low[i]+conn[y]-up[i]-conn[x] for i,(x,y) in enumerate(edges)])
        errors.extend([maxabs(low-flux-detour), maxabs(signs@grad),
                       maxabs(signs@detour-signs@up)])
        wrong.append(maxabs(detour[0]-conn[edges[0][0]]-up[0]+conn[3]))
        # A second independent edge for each endpoint pair represents the other arm.
        pair_grad = np.vstack([grad,grad])
        parallel = np.hstack([np.eye(4),-np.eye(4)])
        errors.append(maxabs(parallel@pair_grad))
        assert maxabs(parallel@np.vstack([grad,0*grad])) > 0.5
        # Compare products in the two gauges, including the virtual root.
        rep = [qexp(a) for a in up]
        con = [qexp(a) for a in conn]
        lifted = [word([con[x],rep[i],inv(con[y])]) for i,(x,y) in enumerate(edges)]
        def loop(g):
            return word([g[0],g[1],inv(g[2]),inv(g[3])])
        observed = loop(rep)
        recovered = word([con[0],observed,inv(con[0])])
        errors.append(maxabs(loop(lifted)-recovered))
        wrong.append(maxabs(loop(lifted)-observed))
        # An exact chord with a left and a right tree word.
        z = low[0]
        left, right = word(rep[:2]), word([inv(rep[2]),inv(rep[3])])
        def change(x):
            return qlog(word([left,qexp(x),right]))
        def haar(x):
            r = np.linalg.norm(x)
            return (sin(r)/r)**2
        step = 2e-5
        matrix = np.column_stack([(change(z+step*d)-change(z-step*d))/(2*step)
                                  for d in np.eye(3)])
        value = abs(matrix[0]@np.cross(matrix[1],matrix[2]))
        jac.append(abs(value-haar(z)/haar(change(z))))
        wrong.append(abs(value-1))
    print(f"paths trials=9 max_error={max(errors):.5g} jac_error={max(jac):.5g}"
          f" min_wrong={min(wrong):.5g} failed_crossing=detected")
    assert max(errors+jac) < 1e-8 and min(wrong) > 1e-4


def logdet(a):
    # Two paths with different reductions.
    chol = np.linalg.cholesky(a)
    val = 2*sum(log(float(x.real)) for x in np.diag(chol))
    other = sum(log(float(x)) for x in np.linalg.eigvalsh(a))
    assert abs(val-other) < 1e-8
    return val


def gaussian():
    errors, losses, wrong = [], [], []
    for d, angle in product((4,7,11),(0.,0.71,2.2)):
        m = 4*d
        mask = [0,1,m-1]
        pins = [d,m-d]
        freq = [0.38/d,1.1/d,2.7/d]
        allcov = np.zeros((15,15),dtype=complex)
        residual = []
        for j,w in enumerate(freq):
            # Seam at time 2d away from the open bridge. Solve the full cyclic system.
            a = np.eye(m,dtype=complex)*2*cosh(w)
            for i in range(m):
                a[i,(i+1)%m] = -np.exp(1j*angle) if i==2*d else -1
                a[(i+1)%m,i] = a[i,(i+1)%m].conjugate()
            c = np.linalg.solve(a,np.eye(m))
            cc = c[np.ix_(mask+pins,mask+pins)]
            offsets = np.arange(j,15,3)
            allcov[np.ix_(offsets,offsets)] = cc
            r = exp(-m*w)
            formula = (1-r*r)/((1-2*r*cos(angle)+r*r)*2*sinh(w))
            errors.append(maxabs(np.diag(cc)-formula))
            beta = np.linalg.solve(cc[3:,3:],cc[3:,:3]).conj().T
            predicted = np.array([[sinh((d+t)*w),sinh((d-t)*w)]
                                  for t in (0,1,-1)])/sinh(2*d*w)
            errors.append(maxabs(beta-predicted))
            cond = cc[:3,:3]-beta@cc[3:,:3]
            v = np.array([sinh((d-t)*w)*sinh((d+t)*w)/(sinh(w)*sinh(2*d*w))
                          for t in (0,1,-1)])
            residual.append(v[0])
            errors.append(maxabs(np.diag(cond)-v))
            wrong.append(maxabs(beta[1]-beta[2]))
        # Noncommuting frequency projection in the PC test.
        proj = np.array([[1.,-1.,0.],[1.,1.,-2.]])/np.sqrt([[2.],[6.]])
        for noise in (0.,0.31):
            b = np.zeros((8,15))
            b[:2,:3] = proj/np.sqrt(d)
            b[2:,9:] = np.eye(6)
            joint = b@allcov@b.T
            joint[:2,:2] += np.eye(2)*noise
            direct = (logdet(joint[:2,:2])+logdet(joint[2:,2:])-logdet(joint))/2
            cmp = proj@np.diag(residual)@proj.T/d+noise*np.eye(2)
            regression = (logdet(joint[:2,:2])-logdet(cmp))/2
            errors.append(abs(direct-regression))
            full = (logdet(allcov[:3,:3])-sum(map(log,residual)))/2
            losses.append(full-direct)
    print(f"bridges twisted_and_clean=27 max_error={max(errors):.5g}"
          f" min_loss={min(losses):.5g} min_wrong={min(wrong):.5g}")
    assert max(errors) < 1e-8 and min(losses) > 0 and min(wrong) > 1e-4


if __name__ == "__main__":
    guard()
    print("numpy",np.__version__)
    geometry()
    guard()
    gaussian()
    guard()
    print("checks passed")
    print("peak_bytes",resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
          "nice",os.getpriority(os.PRIO_PROCESS,0),file=sys.stderr)
