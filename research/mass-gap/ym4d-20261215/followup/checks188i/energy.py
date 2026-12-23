"""EC188i. Test a determinant split and full-neighbor redraw in a finite system."""
import itertools
import numpy as np


def test():
    m, d, num = 2, 2, 4
    j, k = 7, 4
    rho = .5
    bits = np.array(list(itertools.product([-1., 1.], repeat=m+d)))
    rows = np.repeat(bits, num, axis=0)
    theta = np.tile(np.arange(1, num+1)*np.pi/(num+1), len(bits))
    p = np.sin(theta)**2
    p /= p.sum()
    f = np.tanh(rows[:, m:].sum(axis=1)+np.cos(theta))
    df = -np.sin(theta)*(1-f*f)
    signs = rows[:, None, :m]*rows[None, :, :m]
    weight = np.sqrt(np.outer(p, p))
    lam = p @ (f*f)

    def crossing(r):
        a = np.prod(1+r*signs, axis=-1)
        b = np.prod(1-r*signs, axis=-1)
        return (a+b)/2, (a-b)/2

    a, b = crossing(rho)
    t = weight*(a+b*np.outer(f, f))
    dt = weight*b*np.outer(df, f)
    kj = np.linalg.matrix_power(t, j)
    z = np.sum(kj**2)
    prev = np.linalg.matrix_power(t, j-1)
    dx = dt @ prev
    dxz = dt @ np.linalg.matrix_power(t, j-2) @ dt.T
    l = (kj*dxz-dx*dx.T)/z
    r = rho**j
    alpha = lam**(j-1)
    exact = alpha/z*(1+r*r)**(m-1)*r*(p @ abs(df))**2
    w = rows[:, 0]*np.sign(df)
    observed = w @ l @ w
    assert abs(observed/exact-1) < 2e-12
    # Pair energy truncation in an eigenbasis of the actual step.
    eig, u = np.linalg.eigh(t)
    ok = eig > 1e-12
    eig, u = eig[ok], u[:, ok]
    du = (dt @ u)/eig
    cut = 1.6
    low, high = np.zeros_like(t), np.zeros_like(t)
    for i, h in itertools.combinations(range(len(eig)), 2):
        e = -np.log(eig[i]*eig[h])
        v = u[:, i]*du[:, h]-u[:, h]*du[:, i]
        co = np.exp(-j*e)
        top = np.exp(-(j-k)*(cut+abs(e-cut))-k*e)
        low += (co-top)*np.outer(v, v)/z
        high += top*np.outer(v, v)/z
    err = np.linalg.norm(l-low-high)/np.linalg.norm(l)
    print("signed, pair split relative error, low and high", observed, err, w @ low @ w, w @ high @ w)
    assert err < 1e-11
    assert min(w @ low @ w, w @ high @ w) > 1e-9
    assert min(np.linalg.eigvalsh(low)[0], np.linalg.eigvalsh(high)[0]) > -1e-13
    # Integrate both real adjacent rows. Compute the conditional second moment
    # once via recentering and once via drawing the active value twice.
    score = dx/kj
    variance = np.sum(dx*dx)/z
    redraw = 0.
    wrong = variance
    for ii in range(len(bits)):
        ids = np.arange(num)+num*ii
        pair = t[:, ids].T[:, :, None]*t[:, ids].T[:, None, :]
        den = pair.sum(axis=0)
        # Sum a full old-and-new pair of distinct active values.
        for a, b in itertools.combinations(range(num), 2):
            change = score[:, ids[a]]-score[:, ids[b]]
            redraw += np.sum(((prev.T*change**2) @ prev)*(pair[a]*pair[b]/den))/z
        for x in range(len(p)):
            hidden = np.outer(prev[x], prev[x])
            first = np.einsum('a,aij->ij', score[x, ids], pair)
            variance -= np.sum(hidden*first**2/den)/z
            # Adverse substitution removes both neighbors before drawing.
            wrong -= np.sum(hidden*first)**2/np.sum(hidden*den)/z
    print("recentered, two draws, wrong conditioning", variance, redraw, wrong)
    assert variance > 0 and abs(variance/redraw-1) < 2e-10
    assert wrong > 1.01*variance


if __name__ == "__main__":
    test()
