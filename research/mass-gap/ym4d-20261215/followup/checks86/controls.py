"""Finite checks for BC86, HM86, UC86, MP86 and OP86. No large-volume inference."""
import itertools
import math
import os
import resource
import sys

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS"):
    if os.environ.get(key) != "1":
        raise RuntimeError(f"set {key}=1")
if not __debug__ or os.getpriority(os.PRIO_PROCESS, 0) <= 0:
    raise RuntimeError("run at positive nice with assertions enabled")

import numpy as np


def resident():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak if sys.platform == "darwin" else 1024 * peak


def relative(p, q):
    assert np.min(p) > 0 and np.min(q) > 0
    return np.sum(p * np.log(p / q))


def sphere(order):
    # x is the scalar part of a Haar unit quaternion. Two hidden signs.
    theta = math.pi * np.arange(1, order + 1) / (order + 1)
    x = np.cos(theta)
    w = 2 * np.sin(theta)**2 / (order + 1)
    g = 1 - x*x
    m = np.arange(1, 23)
    basis = np.sin(theta[:, None] * m) / np.sin(theta[:, None])
    deriv = (x[:, None]*basis - m*np.cos(theta[:, None]*m)) / g[:, None]
    lam = m*m - 1
    assert np.max(abs(basis.T @ (w[:, None]*basis) - np.eye(len(m)))) < 1e-12

    def evolve(f, t, jump=False):
        rate = (lam > 0).astype(float) if jump else lam
        cf = basis.T @ (w[:, None]*f)
        cf *= np.exp(-t*rate[:, None])
        return basis @ cf, deriv @ cf, basis @ (-lam[:, None]*cf)

    def integrate(f):
        return np.sum(w[:, None]*f)

    # h(s,x) proportional to exp((a + b*s)*x). The displayed sign is
    # conditionally flipped with probability eta given the hidden one.
    out = []
    for a, b, eta in [(0.18, 0.78, 0.15), (-0.23, 1.21, 0.06),
                      (0.27, 0.62, 0.43)]:
        slope = np.array([a+b, a-b])
        flip = np.array([[1-eta, eta], [eta, 1-eta]])
        arm = np.exp(x[:, None]*slope)
        arm /= math.sqrt(w @ arm.sum(axis=1)**2)
        obs = arm @ flip
        marginal = obs.sum(axis=1)
        p = marginal**2
        cond = obs/marginal[:, None]
        mat = (obs[:, :, None]*obs[:, None, :]).reshape(order, 4)
        force = ((arm*slope) @ flip) / obs
        center = np.sum(cond*force, axis=1)
        variance = g*np.sum(cond*(force-center[:, None])**2, axis=1)
        target = 2*w @ (p*variance**2)
        # Haar jump changes x to z. The covariance is an operator in z.
        residual = obs.T[None, :, :]/obs[:, :, None]
        residual -= (marginal[None, :]/marginal[:, None])[:, None, :]
        gram = (residual*w) @ residual.transpose(0, 2, 1)
        jump_target = 0.5*w @ (p*np.sum(gram**2 * cond[:, :, None]
                                        * cond[:, None, :], axis=(1, 2)))

        def information(t, jump):
            density = evolve(mat, t, jump)[0].reshape(order, 2, 2)
            left = density.sum(axis=2)
            right = density.sum(axis=1)
            prod = left[:, :, None]*right[:, None, :]/left.sum(axis=1)[:, None, None]
            diff = density - prod
            # Restored linear term integrates to zero. Remove it locally.
            value = density*np.log1p(diff/prod)-diff
            return w @ value.sum(axis=(1, 2))

        for jump, expected in [(False, target), (True, jump_target)]:
            quot = [information(t, jump)/t**2 for t in (0.0002, 0.0001, 0.00005)]
            extrap = (8*quot[2]-6*quot[1]+quot[0])/3
            assert expected > 0 and abs(extrap/expected-1) < 3e-7
            out.append(extrap/expected)

        # Run the single-label law directly. Radial Hessian has one
        # meridional and two equal transverse eigenvalues on the unit S^3.
        joint = obs * marginal[:, None]

        def fisher(t):
            q, dq, lq = evolve(joint, t)
            y = q.sum(axis=1, keepdims=True)
            dy = dq.sum(axis=1, keepdims=True)
            ly = lq.sum(axis=1, keepdims=True)
            z, dz = dq/q, dy/y
            speed = g[:, None]
            sq = speed*z*z
            R = lq/q
            transverse = -x[:, None]*z
            axial = R - sq - 2*transverse
            hs = axial**2 + 2*transverse**2
            error = integrate(q*(hs - R**2 + 0.5*R*sq + 2*sq))
            assert abs(error) < 1e-10
            h = ly/y - speed*dz**2 + 2*x[:, None]*dz
            v = z-dz
            hv = axial-h
            # Full first derivative of an invariant gradient adds Ricci/2.
            grad2 = hv**2 + 2*x[:, None]**2*v**2 + 2*speed*v**2
            mval = integrate(q*speed*v**2)
            slopeval = integrate(q*(-2*grad2+4*speed*v**2*h))
            label = w @ q
            info = integrate(q*np.log(q/(y*label)))
            return mval, slopeval, info

        for t in [0.002, 0.07, 0.35]:
            eps = 2e-6
            plus, minus = fisher(t+eps), fisher(t-eps)
            val, slopeval, _ = fisher(t)
            err1 = abs((plus[0]-minus[0])/(2*eps)-slopeval)
            err2 = abs((plus[2]-minus[2])/(2*eps)+val)
            assert max(err1, err2) < 2e-8
            out.extend([err1, err2])
    return np.array(out).reshape(3, 8)


def transfer():
    # Positive definite, positive entries, nonuniform eigenvector.
    worst = 0.
    wrong = 0.
    cases = 0
    for raw, d, p in itertools.product(
            [np.array([[1., .09, .13], [.09, .91, .05], [.13, .05, 1.04]]),
             np.array([[1.2, .44, .61], [.44, .84, .12], [.61, .12, 1.08]])],
            [2, 3, 5], [2, 3]):
        assert np.linalg.eigvalsh(raw)[0] > 0
        T = raw/np.linalg.eigvalsh(raw)[-1]

        def kernel(j):
            return np.linalg.matrix_power(T, j)

        def trace(j):
            return math.log(np.trace(kernel(j)))

        m, h = 2*p*d, d//2
        short = kernel(d)**2/np.trace(kernel(2*d))
        long = kernel(d)*kernel(m-d)/np.trace(kernel(m))
        if p == 2:
            b = trace(2*d)+trace(6*d)-2*trace(4*d)
            cost = math.log(np.sum(long**2/short))
            assert abs(cost-b) < 1e-12
            wrong = max(wrong, abs(math.log(np.sum(short**2/long))-b))
        # Extra anchor at index zero. Sum the long loop by enumeration.
        idx = np.indices((3,)*(2*p+1))
        joint = kernel(d-h)[idx[0], idx[1]]*kernel(h)[idx[-1], idx[0]]
        for i in range(1, 2*p):
            joint *= kernel(d)[idx[i], idx[i+1]]
        assert abs(math.log(joint.sum())-trace(m)) < 1e-12
        joint /= joint.sum()
        dh, dd = trace(h)-trace(m), trace(2*d)-trace(m)
        old = math.inf
        for t in [0., 0.07, 0.5, 1., 4.]:
            def noise(i):
                a = math.exp(-t*(1+0.1*i))
                return a*np.eye(3)+(1-a)/3

            heated = joint.copy()
            for i in range(1, 2*p+1):
                heated = np.moveaxis(np.tensordot(noise(i), heated, (1, i)), 0, i)
            obs = heated.sum(axis=0)
            anchor = heated.sum(axis=tuple(range(1, heated.ndim)))
            total = relative(heated, np.multiply.outer(anchor, obs))
            gains = 0.
            product = 1.
            for i in range(1, 2*p+1, 2):
                marginal = heated.sum(axis=tuple(k for k in range(1, 2*p+1)
                                                  if k not in [i, i+1]))
                gains += relative(marginal, np.multiply.outer(anchor, marginal.sum(axis=0)))
                product = np.multiply.outer(product, noise(i) @ short @ noise(i+1).T)
            loss = relative(obs, product)
            excess = loss-gains+total
            worst = max(worst, -excess, excess-p*dd-3*dh, total-trace(m)-3*dh, excess-old)
            if t == 0:
                worst = max(worst, abs(loss-p*trace(2*d)+trace(m)))
            old = excess
            cases += 1
    assert wrong > 1e-6 and worst < 1e-12
    print(f"transfer cases {cases}, maximum violation {worst:.3g}")
    print(f"reversing the pair likelihood changes log moment by up to {wrong:.8f}")


def opposite(order, points):
    # One SU(2) variable per row. The transfer between adjacent marks
    # is 1+k*x*y for scalar parts x,y. No spatial gauge projection.
    theta = math.pi*np.arange(1, order+1)/(order+1)
    x, y, z, w = [np.cos(theta).reshape([order if k == i else 1 for k in range(4)])
                  for i in range(4)]
    wt = 2*np.sin(theta)**2/(order+1)
    weights = np.einsum("i,j,k,l->ijkl", wt, wt, wt, wt)
    nodes, coeff = np.polynomial.legendre.leggauss(points)
    errors = []
    for k in (0.28, 0.56, 0.82):
        l = k*k/4
        norm = 1+(k/4)**4
        pair = (1+l*x*z)**2/norm
        clean = (1+k*x*y)*(1+k*y*z)*(1+k*z*w)*(1+k*w*x)/norm
        q0 = np.sum(weights*clean*np.log(clean/(pair*(1+l*y*w)**2/norm)))
        short = math.log1p((k/4)**2)
        long = math.log(norm)
        assert long <= q0 <= long+4*(short-long)
        assert np.max(abs(np.einsum("ijkl,j,l->ik", clean, wt, wt)
                          - pair[:, 0, :, 0])) < 1e-12

        def gain(a):
            # a=exp(-t), heat both X and Z. Y,W are exact.
            def second(v):
                return 0.25+(v*v-0.25)*a**8

            def arm(v):
                return 1+k*(y+w)*a**3*v+k*k*y*w*second(v)

            heated = arm(x)*arm(z)/norm
            joint_score = (k*(y+w)*a**3+2*k*k*y*w*a**8*x)/arm(x)
            marginal_score = ((2*l*a**6*z+2*l*l*a**8*x*second(z))
                              / (1+2*l*a**6*x*z+l*l*second(x)*second(z)))
            return np.sum(weights*heated*(1-x*x)*(joint_score-marginal_score)**2)

        diff = k*y/(1+k*x*y)-k*w/(1+k*x*w)
        clean_ci = np.sum(weights*clean*(1-x*x)*diff**2)
        integrated = sum(c*gain((1+b)/2)/((1+b)/2) for b, c in zip(nodes, coeff))
        errors.append([abs(clean_ci-gain(1)), abs(q0-integrated)])
    return np.max(errors, axis=0)


if __name__ == "__main__":
    np.seterr(all="raise")
    low, high = sphere(64), sphere(112)
    assert np.max(abs(low-high)) < 1e-8
    print("one-link sphere with two hidden signs, 3 parameter sets")
    print(f"largest relative tangent error (heat) {np.max(abs(high[:, 0]-1)):.3g}")
    print(f"largest relative tangent error (replacement) {np.max(abs(high[:, 1]-1)):.3g}")
    print(f"maximum Fisher and information derivative errors {np.max(high[:, 2:]):.3g}")
    transfer()
    coarse = opposite(14, 24)
    fine = opposite(20, 40)
    assert max(coarse) < 1e-7 and max(fine) < 1e-10
    print(f"opposite pairs, max initial error {fine[0]:.3g}, integral error {fine[1]:.3g}")
    print("python", sys.version.split()[0], "numpy", np.__version__,
          "nice", os.getpriority(os.PRIO_PROCESS, 0), "peak bytes", resident(),
          file=sys.stderr)
    assert resident() < 2_000_000_000
