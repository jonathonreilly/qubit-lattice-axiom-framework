"""Independent mask summation, finite transfer and scalar Gaussian controls."""
from itertools import product
from math import exp, log, pi, sqrt

from controls import memory, np, priority, sys


def info(a):
    p = a/a.sum()
    return np.sum(p*np.log(p/(p.sum(axis=0)[None, :]*p.sum(axis=1)[:, None])))


def mask_info(a, x, flags):
    groups = {}
    for i, row in enumerate(x):
        key = tuple(v for v, keep in zip(row, flags) if keep)
        groups.setdefault(key, np.zeros(a.shape[1]))
        groups[key] += a[i]
    return info(np.stack(list(groups.values())))


def ring(beta, d):
    rows = np.array(list(product((-1., 1.), repeat=2)))
    endpoints = np.array([np.r_[u, v] for u in rows for v in rows])
    potential = np.exp(.22*rows[:, 0]*rows[:, 1] + .13*rows[:, 0])
    T = np.exp(beta*rows@rows.T)*np.outer(potential, potential)
    T /= np.linalg.eigvalsh(T).max()
    power = lambda j: np.linalg.matrix_power(T, j)
    G = lambda j: log(np.trace(power(j)))
    joint = np.einsum("ij,jr,rs,si->ijrs", T, power(d-1), power(2*d), power(d))
    err = abs(log(joint.sum())-G(4*d))
    joint /= joint.sum()
    a = joint.reshape(16, 16)
    b1 = sum(info(joint[i].reshape(4, 16))*joint[i].sum() for i in range(4))
    b2 = sum(info(joint[:, j].reshape(4, 16))*joint[:, j].sum() for j in range(4))
    err = max(err, abs(info(a)-info(joint.sum(axis=1).reshape(4, 16))-b1))
    # The split removes the crossing interaction on the one-step
    # reference, at arbitrary (nonzero, asymmetric) observations.
    r = .73
    z = np.array([.31, -.87])
    y = np.sqrt(r)*rows[:, None, :]+beta/np.sqrt(r)*rows[None, :, :]
    split = T*np.exp(-.5*((y-z)**2).sum(axis=-1))
    err = max(err, np.linalg.svd(split, compute_uv=False)[1])
    bad = T*np.exp(-.5*((y+beta/np.sqrt(r)*rows[None, :, :]-z)**2).sum(axis=-1))
    p = 1-exp(-2*beta)
    retained = shared = 0.
    for flags in product((0, 1), repeat=4):
        retained += p**sum(flags)*(1-p)**(4-sum(flags))*mask_info(a, endpoints, flags)
    for flags in product((0, 1), repeat=2):
        shared += p**sum(flags)*(1-p)**(2-sum(flags))*mask_info(a, endpoints, flags*2)
    budget = G(4*d-1)-G(4*d)+b1+b2
    assert -1e-12 <= info(a)-retained <= budget+1e-12
    assert budget <= G(4*d-1)-G(4*d)+2*(G(2)-G(4*d))/(d-2)+1e-12
    return err, abs(retained-shared), np.linalg.svd(bad, compute_uv=False)[1]


def gaussian(P, h, n):
    # Direct integration for a binary label and two antipodal inputs.
    z = np.linspace(-14, 14, n+1)
    noise = np.exp(-.5*(z[:, None]-sqrt(h)*np.array([-1., 1.]))**2)/sqrt(2*pi)
    a = noise@P
    b = a.sum(axis=1)[:, None]*P.sum(axis=0)[None, :]
    f = np.sum(a*np.log(a/b), axis=1)
    return (f[0]+f[-1]+4*f[1:-1:2].sum()+2*f[2:-1:2].sum())*28/(3*n)


def check():
    data = np.array([ring(b, d) for b in (.11, .55, .86) for d in (4, 6, 9)])
    err, shared, wrong = data.max(axis=0)
    print(f"9 rings   max identity error {err:.4g}")
    print(f"shared masks change information by up to {shared:.6g}")
    print(f"wrong shift second singular value up to {wrong:.6g}")
    assert err < 1e-10 and min(shared, wrong) > 1e-5
    errors, slack = [], []
    for P in (np.array([[.2, .1], [.15, .55]]),
              np.array([[.45, .04], [.03, .48]])):
        for h in (.01, .35, 1., 4., 12.):
            f = gaussian(P, h, 2048)
            errors.append(abs(f-gaussian(P, h, 1024)))
            slack.append((1-exp(-h))*info(P)-f)
    print(f"10 Gaussian comparisons   grid change {max(errors):.4g}   min slack {min(slack):.4g}")
    assert max(errors) < 1e-10 and min(slack) > 0
    print("PASS")
    print("Python", sys.version.split()[0], "NumPy", np.__version__,
          "nice", priority, "peak bytes", memory(), file=sys.stderr)


if __name__ == "__main__":
    check()
