"""Three pair laws at a single asymmetric circle site and the entropy comparison.
These are finite checks of PL172i. They do not test thermodynamic convergence.
"""
import numpy as np

errors = []


def check(left, right):
    errors.append(abs(left-right))
    assert errors[-1] < 5e-12, (left, right)


def asymmetric(beta):
    # Exact Gibbs dependence at x. The exterior law is deliberately asymmetric.
    theta = (np.arange(97)*2*np.pi/97)[:, None]
    angles = theta - np.array([.21, 1.09, 3.75])
    ell = beta*np.cos(angles)+.24*np.sin(2*theta)
    u = -beta*np.sin(angles)+.48*np.cos(2*theta)
    lap = -beta*np.cos(angles)-.96*np.sin(2*theta)
    divergence = lap+u*u
    H = divergence[:, :, None]+u[:, :, None]*u[:, None, :]
    weight = np.exp(ell)
    pair = weight[:, :, None]*weight[:, None, :]
    check(np.max(abs(np.mean(pair*H, axis=0))), 0.)
    joint = pair*np.array([[.2, .4, 2.1], [1., .8, 3.9], [.05, .5, .17]])
    joint /= joint.sum()
    x = joint.sum((1, 2))
    fwd = joint.sum(2)
    back = joint.sum(1)
    cut = weight*np.array([.5, 2., .6])
    cut /= cut.sum(1, keepdims=True)

    # G is the backward label. Sum the three pair laws without taking derivatives.
    prediction = joint/back[:, None, :]
    first = np.einsum('xac,xbc,xc->xab', prediction, prediction, back)
    second = fwd[:, :, None]*cut[:, None, :]
    third = cut[:, :, None]*back[:, None, :]
    for law in (first, second, third):
        check(law.sum(), 1.)
    gain = ((first-second+third)*H).sum()
    mu = (prediction*u[:, :, None]).sum(1)
    b = (cut*u).sum(1)
    check(gain, np.sum(back*(mu-b[:, None])**2))
    # Mixing with a forward step twice should not give this square.
    bad = abs(((second.swapaxes(1, 2)-third)*H).sum())
    assert gain > 0 and bad > .005

    # Reverse cut from the actual outer row, then use the conditional cut step.
    m = weight @ np.array([.5, 2., .6])
    reverse = weight*m[:, None]
    reverse /= reverse.sum(0)
    ref = (fwd.sum(0)*reverse)[:, :, None]*cut[:, None, :]
    price = np.sum(fwd*np.log(fwd/(fwd.sum(0)*reverse)))
    delta = np.sum(joint*np.log(prediction/cut[:, :, None]))
    spent = np.sum(first*np.log(first/ref))
    assert spent <= price+delta+1e-13
    check(np.sum(ref*H), 0.)
    check(np.sum(x), 1.)
    print(f"beta={beta} square={gain:.9g} wrong side={bad:.9g} budget slack={price+delta-spent:.9g}")


def intervals():
    # A nonreversible stationary chain and a symmetric positive transfer comparison.
    P = np.array([[.2, .7, .1], [.1, .2, .7], [.7, .1, .2]])
    D = np.array([[2.2, .2, .4], [.1, 1.3, .2], [.1, .4, 1.1]])
    T = D@D.T
    values, vec = np.linalg.eigh(T)
    psi = abs(vec[:, -1])
    T /= values[-1]
    price = np.sum(P*np.log(P/(T*psi[None, :]/psi[:, None])))/3
    for gap in range(1, 12):
        q = np.linalg.matrix_power(P, gap)
        t = np.linalg.matrix_power(T, gap)
        ref = t*psi[None, :]/psi[:, None]
        info = np.sum(q*np.log(3*q))/3
        cost = np.sum(q*np.log(q/ref))/3
        trial = np.sum(q*np.log(3*ref))/3
        check(info, cost+trial)
        assert cost <= gap*price+1e-13
        assert trial <= np.log(np.trace(t))+1e-13


if __name__ == "__main__":
    for coupling in (.6, 1.4, 2.7):
        asymmetric(coupling)
    intervals()
    print(f"{len(errors)} comparisons, maximum absolute error {max(errors):.5g}")
