"""Circle quadrature for the cut and the two posterior scores. No SU(2) limit."""
import os
import sys

import numpy as np

from controls import memory


def heat(p, t, axes):
    n = p.shape[0]
    k = np.fft.fftfreq(n, 1/n)
    for axis in axes:
        shape = [1]*p.ndim
        shape[axis] = n
        p = np.fft.ifft(np.fft.fft(p, axis=axis)*np.exp(-t*k*k).reshape(shape),
                        axis=axis).real
    assert p.min() > 0
    return p


def score(p):
    n = p.shape[0]
    k = np.fft.fftfreq(n, 1/n)
    return np.fft.ifft(np.fft.fft(p, axis=0)*(1j*k).reshape(
        [n]+[1]*(p.ndim-1)), axis=0).real/p


def kl(p, q):
    return np.mean(p*np.log(p/q))


def test(n):
    x = np.arange(n)*2*np.pi/n
    v = 1+.12*np.cos(x)
    step = np.outer(v, v)*(1+.91*np.cos(x[:, None]-x))
    op = step/n
    op /= np.linalg.eigvalsh(op)[-1]

    def kernel(r):
        return n*np.linalg.matrix_power(op, r)

    def G(r):
        return np.log(np.trace(np.linalg.matrix_power(op, r)))

    d, depth, time, eps = 2, 1, .16, 1.e-5
    size = 4*d
    # The two terminal rows are axes 1 and 2. Keep the return arc in P.
    pi = kernel(size).diagonal()/np.exp(G(size))
    arm = kernel(depth)
    core = arm[:, :, None]*arm[:, None, :]
    P = core*kernel(size-2*depth)[None, :, :]/np.exp(G(size))
    Q = core*np.sqrt(np.outer(pi, pi))[None, :, :]
    Q /= Q.mean()
    U = heat(P, time, [0])
    left, right = U.mean(axis=2), U.mean(axis=1)
    join = left[:, :, None]*right[:, None, :]/left.mean(axis=1)[:, None, None]
    cut = kl(P, Q)
    price = G(size-2*depth)-G(size)
    err = [abs(kl(U, Q)-kl(U, join)-kl(join, Q)),
           np.max(abs(score(P)-score(Q)))]
    assert 0 < cut < price and kl(U, join) > 0.
    # Densities use normalized Haar on the grid, not counting measure.
    r = kernel(d)
    long = (r[:, :, None, None]*r[None, :, :, None] *
            r[None, None, :, :]*r[:, None, None, :])/np.exp(G(size))
    short = r*r/np.exp(G(2*d))
    xi = G(2*d)+G(6*d)-2*G(4*d)
    err += [abs(long.mean()-1), abs(short.mean()-1),
            abs(np.log(np.mean(long.mean(axis=(2, 3))**2/short))-xi)]
    assert 0 < xi < G(2*d)-G(4*d)
    memory()

    def losses(t):
        w = heat(long, t, range(4))
        v = heat(short, t, range(2))
        m = w.mean(axis=(2, 3))
        return np.array([kl(w, v[:, :, None, None]*v[None, None, :, :]),
                         kl(m, v)])

    W = heat(long, time, range(4))
    M = W.mean(axis=(2, 3))
    V = heat(short, time, range(2))
    b, p, s = score(W), score(M), score(V)
    total = np.mean(W*(b-s[:, :, None, None])**2)
    first = np.mean(W*(b-p[:, :, None, None])**2)
    second = np.mean(M*(p-s)**2)
    wrong = np.mean(V*(p-s)**2)
    slope = (losses(time-eps)-losses(time+eps))/(2*eps)
    err += [abs(total-first-second), abs(slope[0]-4*total), abs(slope[1]-2*second)]
    print('nodes', n, 'cut vs price', f'{cut:.9g}', f'{price:.9g}',
          'two scores', f'{first:.9g}', f'{second:.9g}',
          'wrong-law error', f'{abs(wrong-second):.3g}',
          'max identity error', f'{max(err):.3g}')
    assert abs(wrong-second) > 1.e-7 and min(first, second) > 0.
    if n >= 24:
        assert max(err) < 2.e-7
    memory()


if __name__ == '__main__':
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 1
    for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
        assert os.environ[key] == '1'
    for count in (16, 24, 32):
        test(count)
    print('Finite circle transfer only.')
    print('peak resident bytes', memory(), file=sys.stderr)
