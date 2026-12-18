"""PN65. Direct twisted-circle Gaussian checks independent of the mode formula."""

from math import cosh, pi, sinh
import resource

import numpy as np

from pressure65 import rotation


def maximum(a):
    return np.max(np.abs(a))


def test(d, x, close):
    period = 4*d
    w = x/d
    size = 3*period
    steps = [rotation(i % 3, 0.43 + i*0.09) for i in range(period)]
    identity = np.eye(3)
    axis = np.eye(size).reshape(period, 3, size)
    if close:
        steps[-1] = np.linalg.multi_dot(steps[:-1]).T
    winding = np.linalg.multi_dot(steps)
    cos_phase = (np.trace(winding)-1)/2
    diff = np.stack([axis[i] - steps[i] @ axis[(i+1) % period] for i in range(period)])
    matrix = diff.reshape(size, size)
    covariance = np.linalg.inv(matrix.T @ matrix + 4*sinh(w/2)**2*np.eye(size))
    score = diff[0] + steps[-1].T @ diff[-1]
    display = np.concatenate([axis[i] for i in range(0, period, d)])
    fitted = (score @ covariance @ display.T
              @ np.linalg.solve(display @ covariance @ display.T, display))
    forward = np.linalg.multi_dot(steps[:d])
    backward = np.linalg.multi_dot(steps[-d:]).T
    expected = (sinh(w)/sinh(x))*(backward @ axis[-d] - forward @ axis[d])
    assert maximum(fitted-expected) < 1e-8

    def variance(c):
        ratio = (2*cosh(2*x)-1-c)/(cosh(4*x)-c)
        return sinh(w)*sinh(2*x)*ratio/sinh(x)**2

    predicted = np.sort([variance(1), variance(cos_phase), variance(cos_phase)])
    observed = np.linalg.eigvalsh(fitted @ covariance @ fitted.T)
    assert maximum(observed-predicted) < 1e-8
    assert abs(variance(1) - 2*sinh(w)/sinh(2*x)) < 1e-8
    if close:
        cross = axis[0] @ covariance @ axis[d].T
        factor = cosh(x)/(2*sinh(w)*sinh(2*x))
        assert maximum(cross-factor*forward) < 1e-8
        assert maximum(cross-factor*forward.T) > 1e-6

    def prediction(k):
        r = np.linalg.multi_dot(steps[:k])
        a = sinh((k-1)*w)/sinh(k*w)
        b = sinh(w)/sinh(k*w)
        return (1-a)*axis[0] - b*r @ axis[k], a

    near, a_near = prediction(d-1)
    far, a_far = prediction(d)
    residual = near - far
    assert maximum(residual @ covariance @ residual.T - (a_far-a_near)*identity) < 1e-8
    print(d, x, "closed" if close else "twisted",
          "trace", round(sum(observed), 8), "near excess", round(a_far-a_near, 8))


if __name__ == "__main__":
    for args in [(3, 0.025), (5, 1.3), (11, 4.0)]:
        for closed in (False, True):
            test(*args, closed)
    width = 0.001
    radial = 0
    for i in range(45_000):
        r = (i+0.5)*width
        radial += 2*width*r**3/(pi*pi*sinh(r))
    assert abs(radial - pi*pi/4) < 1e-10
    print("radial and predicted", round(radial, 10), round(pi*pi/4, 10))
    print("inverse, prediction, variance and orientation checks passed, floating only")
    assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss < 1_900_000_000
