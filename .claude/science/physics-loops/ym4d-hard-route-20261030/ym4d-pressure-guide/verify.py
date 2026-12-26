"""Finite positive-law check, independent integral and field normalization."""
import math
import numpy as np
from analyze import statistics

# Symmetric magnetic energies at fixed electric energy; mimics the flip at lambda=0.
electric = np.array([0, 0, .6, .6, 1.3, 1.3])
mag = np.array([.25, 1.75, .5, 1.5, .75, 1.25])
base = np.array([1, 1, 3, 3, 2, 2])


def law(b, lam):
    w = base*np.exp(-b*(electric+lam*mag))
    return w/w.sum()


def integral(b, lam):
    # Composite Simpson on the actual third-cumulant integrand of (12).
    v = np.linspace(lam, 1, 513)
    w = base*np.exp(-b*(electric+v[:,None]*mag))
    w /= w.sum(axis=1)[:,None]
    mean = (w*mag).sum(axis=1)
    third = (w*(mag-mean[:,None])**3).sum(axis=1)
    f = (1-v)**2*third
    return b**3*(1-lam)/(3*512)*(f[0]+f[-1]+4*sum(f[1:-1:2])+2*sum(f[2:-1:2]))


def compressed(b, lam):
    w = law(b, lam)
    x, y = b*(electric+lam*mag)-.317, b*mag+1.71
    z = (mag-1)**2
    row = np.array([0,0,w@x,w@y,w@(x*x),w@(x*y),w@(y*y),w@(x*x*y),
                    w@(x*y*y),w@(x*x*y*y),w@z,w@(z*x),w@(z*x*x),0,0,0])
    return statistics(row,b,round(2*lam))[0]


def main():
    b, h = 1.75, .001
    print('lambda,integral_second_difference,endpoint_response,absolute_error')
    for lam in (0, .5):
        # Five-point second derivative. This path never evaluates J or its cumulants.
        vals = [integral(b+i*h,lam) for i in (-2,-1,0,1,2)]
        numerical = np.dot([-1,16,-30,16,-1], vals)/(12*h*h)
        endpoint = 2*(compressed(b,lam)-compressed(b,1))
        error = abs(numerical-endpoint)
        if not math.isfinite(error) or error > 2e-8:
            raise ValueError(f'interpolation check {lam}: {error}')
        print(f'{lam},{numerical:.12g},{endpoint:.12g},{error:.6g}')


if __name__ == '__main__':
    main()
