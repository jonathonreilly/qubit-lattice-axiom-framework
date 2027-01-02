#!/usr/bin/env python3
"""One-loop (Gaussian) coefficient h1(d,n) of the one-wall stiffness
   H(d) = beta + h1(d,n) + O(1/beta)   (fixed box),
for SU(2) Wilson on a slab of height d over a periodic (Z/n)^Ds spatial torus,
flat walls, twist exp(theta X) on the s-links of the wall t=0.
Wall-anchored axial frame; fields a_mu(x,t), t=1..d-1 and tau_x (top temporal links).
Floating point guide only.  Usage: oneloop.py d n [Ds] [mu2 ...]
"""
import sys, itertools, numpy as np

def run(d, n, Ds=3, mu2s=(), sym=True):
    s = 0
    m = Ds*(d-1) + 1
    itau = m-1
    idx = lambda mu, t: (t-1)*Ds + mu       # t in 1..d-1
    c = lambda t: 1.0 - t/d
    ks = 2*np.pi*np.arange(n)/n
    tot = dict(T1=0.0, T2=0.0, VFF=0.0, VBB=0.0, VFB=0.0, T1u1=0.0)
    res = {mu2: 0.0 for mu2 in mu2s}
    # batch over last momentum component
    pl = ks
    B = n
    def acc(pre, wgt):
        # pre: tuple of the first Ds-1 momentum components
        p = [np.full(B, x) for x in pre] + [pl]
        e = [np.exp(1j*pp) for pp in p]          # e^{i p_mu}
        rows = []   # list of (B,m) arrays: linear forms
        tag = []
        # time rows: a_mu(t)-a_mu(t+1), t=0..d-1
        for t in range(d):
            for mu in range(Ds):
                L = np.zeros((B, m), complex)
                if t >= 1: L[:, idx(mu, t)] += 1
                if t+1 <= d-1: L[:, idx(mu, t+1)] -= 1
                else: L[:, itau] -= (1 - e[mu])
                rows.append(L); tag.append(('t', t, mu))
        for t in range(1, d):
            for mu in range(Ds):
                for nu in range(mu+1, Ds):
                    L = np.zeros((B, m), complex)
                    L[:, idx(mu, t)] += (1 - e[nu])
                    L[:, idx(nu, t)] -= (1 - e[mu])
                    rows.append(L); tag.append(('s', t, mu, nu))
        Lm = np.stack(rows, axis=1)              # (B, R, m)
        K = np.conj(np.swapaxes(Lm, 1, 2)) @ Lm
        zero = np.ones(B, bool)
        for pp in p: zero &= (np.abs(np.sin(pp/2)) < 1e-12)
        K[zero, itau, itau] = 1.0
        C = np.linalg.inv(K)
        # T1: sum over time-s rows of L C L^dagger
        LC = Lm @ C
        diag = np.einsum('brc,brc->br', LC, Lm.conj()).real
        t1 = 0.0
        for r, tg in enumerate(tag):
            if tg[0] == 't' and tg[2] == s:
                t1 += diag[:, r]
        # tau zero mode contributes nothing (its L entries vanish at p=0)
        tot['T1'] += float((wgt*(-3.0/(2*d))*t1).sum())
        tot['T1u1'] += float((wgt*(-1.0/(2*d))*t1).sum())
        # T2
        t2 = np.zeros(B)
        for t in range(1, d):
            for j in range(Ds):
                if j == s: continue
                mj = ((1 - e[j])*C[:, idx(s, t), idx(j, t)] + e[s]*C[:, idx(j, t), idx(j, t)]).real
                t2 += 8*d*c(t)**2*mj
        tot['T2'] += float((wgt*t2).sum())
        # W matrices
        WF = np.zeros((B, m, m), complex); WB = np.zeros((B, m, m), complex)
        def add(W, A, Bi, q, ph):
            W[:, A, Bi] += q*ph
            W[:, Bi, A] -= q*np.conj(ph)
        one = np.ones(B, complex)
        for t in range(1, d-1):
            add(WF, idx(s, t), idx(s, t+1), 1.0/d, one)
        if d >= 2:
            add(WF, idx(s, d-1), itau, 1.0/d, one)
            add(WF, idx(s, d-1), itau, -1.0/d, e[s])
        add(WF, itau, itau, -1.0/d, e[s])
        for t in range(1, d):
            for j in range(Ds):
                if j == s: continue
                ct = c(t)
                add(WB, idx(s, t), idx(j, t), 2*ct, one)                # a_s(x) x a_j(x)
                add(WB, idx(j, t), idx(j, t), 2*ct, np.conj(e[s]))      # a_j(x+s) x a_j(x): r_B-r_A = -s
                add(WB, idx(s, t), idx(j, t), -2*ct, np.conj(e[j]))     # -a_s(x+j) x a_j(x)
        def trf(W1, W2):
            A1 = W1 @ C                                   # (W1 C)_{ad}
            A2 = np.conj(np.swapaxes(W2, 1, 2)) @ C       # (W2^dagger C)_{da}
            return np.einsum('bad,bda->b', A1, A2).real
        vff = trf(WF, WF); vbb = trf(WB, WB); vfb = trf(WF, WB)
        tot['VFF'] += float((wgt*vff).sum()); tot['VBB'] += float((wgt*vbb).sum()); tot['VFB'] += float((wgt*vfb).sum())
        W = WF + WB
        for mu2 in mu2s:
            G = np.linalg.inv(K + mu2*np.eye(m))
            Dm = 0.5*mu2*(G @ W + W @ G)
            res[mu2] += float((wgt*trf(Dm, Dm)).sum())
    if sym:
        # use p -> -p symmetry per component for the first Ds-1 components (checked against sym=False)
        half = list(range(n//2 + 1))
        def w1(i): return 1.0 if (i == 0 or 2*i == n) else 2.0
        for pre in itertools.product(half, repeat=Ds-1):
            wg = 1.0
            for i in pre: wg *= w1(i)
            acc(tuple(ks[i] for i in pre), wg)
    else:
        for pre in itertools.product(range(n), repeat=Ds-1):
            acc(tuple(ks[i] for i in pre), 1.0)
    vol = n**Ds
    out = {k: v/vol for k, v in tot.items()}
    T3 = -d*(out['VFF'] + out['VBB'] + 2*out['VFB'])
    h1 = out['T1'] + out['T2'] + T3
    r = dict(d=d, n=n, Ds=Ds, T1=out['T1'], T2=out['T2'], VFF=d*out['VFF'], VBB=d*out['VBB'], VFB=d*out['VFB'],
             T3=T3, h1=h1, h1_u1=out['T1u1'])
    for mu2 in mu2s: r['res_%g' % mu2] = d*res[mu2]/vol
    return r

if __name__ == '__main__':
    d = int(sys.argv[1]); n = int(sys.argv[2]); Ds = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    mu2s = tuple(float(x) for x in sys.argv[4:])
    r = run(d, n, Ds, mu2s)
    print(' '.join('%s=%s' % (k, ('%.8f' % v) if isinstance(v, float) else v) for k, v in r.items()))
