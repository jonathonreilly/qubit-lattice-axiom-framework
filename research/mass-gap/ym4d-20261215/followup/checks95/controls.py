"""Finite checks for AM95, FT95, CP95 and FD95. No sampling of a Wilson law."""
import os
import resource
import sys

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    assert os.environ[variable] == "1"
priority = os.getpriority(os.PRIO_PROCESS, 0)
assert priority > 0

import numpy as np

rng = np.random.default_rng(9521)
inv = np.linalg.inv
kron = np.kron
eye = np.eye


def memory():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    assert peak < 1_000_000_000
    return peak


def laplace(n, circle=False):
    diff = np.diff(eye(n), axis=0)
    if circle:
        diff = np.vstack((diff, eye(n)[0]-eye(n)[-1]))
    return diff.T @ diff


def matrices(d, kappa, paired, t):
    shift = np.roll(eye(4), 1, axis=1)
    A = 2 * eye(4)[[1, 0, 3, 2]] if paired else shift + shift.T
    w = np.arccosh(1 + kappa/2)
    x = d*w
    G = d*np.sinh(w)*(2*eye(4)/np.tanh(x) - A/np.sinh(x))
    B = inv(G)
    return B, B + 2*t*eye(4), inv(G + eye(4)/(2*t))


def pin_rows(d, paired):
    if paired:
        return kron(eye(2), laplace(2*d, True))
    return laplace(4*d, True)


def check_graph():
    # One fixed transverse frequency, vary the normal index. Embed an open
    # path in a strictly longer path. Solve full precision in position space.
    d, l, pad, mass, t = 3, 64, 3, .08, .63
    n = l + 2*pad
    kappa, F = np.linalg.eigh(laplace(l) + mass*eye(l))
    ext = np.pad(F, ((pad, pad), (0, 0)))
    U = np.array([matrices(d, k, False, t) for k in kappa])
    P = np.array([matrices(d, k, True, t) for k in kappa])
    w = np.arccosh(1+kappa/2)
    u = [np.sinh(h*w)/np.sinh(d*w) for h in range(1, d+1)]
    # Joint kernel of all row entries, both endpoints. In this scalar
    # nearest-neighbour problem one zero layer suffices.
    mult = [np.ones(l), 1/kappa]
    for z in [U[:, 0], P[:, 0], P[:, 2]]:
        for g in u:
            mult.extend(g*z[:, 0, j] for j in range(4))
    mult = np.stack(mult)
    trace = np.vstack([mult * f for f in F[[0, -1]]])
    _, singular, vh = np.linalg.svd(trace, full_matrices=True)
    rank = np.count_nonzero(singular > 1e-12)
    E = vh[rank:].T
    assert E.shape[1] > 5
    error = [np.max(abs(trace @ E))]
    lost = []
    # Direct global Green operator versus zero-extended local lift.
    J = laplace(n) + mass*eye(n)
    pin = kron(eye(4*d)[::d], eye(n))/np.sqrt(d)
    for paired, data in [(False, U), (True, P)]:
        A = kron(eye(4*d), J) + kron(pin_rows(d, paired), eye(n))
        for col in ([0, 2] if paired else [0]):
            H = A if col == 0 else A + pin.T@pin/(2*t)
            src = pin.T @ kron(eye(4), ext)
            direct = np.linalg.solve(H, src)
            blocks = data[:, col]
            local = np.einsum("kij,uk,vk->iujv", blocks, ext, eye(l))
            local = local.reshape(4*n, 4*l)
            delta = pin @ direct - local
            error.append(np.max(abs(delta @ kron(eye(4), E))))
            lost.append(np.max(abs(delta)))
            # Arbitrary complement, unnormalized pin test direction.
            test = kron(eye(4), E)
            y = rng.normal(size=4*n)
            clean = rng.normal(size=4*d*n)
            dtest = test @ rng.normal(size=test.shape[1])
            dx = direct @ dtest
            drow = local @ dtest
            dy = drow + 2*t*kron(eye(4), ext)@dtest if col == 0 else y*0
            lhs = (dx @ (A @ (clean+dx/2)) +
                   (dy-pin@dx) @ (y-pin@clean + (dy-pin@dx)/2)/(2*t))
            direction = kron(eye(4), ext)@dtest
            if col == 0:
                rhs = direction @ (y + dy/2)
            else:
                rhs = direction @ (pin@clean + drow/2) - drow@y/(2*t)
            error.append(abs(lhs-rhs))
            memory()
    print(f"path kernel {l} -> {E.shape[1]}   max error {max(error):.4g}")
    print(f"without boundary restriction min discrepancy {min(lost):.6g}")
    assert max(error) < 1e-9 and min(lost) > 1e-5


def kl(A, B):
    R = np.linalg.solve(B, A)
    sign, logdet = np.linalg.slogdet(R)
    assert sign > 0
    return (np.trace(R) - len(R) - logdet)/2


def check_scores():
    errors, costs = [], []
    for d in (2, 5, 11):
        for x in (.42, 1., 1.9, 3.5):
            k = 2*np.cosh(x/d)-2
            for t in (.17, .84, 2.5):
                direct = []
                for paired in (False, True):
                    C = inv(pin_rows(d, paired) + k*eye(4*d))[::d, ::d]/d
                    B, S, D = matrices(d, k, paired, t)
                    errors.append(np.max(abs(B-C)))
                    errors.append(np.max(abs(D - (C-C@inv(S)@C))))
                    direct.append((C, C+2*t*eye(4), D))
                B, S, D = direct[0]
                b, s, a = direct[1]
                M = S.copy()
                M[:2, 2:] = M[2:, :2] = 0
                T = B@inv(S) - b@inv(s)
                post = kl(D, a) + np.trace(inv(a)@T@S@T.T)/2
                costs.append(post)
                errors.append(abs(kl(B, b)-kl(S, s)-post))
                errors.append(abs(kl(S, s)-kl(S, M)-kl(M, s)))
                for R in (S, M):
                    v = inv(s)-inv(R)
                    energy = np.trace(v@S@v.T)
                    # Derivative from the trace and two log determinants.
                    derivative = (np.trace(inv(s)-inv(s)@inv(s)@R)
                                  + np.trace(inv(s)-inv(R)))
                    errors.append(abs(energy+derivative))
    print(f"36 time solves and force identities   max error {max(errors):.4g}")
    print(f"without posterior cost max discrepancy {max(costs):.6g}")
    assert max(errors) < 1e-9 and max(costs) > 1e-3


def check_labels():
    # Full joint endpoint, two path variables. The tag is not uniform
    # and labels correlate with endpoints.
    K = np.array([[1., .4, .2], [.4, 2., .6], [.2, .6, 1.5]])
    p = (K[:, None, :]*K[None, :, :])
    p /= p.sum(axis=-1, keepdims=True)
    ref = np.einsum("ija,ijb->ijab", p, p)
    tag = np.array([0, 1, 0])
    match = (tag[:, None] == tag)
    prob = p @ match
    tilted = ref*match/prob[:, :, :, None]
    err = max(np.max(abs(tilted.sum(axis=j)-p)) for j in (2, 3))
    ratios = np.where(match, tilted/ref, 1.)
    cost = (tilted*np.log(ratios)).sum(axis=(2, 3))
    err = max(err, np.max(abs(cost+(p*np.log(prob)).sum(axis=2))))
    rejected = ref*match
    rejected /= rejected.sum(axis=(2, 3), keepdims=True)
    bad = np.max(abs(rejected.sum(axis=3)-p))
    print(f"9 endpoint laws   max error {err:.4g}   max KL {cost.max():.6g}")
    print(f"conditioning both paths on a match changes marginal by {bad:.6g}")
    assert err < 1e-9 and cost.max() <= np.log(2) and bad > .01


if __name__ == "__main__":
    check_graph()
    check_scores()
    check_labels()
    print("PASS")
    print("Python", sys.version.split()[0], "NumPy", np.__version__,
          "nice", priority, "peak bytes", memory(), file=sys.stderr)
