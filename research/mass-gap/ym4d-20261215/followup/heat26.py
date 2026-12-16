"""Finite matrix diagnostics for HC26; numpy required. Not a continuum check."""
import numpy as np

rng = np.random.default_rng(261216)


def coeff(block):
    """Uniform arbitrary-weight reverse row TV bound from cross ratios."""
    log_b = np.log(block)
    # For any two rows, log ratio osc gives likelihood bound after weighting.
    cross = max(np.ptp(log_b[i] - log_b[j])
                for i in range(len(block)) for j in range(len(block)))
    return np.tanh(cross / 4)


def ordered_product(ms):
    ans = np.eye(len(ms[0]))
    for mat in ms:
        ans = mat @ ans
    return ans


def diagnostics(beta, fields, spins, rotate):
    p_period, ns = len(fields), len(spins)
    ell, nruns = 2, 4
    length = 1 + ell * nruns
    kernels = [np.exp(beta * (spins @ a)[:, None]
                      + beta * (spins @ (rotate if t == 0 else np.eye(4))
                                @ spins.T)) / ns
               for t, a in enumerate(fields)]
    cyc = ordered_product(kernels)
    eigs, ev = np.linalg.eig(cyc)
    lead = np.argmax(eigs.real)
    rho = eigs[lead].real
    p = ev[:, lead].real
    p /= p.sum()
    gs = []
    for mat in kernels:
        p = mat @ p
        gs.append(p.sum())
        p /= p.sum()
    assert abs(np.log(rho) - np.sum(np.log(gs))) < 3e-10
    hats, bs = [], []
    raw_osc_ratio_max = 0.0
    for t in range(p_period):
        window = [kernels[s % p_period] for s in range(t-length, t)]
        assert len(window) == length
        b = np.prod([coeff(ordered_product(window[j:j+ell]))
                     for j in range(1, length, ell)])
        p0 = np.ones(ns)/ns
        for mat in window:
            p0 = mat @ p0
            p0 /= p0.sum()
        gh = (kernels[t] @ p0).sum()
        hats.append(gh)
        bs.append(b)
        err = abs(np.log(gh) - np.log(gs[t]))
        assert err <= 4*beta*b + 2e-11
        raw_osc_ratio_max = max(raw_osc_ratio_max, err / max(4*beta*b, 1e-14))
    logz = np.log(np.trace(cyc))
    assert abs(logz - np.log(rho)) <= 4*beta*bs[0] + 2e-11
    err = logz - sum(np.log(hats))
    penalty = 8*beta*sum(bs)
    assert abs(err) <= penalty + 2e-11
    loss = err + penalty
    assert -2e-11 <= loss <= 2*penalty + 2e-11
    return logz, loss, penalty, raw_osc_ratio_max


def main():
    ns, p_period = 15, 17
    spins = rng.normal(size=(ns, 4))
    spins /= np.linalg.norm(spins, axis=1)[:, None]
    rotation = np.linalg.qr(rng.normal(size=(4,4)))[0]
    if np.linalg.det(rotation) < 0:
        rotation[:, 0] *= -1
    # Correlated exterior mixture: two fields share a random base, not IID replicas.
    base = rng.normal(size=(p_period, 4))
    ordinary, lower, penalties = [], [], []
    max_ratio = 0
    for beta in [.25, .55, 1.05]:
        for _ in range(8):
            z = loss = bound = 0
            for sign in [-1, 1]:
                fields = base + sign*rng.normal(scale=.2, size=base.shape)
                fields *= np.minimum(1., 4/np.linalg.norm(fields, axis=1))[:, None]
                lz, ll, b, ratio = diagnostics(beta, fields, spins, rotation)
                z += lz
                loss += ll
                bound += 2*b
                max_ratio = max(max_ratio, ratio)
            ordinary.append(z)
            lower.append(z-loss)
            penalties.append(bound)
    # Jensen under the actual, nonuniform exterior posterior.
    offset = max(ordinary)
    w = np.exp(np.array(ordinary)-offset)
    z0 = sum(w)
    z1 = sum(np.exp(np.array(lower)-offset))
    actual = np.log(z0/z1)
    bound = sum(w*np.array(penalties))/z0
    assert -1e-12 <= actual <= bound+1e-12
    print("48 periodic rotated chain checks passed; max increment/bound", max_ratio)
    print("correlated exterior log loss / original Jensen bound", actual, bound)
    for a in [0.1, 0.01, 0.001]:
        lam = np.exp(-a*a)
        slow = np.array([[1+lam, 1-lam], [1-lam, 1+lam]])/2
        p = round(2/a)
        h = np.trace(np.linalg.matrix_power(slow, p))
        assert abs(h - (1+np.exp(-p*a*a))) < 1e-9
        print("slow exterior: a, physical edge, normalized heat", a, a, h)

if __name__ == "__main__":
    main()
